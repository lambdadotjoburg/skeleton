from ......cmd.command import Command

from ......context.context import CLIContext

from ......validation.portal import PORTAL_RULES

def docs() -> Command.Definition.Scope[CLIContext]:

    return Command.Definition.Scope(

        flags=["open"],

        arguments={
            "url": "*",
        },
        
        defaults={
            "url": None,
        },

        validators={
            **PORTAL_RULES,
        },
    )