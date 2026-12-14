import re

from typing import Any, cast

from collections.abc import Mapping

from ...cmd.types import Validator

EXTENSION_PATTERN = re.compile(r"^\.?[a-zA-Z0-9][a-zA-Z0-9_-]*$")

def extensions(name: str) -> Validator:

    def validate(values: Mapping[str, Any]) -> str | None:

        value = values.get(name)

        if value is None:
            return None

        if not isinstance(value, list):
            return "Expected a list of extensions!"

        items = cast(list[Any], value)

        validate_extension = extension("extension")

        for item in items:

            error = validate_extension({"extension": item})

            if error is not None:
                return error

        return None

    return validate

def extension(name: str) -> Validator:

    def validate(values: Mapping[str, Any]) -> str | None:

        value = values.get(name)

        if value is None:
            return None

        if not isinstance(value, str):
            return "Extension must be a string!"

        if not EXTENSION_PATTERN.fullmatch(value):
            return f"Invalid extension: {value!r}!"

        return None

    return validate