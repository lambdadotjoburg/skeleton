from typing import Any

from ...runtime.mode import RuntimeMode

from ...context.roles import Role
from ...context.context import CLIContext

from ...validation.network import NETWORK_RULES

from ...decorators.command import command
from ...decorators.command import Command

from ..implementations.start import start as execute_start

@command(
    
    name="start",

    roles=[Role.CLIENT],

    description=(
        "start skeleton orchestration "
        "engine & launch gateway server!"
    ),

    arguments={

        "mode": [
            mode.value
            for mode
            in RuntimeMode
        ],

        "ssl-certfile": "*",
        "ssl-keyfile": "*",
    },

    defaults={
        "mode": None,
        "ssl-certfile": None,
        "ssl-keyfile": None,
    },

    scopes={

        "gateway": Command.Definition.Scope(
            arguments={
                "port": "*",
                "host": "*",
            },
            defaults={
                "port": None,
                "host": None,
            },
            validators={
                **NETWORK_RULES
            },
        ),

        "frontend": Command.Definition.Scope(
            arguments={
                "port": "*",
                "host": "*",
            },
            defaults={
                "port": None,
                "host": None,
            },
            validators={
                **NETWORK_RULES
            },
        ),

        "backend": Command.Definition.Scope(
            arguments={
                "port": "*",
                "host": "*",
            },
            defaults={
                "port": None,
                "host": None,
            },
            validators={
                **NETWORK_RULES
            },
        ),
    },
)
def start(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    return execute_start(
        values=values,
        context=context,
    )