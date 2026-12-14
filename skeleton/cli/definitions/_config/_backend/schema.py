from .....cmd.command import Command

from .....context.context import CLIContext

from ._schemas.http import http
from ._schemas.ws import ws

def schema() -> Command.Definition.Scope[CLIContext]:

    return Command.Definition.Scope(
            
        scopes={

            "http": http(),

            "ws": ws(),
        },
    )