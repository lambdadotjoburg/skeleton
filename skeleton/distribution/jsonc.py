import json

from typing import cast
from pathlib import Path

# ---------------------------------------------------------------------------
# JSON helpers
# ---------------------------------------------------------------------------

def parse_jsonc(source: str) -> object:

    output: list[str] = []

    index = 0
    length = len(source)

    in_string = False
    escaped = False

    while index < length:

        char = source[index]
        next_char = (
            source[index + 1]
            if index + 1 < length
            else ""
        )

        if in_string:

            output.append(char)

            if escaped:
                escaped = False

            elif char == "\\":
                escaped = True

            elif char == '"':
                in_string = False

            index += 1
            continue

        if char == '"':
            in_string = True
            output.append(char)
            index += 1
            continue

        # Line comments.
        if char == "/" and next_char == "/":

            index += 2

            while index < length and source[index] not in "\r\n":
                index += 1

            continue

        # Block comments.
        if char == "/" and next_char == "*":

            index += 2

            while index + 1 < length:

                if source[index] == "*" and source[index + 1] == "/":
                    index += 2
                    break

                index += 1

            else:
                raise ValueError(
                    "Unterminated block comment in JSONC."
                )

            continue

        # Trailing commas.
        if char == ",":

            lookahead = index + 1

            while (
                lookahead < length and
                source[lookahead].isspace()
            ):
                lookahead += 1

            if (
                lookahead < length and
                source[lookahead] in "}]"
            ):
                index += 1
                continue

        output.append(char)
        index += 1

    return cast(
        object,
        json.loads("".join(output)),
    )

def object_dict(
    value: object,
    *,
    description: str,
) -> dict[str, object]:

    if not isinstance(value, dict):
        raise ValueError(
            "Expected an object: "
            f"{description}"
        )

    result: dict[str, object] = {}

    for key, item in cast(
        dict[object, object],
        value,
    ).items():

        if not isinstance(key, str):
            raise ValueError(
                "Invalid object key in: "
                f"{description}."
            )

        result[key] = item

    return result

def object_list(
    value: object,
    *,
    description: str,
) -> list[object]:

    if not isinstance(value, list):
        raise ValueError(
            f"Expected an array for {description}."
        )

    return cast(list[object], value)

def read_json(path: Path) -> dict[str, object]:

    if not path.is_file():
        raise FileNotFoundError(
            "Required config file "
            f"does not exist: {path}"
        )

    return object_dict(
        parse_jsonc(
            path.read_text(encoding="utf-8")
        ),
        description=str(path),
    )