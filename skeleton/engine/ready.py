import asyncio

from .ping import ping

from .tls import create_tls_context

from ..runtime.mode import RuntimeMode

from ..runtime.process import Process

TIMEOUT = 60
INTERVAL = 0.25

# IMPORTANT:

# await wait(
#     process,
#     f"{url.resolve()}/openapi.json",
#     name="Gateway",
# )

# cannot use openapi.json endpoint to check for readiness,
# because the client's configuration controls whether or not
# the gateway's documentation is enabled, and if not, then
# the readiness-check won't work, obviously, so we use a
# dedicated "ping" endpoint instead!

async def ready(
    process: Process,
    url: str,
    *,
    name: str,
    mode: RuntimeMode,
    timeout: float = TIMEOUT,
) -> None:

    deadline = asyncio.get_running_loop().time() + timeout

    while asyncio.get_running_loop().time() < deadline:

        if process.returncode is not None:
            raise RuntimeError(
                f"{name.title()}"
                "process exited before becoming ready "
                f"(exit code: {process.returncode})."
            )

        if await ping(url, context=create_tls_context(mode)):
            return

        await asyncio.sleep(INTERVAL)

    raise TimeoutError(
        f"{name.title()} did not become ready "
        f"within {timeout} seconds: {url}"
    )
