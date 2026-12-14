from .....cmd.command import Command

from .....context.context import CLIContext

from .....validation.tls import TLS_RULES

def tls() -> Command.Definition.Scope[CLIContext]:

    return Command.Definition.Scope(

        arguments={
            "ssl-certfile": "*",
            "ssl-keyfile": "*",
        },

        defaults={
            "ssl-certfile": None,
            "ssl-keyfile": None,
        },

        validators={
            **TLS_RULES,
        }
    )