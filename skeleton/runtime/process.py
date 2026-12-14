import os
import signal
import asyncio

import subprocess

import dataclasses

from pathlib import Path

from .service import Service

class Process:

    @dataclasses.dataclass(
        frozen=True,
        kw_only=True,
    )
    class Command:

        cwd: Path

        name: Service

        command: list[str]

    def __init__(self, command: Command) -> None:
        
        self.command = command
        
        self._lock = asyncio.Lock()

        self._process: asyncio.subprocess.Process | None = None

    @property
    def returncode(self) -> int | None:

        if self._process is None:
            return None

        return self._process.returncode

    async def start(self) -> None:

        async with self._lock:            
            await self._start()

    async def _start(self) -> None:

        if (
            self._process is not None
            and self._process.returncode is None
        ):
            raise RuntimeError(
                f"{self.command.name}"
                " is already running!"
            )

        print(f"\nStarting {self.command.name} ...", flush=True)

        self._process = await asyncio.create_subprocess_exec(
            *self.command.command,
            cwd=self.command.cwd,
            creationflags=(
                subprocess.CREATE_NEW_PROCESS_GROUP
                if os.name == "nt" else 0
            ),
        )

    async def stop(self) -> None:

        async with self._lock:

            await self._stop()

    async def _stop(self) -> None:

        process = self._process

        if process is None:
            return

        if process.returncode is not None:
            self._process = None
            return

        if os.name == "nt":

            try:
                process.send_signal(signal.CTRL_BREAK_EVENT)

            except ProcessLookupError:
                await process.wait()

            except OSError:
                process.kill()
                await process.wait()

            else:
                try:
                    await asyncio.wait_for(
                        process.wait(),
                        timeout=5,
                    )

                except asyncio.TimeoutError:
                    process.kill()
                    await process.wait()

        else:

            process.terminate()

            try:
                await asyncio.wait_for(
                    process.wait(),
                    timeout=5,
                )

            except asyncio.TimeoutError:
                process.kill()
                await process.wait()

        self._process = None

    async def restart(self) -> None:

        async with self._lock:
            await self._stop()
            await self._start()

    async def wait(self) -> int:

        while True:

            process = self._process

            if process is None:
                raise RuntimeError(
                    f"{self.command.name}"
                    " has not been started!"
                )

            returncode = await process.wait()

            async with self._lock:

                if self._process is process:
                    return returncode

                if self._process is None:
                    return returncode