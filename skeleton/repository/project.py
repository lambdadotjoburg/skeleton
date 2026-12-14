import dataclasses

from ..layout.gateway import GatewayLayout
from ..layout.backend import BackendLayout
from ..layout.frontend import FrontendLayout

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class ProjectRepository:

    gateway: GatewayLayout
    frontend: FrontendLayout | None = None
    backend: BackendLayout | None = None