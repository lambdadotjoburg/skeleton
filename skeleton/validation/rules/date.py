from typing import Any, Mapping

from datetime import date

def iso_date(values: Mapping[str, Any]) -> str | None:

    value = values.get("date")

    if value is None:
        return None

    if not isinstance(value, str):
        return "Expected a date string."

    try:
        date.fromisoformat(value)
    except ValueError:
        return "Expected a valid iso format YYYY-MM-DD date."

    if len(value) != 10:
        return "Expected a valid iso format YYYY-MM-DD date."

    return None