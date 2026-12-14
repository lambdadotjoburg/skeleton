from ....cmd.command import Command

from ....context.context import CLIContext

from ._gateway.tls import tls
from ._gateway.network import network
from ._gateway.settings import settings
from ._gateway.portal import portal

def gateway() -> Command.Definition.Scope[CLIContext]:

    return Command.Definition.Scope(

        description="Configure gateway service!",

        scopes={

            "tls": tls(),

            "network": network(),

            "settings": settings(),
            
            "portal": portal(),
        },
    )