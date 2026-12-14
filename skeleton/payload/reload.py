import dataclasses

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class Reload:

    enabled: bool = True

    directories: list[str] = dataclasses.field(
        default_factory=lambda: ["src"]
    )

    extensions: list[str] = dataclasses.field(
        default_factory=lambda: [".py"]
    )