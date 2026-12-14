import dataclasses

from typing import Any

from pathlib import Path

from .loader import load

from .construct import construct

from ..payload.skeleton import SkeletonConfig
from ..constants.config import SKELETON_CONFIG

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class Skeleton:

    root: Path

    SKELETON: Path = dataclasses.field(init=False)
    
    def __post_init__(self) -> None:
        object.__setattr__(
            self, "SKELETON",
            self.root / SKELETON_CONFIG
        )

    _data: dict[str, Any] | None = dataclasses.field(
        default=None,
        init=False,
        repr=False,
        compare=False,
    )

    _config: SkeletonConfig | None = dataclasses.field(
        default=None,
        init=False,
        repr=False,
        compare=False,
    )

    def invalidate(self) -> None:

        object.__setattr__(self, "_data", None)
        object.__setattr__(self, "_config", None)

    def _discover(self) -> dict[str, Any]:
    
            data: dict[str, Any] = {}
    
            if (self.root / "frontend").is_dir():
                data["frontend"] = {}
    
            if (self.root / "backend").is_dir():
                data["backend"] = {}
    
            return data

    @property
    def data(self) -> dict[str, Any]:

        if self._data is None:

            try:
                data = load(self.SKELETON)
            except FileNotFoundError:
                data = {}

            object.__setattr__(
                self,
                "_data",
                data,
            )

        assert self._data is not None
        return self._data

    @property
    def config(self) -> SkeletonConfig:

        if self._config is None:

            data = self.data

            if not data:
                data = self._discover()

            object.__setattr__(
                self,
                "_config",
                construct(
                    SkeletonConfig,
                    data,
                ),
            )

        assert self._config is not None
        return self._config