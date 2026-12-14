import dataclasses

from .schemas import RouteContext

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class RouteTable:

    routes: tuple[RouteContext, ...]
