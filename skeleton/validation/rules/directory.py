from pathlib import Path

from typing import Any, cast

from collections.abc import Mapping

from ...cmd.types import Validator

def directories(name: str) -> Validator:

    def validate(values: Mapping[str, Any]) -> str | None:

        value = values.get(name)

        if value is None:
            return None

        if not isinstance(value, list):
            return "Expected a list of dirs!"

        items = cast(list[Any], value)

        validate_directory = directory("dir")

        for item in items:

            error = validate_directory({"dir": item})

            if error is not None:
                return error

        return None

    return validate

def directory(name: str) -> Validator:

    def validate(values: Mapping[str, Any]) -> str | None:

        value = values.get(name)

        if value is None:
            return None

        if (
            isinstance(value, bool)
            or not isinstance(value, (str, Path))
        ):
            return "Expected a dir path!"

        if isinstance(value, str) and not value.strip():
            return "Dir path cannot be empty!"

        return None

    return validate