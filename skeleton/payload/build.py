import dataclasses

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class Build:

    outdir: str = "dist"

    artifacts: list[str] = dataclasses.field(
        default_factory=list[str]
    )