import dataclasses

from pathlib import Path

from typing import Self, override

from .service import ServiceLayout

from ..payload.url import URL
from ..payload.tls import TLS

from ..payload.settings import Settings

from ..payload.gateway import GatewayConfig
from ..payload.portal import GatewayPortal

from ..runtime.service import Service
from ..runtime.process import Process
from ..runtime.overrides import RuntimeOverrides

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class GatewayLayout(ServiceLayout[GatewayConfig]):

    project: GatewayConfig

    @property
    def name(self) -> Service:
        return Service.GATEWAY

    @property
    def module(self) -> str:
        return "skeleton.server.main"

    @property
    def settings(self) -> Settings:
        return self.project.settings

    @property
    def portal(self) -> GatewayPortal:
        return self.project.portal

    @property
    def tls(self) -> TLS | None:
        return self.project.tls

    @property
    def certfile(self) -> Path | None:
        return (
            self.tls.ssl_certfile
            if self.tls is not None
            else None
        )

    @property
    def keyfile(self) -> Path | None:
        return (
            self.tls.ssl_keyfile
            if self.tls is not None
            else None
        )

    @property
    def scheme(self) -> URL.Scheme:
        return (
            URL.Scheme.HTTPS
            if self.tls is not None
            and self.tls.configured
            else URL.Scheme.HTTP
        )

    @property
    @override
    def url(self) -> URL:
        return URL(
            host=self.network.host,
            port=self.network.port,
            scheme=self.scheme,
        )

    @override
    def resolve(self, overrides: RuntimeOverrides) -> Self:

        layout = super().resolve(overrides)

        tls = (
            overrides.tls
            if overrides.tls is not None
            else layout.project.tls
        )

        if tls is not None:
            tls = tls.resolve(overrides.cwd)

        project = dataclasses.replace(layout.project, tls=tls)

        dataclasses.replace(layout, project=project)

        return self

    def command(
        self, *,
        core: Path,
        services: Path,
        cwd: Path | None = None,
    ) -> Process.Command:

        import sys

        command: list[str] = [
            str(sys.executable),
            "-m",
            self.module,
            "--root", str(cwd),
            "--core", str(core),
            "--services", str(services),
        ]
        
        return Process.Command(
            name=self.name,
            command=command,
            cwd=(
                cwd if cwd is not None
                else self.root.parent
            )
        )