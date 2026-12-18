from pathlib import Path

from typing import Callable

from dataclasses import dataclass

# ---------------------------------------------------------------------------
# Types
# ---------------------------------------------------------------------------

Version = tuple[int, int, int]

VersionReader = Callable[[Path], Version | None]
VersionWriter = Callable[[Path, Version], bool]

@dataclass(frozen=True, kw_only=True)
class VersionTarget:

    name: str
    path: Path

    read: VersionReader
    write: VersionWriter

@dataclass(frozen=True, kw_only=True)
class TargetSelection:

    backend: bool
    frontend: bool
    skeleton: bool
    workspace: bool
    packages: bool