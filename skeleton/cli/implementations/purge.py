from typing import Any

from ...context.mode import Mode
from ...context.context import CLIContext

from ...purge.client import purge_client
from ...purge.framework import purge_framework

# ---------------------------------------------------------------------------
# Purge dispatcher
# ---------------------------------------------------------------------------

def purge(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    if context.mode == Mode.FRAMEWORK:

        return purge_framework(
            values=values,
            context=context,
        )

    return purge_client(
        values=values,
        context=context,
    )
