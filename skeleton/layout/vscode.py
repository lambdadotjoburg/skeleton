import dataclasses

from typing import Any

from pathlib import Path

from ..config.loader import load

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class VSCodeLayout:

    root: Path

    def settings(self, dir: str) -> dict[str, Any]:

        return load(
            self.root / dir / "settings.json"
        )
        