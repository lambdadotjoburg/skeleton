from pathlib import Path

from typing import Any, cast

from collections.abc import Mapping

from ...cmd.types import Validator

def files(name: str) -> Validator:

    def validate(values: Mapping[str, Any]) -> str | None:

        value = values.get(name)

        if value is None:
            return None

        if not isinstance(value, list):
            return "Expected a list of file paths!"

        items = cast(list[Any], value)

        validate_file = file("file")

        for item in items:

            error = validate_file({"file": item})

            if error is not None:
                return error

        return None

    return validate

def file(name: str) -> Validator:

    def validate(values: Mapping[str, Any]) -> str | None:

        value = values.get(name)

        if value is None:
            return None

        if (
            isinstance(value, bool)
            or not isinstance(value, (str, Path))
        ):
            return "Expected a file path!"

        if isinstance(value, str) and not value.strip():
            return "File path cannot be empty!"

        return None

    return validate