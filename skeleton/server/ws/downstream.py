from fastapi import WebSocket

from websockets import ClientConnection

from ..disconnect import Disconnect

async def downstream_to_upstream(
    downstream: WebSocket,
    upstream: ClientConnection,
) -> Disconnect:

    while True:
        
        message = await downstream.receive()

        if message["type"] == "websocket.disconnect":

            return Disconnect(
                code=message["code"],
                reason=message.get("reason", ""),
            )

        if message.get("text") is not None:
            await upstream.send(message["text"])

        elif message.get("bytes") is not None:
            await upstream.send(message["bytes"])