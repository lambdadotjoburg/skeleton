from typing import Any

from ...context.roles import Role
from ...context.context import CLIContext

from ...cmd.command import Command
from ...decorators.command import command

from ._packages.scope import script_packages_scope

from ...parsers.script import custom_script_parser

from ..implementations.script import script as execute_script

@command(

    name="script",

    roles=[Role.CLIENT],

    description="Run a client-defined npm script!",

    arguments={
        "script": "*",
    },

    scopes={

        "packages": Command.Definition.Scope(
            factory=script_packages_scope(
                parser=custom_script_parser,
            ),
        ),

        "workspace": Command.Definition.Scope(
            parser=custom_script_parser,
            arguments={
                "script": "*",
            },
        ),

        "frontend": Command.Definition.Scope(
            parser=custom_script_parser,
            arguments={
                "script": "*",
            },
        ),
    },
)
def script(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    return execute_script(
        values=values,
        context=context,
    )