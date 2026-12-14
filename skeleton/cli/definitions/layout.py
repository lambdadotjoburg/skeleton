from typing import Any

from ...context.roles import Role
from ...context.context import CLIContext

from ...decorators.command import command

from ...parsers.scope import custom_scope_parser

from ..implementations.layout import layout as execute_layout

@command(
    name="layout",

    parser=custom_scope_parser,

    roles=[Role.CLIENT],

    description="Inspect app layout & config!",

    arguments={
        "scope": [
            "mode",
            "metadata",
            "frontend",
            "backend",
            "gateway",
        ],
    },

    defaults={
        "scope": None,
    },
)
def layout(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    return execute_layout(
        values=values,
        context=context,
    )