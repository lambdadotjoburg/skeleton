from .....cmd.command import Command

from .....context.context import CLIContext

from .....validation.frontend import FRONTEND_LIB_RULES

def lib() -> Command.Definition.Scope[CLIContext]:

    return Command.Definition.Scope(
            
        arguments={
            "src": "*",
            "main": "*",
            "index": "*",
            "static": "*",
        },

        defaults={
            "src": None,
            "main": None,
            "index": None,
            "static": None,
        },

        validators={
            **FRONTEND_LIB_RULES,
        },
    )