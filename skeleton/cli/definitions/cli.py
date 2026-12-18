from typing import Any

from ...cmd.command import Command

from ...context.roles import Role
from ...context.context import CLIContext

from ...decorators.command import command

from ..implementations.cli import cli as execute_cli

# A readable CLI command string.
# A shell script containing that command.
# A Docker-related startup script.
# A command sequence that includes --start.

# Usage:
# skeleton --cli [scope(s)] --template --format json --write ./path/to/template.json
# skeleton --cli [scope(s)] --format shell --write ./path/to/command.sh
# skeleton --cli [scope(s)] --format tokens --write ./path/to/tokens.json
@command(
        
    name="cli",

    roles=[Role.CLIENT],

    description="Generate cli input string from skeleton.json config!",

    flags=[
        "template",
    ],

    arguments={

        "write": "*",

        "format": [
            "tokens",
            "shell",
            "json",
        ],
    },

    defaults={
        "format": "shell",
    },

    scopes={
        
        "mode": Command.Definition.Scope(),

        "metadata": Command.Definition.Scope(),

        "frontend": Command.Definition.Scope(),
        "backend": Command.Definition.Scope(),
        "gateway": Command.Definition.Scope(),

        "plugins": Command.Definition.Scope(),
        "workspace": Command.Definition.Scope(),
    },
)
def cli(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    return execute_cli(
        values=values,
        context=context,
    )