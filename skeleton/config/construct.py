import types
import enum

import dataclasses

from pathlib import Path

from typing import (
    Any,
    Union,
    TypeVar,
    cast,
)

from typing import (
    get_args,
    get_origin,
    get_type_hints,
)

from .normalize import normalize
from .merge import merge_defaults
from .resolve import resolve_typevar

from .types import T

def construct(
    cls: type[T],
    data: object,
) -> T:

    if not isinstance(data, dict):
        raise ValueError(
            "Config data must be a dict."
        )

    return cast(
        T,
        _construct(
            cls,
            cast(dict[str, Any], data),
        ),
    )

def _construct(
    cls: Any,
    data: dict[str, Any],
    typevars: dict[TypeVar, Any] | None = None,
) -> Any:

    origin = get_origin(cls)

    if origin is not None:
        arguments = get_args(cls)

        parameters = getattr(
            origin,
            "__parameters__",
            ()
        )

        resolved = dict(typevars or {})

        for parameter, argument in zip(
            parameters,
            arguments
        ):
            if parameter is argument:
                continue

            resolved[parameter] = argument

        typevars = resolved
        cls = origin

    if not dataclasses.is_dataclass(cls):
        raise TypeError(
            f"Expected a dataclass type, got {cls!r}."
        )

    dataclass_type = cast(type[Any], cls)

    data = {
        normalize(name): value
        for name, value in data.items()
    }

    fields = {
        field.name: field
        for field in
        dataclasses.fields(dataclass_type)
        if field.init
    }

    unknown = data.keys() - fields.keys()

    if unknown:
        raise TypeError(
            "Unexpected configuration for "
            f"{dataclass_type.__name__}: "
            f"{', '.join(sorted(unknown))}"
        )

    hints = get_type_hints(cls)

    values: dict[str, Any] = {}

    for name, value in data.items():

        field = fields[name]

        if isinstance(value, dict):

            value = merge_defaults(
                field,
                cast(
                    dict[str, Any],
                    value
                ),
            )

        values[name] = _construct_value(
            hints[name],
            value,
            typevars=typevars,
        )

    return dataclass_type(**values)

def _construct_value(
    annotation: Any,
    value: Any,
    typevars: dict[TypeVar, Any] | None = None,
) -> Any:

    if value is None:
        return None

    typevars = typevars or {}

    # Resolve TypeVar
    annotation = resolve_typevar(annotation, typevars)

    origin = get_origin(annotation)
    arguments = get_args(annotation)

    # Union / Optional
    if origin in (Union, types.UnionType):

        for argument in arguments:

            if argument is type(None):
                continue

            resolved = resolve_typevar(argument, typevars)

            resolved_origin = get_origin(resolved)
            resolved_type = resolved_origin or resolved

            if (
                isinstance(resolved_type, type)
                and dataclasses.is_dataclass(resolved_type)
                and isinstance(value, dict)
            ):
                return _construct_value(
                    resolved,
                    value,
                    typevars=typevars,
                )

        for argument in arguments:
            if argument is type(None):
                continue

            resolved = resolve_typevar(argument, typevars)

            return _construct_value(
                resolved,
                value,
                typevars=typevars,
            )

    # Generic dataclass
    if (
        origin is not None
        and isinstance(origin, type)
        and dataclasses.is_dataclass(origin)
    ):
        return _construct(
            annotation,
            value,
            typevars=typevars,
        )

    # Nested dataclass
    if (
        isinstance(annotation, type)
        and dataclasses.is_dataclass(annotation)
    ):
        return _construct(
            annotation,
            value,
            typevars=typevars,
        )

    # Dictionary
    if origin is dict:

        key_type, value_type = arguments

        return {
            _construct_value(
                key_type,
                key,
                typevars=typevars,
            ):
            _construct_value(
                value_type,
                item,
                typevars=typevars,
            )
            for key, item in value.items()
        }

    # List
    if origin is list:

        item_type = arguments[0]

        return [
            _construct_value(
                item_type,
                item,
                typevars=typevars,
            )
            for item in value
        ]

    # Tuple
    if origin is tuple:

        item_types = arguments

        if len(item_types) == 2 and item_types[1] is Ellipsis:
            return tuple(
                _construct_value(
                    item_types[0],
                    item,
                    typevars=typevars,
                )
                for item in value
            )

        return tuple(
            _construct_value(
                item_type,
                item,
                typevars=typevars,
            )
            for item_type, item
            in zip(item_types, value)
        )

    # Enum
    if (
        isinstance(annotation, type)
        and issubclass(annotation, enum.Enum)
    ):
        return annotation(value)

    # coallesce types!

    # Primitive types
    if annotation is int:
        return int(value)

    if annotation is float:
        return float(value)

    if annotation is str:
        return str(value)

    if annotation is Path:
        return Path(value)

    if annotation is bool:

        if isinstance(value, str):
            normalized = value.lower()

            if normalized in ("true", "1"):
                return True

            if normalized in ("false", "0"):
                return False

            raise ValueError(
                f"Cannot convert {value!r} to bool."
            )

        return bool(value)

    return value
    