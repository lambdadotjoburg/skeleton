from ....cmd.command import Command

from ....context.context import CLIContext

from ._backend.network import network
from ._backend.lib import lib
from ._backend.build import build
from ._backend.portal import portal
from ._backend.schema import schema
from ._backend.reload import reload

# from ....validation.directory import directory
from ....validation.backend import BACKEND_RULES

def backend() -> Command.Definition.Scope[CLIContext]:

    return Command.Definition.Scope(

        description="Configure client backend project!",

        arguments={
            "venv": "*",
            "dir": "*",
        },

        defaults={
            "venv": None,
            "dir": None,
        },

        scopes={

            "network": network(),

            "lib": lib(),

            "build": build(),

            "portal": portal(),

            "schema": schema(),

            "reload": reload(),
        },

        validators={
            **BACKEND_RULES,
        }
    )