from typing import Any

from ...context.roles import Role
from ...context.context import CLIContext

from ...decorators.command import command
from ...cmd.command import Command

from ..implementations.init import init as execute_init

# skeleton --init
# skeleton --init project
# skeleton --init frontend
# skeleton --init backend frontend
# skeleton --init workspace
# skeleton --init project frontend workspace
# skeleton --init --dry
@command(
    name="init",
    roles=[Role.CLIENT],
    description="Initialize & prepare app!",
    flags=[
        "dry",
        "verbose",
    ],
    scopes={
        "project": Command.Definition.Scope(),
        "backend": Command.Definition.Scope(),
        "frontend": Command.Definition.Scope(),
        "plugins": Command.Definition.Scope(),
        "workspace": Command.Definition.Scope(),
    },
)
def init(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    return execute_init(
        values=values,
        context=context,
    )