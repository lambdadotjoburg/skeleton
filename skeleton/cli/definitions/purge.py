from typing import Any

from ...context.roles import Role
from ...context.context import CLIContext

from ...decorators.command import command
from ...cmd.command import Command

from ..implementations.purge import purge as execute_purge

from ._packages.scope import packages_scope

@command(
        
    name="purge",

    roles=[Role.CLIENT, Role.FRAMEWORK],

    description="Purge build/dist artifacts!",

    flags=[
        "dry",
        "verbose",
    ],
    
    scopes={
        "backend": Command.Definition.Scope(),
        "frontend": Command.Definition.Scope(),
        "workspace": Command.Definition.Scope(),
        "packages": Command.Definition.Scope(
            factory=packages_scope,
        ),
    },
)
def purge(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    return execute_purge(
        values=values,
        context=context,
    )