import sys

from pathlib import Path

from collections.abc import Callable
from collections.abc import Awaitable

from watchfiles import Change
from watchfiles import awatch # type: ignore[reportUnknownVariableType]

from ..runtime.process import Process

async def watch(
    *,
    name: str,
    process: Process,
    directories: tuple[Path, ...],
    ready: Callable[[], Awaitable[None]],
    watch_filter: Callable[[Change, str], bool],
    validate: Callable[[], None] | None = None,
) -> None:

    if not directories:
        raise ValueError(
            f"{name}"
            " has no watch dirs configured."
        )

    missing = [
        directory
        for directory in directories
        if not directory.is_dir()
    ]

    if missing:
        raise NotADirectoryError(
            f"{name} watch directories not found:\n"
            + "\n".join(
                f"  - {directory}"
                for directory in missing
            )
        )

    async for changes in awatch(
        *directories,
        watch_filter=watch_filter,
        debounce=300,
        step=50,
    ):
        print(
            f"\n{name} changes detected."
            " Attempting restart ...\n",
            flush=True,
        )

        for _, path in changes:
            print(f"  {path}", flush=True)

        if validate is not None:

            try:
                validate()

            except ValueError as error:

                print(
                    f"\n{name} reload postponed:"
                    f"\n{error}\n",
                    file=sys.stderr,
                    flush=True,
                )

                continue

        print(
            f"\nRestarting {name} ...",
            flush=True,
        )

        await process.restart()

        await ready()