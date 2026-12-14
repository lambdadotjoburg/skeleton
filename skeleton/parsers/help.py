from __future__ import annotations

from ..cmd.types import Values
from ..cmd.types import ContextT
from ..cmd.types import DefinitionT

def custom_help_parser(
    definition: DefinitionT[ContextT],
    tokens: list[str],
) -> Values:

    return {
        "commands": [
            token.removeprefix("--")
            for token in tokens
        ],
    }