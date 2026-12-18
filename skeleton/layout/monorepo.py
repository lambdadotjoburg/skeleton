import dataclasses

from pathlib import Path

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class MonorepoLayout:

    root: Path

    PACKAGE: Path = dataclasses.field(
        init=False,
        repr=False,
    )

    TSCONFIG: Path = dataclasses.field(
        init=False,
        repr=False,
    )

    BASE: Path = dataclasses.field(
        init=False,
        repr=False,
    )

    def __post_init__(self) -> None:

        object.__setattr__(
            self, "PACKAGE",
            self.root / "package.json",
        )

        object.__setattr__(
            self, "TSCONFIG",
            self.root / "tsconfig.json",
        )

        object.__setattr__(
            self, "BASE",
            self.root / "tsconfig.base.json",
        )

    @property
    def package(self) -> Path:
        return self.PACKAGE

    @property
    def tsconfig(self) -> Path:
        return self.TSCONFIG

    @property
    def base(self) -> Path:
        return self.BASE