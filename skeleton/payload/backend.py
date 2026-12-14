import dataclasses

from .schema import Schema
from .network import Network

from .service import ServiceConfig
from .project import ProjectConfig

from .portal import BackendPortal
from .portal import BackendDocs

from .build import Build
from .lib import BackendLib

from .mypy import Mypy
from .reload import Reload

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class BackendConfig(
    ServiceConfig[Schema],
    ProjectConfig[BackendLib],
):
    venv: str = ".venv"
    dir: str = "backend"

    pyproject: str = "pyproject.toml"

    mypy: Mypy = dataclasses.field(
        default_factory=Mypy
    )

    lib: BackendLib = dataclasses.field(
        default_factory=BackendLib
    )

    build: Build = dataclasses.field(
        default_factory=lambda: Build(
            artifacts=[
                "dist",
                "build",
                "*.egg-info",
                "**/__pycache__",
            ]
        )
    )

    portal: BackendPortal = dataclasses.field(
        default_factory=lambda: BackendPortal(
            docs=BackendDocs(open=True)
        )
    )

    reload: Reload = dataclasses.field(
        default_factory=Reload
    )

    network: Network = dataclasses.field(
        default_factory=lambda: Network(
            host="127.0.0.1",
            port=8000,
        )
    )

    schema: Schema = Schema(
        http=Schema.Route(
            routes=["/api", "/backend"],
            strip=True,
        ),
        ws=Schema.Route(
            routes=["/"],
            strip=True,
        ),
    )