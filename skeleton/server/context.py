import dataclasses

from pathlib import Path

from .table import RouteTable

from .schemas import RouteContext

from ..payload.settings import Settings
from ..payload.portal import CoreDocs
from ..payload.network import Network

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class AppContext:

    cwd: Path

    settings: Settings

    network: Network

    docs: CoreDocs | None

    table: RouteTable

    fallback: RouteContext | None