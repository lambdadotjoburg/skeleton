from typing import Any

from .normalize import normalize_targets
from .venv import in_virtual_environment

from ..context.context import CLIContext

from .exec import execute_purge

# ---------------------------------------------------------------------------
# Framework purge
# ---------------------------------------------------------------------------

def purge_framework(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    dry = values.get("dry", False) is True
    verbose = values.get("verbose", False) is True

    # Framework purge does not support client scopes.
    targets = {
        "backend",
        "frontend",
        "workspace",
        "packages",
    }

    if any(
        target in values
        for target in targets
    ):
        raise ValueError(
            "Client purge scopes " \
            "are not available "
            "in framework mode!"
        )

    layout = context.FRAMEWORK

    root = layout.root

    collected = list(layout.artifacts)

    targets_to_remove = normalize_targets(
        [
            path
            for path in collected
            if (
                path.exists() or
                path.is_symlink()
            )
            and not in_virtual_environment(path)
        ]
    )

    if not targets_to_remove:

        print("\nNothing to purge!")

        return 0

    return execute_purge(
        root=root,
        targets=targets_to_remove,
        dry=dry,
        verbose=verbose,
    )