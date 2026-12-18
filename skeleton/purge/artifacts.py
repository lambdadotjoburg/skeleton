from pathlib import Path

from .workspace import (
    workspace_artifacts,
    workspace_root_artifacts,
)

from ..context.context import CLIContext

# ---------------------------------------------------------------------------
# Client artifact collection
# ---------------------------------------------------------------------------

def collect_client_artifacts(
    *,
    context: CLIContext,
    backend_selected: bool,
    frontend_selected: bool,
    workspace_selected: bool,
    packages_selected: bool,
    package_selection: dict[str, object],
) -> list[Path]:

    client = context.CLIENT

    if client is None:
        raise RuntimeError(
            "Client layout is unavailable!"
        )

    collected: list[Path] = []

    # -----------------------------------------------------------------------
    # Backend
    # -----------------------------------------------------------------------

    if backend_selected:

        backend = client.backend

        if backend.root.is_dir():

            collected.extend(
                backend.artifacts
            )

    # -----------------------------------------------------------------------
    # Frontend
    # -----------------------------------------------------------------------

    if frontend_selected:

        frontend = client.frontend

        if frontend.root.is_dir():

            collected.extend(
                frontend.artifacts
            )

    # -----------------------------------------------------------------------
    # Workspace
    # -----------------------------------------------------------------------

    workspace = client.workspace

    if workspace is not None:

        # -------------------------------------------------------------------
        # Workspace root
        # -------------------------------------------------------------------

        if workspace_selected:

            collected.extend(
                workspace_root_artifacts(workspace)
            )

        # -------------------------------------------------------------------
        # Workspace packages
        # -------------------------------------------------------------------

        if workspace_selected or packages_selected:

            collected.extend(
                workspace_artifacts(
                    workspace=workspace,
                    selection=package_selection,
                )
            )

    return collected