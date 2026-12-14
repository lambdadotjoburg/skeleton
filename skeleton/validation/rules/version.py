import re

from typing import Any, Mapping

VERSION_PATTERN = re.compile(
    r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
)

def version(values: Mapping[str, Any]) -> str | None:

    value = values.get("version")

    if value is None:
        return None

    if not isinstance(value, str):
        return "Expected a version string."

    if not VERSION_PATTERN.fullmatch(value):
        return "Expected MAJOR.MINOR.PATCH."

    return None