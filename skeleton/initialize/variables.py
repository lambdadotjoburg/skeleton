from typing import Any
from datetime import datetime
from dataclasses import asdict

from ..layout.frontend import FrontendLayout
from ..layout.backend import BackendLayout
from ..layout.profile import ProfileLayout
from ..layout.workspace import WorkspaceLayout

from ..utils.normalize import slug

# ---------------------------------------------------------------------------
# Template variables
# ---------------------------------------------------------------------------

def build_variables(
    *,
    layout: Any,
    frontend: FrontendLayout | None,
    backend: BackendLayout | None,
    profile: ProfileLayout | None,
    workspace: WorkspaceLayout | None,
) -> dict[str, Any]:

    metadata = layout.skeleton.config.metadata

    variables: dict[str, Any] = {
        **asdict(metadata),

        "_normalized_org": slug(metadata.org),
        "_normalized_name": slug(metadata.name),

        "year": str(datetime.now().year),
    }

    # -----------------------------------------------------------------------
    # Frontend
    # -----------------------------------------------------------------------

    if frontend is not None:

        assert profile is not None

        variables.update(
            {
                "profile": profile.name,
                "frontend": frontend.dir,
            }
        )

    # -----------------------------------------------------------------------
    # Backend
    # -----------------------------------------------------------------------

    if backend is not None:

        variables.update(
            {
                "backend": backend.dir,
                "app": backend.app,

                "venv": backend.venv.relative_to(
                    backend.root
                ).as_posix(),

                "venv_python": backend.venv_python.relative_to(
                    backend.root
                ).as_posix(),
            }
        )

    # -----------------------------------------------------------------------
    # Workspace
    # -----------------------------------------------------------------------

    if workspace is not None:

        variables.update(
            {
                "_normalized_workspace_org": slug(metadata.org),
                "_normalized_workspace_name": slug("skeleton-monorepo"),
                "workspace_description": "Skeleton Monorepo Workspace",
                
                "workspace_version": metadata.version,
                "workspace_author": metadata.author,
                "workspace_license": metadata.license,
            }
        )

    return variables