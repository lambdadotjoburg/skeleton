from typing import Any

from ...context.roles import Role
from ...context.context import CLIContext

from ...decorators.command import command

from ..implementations.preview import preview as execute_preview

@command(
    
    name="preview",

    roles=[Role.CLIENT],
    
    description=(
        "preview frontend build app!"
    ),
)
def preview(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    return execute_preview(
        values=values,
        context=context,
    )