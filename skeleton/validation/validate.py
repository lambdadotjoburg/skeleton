from typing import Any

from collections.abc import Mapping

from ..cmd.types import Rules

def validate(
    *,
    values: Mapping[str, Any],
    rules: Rules,
) -> list[str]:

    errors: list[str] = []

    for name, field_rules in rules.items():

        value = {name: values.get(name)}

        for rule in field_rules:

            error = rule(value)

            if error is not None:
                errors.append(f"{name}: {error}")

    return errors