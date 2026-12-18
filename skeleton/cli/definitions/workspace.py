from typing import Any

from ...context.roles import Role
from ...context.context import CLIContext

from ...decorators.command import command

from ..implementations.workspace import workspace as execute_workspace

# skeleton --workspace --create core \
#     --author "Name + surname" \
#     --version "1.2.3" \
#     --license MIT \
#     --description "Core engine package"
@command(
    
    name="workspace",

    roles=[Role.CLIENT],

    description="Generate a workspace package!",

    flags=["dry", "verbose",],

    arguments={

        # "packages": "*",
        # "show": "*",
        # "find": "*",

        "create": "*",
        "remove": "*",

        "author": "*",
        "version": "*",
        "license": "*",

        "description": "*",
    }
)
def workspace(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    return execute_workspace(
        values=values,
        context=context,
    )