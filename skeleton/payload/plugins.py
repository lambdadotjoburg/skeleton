import dataclasses

from pathlib import Path

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class Plugins:

    dir: Path = Path("plugins")