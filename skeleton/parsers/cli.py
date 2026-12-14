from __future__ import annotations

from ..cmd.types import Values
from ..cmd.types import ContextT
from ..cmd.types import DefinitionT

def custom_cli_parser(
    definition: DefinitionT[ContextT],
    tokens: list[str],
) -> Values:

    scopes = definition.arguments["scope"]
    formats = definition.arguments["format"]
    flags = definition.flags

    values: Values = {
        "write": None,
        "format": "shell",
        "template": False,
        "scope": [],
    }

    selected: list[str] = []

    index = 0

    while index < len(tokens):

        token = tokens[index]

        if token.startswith("--") and token[2:] in flags:

            flag = token[2:]

            if flag == "template":

                if values["template"]:
                    raise ValueError(
                        "Flag already specified: '--template'."
                    )

                values["template"] = True

        elif token == "--write":

            index += 1

            if index >= len(tokens):
                raise ValueError(
                    "Missing value for argument: --write"
                )

            path = tokens[index]

            if path in scopes or path.startswith("--"):
                raise ValueError(
                    "Missing value for argument: --write"
                )

            values["write"] = path

        elif token == "--format":

            index += 1

            if index >= len(tokens):
                raise ValueError(
                    "Missing value for argument: --format"
                )

            format = tokens[index]

            if format in scopes or format.startswith("--"):
                raise ValueError(
                    "Missing value for argument: --format"
                )

            if format not in formats:
                raise ValueError(
                    f"Invalid value for --format: '{format}'."
                )

            values["format"] = format

        elif token in scopes:

            if token in selected:
                raise ValueError(
                    f"Scope already selected: '{token}'."
                )

            selected.append(token)

        else:
            raise ValueError(
                f"Unexpected argument: '{token}'."
            )

        index += 1

    values["scope"] = selected

    return values