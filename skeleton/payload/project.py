import dataclasses

from typing import Generic, TypeVar

from .lib import Lib

from .build import Build

LibT = TypeVar(
    "LibT",
    bound=Lib,
    covariant=True,
)

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class ProjectConfig(Generic[LibT]):

    dir: str

    lib: LibT

    build: Build