import dataclasses

from typing import Self

from fastapi import FastAPI

from .context import AppContext

from .create import (
    create_lifespan,
    create_application,
    create_proxy,
    configure_middleware,
    register_system_routes,
    register_proxy_routes,
    register_websocket_routes
)

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class App:

    context: AppContext

    app: FastAPI | None = None

    @property
    def fastapi(self) -> FastAPI:

        if self.app is None:
            raise RuntimeError(
                "App has not "
                "been assembled!"
            )

        return self.app

    @classmethod
    def create(cls, context: AppContext) -> Self:

        from .ws.lifespan import WSAsyncClientManager
        from .http.lifespan import HTTPAsyncClientManager

        from .admission.http import HTTPAdmissionController
        from .admission.ws import WSAdmissionController

        ws_client = WSAsyncClientManager(
            settings=context.settings.ws
        )
        
        http_client = HTTPAsyncClientManager(
            settings=context.settings.http
        )
    
        http_admission = HTTPAdmissionController(
            settings=context.settings.http.connection
        )

        ws_admission = WSAdmissionController(
            settings=context.settings.ws.connection
        )

        lifespan = create_lifespan(
            http_client,
            ws_client,
            http_admission,
            ws_admission,
        )

        application = create_application(
            context=context,
            lifespan=lifespan,
        )

        reverseproxy = create_proxy(
            context=context,
            http_client=http_client,
            ws_client=ws_client,
            http_admission=http_admission,
            ws_admission=ws_admission,
        )

        configure_middleware(
            application,
            context,
        )

        register_system_routes(
            application,
            context,
        )

        register_proxy_routes(
            application,
            context,
            reverseproxy,
        )

        register_websocket_routes(
            application,
            reverseproxy,
        )

        return cls(
            app=application,
            context=context,
        )