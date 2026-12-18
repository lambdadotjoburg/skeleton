import json
import dataclasses

from typing import cast

from pathlib import Path

from pathlib import PurePosixPath

from fnmatch import fnmatchcase

from .node import NodeLayout
from .package import PackageLayout

from ..payload.build import Build
from ..payload.package import PackageConfig
from ..payload.workspace import WorkspaceConfig

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class WorkspaceLayout(NodeLayout):

    config: WorkspaceConfig

    @property
    def package(self) -> Path:
        return self.root / self.config.package

    @property
    def tsconfig(self) -> Path:
        return self.root / self.config.tsconfig

    @property
    def base(self) -> Path:
        return self.root / self.config.base

    @property
    def path(self) -> Path:
        return self.root / self.config.dir

    # define create(self, name: str) & remove(self, name: str) HERE!

    # -----------------------------------------------------------------------
    # Workspace membership
    # -----------------------------------------------------------------------

    def is_member(self, path: Path) -> bool:

        try:

            relative = path.relative_to(
                self.root
            ).as_posix()

        except ValueError:

            return False

        included = False

        for entry in self.config.workspaces:

            excluded = entry.startswith("!")

            pattern = PurePosixPath(
                entry[1:] if excluded else entry
            ).as_posix()

            if fnmatchcase(relative, pattern):
                included = not excluded

        return included

    # -----------------------------------------------------------------------
    # Package layout
    # -----------------------------------------------------------------------

    def member(self, name: str) -> PackageLayout:

        package = PackageLayout(
            root=self.path / name,
            project=PackageConfig(
                dir=name,
            ),
        )

        # -------------------------------------------------------------------
        # New package: return its default creation configuration
        # -------------------------------------------------------------------

        if (
            not package.package.is_file()
            or not package.tsconfig.is_file()
        ):
            return package

        # -------------------------------------------------------------------
        # Read TypeScript configuration
        # -------------------------------------------------------------------

        try:

            config = json.loads(
                package.tsconfig.read_text(
                    encoding="utf-8",
                )
            )

        except json.JSONDecodeError as error:

            raise ValueError(
                f"Invalid TypeScript configuration: "
                f"{package.tsconfig}"
            ) from error

        if not isinstance(config, dict):
            raise ValueError(
                f"Invalid TypeScript configuration: "
                f"{package.tsconfig}"
            )

        config_dict = cast(
            dict[str, object],
            config,
        )

        compiler_options_value = config_dict.get(
            "compilerOptions",
        )

        if not isinstance(compiler_options_value, dict):
            raise ValueError(
                f"Missing compilerOptions in "
                f"{package.tsconfig}"
            )

        compiler_options = cast(
            dict[str, object],
            compiler_options_value,
        )

        # -------------------------------------------------------------------
        # Resolve output directory
        # -------------------------------------------------------------------

        outdir: object = compiler_options.get("outDir")

        if not isinstance(outdir, str) or not outdir.strip():
            raise ValueError(
                f"Missing compilerOptions.outDir in "
                f"{package.tsconfig}"
            )

        output = Path(outdir)

        if (
            output.is_absolute()
            or ".." in output.parts
            or output == Path(".")
        ):
            raise ValueError(
                f"Invalid TypeScript output directory "
                f"{package.tsconfig}: {outdir}"
            )

        # -------------------------------------------------------------------
        # Resolve incremental build information
        # -------------------------------------------------------------------

        build_info: object = compiler_options.get(
            "tsBuildInfoFile",
            "tsconfig.tsbuildinfo",
        )

        if (
            not isinstance(build_info, str)
            or not build_info.strip()
        ):
            raise ValueError(
                f"Invalid compilerOptions.tsBuildInfoFile "
                f"{package.tsconfig}"
            )

        build_info_path = Path(build_info)

        if (
            build_info_path.is_absolute()
            or ".." in build_info_path.parts
            or build_info_path == Path(".")
        ):
            raise ValueError(
                f"Invalid TypeScript build information path "
                f"{package.tsconfig}: {build_info}"
            )

        # -------------------------------------------------------------------
        # Construct resolved package configuration
        # -------------------------------------------------------------------

        project = dataclasses.replace(
            package.project,
            build=Build(
                outdir=output.as_posix(),
                artifacts=[
                    output.as_posix(),
                    build_info_path.as_posix(),
                ],
            ),
        )

        return dataclasses.replace(
            package,
            project=project,
        )

    # -----------------------------------------------------------------------
    # Discovery
    # -----------------------------------------------------------------------

    def discover(self) -> list[PackageLayout]:

        if not self.path.is_dir():
            return []

        return [

            self.member(path.name)

            for path in sorted(self.path.iterdir())

            if (
                path.is_dir()
                and (path / "package.json").is_file()
                and (path / "tsconfig.json").is_file()
            )
        ]

    # -----------------------------------------------------------------------
    # TypeScript references
    # -----------------------------------------------------------------------

    def references(self) -> list[dict[str, str]]:

        return [

            {
                "path": (
                    "./"
                    + package.root.relative_to(
                        self.root
                    ).as_posix()
                )
            }

            for package in self.discover()
        ]
