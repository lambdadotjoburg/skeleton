from collections.abc import Awaitable, Callable

class AdmissionReservation:

    def __init__(
        self,
        release: Callable[[], Awaitable[None]],
    ) -> None:

        self._release = release
        self._released = False

    async def release(self) -> None:

        if self._released:
            return

        self._released = True

        await self._release()
