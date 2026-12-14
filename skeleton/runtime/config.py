import sys

import dataclasses

from typing import Self

from pathlib import Path

from ..runtime.mode import RuntimeMode

from ..runtime.overrides import RuntimeOverrides

from ..repository.project import ProjectRepository

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class RuntimeConfig:

    profile: str | None

    cwd: Path
    
    root: Path

    mode: RuntimeMode

    repository: ProjectRepository

    venv_python: Path = dataclasses.field(
        default_factory=lambda: Path(
            sys.executable
        )
    )

    @property
    def skeleton(self) -> Path:
        return self.cwd / ".skeleton"

    @property
    def core(self) -> Path:
        return (
            self.skeleton /
            "core.config.json"
        )

    @property
    def services(self) -> Path:
        return (
            self.skeleton /
            "services.config.json"
        )

    # Canonical Runtime Configuration Object!
    def resolve(self, overrides: RuntimeOverrides) -> Self:

        repository = dataclasses.replace(

            self.repository,

            gateway=self.repository.gateway.resolve(overrides),

            frontend=(
                self.repository.frontend.resolve(overrides)
                if self.repository.frontend is not None
                else None
            ),

            backend=(
                self.repository.backend.resolve(overrides)
                if self.repository.backend is not None
                else None
            ),
        )

        return dataclasses.replace(
            self,
            mode=(
                overrides.mode
                or self.mode
            ),
            repository=repository,
        )