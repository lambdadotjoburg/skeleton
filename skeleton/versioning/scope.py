from typing import Any, cast

def package_scope(
    values: dict[str, Any],
) -> dict[str, Any]:

    selection: object = values.get("packages", {})

    if not isinstance(selection, dict):
        raise TypeError("Invalid workspace packages scope.")

    return cast(dict[str, Any], selection)