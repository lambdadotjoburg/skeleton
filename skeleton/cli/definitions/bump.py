from typing import Any

from ...context.roles import Role
from ...context.context import CLIContext
from ...decorators.command import command

from ...cmd.command import Command
from ...parsers.bump import custom_bump_parser

from ..implementations.bump import bump as execute_bump

from ._packages.scope import packages_scope

# skeleton --bump --dry --major frontend
# skeleton --bump --dry --major packages
# skeleton --bump --dry --major 3 --minor 2 --patch 1 workspace packages core jsx
@command(
    parser=custom_bump_parser,

    name="bump",

    roles=[Role.CLIENT, Role.FRAMEWORK],

    description="Update release version: major, minor, patch!",

    arguments={
        "major": "*",
        "minor": "*",
        "patch": "*",
    },

    flags=[
        "dry",
        "verbose",
        "force",
        "sync",
    ],

    scopes={

        "backend": Command.Definition.Scope(),

        "frontend": Command.Definition.Scope(),

        "skeleton": Command.Definition.Scope(),

        "workspace": Command.Definition.Scope(),

        "packages": Command.Definition.Scope(
            factory=packages_scope,
        ),
    },
)
def bump(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    return execute_bump(
        values=values,
        context=context,
    )