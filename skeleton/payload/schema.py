import dataclasses

from typing import TypeVar

SchemaT = TypeVar(
    "SchemaT",
    bound="Schema | None",
)

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class Schema:
    @dataclasses.dataclass(
        frozen=True,
        kw_only=True,
    )
    class Route:
        strip: bool = False
        routes: list[str] = dataclasses.field(
            default_factory=lambda: ["/"]
        )

    http: Route | None = None
    ws: Route | None = None
