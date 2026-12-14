from .lifespan import WSAsyncClientManager

from websockets import ClientConnection

class WSProxyClient:

    def __init__(
        self,
        manager: WSAsyncClientManager,
    ) -> None:
        self.manager = manager

    async def connect(
        self,
        uri: str,
    ) -> ClientConnection:
        return await self.manager.connect(uri)

    async def close(
        self,
        connection: ClientConnection,
        *,
        code: int = 1000,
        reason: str = "",
    ) -> None:

        await self.manager.close(
            connection,
            code=code,
            reason=reason,
        )