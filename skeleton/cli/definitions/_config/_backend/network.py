from .....cmd.command import Command

from .....context.context import CLIContext

from .....validation.network import NETWORK_RULES

def network() -> Command.Definition.Scope[CLIContext]:

    return Command.Definition.Scope(
            
        arguments={
            "host": "*",
            "port": "*",
        },

        defaults={
            "host": None,
            "port": None,
        },

        validators={
            **NETWORK_RULES,
        },
    )