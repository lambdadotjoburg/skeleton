from typing import Any

from ...context.roles import Role
from ...context.context import CLIContext

from ...decorators.command import command

from ...parsers.cli import custom_cli_parser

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

    parser=custom_cli_parser,

    roles=[Role.CLIENT],

    description="Generate client's cli input string from skeleton.json config!",

    flags=["template"],

    arguments={

        "write": "*",
        
        "format": ["tokens", "shell", "json"],

        "scope": [
            "mode",
            "metadata",
            "frontend",
            "backend",
            "gateway",
        ],
    },

    defaults={
        "format": "shell",
        "scope": [],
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