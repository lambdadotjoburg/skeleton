import asyncio

from fastapi import WebSocket

from websockets.asyncio.client import ClientConnection

from .downstream import downstream_to_upstream
from .upstream import upstream_to_downstream

from ..disconnect import Disconnect
from ..disconnect import resolve_code

async def relay(
    downstream: WebSocket,
    upstream: ClientConnection,
) -> None:

    downstream_task: asyncio.Task[Disconnect] = asyncio.create_task(
        downstream_to_upstream(downstream, upstream)
    )

    upstream_task: asyncio.Task[Disconnect] = asyncio.create_task(
        upstream_to_downstream(downstream, upstream)
    )

    tasks: set[asyncio.Task[Disconnect]] = {
        downstream_task,
        upstream_task,
    }

    try:

        done, _ = await asyncio.wait(
            tasks,
            return_when=asyncio.FIRST_COMPLETED,
        )

        if downstream_task in done:

            disconnect = downstream_task.result()

            await upstream.close(
                code=resolve_code(disconnect.code),
                reason=disconnect.reason,
            )

        elif upstream_task in done:

            disconnect = upstream_task.result()

            await downstream.close(
                code=resolve_code(disconnect.code),
                reason=disconnect.reason,
            )

    finally:

        for task in tasks:
            task.cancel()

        await asyncio.gather(
            *tasks,
            return_exceptions=True,
        )

# import asyncio
# import logging

# from fastapi import WebSocket

# from websockets.asyncio.client import ClientConnection

# from .downstream import downstream_to_upstream
# from .upstream import upstream_to_downstream

# from ..disconnect import Disconnect
# from ..disconnect import resolve_code

# logger = logging.getLogger(__name__)

# async def relay(
#     downstream: WebSocket,
#     upstream: ClientConnection,
# ) -> None:

#     downstream_task: asyncio.Task[Disconnect] = asyncio.create_task(
#         downstream_to_upstream(downstream, upstream)
#     )

#     upstream_task: asyncio.Task[Disconnect] = asyncio.create_task(
#         upstream_to_downstream(downstream, upstream)
#     )

#     tasks: set[asyncio.Task[Disconnect]] = {
#         downstream_task,
#         upstream_task,
#     }

#     async def close_upstream(
#         code: int,
#         reason: str,
#     ) -> None:

#         try:
#             await upstream.close(
#                 code=code,
#                 reason=reason,
#             )

#         except Exception:
#             logger.exception(
#                 "Failed to close upstream WebSocket"
#             )

#     async def close_downstream(
#         code: int,
#         reason: str,
#     ) -> None:

#         try:
#             await downstream.close(
#                 code=code,
#                 reason=reason,
#             )

#         except Exception:
#             logger.exception(
#                 "Failed to close downstream WebSocket"
#             )

#     try:

#         done, _ = await asyncio.wait(
#             tasks,
#             return_when=asyncio.FIRST_COMPLETED,
#         )

#         errors: dict[
#             asyncio.Task[Disconnect],
#             Exception,
#         ] = {}

#         for task in done:

#             try:
#                 task.result()

#             except Exception as exc:
#                 errors[task] = exc

#                 logger.error(
#                     "WebSocket forwarding task failed",
#                     exc_info=(
#                         type(exc),
#                         exc,
#                         exc.__traceback__,
#                     ),
#                 )

#         # Handle forwarding failures.

#         if downstream_task in errors:

#             await close_upstream(
#                 code=1011,
#                 reason="WebSocket relay failed",
#             )

#         if upstream_task in errors:

#             await close_downstream(
#                 code=1011,
#                 reason="WebSocket relay failed",
#             )

#         # Handle normal disconnections.

#         if errors:

#             await asyncio.gather(
#                 close_downstream(
#                     code=1011,
#                     reason="WebSocket relay failed",
#                 ),
#                 close_upstream(
#                     code=1011,
#                     reason="WebSocket relay failed",
#                 ),
#             )

#         # Handle normal disconnections.

#         else:

#             if (
#                 downstream_task in done
#                 and upstream_task not in done
#             ):

#                 disconnect = downstream_task.result()

#                 await close_upstream(
#                     code=resolve_code(disconnect.code),
#                     reason=disconnect.reason,
#                 )

#             elif (
#                 upstream_task in done
#                 and downstream_task not in done
#             ):

#                 disconnect = upstream_task.result()

#                 await close_downstream(
#                     code=resolve_code(disconnect.code),
#                     reason=disconnect.reason,
#                 )

#     finally:

#         for task in tasks:
#             task.cancel()

#         await asyncio.gather(
#             *tasks,
#             return_exceptions=True,
#         )
