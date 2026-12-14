from typing import Any, Mapping

from ...constants.licenses import LICENSES

def license(values: Mapping[str, Any]) -> str | None:

    value = values.get("license")

    if value is None:
        return None

    if value not in LICENSES:
        return (
            "Unsupported license. "
            f"Choose one of: {', '.join(LICENSES)}"
        )

    return None