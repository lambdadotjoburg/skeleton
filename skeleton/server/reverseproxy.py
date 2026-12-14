from typing import Any

from collections.abc import AsyncIterator

from fastapi import HTTPException, Request, WebSocket
from fastapi.responses import StreamingResponse

from starlette.responses import PlainTextResponse

from urllib.parse import urljoin

from .schemas import UpstreamRequest
from .protocol import Protocol
from .router import ProxyRouter

from .http.client import HTTPProxyClient
from .ws.client import WSProxyClient

from .admission.http import HTTPAdmissionController
from .admission.ws import WSAdmissionController

from .ws.target import create_websocket_target
from .ws.relay import relay

class ReverseProxy:

    def __init__(
        self,
        router: ProxyRouter,
        http_client: HTTPProxyClient,
        ws_client: WSProxyClient,
        http_admission: HTTPAdmissionController,
        ws_admission: WSAdmissionController,
    ) -> None:

        self.router = router

        self.http_client = http_client
        self.ws_client = ws_client

        self.http_admission = http_admission
        self.ws_admission = ws_admission

    async def handle_http_request(
        self,
        request: Request,
    ) -> StreamingResponse:

        client = (
            request.client.host
            if request.client is not None
            else "unknown"
        )

        reservation = await self.http_admission.acquire(client)

        if reservation is None:
            raise HTTPException(
                status_code=429,
                detail="Gateway request limit exceeded.",
            )

        try:

            upstream = self.router.resolve(
                request.url.path,
                Protocol.HTTP,
            )

            target = urljoin(
                upstream.target,
                upstream.path,
            )

            if request.url.query:
                target += f"?{request.url.query}"

            response = await self.http_client.request(
                UpstreamRequest(
                    request=request,
                    target=target,
                )
            )

            # Keep the reservation for the entire response stream.
            original_iterator = response.body_iterator

            async def stream() -> AsyncIterator[Any]:

                try:
                    async for chunk in original_iterator:
                        yield chunk

                finally:
                    await reservation.release()

            response.body_iterator = stream()

            return response

        except BaseException:
            await reservation.release()
            raise

    async def handle_websocket_request(
        self,
        websocket: WebSocket,
    ) -> None:

        upstream = self.router.resolve(
            websocket.url.path,
            Protocol.WS,
        )

        target = create_websocket_target(
            target=upstream.target,
            path=upstream.path,
            query=websocket.url.query,
        )

        client = (
            websocket.client.host
            if websocket.client is not None
            else "unknown"
        )

        reservation = await self.ws_admission.acquire(client)

        if reservation is None:

            await websocket.send_denial_response(
                PlainTextResponse(
                    "Gateway connection limit exceeded.",
                    status_code=429,
                )
            )

            return

        connection = None

        try:

            connection = await self.ws_client.connect(
                uri=target,
            )

            await websocket.accept()

            await relay(
                downstream=websocket,
                upstream=connection,
            )

        finally:

            try:

                if connection is not None:
                    await self.ws_client.close(connection)

            finally:
                await reservation.release()
