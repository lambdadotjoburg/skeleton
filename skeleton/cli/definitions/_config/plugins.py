from ....cmd.command import Command

from ....context.context import CLIContext

from ....validation.plugins import PLUGINS_RULES

def plugins() -> Command.Definition.Scope[CLIContext]:

    return Command.Definition.Scope(
        
        arguments={
            "dir": "*",
        },

        defaults={
            "dir": None,
        },

        validators={
            **PLUGINS_RULES
        }
    )