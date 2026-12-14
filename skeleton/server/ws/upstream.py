from fastapi import WebSocket

from websockets import ClientConnection

from websockets.exceptions import ConnectionClosed

from ..disconnect import Disconnect

async def upstream_to_downstream(
    downstream: WebSocket,
    upstream: ClientConnection,
) -> Disconnect:

    while True:

        try:
            message = await upstream.recv()

        except ConnectionClosed as exc:

            if exc.rcvd is not None:
                return Disconnect(
                    code=exc.rcvd.code,
                    reason=exc.rcvd.reason,
                )

            raise

        if isinstance(message, str):
            await downstream.send_text(message)

        else:
            await downstream.send_bytes(message)