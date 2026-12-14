import dataclasses

from pathlib import Path

from .network import Network
from .service import ServiceConfig

from .project import ProjectConfig
from .portal import FrontendPortal

from .build import Build
from .lib import FrontendLib

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class FrontendConfig(
    ServiceConfig[None],
    ProjectConfig[FrontendLib],
):
    profile: str | None = None

    dir: str = "frontend"

    package: str = "package.json"
    tsconfig: str = "tsconfig.json"
    webpack: str = "webpack.config.js"

    lib: FrontendLib = dataclasses.field(
        default_factory=FrontendLib
    )

    build: Build = dataclasses.field(
        default_factory=lambda: Build(
            artifacts=[
                "dist",
                "build",
                "node_modules",
                "package-lock.json",
                "*.tsbuildinfo",
            ]
        )
    )

    portal: FrontendPortal = dataclasses.field(
        default_factory=FrontendPortal
    )

    network: Network = dataclasses.field(
        default_factory=lambda: Network(
            host="127.0.0.1",
            port=3000,
        )
    )

    def discover(self, root: Path, profiles: Path) -> str:

        if self.profile is not None:
            return self.profile

        package = root / self.package

        if not package.is_file():
            raise ValueError(
                "Unable to discover frontend profile!"
                f"package.json not found: {package}"
                "\n"
                "run --config frontend --profile <profile> "
                "to explicitly configure "
                "a frontend profile in skeleton.json"
            )

        import json

        data = json.loads(
            package.read_text(encoding="utf-8")
        )

        dependencies = {
            **data.get("dependencies", {}),
            **data.get("devDependencies", {}),
        }

        available = [
            path.name
            for path in profiles.iterdir()
            if path.is_dir()
        ]

        detected = [
            profile
            for profile in available
            if profile != "vanilla"
            and any(
                profile in dependency.lower()
                for dependency in dependencies
            )
        ]

        if len(detected) == 1:
            return detected[0]

        if len(detected) > 1:
            raise ValueError(
                "Unable to determine frontend profile!"
                "Multiple supported frameworks were detected: "
                f"({', '.join(detected)})"
                "\n"
                "run --config frontend --profile <profile> "
                "to explicitly configure "
                "a frontend profile in skeleton.json"
            )

        if "vanilla" in available:
            return "vanilla"

        raise ValueError(
            "Unable to discover frontend "
            "profile from package.json!\n"
        )