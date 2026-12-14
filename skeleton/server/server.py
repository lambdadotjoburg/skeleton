import sys

import uvicorn

import dataclasses

from fastapi import FastAPI

from ..payload.tls import TLS

# from ..payload.address import Address

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class ServerContext:

    app: FastAPI
    
    host: str
    port: int

    tls: TLS | None = None

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class Server:

    context: ServerContext

    def run(self) -> None:

        tls = self.context.tls

        if tls is not None:
            tls.validate()

        uvicorn.run(
            self.context.app,
            host=self.context.host,
            port=self.context.port,
            # https://github.com/Kludex/uvicorn/discussions/2105
            loop=(
                "asyncio:SelectorEventLoop"
                if sys.platform == "win32"
                and tls is not None
                else "auto"
            ),
            ssl_certfile=(
                str(tls.ssl_certfile)
                if tls is not None
                and tls.ssl_certfile
                is not None else None
            ),
            ssl_keyfile=(
                str(tls.ssl_keyfile)
                if tls is not None
                and tls.ssl_keyfile
                is not None else None
            ),
        )