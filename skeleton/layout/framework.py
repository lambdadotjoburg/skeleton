from __future__ import annotations

import sys

import dataclasses

from pathlib import Path

from typing import override

from ..docs.readme import Readme

from ..payload.build import Build

from .python import PythonLayout

from .boilerplate import BoilerplateLayout

@dataclasses.dataclass(
    kw_only=True,
    frozen=True,
)
class FrameworkLayout(PythonLayout):

    root: Path

    CLI: Path = dataclasses.field(init=False)

    README: Readme = dataclasses.field(init=False)

    BOILERPLATE: BoilerplateLayout = dataclasses.field(init=False)

    @property
    def build(self) -> Build:

        from ..config.loader import load
        
        from ..config.construct import construct

        from ..constants.config import SKELETON_CONFIG

        return construct(Build, load(self.root / SKELETON_CONFIG)["build"])

    @property
    @override
    def main(self) -> Path:
        return (
            self.root
            / "run.py"
        )

    @property
    @override
    def venv(self) -> Path:
        return Path(sys.prefix).resolve()

    @property
    def outdir(self) -> Path:
        return self.root / self.build.outdir

    @property
    @override
    def venv_python(self) -> Path:
        return Path(sys.executable).resolve()

    def __post_init__(self) -> None:

        object.__setattr__(
            self, "CLI",
            self.root
            / "skeleton"
            / "cli"
            / "definitions"
        )

        object.__setattr__(
            self, "BOILERPLATE",
            BoilerplateLayout(
                root=self.root
                / "skeleton"
                / "boilerplate",
            ),
        )

        object.__setattr__(
            self, "README",
            Readme(
                root=self.root
                / "skeleton"
                / "docs",
            ),
        )

    @property
    def vscode(self) -> Path:
        return (
            self.root
            / ".vscode"
            / "settings.json"
        )

    @property
    def artifacts(self) -> list[Path]:

        return [
            path
            for pattern in self.build.artifacts
            for path in self.root.glob(pattern)
        ]