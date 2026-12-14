import dataclasses

from enum import Enum
from pathlib import Path

from typing import Any, cast

def serialize(value: Any) -> Any:

    if isinstance(value, Path):
        return str(value)

    if isinstance(value, Enum):
        return value.value

    if dataclasses.is_dataclass(value):

        result: dict[str, Any] = {}

        for field in dataclasses.fields(value):

            if not field.init:
                continue

            if field.metadata.get("exclude", False):
                continue

            item = getattr(value, field.name)

            if item is None:
                continue

            result[field.name] = serialize(item)

        return result

    if isinstance(value, dict):

        dictionary = cast(dict[str, Any], value)

        serialized: dict[str, Any] = {}

        for key, item in dictionary.items():

            if item is None:
                continue

            serialized[key] = serialize(item)

        return serialized

    if isinstance(value, (list, tuple)):

        items = cast(list[Any] | tuple[Any, ...], value)

        serialized_items: list[Any] = []

        for item in items:

            if item is None:
                continue

            serialized_items.append(serialize(item))

        return serialized_items

    return value