from abc import abstractmethod

from typing_extensions import Literal, Protocol, runtime_checkable


@runtime_checkable
class BaseNetworkStream(Protocol):
    @abstractmethod
    def read(self, max_bytes: int, timeout: float | None = None) -> bytes: ...
    @abstractmethod
    def write_all(self, data: bytes, timeout: float | None = None) -> int: ...
    def close(self) -> None: ...
    def abort(self) -> None:
        """Close the stream without waiting for the peer; unsent data may be lost."""
        self.close()

    def start_tls(
        self,
        *,
        server_hostname: str | None = None,
    ) -> "BaseNetworkStream":
        return self

    def selected_alpn_protocol(self) -> Literal["http/1.1", "h2"] | None:
        return None

    def is_readable(self) -> bool:
        """Return True if the peer sent anything we haven't read yet (data, EOF, or an error),
        or the stream is already closed.

        Used to detect idle connections that are unsafe to reuse. Return False if this can't be determined.
        """
        return False


@runtime_checkable
class AsyncBaseNetworkStream(Protocol):
    @abstractmethod
    async def read(self, max_bytes: int, timeout: float | None = None) -> bytes: ...
    @abstractmethod
    async def write_all(self, data: bytes, timeout: float | None = None) -> int: ...
    async def start_tls(
        self,
        *,
        server_hostname: str | None = None,
    ) -> "AsyncBaseNetworkStream":
        return self

    async def close(self) -> None: ...
    async def abort(self) -> None:
        """Close the stream without waiting for the peer; unsent data may be lost."""
        await self.close()

    def selected_alpn_protocol(self) -> Literal["http/1.1", "h2"] | None:
        return None

    def is_readable(self) -> bool:
        """Return True if the peer sent anything we haven't read yet (data, EOF, or an error),
        or the stream is already closed.

        Used to detect idle connections that are unsafe to reuse. Return False if this can't be determined.
        """
        return False


class BaseTransport(Protocol):
    def connect(
        self,
        host: str,
        port: int,
        server_hostname: str | None = None,
        tls: bool = False,
        *,
        alpn_protocols: list[Literal["http/1.1", "h2"]] | None = None,
        timeout: float | None = None,
    ) -> BaseNetworkStream: ...


class AsyncBaseTransport(Protocol):
    async def aconnect(
        self,
        host: str,
        port: int,
        server_hostname: str | None = None,
        tls: bool = False,
        *,
        alpn_protocols: list[Literal["http/1.1", "h2"]] | None = None,
        timeout: float | None = None,
    ) -> AsyncBaseNetworkStream: ...
