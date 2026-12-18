from __future__ import annotations

from pathlib import Path

from dataclasses import dataclass

from typing import TYPE_CHECKING

from ..runtime.mode import RuntimeMode

from ..runtime.webpack import WebpackConfig

if TYPE_CHECKING:
    from .frontend import FrontendLayout

@dataclass(
    frozen=True,
    kw_only=True,
)
class WebpackLayout:

    frontend: FrontendLayout

    @property
    def root(self) -> Path: 
        return self.frontend.root

    @property
    def config(self) -> Path:

        return (
            self.root.parent
            / ".skeleton"
            / "webpack.config.json"
        )

    @property
    def runtime(self) -> Path:

        return (
            self.root /
            self.frontend.project.webpack
        )

    @property
    def bin(self) -> Path:
        return (
            self.frontend.node_modules
            / "webpack-cli" / "bin"
        )

    @property
    def cli(self) -> Path:

        for root in (
            self.frontend.root,
            *self.frontend.root.parents,
        ):
            cli = (
                root
                / "node_modules"
                / "webpack-cli"
                / "bin"
                / "cli.js"
            )

            if cli.is_file():
                return cli

        return (
            self.frontend.node_modules
            / "webpack-cli"
            / "bin"
            / "cli.js"
        )

    def resolve(
        self, *,
        profile: str,
        mode: RuntimeMode,
    ) -> WebpackConfig:

        frontend = self.frontend
        project = frontend.project

        return WebpackConfig(
            target=self.config,
            cwd=self.root.parent,
            mode=mode,
            profile=profile,
            dir=project.dir,
            tsconfig=project.tsconfig,
            lib=project.lib,
            build=project.build,
            network=project.network,
        )