from .....cmd.command import Command

from .....context.context import CLIContext

from ._settings.http import http
from ._settings.ws import ws

def settings() -> Command.Definition.Scope[CLIContext]:

    return Command.Definition.Scope(

        scopes={

            "http": http(),
            
            "ws": ws(),
        },
    )