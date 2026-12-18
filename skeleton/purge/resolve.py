from typing import Any, cast

from ..context.context import CLIContext

# ---------------------------------------------------------------------------
# Client target selection
# ---------------------------------------------------------------------------

def resolve_client_targets(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> tuple[
    bool, bool, bool, bool,
    dict[str, object],
]:

    client = context.CLIENT

    if client is None:
        raise RuntimeError(
            "Client layout is unavailable!"
        )

    config = client.skeleton.config

    targets = {
        "backend",
        "frontend",
        "workspace",
        "packages",
    }

    explicit = any(
        target in values
        for target in targets
    )

    # -----------------------------------------------------------------------
    # Resolve target selection
    # -----------------------------------------------------------------------

    if explicit:

        backend_selected = "backend" in values
        frontend_selected = "frontend" in values
        workspace_selected = "workspace" in values
        packages_selected = "packages" in values

    else:

        # Default: purge every configured target.
        backend_selected = config.backend is not None
        frontend_selected = config.frontend is not None

        workspace_selected = (
            client.workspace is not None
        )

        packages_selected = (
            client.workspace is not None
        )

    # -----------------------------------------------------------------------
    # Validate configured targets
    # -----------------------------------------------------------------------

    if backend_selected and config.backend is None:
        raise ValueError(
            "Cannot purge the backend: "
            "no backend configured!"
        )

    if frontend_selected and config.frontend is None:
        raise ValueError(
            "Cannot purge the frontend: "
            "no frontend configured!"
        )

    if (
        workspace_selected or
        packages_selected
    ) and client.workspace is None:
        raise ValueError(
            "Cannot purge workspace packages: "
            "no workspaces configured!"
        )

    # -----------------------------------------------------------------------
    # Resolve package selection
    # -----------------------------------------------------------------------

    package_selection: dict[str, object] = {}

    if packages_selected:

        selection = values.get("packages", {})

        if not isinstance(selection, dict):
            raise ValueError(
                "Invalid workspace package selection!"
            )

        for name in cast(
            dict[object, object],
            selection,
        ):

            if not isinstance(name, str):
                raise ValueError(
                    "Invalid workspace package name!"
                )

            package_selection[name] = selection[name]

    return (
        backend_selected,
        frontend_selected,
        workspace_selected,
        packages_selected,
        package_selection,
    )