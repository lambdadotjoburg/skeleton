from typing import Any, cast

from ..context.context import CLIContext

from .types import VersionTarget, TargetSelection

from .workspace import select_workspace_packages

from .scope import package_scope

from .read import (
    read_package_version,
    read_pyproject_version,
    read_skeleton_version,
    read_workspace_version,
)

from .write import (
    write_package_version,
    write_pyproject_version,
    write_skeleton_version,
    write_workspace_version,
)

# ---------------------------------------------------------------------------
# Client target resolution
# ---------------------------------------------------------------------------

def client_targets(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> list[VersionTarget]:

    client = context.CLIENT

    if client is None:
        raise RuntimeError("Client layout is unavailable!")

    selected = cast(TargetSelection, values["_targets"])

    targets: list[VersionTarget] = []

    # -----------------------------------------------------------------------
    # Backend
    # -----------------------------------------------------------------------

    if selected.backend:

        if client.skeleton.config.backend is not None:

            path = client.backend.pyproject

            if path.is_file():
                targets.append(
                    VersionTarget(
                        name="Backend",
                        path=path,
                        read=read_pyproject_version,
                        write=write_pyproject_version,
                    )
                )

    # -----------------------------------------------------------------------
    # Frontend
    # -----------------------------------------------------------------------

    if selected.frontend:

        if client.skeleton.config.frontend is not None:

            path = client.frontend.package

            if path.is_file():
                targets.append(
                    VersionTarget(
                        name="Frontend",
                        path=path,
                        read=read_package_version,
                        write=write_package_version,
                    )
                )

    # -----------------------------------------------------------------------
    # Client Skeleton configuration
    # -----------------------------------------------------------------------

    if selected.skeleton:

        path = client.skeleton.SKELETON

        if path.is_file():
            targets.append(
                VersionTarget(
                    name="Skeleton",
                    path=path,
                    read=read_skeleton_version,
                    write=write_skeleton_version,
                )
            )

    # -----------------------------------------------------------------------
    # Workspace root package.json
    # -----------------------------------------------------------------------

    workspace = client.workspace

    if selected.workspace:

        if workspace is None:
            raise RuntimeError(
                "Workspace is not configured for this project!"
            )

        path = workspace.package

        if path.is_file():
            targets.append(
                VersionTarget(
                    name="Workspace",
                    path=path,
                    read=read_workspace_version,
                    write=write_workspace_version,
                )
            )

    # -----------------------------------------------------------------------
    # Workspace packages
    # -----------------------------------------------------------------------

    if selected.packages:

        if workspace is None:
            raise RuntimeError(
                "Workspace is not configured for this project!"
            )

        selection = package_scope(values)

        packages = select_workspace_packages(
            workspace=workspace,
            selection=selection,
        )

        for package in packages:

            path = package.package

            if path.is_file():
                targets.append(
                    VersionTarget(
                        name=f"Workspace ({package.root.name})",
                        path=path,
                        read=read_package_version,
                        write=write_package_version,
                    )
                )

    return targets