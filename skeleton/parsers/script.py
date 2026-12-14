from __future__ import annotations

from ..cmd.types import Values
from ..cmd.types import ContextT
from ..cmd.types import DefinitionT

def custom_script_parser(
    definition: DefinitionT[ContextT],
    tokens: list[str],
) -> Values:

    if not tokens:
        raise ValueError(
            "Expected a script name after --script."
        )

    if len(tokens) > 1:
        raise ValueError(
            "Expected exactly one script name after --script."
        )

    return { "script": tokens[0], }