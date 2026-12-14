import dataclasses

from pathlib import Path

from typing import override

from .python import PythonLayout

from .service import ServiceLayout
from .project import ProjectLayout

from ..payload.schema import Schema
from ..payload.reload import Reload

from ..payload.lib import BackendLib
from ..payload.portal import BackendPortal
from ..payload.backend import BackendConfig

from ..runtime.service import Service
from ..runtime.mode import RuntimeMode
from ..runtime.process import Process

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class BackendLayout(
    PythonLayout,
    ProjectLayout[BackendConfig],
    ServiceLayout[BackendConfig],
):
    @property
    def name(self) -> Service:
        return Service.BACKEND

    @property
    @override
    def lib(self) -> BackendLib:
        return self.project.lib

    @property
    @override
    def main(self) -> Path:
        return self.src / f"{self.lib.main}.py"

    @property
    @override
    def module(self) -> str:
        return ".".join(
            (
                *self.src.relative_to(self.root).parts,
                self.main.stem,
            )
        )

    @property
    def app(self) -> str:
        return self.lib.app

    @property
    @override
    def venv(self) -> Path:
        return self.root / self.project.venv

    @property
    @override
    def pyproject(self) -> Path:
        return self.root / self.project.pyproject

    @property
    def reload(self) -> Reload:
        return self.project.reload

    @property
    def portal(self) -> BackendPortal:
        return self.project.portal

    @property
    def schema(self) -> Schema:
        return self.schema

    def command(
        self, *,
        mode: RuntimeMode
    ) -> Process.Command:

        host = self.host
        port = self.port

        # check venv availablibity!
        if not self.venv.is_dir():
            raise FileNotFoundError(
                "Backend venv not found: "
                f"{self.venv}"
            )

        command: list[str] = [
            str(self.venv_python),
            "-m",
            "uvicorn",
            f"{self.module}:{self.app}",
            "--host", host,
            "--port", str(port),
        ]

        return Process.Command(
            name=self.name,
            cwd=self.root,
            command=command,
        )