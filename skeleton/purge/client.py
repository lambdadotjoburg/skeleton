from typing import Any

from .resolve import resolve_client_targets
from .artifacts import collect_client_artifacts

from .normalize import normalize_targets
from .venv import in_virtual_environment

from .exec import execute_purge

from ..context.context import CLIContext

# ---------------------------------------------------------------------------
# Client purge
# ---------------------------------------------------------------------------

def purge_client(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    client = context.CLIENT

    if client is None:
        raise RuntimeError("Client layout is unavailable!")

    dry = values.get("dry", False) is True
    verbose = values.get("verbose", False) is True

    (
        backend_selected,
        frontend_selected,
        workspace_selected,
        packages_selected,
        package_selection,
    ) = resolve_client_targets(
        values=values,
        context=context,
    )

    collected = collect_client_artifacts(
        context=context,
        backend_selected=backend_selected,
        frontend_selected=frontend_selected,
        workspace_selected=workspace_selected,
        packages_selected=packages_selected,
        package_selection=package_selection,
    )

    targets = normalize_targets(
        [
            path for path in collected if (
                path.exists() or path.is_symlink()
            ) and not in_virtual_environment(path)
        ]
    )

    return execute_purge(
        root=client.root,
        targets=targets,
        dry=dry,
        verbose=verbose,
    )