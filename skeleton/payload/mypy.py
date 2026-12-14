import dataclasses

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class Mypy:

    cache: str = ".mypy_cache"