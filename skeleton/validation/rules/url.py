import re

from typing import Any, cast

from collections.abc import Mapping

from ...cmd.types import Validator

URL_PATTERN = re.compile(
    r"^(?:/|/?[a-z0-9]+(?:[-_.~][a-z0-9]+)*(?:/[a-z0-9]+(?:[-_.~][a-z0-9]+)*)*/?)$"
)

def urls(name: str) -> Validator:

    def validate(values: Mapping[str, Any]) -> str | None:

        value = values.get(name)

        if value is None:
            return None

        if not isinstance(value, list):
            return "Expected a list of URL paths!"

        items = cast(list[Any], value)

        validate_url = url("url")

        for item in items:

            error = validate_url({"url": item})

            if error is not None:
                return error

        return None

    return validate

def url(name: str) -> Validator:

    def validate(values: Mapping[str, Any]) -> str | None:

        value = values.get(name)

        if value is None:
            return None

        if not isinstance(value, str):
            return "Expected a URL path string!"

        if not URL_PATTERN.fullmatch(value):
            return f"Invalid URL path: {value!r}!"

        return None

    return validate