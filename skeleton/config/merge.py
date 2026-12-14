import dataclasses

from typing import Any

def merge_defaults(
    field: dataclasses.Field[Any],
    value: dict[str, Any],
) -> dict[str, Any]:

    if field.default_factory is not dataclasses.MISSING:

        default = field.default_factory()

    else:

        default = field.default

    if (
        default is dataclasses.MISSING
        or not dataclasses.is_dataclass(default)
    ):
        return value

    from .serialize import serialize

    base = serialize(default)

    return {
        **base,
        **value,
    }