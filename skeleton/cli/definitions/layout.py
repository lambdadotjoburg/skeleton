from typing import Any

from ...cmd.command import Command

from ...context.roles import Role
from ...context.context import CLIContext

from ...decorators.command import command

from ..implementations.layout import layout as execute_layout

@command(
    name="layout",

    roles=[Role.CLIENT],

    description="Inspect app layout & config!",

    scopes={
        "mode": Command.Definition.Scope(),
        "metadata": Command.Definition.Scope(),

        "frontend": Command.Definition.Scope(),
        "backend": Command.Definition.Scope(),
        "gateway": Command.Definition.Scope(),

        "plugins": Command.Definition.Scope(),
        "workspace": Command.Definition.Scope(),
    },
)
def layout(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    return execute_layout(
        values=values,
        context=context,
    )