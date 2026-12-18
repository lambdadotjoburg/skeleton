from typing import Any

from ...context.mode import Mode
from ...context.context import CLIContext

from ...distribution.client import dist_client
from ...distribution.framework import dist_framework

# ---------------------------------------------------------------------------
# Distribution dispatcher
# ---------------------------------------------------------------------------

def dist(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    if context.mode == Mode.FRAMEWORK:

        return dist_framework(
            values=values,
            context=context,
        )

    return dist_client(
        values=values,
        context=context,
    )
