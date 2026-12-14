import dataclasses

from pathlib import Path

from ..config.skeleton import Skeleton

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class AppLayout:

    root: Path

    _skeleton: Skeleton | None = dataclasses.field(
        default=None,
        init=False,
        repr=False,
        compare=False,
    )

    @property
    def backend(self) -> Path:
        return self.root / "backend"

    @property
    def frontend(self) -> Path:
        return self.root / "frontend"

    @property
    def gitignore(self) -> Path:
        return self.root / ".gitignore"

    @property
    def readme(self) -> Path:
        return self.root / "README.md"

    @property
    def license(self) -> Path:
        return self.root / "LICENSE"

    @property
    def index(self) -> Path:
        return self.frontend / "src" / "index.html"

    @property
    def main(self) -> Path:
        return self.backend / "src" / "main.py"

    @property
    def pyproject(self) -> Path:
        return self.backend / "pyproject.toml"

    @property
    def skeleton(self) -> Skeleton:

        if self._skeleton is None:

            object.__setattr__(
                self, "_skeleton",
                Skeleton(root=self.root)
            )

        assert self._skeleton is not None
        return self._skeleton