from __future__ import annotations

from ..cmd.types import Values
from ..cmd.types import ContextT
from ..cmd.types import DefinitionT

def custom_scope_parser(
    definition: DefinitionT[ContextT],
    tokens: list[str],
) -> Values:

    options = definition.arguments["scope"]

    if not tokens:
        return { "scope": None, }

    scope = tokens[0]
    
    if scope not in options:
        raise ValueError(
            f"Invalid scope '{scope}'. "
            f"Expected one of: {', '.join(options)}"
        )

    return { "scope": scope }