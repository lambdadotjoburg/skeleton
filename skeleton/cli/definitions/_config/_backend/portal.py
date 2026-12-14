from .....cmd.command import Command

from .....context.context import CLIContext

from ._portal.docs import docs

def portal() -> Command.Definition.Scope[CLIContext]:

    return Command.Definition.Scope(

        flags=["open"],

        arguments={
            "browser": "*",
        },

        defaults={
            "browser": None,
        },

        scopes={

            "docs": docs(),
        },
    )