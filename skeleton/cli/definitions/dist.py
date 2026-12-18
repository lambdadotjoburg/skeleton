from typing import Any

from ...context.roles import Role
from ...context.context import CLIContext

from ...decorators.command import command

from ...cmd.command import Command

from ..implementations.dist import dist as execute_dist

from ._packages.scope import packages_scope

@command(

    name="dist",

    roles=[Role.CLIENT, Role.FRAMEWORK],

    description="Build dist output!",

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

        # client plugins is NOT a pyproject
        # "plugins": Command.Definition.Scope(),
    },
)
def dist(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    return execute_dist(
        values=values,
        context=context,
    )