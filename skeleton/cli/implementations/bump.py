from typing import Any

from ...context.mode import Mode

from ...context.context import CLIContext

from ...versioning.types import TargetSelection

from ...versioning.client import bump_client

from ...versioning.scope import package_scope

from ...versioning.framework import bump_framework

from ...versioning.workspace import select_workspace_packages

def bump(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    if context.mode == Mode.FRAMEWORK:
        return bump_framework(
            values=values,
            context=context,
        )

    client = context.CLIENT

    if client is None:
        raise RuntimeError(
            "Client layout is unavailable."
        )

    # -----------------------------------------------------------------------
    # Resolve selected scopes
    # -----------------------------------------------------------------------

    explicit = any(
        name in values
        for name in (
            "backend",
            "frontend",
            "skeleton",
            "workspace",
            "packages",
        )
    )

    selected = TargetSelection(
        backend="backend" in values,
        frontend="frontend" in values,
        skeleton="skeleton" in values,
        workspace="workspace" in values,
        packages="packages" in values,
    )

    # -----------------------------------------------------------------------
    # Default selection: all available targets
    # -----------------------------------------------------------------------

    if not explicit:

        has_workspace = client.workspace is not None

        selected = TargetSelection(
            backend=True,
            frontend=True,
            skeleton=True,
            workspace=has_workspace,
            packages=has_workspace,
        )

    # -----------------------------------------------------------------------
    # Validate explicit workspace selections
    # -----------------------------------------------------------------------

    if (
        selected.workspace or selected.packages
    ) and client.workspace is None:

        print(
            "Workspace is not configured for this project."
        )
        return 1

    # -----------------------------------------------------------------------
    # Resolve targets
    # -----------------------------------------------------------------------

    resolved: dict[str, Any] = {
        **values,
        "_targets": selected,
    }

    try:

        if selected.packages:

            workspace = client.workspace

            if workspace is None:
                raise RuntimeError(
                    "Workspace is not configured for this project."
                )

            selection = package_scope(values)

            resolved["_workspace_packages"] = (
                select_workspace_packages(
                    workspace=workspace,
                    selection=selection,
                )
            )

    except (TypeError, ValueError) as error:

        print(error)
        return 1

    return bump_client(
        values=resolved,
        context=context,
    )
