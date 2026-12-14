import dataclasses

from pathlib import Path

from typing import override

from .service import ServiceLayout
from .project import ProjectLayout

from .node import NodeLayout
from .webpack import WebpackLayout

from ..payload.lib import FrontendLib
from ..payload.portal import FrontendPortal
from ..payload.frontend import FrontendConfig

from ..runtime.process import Process
from ..runtime.service import Service
from ..runtime.mode import RuntimeMode

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class FrontendLayout(
    NodeLayout,
    ProjectLayout[FrontendConfig],
    ServiceLayout[FrontendConfig],
):
    @property
    def name(self) -> Service:
        return Service.FRONTEND

    def profile(self, profiles: Path) -> str:
        return self.project.discover(self.root, profiles)
    
    @property
    @override
    def lib(self) -> FrontendLib:
        return self.project.lib

    @property
    def webpack(self) -> WebpackLayout:
        return WebpackLayout(frontend=self)

    def main(self, extension: str) -> Path:
        return self.src / f"{self.lib.main}.{extension.lstrip('.')}"

    @property
    def index(self) -> Path:
        return self.src / f"{self.lib.index}.html"

    @property
    def static(self) -> Path:
        return self.src / self.lib.static

    @property
    def tsconfig(self) -> Path:
        return self.root / self.project.tsconfig

    @property
    @override
    def package(self) -> Path:
        return self.root / self.project.package

    @property
    def portal(self) -> FrontendPortal:
        return self.project.portal

    @property
    def tcp(self) -> str:        
        return f"tcp://{self.host}:{self.port}"

    def command(
        self, *,
        mode: RuntimeMode,
    ) -> Process.Command:

        command: list[str]

        if mode == RuntimeMode.DEV:

            # check webpack availablibity!
            if not self.webpack.runtime.is_file():
                raise FileNotFoundError(
                    "Webpack config not found: "
                    f"{self.webpack.runtime}"
                )
    
            cli = self.webpack.cli
        
            if not cli.is_file():
                raise FileNotFoundError(
                    "Webpack CLI not found: "
                    f"{cli}"
                )
    
            command = [
                self.node,
                str(cli),
                "serve",
                "--config", str(self.webpack.runtime),
                "--env", f"config={str(self.webpack.config)}",
            ]
    
            # for key, value in engine.client.runtime.env.items():
            #     command.extend(["--env", f"{key}={value}"])
    
        elif mode == RuntimeMode.PREVIEW:
    
            command = [
                self.npm,
                "exec",
                "--",
                "serve",
                "-s",
                str(self.outdir),
                "-l", self.tcp,
            ]
    
        else:
            raise ValueError(
                f"Unsupported frontend runtime mode: {mode}"
            )

        return Process.Command(
            name=self.name,
            cwd=self.root,
            command=command,
        )
        