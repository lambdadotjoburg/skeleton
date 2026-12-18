from typing import Any

from ...context.context import CLIContext

def layout(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    client = context.CLIENT

    if client is None:
        raise RuntimeError("Client layout is unavailable!")

    configuration = client.skeleton.data

    # -----------------------------------------------------------------------
    # Resolve requested scopes
    # -----------------------------------------------------------------------

    available = (
        "mode",
        "metadata",
        "frontend",
        "backend",
        "gateway",
        "plugins",
        "workspace",
    )

    scopes = [
        scope
        for scope in available
        if scope in values
    ]

    # -----------------------------------------------------------------------
    # Resolve configuration
    # -----------------------------------------------------------------------

    if not scopes:
        
        target = configuration.copy()

    else:

        target = {
            scope: configuration[scope]
            for scope in scopes
            if scope in configuration
        }

    # -----------------------------------------------------------------------
    # Display
    # -----------------------------------------------------------------------

    import json

    print(
        json.dumps(
            target,
            indent=4,
        )
    )

    return 0