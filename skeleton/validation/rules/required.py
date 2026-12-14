from typing import Any

from collections.abc import Mapping

from ...cmd.types import Validator

def required(name: str) -> Validator:

    def validate(values: Mapping[str, Any]) -> str | None:

        if name not in values:
            return f"'{name}' is required!"

        value = values[name]

        if value is None:
            return f"'{name}' is required!"

        if isinstance(value, str) and not value.strip():
            return f"'{name}' is required!"

        return None

    return validate