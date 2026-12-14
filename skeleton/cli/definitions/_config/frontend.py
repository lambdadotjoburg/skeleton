from ....cmd.command import Command

from ....context.context import CLIContext

from ._frontend.network import network
from ._frontend.lib import lib
from ._frontend.build import build
from ._frontend.portal import portal

from ....validation.frontend import FRONTEND_RULES

def frontend(context: CLIContext) -> Command.Definition.Scope[CLIContext]:

    return Command.Definition.Scope(

        description="Configure client frontend project!",

        arguments={

            # Profile list is dynamically
            # generated from profile folders:
            # "vanilla", "react", "solid", etc.

            "profile": sorted(
                context.FRAMEWORK
                .BOILERPLATE.profiles
            ),
            
            "dir": "*",
        },

        defaults={
            "profile": "vanilla",
            "dir": None,
        },

        scopes={

            "network": network(),

            "lib": lib(),

            "build": build(),

            "portal": portal(),
        },

        validators={
            **FRONTEND_RULES
        }
    )