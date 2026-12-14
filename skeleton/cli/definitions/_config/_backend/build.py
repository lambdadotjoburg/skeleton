from .....cmd.command import Command

from .....context.context import CLIContext

from .....validation.backend import BACKEND_BUILD_RULES

def build() -> Command.Definition.Scope[CLIContext]:

    return Command.Definition.Scope(

        arguments={
            "outdir": "*",
            "artifacts": ["*"],
        },

        defaults={
            "outdir": None,
            "artifacts": None,
        },

        validators={
            **BACKEND_BUILD_RULES,
        },
    )