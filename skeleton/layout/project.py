import abc

import dataclasses

from pathlib import Path

from typing import Generic, TypeVar

from ..payload.lib import Lib

from ..payload.build import Build

from ..payload.project import ProjectConfig

ProjectT = TypeVar(
    "ProjectT",
    bound=ProjectConfig[Lib],
)

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class ProjectLayout(
    abc.ABC,
    Generic[ProjectT],
):
    root: Path

    project: ProjectT

    @property
    def dir(self) -> str:
        return self.project.dir

    @property
    def lib(self) -> Lib:
        return self.project.lib

    @property
    def build(self) -> Build:
        return self.project.build

    @property
    def src(self) -> Path:
        return self.root / self.lib.src

    @property
    def outdir(self) -> Path:
        return self.root / self.build.outdir

    @property
    def artifacts(self) -> list[Path]:
        return [
            path
            for pattern in self.build.artifacts
            for path in self.root.glob(pattern)
        ]