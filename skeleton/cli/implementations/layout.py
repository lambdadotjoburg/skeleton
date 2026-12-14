from typing import Any

from ...context.context import CLIContext

def layout(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    client = context.CLIENT
    
    if client is None:
        raise RuntimeError(
            "Client layout is unavailable."
        )

    configuration = client.skeleton.data

    scopes: list[str] = values["scope"]

    if not scopes:
        target = configuration.copy()

    else:
        target = {
            scope: configuration[scope]
            for scope in scopes
            if scope in configuration
        }

    import json

    data = json.dumps(
        target,
        indent=4,
    )

    print(data)

    return 0