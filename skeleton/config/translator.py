from __future__ import annotations

from ..cmd.types import Value
from ..cmd.types import DefinitionT

from ..context.context import CLIContext

from ..utils.normalize import kebab_case_to_snake_case

from .types import Representation

def translate(
    configuration: dict[str, Value],
    definition: DefinitionT[CLIContext],
) -> Representation:

    node: Representation = {
        "arguments": {},
        "flags": [],
        "scopes": {},
    }

    for name in definition.arguments:

        key = kebab_case_to_snake_case(name)

        value = configuration.get(key)

        if value is None or isinstance(value, bool):
            continue

        if isinstance(value, list) and not value:
            continue

        node["arguments"][name] = value

    for name in definition.flags:

        key = kebab_case_to_snake_case(name)

        if configuration.get(key) is True:
            node["flags"].append(name)

    for name, scope in definition.scopes.items():

        key = kebab_case_to_snake_case(name)

        if key not in configuration:
            continue

        nested = configuration[key]

        if not isinstance(nested, dict):
            continue

        node["scopes"][name] = translate(
            configuration=nested,
            definition=scope,
        )

    return node