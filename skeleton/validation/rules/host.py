import ipaddress

from typing import Any
from collections.abc import Mapping

def host(values: Mapping[str, Any]) -> str | None:

    value = values.get("host")

    if value is None:
        return None

    if not isinstance(value, str):
        return "Expected a host string!"

    value = value.strip()

    if not value:
        return "Host cannot be empty!"

    if value == "*":
        return None

    try:
        ipaddress.ip_address(value)
    except ValueError:
        return "Expected a valid IP address!"

    return None