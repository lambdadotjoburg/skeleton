from __future__ import annotations

from ..cmd.types import Values
from ..cmd.types import ContextT
from ..cmd.types import DefinitionT

def custom_bump_parser(
    definition: DefinitionT[ContextT],
    tokens: list[str],
) -> Values:

    from ..cmd.parser import parse_default

    components = {
        "major",
        "minor",
        "patch",
    }

    processed: list[str] = []
    supplied: set[str] = set()

    index = 0

    while index < len(tokens):

        token = tokens[index]

        if not token.startswith("--") or token == "--":
            processed.append(token)
            index += 1
            continue

        name = token.removeprefix("--")

        if name not in components:
            processed.append(token)
            index += 1
            continue

        if name in supplied:
            raise ValueError(
                f"Duplicate argument: {token}"
            )

        supplied.add(name)
        processed.append(token)

        # Consume an explicit integer value,
        # otherwise use an implicit increment of 1.
        if index + 1 < len(tokens):

            candidate = tokens[index + 1]

            try:
                int(candidate)
                is_integer = not candidate.startswith("--")
            except ValueError:
                is_integer = False

            if is_integer:
                processed.append(candidate)
                index += 2
                continue

        processed.append("1")
        index += 1

    values = parse_default(
        definition,
        processed,
    )

    # When a version component is requested,
    # unspecified components default to zero.
    if supplied:

        for component in components:

            if component not in supplied:
                values[component] = "0"

    return values
