from .....cmd.command import Command

from .....context.context import CLIContext

from .....validation.backend import BACKEND_LIB_RULES

def lib() -> Command.Definition.Scope[CLIContext]:

    return Command.Definition.Scope(
            
        arguments={
            "src": "*",
            "main": "*",
            "app": "*",
        },

        defaults={
            "src": None,
            "main": None,
            "app": None,
        },

        validators={
            **BACKEND_LIB_RULES,
        },
    )