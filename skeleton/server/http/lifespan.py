import httpx

from ...payload.settings import Settings

class HTTPAsyncClientManager:

    def __init__(self, *, settings: Settings.HTTP) -> None:

        self.settings = settings
        self.client: httpx.AsyncClient | None = None

    async def startup(self) -> None:

        settings = self.settings

        timeout = settings.timeout
        limits = settings.limits

        self.client = httpx.AsyncClient(

            max_redirects=settings.max_redirects,
            follow_redirects=settings.follow_redirects,
            
            timeout=httpx.Timeout(
                connect=timeout.connect,
                read=timeout.read,
                write=timeout.write,
                pool=timeout.pool,
            ),

            limits=httpx.Limits(
                max_connections=limits.max_connections,
                keepalive_expiry=limits.keepalive_expiry,
                max_keepalive_connections=limits.max_keepalive_connections,
            ),
        )

    async def shutdown(self) -> None:

        client = self.client

        if client is None:
            return

        self.client = None

        await client.aclose()
