from dataclasses import dataclass

from typing import Any

# ---------------------------------------------------------------------------
# Initialization targets
# ---------------------------------------------------------------------------

@dataclass(frozen=True, kw_only=True)
class InitTargets:
    project: bool
    backend: bool
    frontend: bool
    plugins: bool
    workspace: bool

def resolve_targets(
    *,
    values: dict[str, Any],
    config: Any,
) -> InitTargets:

    scopes = (
        "project",
        "backend",
        "frontend",
        "plugins",
        "workspace",
    )

    explicit = any(
        scope in values
        for scope in scopes
    )

    if not explicit:

        return InitTargets(
            project=True,
            backend=config.backend is not None,
            frontend=config.frontend is not None,
            plugins=config.plugins is not None,
            workspace=config.workspace is not None,
        )

    return InitTargets(
        project="project" in values,
        backend="backend" in values,
        frontend="frontend" in values,
        plugins="plugins" in values,
        workspace="workspace" in values,
    )

def validate_targets(
    *,
    targets: InitTargets,
    config: Any,
) -> None:

    if targets.backend and config.backend is None:
        raise ValueError(
            "Backend service is not configured!"
        )

    if targets.frontend and config.frontend is None:
        raise ValueError(
            "Frontend service is not configured!"
        )

    if targets.plugins and config.plugins is None:
        raise ValueError(
            "Plugins are not configured!"
        )

    if targets.workspace and config.workspace is None:
        raise ValueError(
            "Workspace is not configured!"
        )