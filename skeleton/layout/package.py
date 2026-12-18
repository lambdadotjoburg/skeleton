import dataclasses

from pathlib import Path
from typing import override

from .node import NodeLayout
from .project import ProjectLayout

from ..payload.lib import PackageLib
from ..payload.package import PackageConfig

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class PackageLayout(
    NodeLayout,
    ProjectLayout[PackageConfig],
):
    @property
    @override
    def lib(self) -> PackageLib:
        return self.project.lib

    @property
    @override
    def package(self) -> Path:
        return self.root / self.project.package

    @property
    def tsconfig(self) -> Path:
        return self.root / self.project.tsconfig

    @property
    def src(self) -> Path:
        return self.root / self.lib.src

    @property
    def main(self) -> Path:
        return self.src / f"{self.lib.main}.ts"

    @property
    def readme(self) -> Path:
        return self.root / "README.md"
    
    @property
    def license(self) -> Path:
        return self.root / "LICENSE"