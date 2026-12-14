import ssl
import asyncio

import urllib.error
import urllib.request

async def ping(
    url: str, *,
    context: ssl.SSLContext | None = None
) -> bool:

    def request() -> bool:
        
        try:
            with urllib.request.urlopen(
                url, timeout=2,
                context=context,
            ) as response:
                return 200 <= response.status < 300
            
        except (
            urllib.error.URLError,
            TimeoutError,
            OSError,
        ):
            return False

    return await asyncio.to_thread(request)