from __future__ import annotations

import asyncio
from typing import TYPE_CHECKING, Any, Callable, Literal, Optional, TypeVar, cast

from typing_extensions import override

from zapros._constants import DEFAULT_READ_SIZE, default_ssl_context

from .._handlers._exc_map import (
    map_asyncio_connect_exceptions,
    map_asyncio_read_exceptions,
    map_asyncio_write_exceptions,
)
from ._base import AsyncBaseNetworkStream, AsyncBaseTransport

if TYPE_CHECKING:
    import ssl
else:
    try:
        import ssl
    except ImportError:
        ssl = None

T = TypeVar("T")


def is_uvloop() -> bool:
    """Return True if the current event loop is uvloop."""

    try:
        import uvloop

        return isinstance(asyncio.get_running_loop(), uvloop.Loop)
    except (ImportError, AttributeError):
        return False


class _AsyncTLSState:
    def __init__(
        self,
        reader: asyncio.StreamReader,
        writer: asyncio.StreamWriter,
        ssl_object: ssl.SSLObject,
        incoming_bio: ssl.MemoryBIO,
        outgoing_bio: ssl.MemoryBIO,
    ) -> None:
        self.reader = reader
        self.writer = writer
        self.ssl_object = ssl_object
        self.incoming_bio = incoming_bio
        self.outgoing_bio = outgoing_bio
        self.handshake_complete = False


class AsyncIOStream(AsyncBaseNetworkStream):
    def __init__(
        self,
        reader: asyncio.StreamReader,
        writer: asyncio.StreamWriter,
        *,
        ssl_context: Optional["ssl.SSLContext"] = None,
        upgrade_ssl_context: Optional["ssl.SSLContext"] = None,
    ) -> None:
        self._reader = reader
        self._writer = writer
        self._closed = False
        self._ssl_context = ssl_context or default_ssl_context()
        self._upgrade_ssl_context = upgrade_ssl_context or default_ssl_context()
        self._tls_state: _AsyncTLSState | None = None

    def _flush_outgoing(self) -> None:
        # Hands everything to the transport without waiting for it to be sent, so that a read
        # never waits on backpressure, and never suspends while holding decrypted data.
        assert self._tls_state is not None
        pending = self._tls_state.outgoing_bio.read()
        if pending:
            with map_asyncio_write_exceptions():
                self._tls_state.writer.write(pending)

    async def _drain(self, timeout: float | None) -> None:
        assert self._tls_state is not None
        with map_asyncio_write_exceptions():
            if timeout is None:
                await self._tls_state.writer.drain()
                return

            # Not `asyncio.wait_for`: before Python 3.12 it swallows a cancellation
            # that arrives once the awaitable is done, which `drain()` usually is.
            draining = asyncio.ensure_future(self._tls_state.writer.drain())
            try:
                done, _ = await asyncio.wait({draining}, timeout=timeout)
            except BaseException:
                draining.cancel()
                raise
            if not done:
                draining.cancel()
                raise asyncio.TimeoutError
            draining.result()

    async def _pump_incoming(self, timeout: float | None = None) -> None:
        assert self._tls_state is not None
        with map_asyncio_read_exceptions():
            if timeout is None:
                data = await self._tls_state.reader.read(DEFAULT_READ_SIZE)
            else:
                data = await asyncio.wait_for(self._tls_state.reader.read(n=DEFAULT_READ_SIZE), timeout)

            if data:
                self._tls_state.incoming_bio.write(data)
            else:
                self._tls_state.incoming_bio.write_eof()

    async def _call_sslobject_method(self, func: Callable[..., T], *args: Any, read_timeout: float | None = None) -> T:
        assert self._tls_state is not None
        while True:
            try:
                result = func(*args)
                self._flush_outgoing()
                return result
            except ssl.SSLWantReadError:
                self._flush_outgoing()
                await self._pump_incoming(read_timeout)
            except ssl.SSLWantWriteError:
                self._flush_outgoing()
            except (ssl.SSLError, ssl.SSLEOFError) as e:
                raise ConnectionError(str(e)) from e

    async def read(self, max_bytes: int, timeout: float | None = None) -> bytes:
        if self._tls_state is not None:
            return await self._call_sslobject_method(self._tls_state.ssl_object.read, max_bytes, read_timeout=timeout)

        with map_asyncio_read_exceptions():
            if timeout is None:
                return await self._reader.read(max_bytes)
            return await asyncio.wait_for(self._reader.read(max_bytes), timeout)

    async def write_all(self, data: bytes, timeout: float | None = None) -> int:
        if self._tls_state is not None:
            await self._call_sslobject_method(self._tls_state.ssl_object.write, data)
            await self._drain(timeout)
            return len(data)

        with map_asyncio_write_exceptions():
            self._writer.write(data)
            if timeout is None:
                await self._writer.drain()
            else:
                await asyncio.wait_for(self._writer.drain(), timeout)
            return len(data)

    async def close(self) -> None:
        if self._closed:
            return
        self._closed = True
        try:
            self._writer.close()
            await self._writer.wait_closed()
        except Exception:
            pass

    @override
    async def abort(self) -> None:
        # Closing a transport first flushes unsent data (and, over TLS, waits for the peer's reply), which can
        # take forever if the peer has stopped responding.
        self._writer.transport.abort()
        await self.close()

    async def start_tls(self, *, server_hostname: str | None = None) -> AsyncBaseNetworkStream:
        assert self._upgrade_ssl_context is not None

        hostname = server_hostname

        incoming = ssl.MemoryBIO()
        outgoing = ssl.MemoryBIO()

        ssl_object = self._upgrade_ssl_context.wrap_bio(incoming, outgoing, server_side=False, server_hostname=hostname)

        self._tls_state = _AsyncTLSState(self._reader, self._writer, ssl_object, incoming, outgoing)

        await self._call_sslobject_method(self._tls_state.ssl_object.do_handshake)
        self._tls_state.handshake_complete = True

        return self

    def selected_alpn_protocol(self) -> Literal["http/1.1", "h2"] | None:
        if self._tls_state is not None:
            return cast(Literal["http/1.1", "h2"], self._tls_state.ssl_object.selected_alpn_protocol())

        ssl_object = self._writer.get_extra_info("ssl_object")
        if ssl_object is None:
            return None

        return ssl_object.selected_alpn_protocol()

    def is_readable(self) -> bool:
        buffered = bool(self._reader._buffer)  # type: ignore[attr-defined]
        return buffered or self._reader.at_eof() or self._writer.is_closing()


class AsyncIOTransport(AsyncBaseTransport):
    def __init__(
        self,
        *,
        ssl_context: Optional["ssl.SSLContext"] = None,
    ) -> None:
        self.ssl_context = default_ssl_context() if ssl_context is None else ssl_context
        self._lock = asyncio.Lock()

    async def aconnect(
        self,
        host: str,
        port: int,
        server_hostname: str | None = None,
        tls: bool = False,
        *,
        alpn_protocols: list[Literal["http/1.1", "h2"]] | None = None,
        timeout: float | None = None,
    ) -> AsyncBaseNetworkStream:

        if alpn_protocols is not None:
            async with self._lock:
                self.ssl_context.set_alpn_protocols(alpn_protocols)

        kwargs: dict[str, Any] = {}
        if not is_uvloop():
            # uvloop's open_connection doesn't support `happy_eyeballs_delay` and `interleave`
            kwargs["happy_eyeballs_delay"] = 0.25
            kwargs["interleave"] = 1
        if tls and timeout is not None:
            kwargs["ssl_handshake_timeout"] = timeout

        with map_asyncio_connect_exceptions():
            connecting = asyncio.open_connection(
                host,
                port,
                ssl=self.ssl_context if tls else None,
                server_hostname=server_hostname if tls else None,
                **kwargs,
            )
            if timeout is None:
                reader, writer = await connecting
            else:
                reader, writer = await asyncio.wait_for(connecting, timeout)

        return AsyncIOStream(
            reader,
            writer,
            ssl_context=self.ssl_context,
            upgrade_ssl_context=self.ssl_context,
        )
