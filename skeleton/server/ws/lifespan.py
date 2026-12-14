import asyncio

from typing import Any

from websockets.asyncio.client import (
    ClientConnection,
    connect as ws_connect,
)

from ...payload.settings import Settings

class WSAsyncClientManager:

    def __init__(self, *, settings: Settings.WS) -> None:

        self.settings = settings

        self.connections: set[ClientConnection] = set()

        self.started = False

        self.lock = asyncio.Lock()

    async def startup(self) -> None:

        async with self.lock:
            self.started = True

    async def connect(
        self,
        uri: str,
        **kwargs: Any,
    ) -> ClientConnection:

        async with self.lock:

            if not self.started:
                raise RuntimeError(
                    "WebSocket client manager "
                    "has not been started!"
                )

        settings = self.settings

        options: dict[str, Any] = {
            "open_timeout": settings.timeout.open_timeout,
            "close_timeout": settings.timeout.close_timeout,
            "ping_interval": settings.ping.ping_interval,
            "ping_timeout": settings.ping.ping_timeout,
            "max_size": settings.limits.max_size,
            "max_queue": settings.limits.max_queue,
            "write_limit": settings.limits.write_limit,
        }

        # Allow explicitly supplied connection options
        # to override the configured defaults.
        options.update(kwargs)

        connection = await ws_connect(uri, **options)

        registered = False

        try:
            async with self.lock:

                if self.started:
                    self.connections.add(connection)
                    registered = True

            if not registered:
                raise RuntimeError(
                    "WebSocket client manager "
                    "has shut down during connection."
                )

            return connection

        finally:

            if not registered:
                await connection.close(
                    code=1001,
                    reason="Gateway shutting down",
                )

    async def close(
        self,
        connection: ClientConnection,
        *,
        code: int = 1000,
        reason: str = "",
    ) -> None:

        async with self.lock:
            self.connections.discard(connection)

        await connection.close(
            code=code,
            reason=reason,
        )

    async def shutdown(self) -> None:

        async with self.lock:

            self.started = False

            connections = tuple(self.connections)

            self.connections.clear()

        await asyncio.gather(
            *(
                connection.close(
                    code=1001,
                    reason="Gateway shutting down",
                )
                for connection in connections
            ),
            return_exceptions=True,
        )
