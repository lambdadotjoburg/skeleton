from .....cmd.command import Command

from .....context.context import CLIContext

from .....validation.portal import PORTAL_RULES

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

            "docs": Command.Definition.Scope(

                flags=["open", "enabled"],

                arguments={
                    "url": "*",
                    "interface": ["docs", "redoc"],
                },
                
                defaults={
                    "url": None,
                    "interface": None,
                },

                validators={
                    **PORTAL_RULES,
                },
            ),
        },
    )