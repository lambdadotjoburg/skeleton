import abc

import dataclasses

from pathlib import Path

from typing import Any, Generic, Self, TypeVar

from ..payload.url import URL
from ..payload.network import Network
from ..runtime.service import Service
from ..runtime.process import Process

from ..runtime.overrides import RuntimeOverrides

from ..payload.service import ServiceConfig

ConfigT = TypeVar(
    "ConfigT",
    bound=ServiceConfig[Any],
)

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class ServiceLayout(
    abc.ABC,
    Generic[ConfigT]
):
    root: Path

    project: ConfigT

    @property
    @abc.abstractmethod
    def name(self) -> Service:
        ...

    @abc.abstractmethod
    def command(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Process.Command:
        ...

    def resolve(self, overrides: RuntimeOverrides) -> Self:

        project = dataclasses.replace(
            self.project,
            network=self.project.network.resolve(
                overrides.network.resolve(self.name),
            ),
        )

        dataclasses.replace(self, project=project)
        
        return self

    @property
    def network(self) -> Network:
        return self.project.network

    @property
    def host(self) -> str:
        return self.network.host

    @property
    def port(self) -> int:
        return self.network.port

    @property
    def url(self) -> URL:
        return URL(
            host=self.host,
            port=self.port,
        )