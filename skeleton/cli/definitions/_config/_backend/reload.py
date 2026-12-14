from .....cmd.command import Command

from .....context.context import CLIContext

from .....validation.reload import RELOAD_RULES

def reload() -> Command.Definition.Scope[CLIContext]:

    return Command.Definition.Scope(

        flags=["enabled"],

        arguments={
            "directories": ["*"],
            "extensions": ["*"],
        },

        defaults={
            "directories": None,
            "extensions": None,
        },

        validators={
            **RELOAD_RULES,
        },
    )