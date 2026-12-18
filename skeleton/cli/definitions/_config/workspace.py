from ....cmd.command import Command

from ....context.context import CLIContext

from ....validation.workspace import WORKSPACE_RULES

def workspace() -> Command.Definition.Scope[CLIContext]:

    return Command.Definition.Scope(

        description="Configure project workspace!",

        flags=["dry"],

        arguments={
            "dir": "*",
            "package": "*",
            "base": "*",
            "tsconfig": "*",
        },

        defaults={
            "dir": None,
            "package": None,
            "base": None,
            "tsconfig": None,
        },

        validators={
            **WORKSPACE_RULES
        },
    )