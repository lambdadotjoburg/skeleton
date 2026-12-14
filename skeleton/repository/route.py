import dataclasses

from ..server.schemas import RouteContext

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class RouteRepository:

    routes: tuple[RouteContext, ...]