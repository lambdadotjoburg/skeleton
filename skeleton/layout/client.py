import dataclasses

from pathlib import Path

from .backend import BackendLayout
from .frontend import FrontendLayout
from .workspace import WorkspaceLayout

from ..runtime.mode import RuntimeMode
from ..config.skeleton import Skeleton

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class ClientLayout:

    root: Path
    profiles: Path

    _skeleton: Skeleton | None = dataclasses.field(
        default=None,
        init=False,
        repr=False,
        compare=False,
    )

    _workspace: WorkspaceLayout | None = dataclasses.field(
        default=None,
        init=False,
        repr=False,
        compare=False,
    )

    _frontend: FrontendLayout | None = dataclasses.field(
        default=None,
        init=False,
        repr=False,
        compare=False,
    )

    _backend: BackendLayout | None = dataclasses.field(
        default=None,
        init=False,
        repr=False,
        compare=False,
    )

    @property
    def skeleton(self) -> Skeleton:

        if self._skeleton is None:

            object.__setattr__(
                self, "_skeleton",
                Skeleton(root=self.root)
            )

        assert self._skeleton is not None
        return self._skeleton

    @property
    def plugins(self) -> Path:

        if self.skeleton.config.plugins is None:
            raise ValueError(
                "Plugins are not configured"
            )

        return (
            self.root /
            self.skeleton.config.plugins.dir
        )

    @property
    def mode(self) -> RuntimeMode:

        return RuntimeMode(
            self.skeleton.config.mode
        )

    @property
    def profile(self) -> str | None:
        
        if self.skeleton.config.frontend is None:
            return None
        
        return self.frontend.profile(self.profiles)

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
    def workspace(self) -> WorkspaceLayout | None:

        if self.skeleton.config.workspace is None:
            return None

        if self._workspace is None:
            object.__setattr__(
                self,
                "_workspace",
                WorkspaceLayout(
                    root=self.root,
                    config=self.skeleton.config.workspace,
                ),
            )

        assert self._workspace is not None

        return self._workspace

    @property
    def frontend(self) -> FrontendLayout:

        if self.skeleton.config.frontend is None:
            raise ValueError(
                "Frontend service is not configured!"
            )

        if self._frontend is None:
            object.__setattr__(
                self, "_frontend",
                FrontendLayout(
                    root = (
                        self.root /
                        self.skeleton.config.frontend.dir
                    ),
                    project = self.skeleton.config.frontend,
                )
            )

        assert self._frontend is not None
        return self._frontend

    @property
    def backend(self) -> BackendLayout:

        if self.skeleton.config.backend is None:
            raise ValueError(
                "Backend service is not configured!"
            )

        if self._backend is None:
            object.__setattr__(
                self, "_backend",
                BackendLayout(
                    root = (
                        self.root /
                        self.skeleton.config.backend.dir
                    ),
                    project = self.skeleton.config.backend,
                ),
            )

        assert self._backend is not None
        return self._backend

    @property
    def vscode(self) -> Path:
        return (
            self.root
            / ".vscode"
            / "settings.json"
        )
    