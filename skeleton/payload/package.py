import dataclasses

from .lib import PackageLib

from .project import Build, ProjectConfig

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class PackageConfig(ProjectConfig[PackageLib]):

    dir: str

    package: str = "package.json"

    tsconfig: str = "tsconfig.json"

    lib: PackageLib = dataclasses.field(
        default_factory=lambda: PackageLib(
            src="src",
            main="index"
        )
    )

    build: Build = dataclasses.field(
        default_factory=lambda: Build(
            outdir="dist",
            artifacts=["dist"]
        )
    )