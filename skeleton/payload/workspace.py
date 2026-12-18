import dataclasses

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class WorkspaceConfig:

    dir: str = "packages"

    package: str = "package.json"

    tsconfig: str = "tsconfig.json"

    base: str = "tsconfig.base.json"

    workspaces: list[str] = dataclasses.field(
        default_factory=list[str]
    )