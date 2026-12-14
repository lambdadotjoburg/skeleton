from typing import Any

from collections.abc import Mapping

def port(values: Mapping[str, Any]) -> str | None:

    value = values.get("port")
        
    if value is None:
        return None

    if isinstance(value, bool):
        return "Expected an integer port number!"

    if isinstance(value, str):

        if not value.isdecimal():
            return "Expected an integer port number!"

        value = int(value)

    if not isinstance(value, int):
        return "Expected an integer port number!"

    if not 1 <= value <= 65535:
        return "Port must be between 1 and 65535"

    return None