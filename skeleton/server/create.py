import dataclasses

from starlette.types import Lifespan

from contextlib import asynccontextmanager

from fastapi.middleware.cors import CORSMiddleware

from fastapi import FastAPI, WebSocket, Request

from .context import AppContext

from .reverseproxy import ReverseProxy

from .swagger import SwaggerDocs

from ..payload.portal import CoreDocs

from .http.lifespan import HTTPAsyncClientManager
from .ws.lifespan import WSAsyncClientManager

from .admission.http import HTTPAdmissionController
from .admission.ws import WSAdmissionController

def create_lifespan(
    http_client: HTTPAsyncClientManager,
    ws_client: WSAsyncClientManager,
    http_admission: HTTPAdmissionController,
    ws_admission: WSAdmissionController,
) -> Lifespan[FastAPI]:

    @asynccontextmanager
    async def lifespan(app: FastAPI):

        try:

            await http_client.startup()
            await ws_client.startup()

            await http_admission.startup()
            await ws_admission.startup()

            yield

        finally:

            try:
                await http_admission.shutdown()

            finally:
                try:
                    await ws_admission.shutdown()

                finally:
                    try:
                        await http_client.shutdown()

                    finally:
                        await ws_client.shutdown()

    return lifespan

def create_docs(
    docs: CoreDocs | None,
) -> SwaggerDocs:

    swagger = SwaggerDocs()

    if docs and docs.enabled:

        url = "/" + docs.url.strip("/")

        swagger.openapi_url = f"{url}/openapi.json"

        if docs.interface == "docs":
            swagger.docs_url = url

        elif docs.interface == "redoc":
            swagger.redoc_url = url

        else:
            raise ValueError(
                f"Unsupported documentation interface: "
                f"{docs.interface!r}"
            )

    return swagger

def create_application(
    *,
    context: AppContext,
    lifespan: Lifespan[FastAPI],
) -> FastAPI:

    swagger = create_docs(context.docs)

    return FastAPI(

        lifespan=lifespan,

        title="Skeleton Server",
        description="Reverse Proxy Gateway Server",

        docs_url=swagger.docs_url,
        redoc_url=swagger.redoc_url,
        openapi_url=swagger.openapi_url,

        swagger_ui_parameters={
            "docExpansion": "none",
            "displayRequestDuration": True,
            "defaultModelsExpandDepth": -1,
        },
    )

def configure_middleware(
    app: FastAPI,
    context: AppContext,
) -> None:

    cors = context.settings.http.cors

    app.add_middleware(
        CORSMiddleware,
        **dataclasses.asdict(cors),
    )

def create_proxy(
    *,
    context: AppContext,
    http_client: HTTPAsyncClientManager,
    ws_client: WSAsyncClientManager,
    http_admission: HTTPAdmissionController,
    ws_admission: WSAdmissionController,
) -> ReverseProxy:

    from .router import ProxyRouter

    router = ProxyRouter(
        table=context.table,
        fallback=context.fallback,
    )

    from .http.client import HTTPProxyClient
    from .ws.client import WSProxyClient

    return ReverseProxy(
        router=router,
        http_client=HTTPProxyClient(http_client),
        ws_client=WSProxyClient(ws_client),
        http_admission=http_admission,
        ws_admission=ws_admission,
    )

def register_system_routes(
    app: FastAPI,
    context: AppContext,
) -> None:

    from uuid import uuid4

    devtools_uuid = str(uuid4())

    from fastapi.responses import JSONResponse

    @app.get(
        "/.well-known/appspecific/com.chrome.devtools.json",
        tags=["devtools"],
        summary="Chrome devtools automatic workspace request",
    )
    async def chrome_devtools():

        return JSONResponse(
            {
                "workspace": {
                    "root": str(context.cwd),
                    "uuid": devtools_uuid,
                },
            }
        )

    @app.get(
        "/ping",
        tags=["ping"],
        summary="ping check endpoint!",
    )
    async def ping():
        return {"status": "ok"}

def register_proxy_routes(
    app: FastAPI,
    context: AppContext,
    reverseproxy: ReverseProxy,
) -> None:

    http = context.settings.http
    methods = http.cors.allow_methods

    # @app.api_route(
    #     "/{path:path}",
    #     methods=proxy.methods,
    #     include_in_schema=False, # NOT unique!
    # )
    async def http_gateway(request: Request):

        return await reverseproxy.handle_http_request(
            request=request,
        )

    for method in methods:

        app.add_api_route(
            "/{path:path}",
            http_gateway,
            methods=[method],
            name=f"http_gateway_{method.lower()}",
            tags=["Skeleton HTTP Handlers"],
            summary=f"Gateway HTTP {method} API endpoint!",
            description=(
                f"Forward the incoming http {method} "
                "request to the appropriate upstream service."
            ),
        )

def register_websocket_routes(
    app: FastAPI,
    reverseproxy: ReverseProxy,
) -> None:

    @app.websocket("/{path:path}")
    async def websocket_gateway(websocket: WebSocket, path: str) -> None:
        await reverseproxy.handle_websocket_request(websocket)
