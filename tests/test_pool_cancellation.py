from __future__ import annotations

import asyncio
import socket
from typing import Any

import anyio
import pytest
import sniffio

from zapros import AsyncClient
from zapros._async_pool import AsyncHttp1ConnectionPool
from zapros._handlers._std._async import AsyncStdNetworkHandler
from zapros._handlers._std._async_http1 import AsyncHttp1Connection
from zapros._handlers._std._common import BrokenConnectionError
from zapros._io._asyncio import AsyncIOStream, AsyncIOTransport

KEY: Any = ("http", "example.com", 80)
LIMIT = 2


class FakeConn:
    is_closed = False

    async def aclose(self) -> None:
        await anyio.sleep(0)

    def can_handle_request(self) -> bool:
        return True

    async def send_request(self, *args: Any, **kwargs: Any) -> Any:
        raise BrokenConnectionError()


class FakeStream:
    async def close(self) -> None:
        pass

    async def abort(self) -> None:
        pass


async def assert_all_slots_free(pool: AsyncHttp1ConnectionPool, key: Any = KEY, limit: int = LIMIT) -> None:
    with anyio.fail_after(2):
        for _ in range(limit):
            await pool.acquire_reservation(key)


@pytest.mark.parametrize("operation", ["release", "release_reuse", "release_reservation"])
async def test_cancelled_release_frees_the_slot(operation: str) -> None:
    pool = AsyncHttp1ConnectionPool(max_connections_per_host=LIMIT)
    for _ in range(LIMIT):
        await pool.acquire(KEY)

    for _ in range(LIMIT):
        with anyio.CancelScope() as scope:
            scope.cancel()
            if operation == "release_reservation":
                await pool.release_reservation(KEY)
            else:
                conn: Any = FakeConn()
                await pool.release(KEY, conn, reuse=operation == "release_reuse")

    await assert_all_slots_free(pool)


@pytest.mark.parametrize("operation", ["acquire", "acquire_reservation"])
async def test_cancelled_acquire_does_not_keep_the_slot(operation: str) -> None:
    pool = AsyncHttp1ConnectionPool(max_connections_per_host=LIMIT)

    async def acquire_in(scope: anyio.CancelScope) -> None:
        with scope:
            await getattr(pool, operation)(KEY)
            await pool.release_reservation(KEY)

    # Cancel a waiter at the moment it is handed the slot.
    for _ in range(20):
        await assert_all_slots_free(pool)
        async with anyio.create_task_group() as tg:
            scope = anyio.CancelScope()
            tg.start_soon(acquire_in, scope)
            await anyio.wait_all_tasks_blocked()
            await pool.release_reservation(KEY)
            scope.cancel()
        await pool.release_reservation(KEY)

    await assert_all_slots_free(pool)


async def test_cancelled_waiter_does_not_leak_host_state() -> None:
    pool = AsyncHttp1ConnectionPool(max_connections_per_host=1)
    await pool.acquire(KEY)

    with anyio.move_on_after(0.01):
        await pool.acquire(KEY)

    await pool.release_reservation(KEY)
    assert pool._states == {}


async def test_slot_is_freed_when_a_retry_fails_to_register_http2() -> None:
    handler = AsyncStdNetworkHandler(http2=True, http1={"max_connections_per_host": 1})
    broken: Any = FakeConn()

    async def new_conn(*args: Any, **kwargs: Any) -> Any:
        return FakeConn()

    handler._new_conn = new_conn  # type: ignore[method-assign]
    pool = handler._http1_pool

    async def acquire(key: Any) -> Any:
        await pool.acquire_reservation(key)
        keys.append(key)
        return broken

    keys: list[Any] = []
    pool.acquire = acquire  # type: ignore[method-assign]
    # Registering in a closed pool raises.
    await handler._http2_pool.close_all()

    with pytest.raises(RuntimeError, match="Pool is closed"):
        await AsyncClient(handler=handler).get("http://example.com/")

    await assert_all_slots_free(pool, keys[0], 1)


@pytest.mark.no_pyodide
async def test_cancelled_upload_frees_the_slot_when_the_peer_stops_reading() -> None:
    # The backlog completes the handshake, but nobody ever reads the body.
    with socket.create_server(("127.0.0.1", 0)) as server:
        url = f"http://127.0.0.1:{server.getsockname()[1]}/"
        handler = AsyncStdNetworkHandler(http1={"max_connections_per_host": LIMIT})
        client = AsyncClient(handler=handler)

        async def upload() -> None:
            await client.put(url, body=b"x" * 20_000_000)

        async def cancel_once() -> None:
            # Raise inside the request once, as `asyncio.Task.cancel()` does. anyio would keep cancelling.
            tasks = [asyncio.create_task(upload()) for _ in range(LIMIT)]
            await asyncio.sleep(0.2)
            for task in tasks:
                task.cancel()
            done, pending = await asyncio.wait(tasks, timeout=5)
            for task in pending:
                task.cancel()
            assert not pending
            assert all(task.cancelled() for task in done)

        if sniffio.current_async_library() == "asyncio":
            await cancel_once()
        else:
            async with anyio.create_task_group() as tg:
                for _ in range(LIMIT):
                    tg.start_soon(upload)
                await anyio.sleep(0.2)
                tg.cancel_scope.cancel()

        assert all(state.semaphore._value == LIMIT for state in handler._http1_pool._states.values())


async def test_cancelled_retry_does_not_free_a_slot_it_never_took() -> None:
    handler = AsyncStdNetworkHandler(http2=True, http1={"max_connections_per_host": 1})
    pool = handler._http1_pool
    keys: list[Any] = []

    async def acquire_broken_http2(key: Any) -> Any:
        # Another request holds the only HTTP/1 slot.
        await pool.acquire_reservation(key)
        keys.append(key)
        return FakeConn()

    async def new_conn(*args: Any, **kwargs: Any) -> Any:
        stream: Any = FakeStream()
        return AsyncHttp1Connection(stream, pool=pool)

    handler._http2_pool.acquire = acquire_broken_http2  # type: ignore[method-assign]
    handler._new_conn = new_conn  # type: ignore[method-assign]

    with anyio.move_on_after(0.05) as scope:
        await AsyncClient(handler=handler).get("http://example.com/")

    assert scope.cancelled_caught
    assert pool._states[keys[0]].semaphore._value == 0


@pytest.mark.no_pyodide
@pytest.mark.parametrize("anyio_backend", ["asyncio", ("asyncio", {"use_uvloop": True})])
async def test_close_delivers_written_data_to_a_slow_peer() -> None:
    received = 0
    done = asyncio.Event()

    async def slow_peer(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        nonlocal received
        writer.transport.pause_reading()  # type: ignore[attr-defined]
        await asyncio.sleep(1.5)
        writer.transport.resume_reading()  # type: ignore[attr-defined]
        while data := await reader.read(65536):
            received += len(data)
        writer.close()
        done.set()

    server = await asyncio.start_server(slow_peer, "127.0.0.1", 0)
    stream = await AsyncIOTransport().aconnect(*server.sockets[0].getsockname())
    assert isinstance(stream, AsyncIOStream)
    sent = 0
    while stream._writer.transport.get_write_buffer_size() < 20_000:
        sent += await stream.write_all(b"x" * 4096)

    await stream.close()
    await asyncio.wait_for(done.wait(), 5)
    server.close()
    assert received == sent
