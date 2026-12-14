import enum
import types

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

from .construct import normalize
from .resolve import resolve_typevar

from .types import T

def partial(
    cls: type[T],
    data: object,
) -> dict[str, Any]:

    if not isinstance(data, dict):
        raise ValueError(
            "Config data must be a dict."
        )

    return _partial(
        cls,
        cast(dict[str, Any], data),
        {},
    )

def _partial(
    cls: Any,
    data: dict[str, Any],
    typevars: dict[TypeVar, Any],
) -> dict[str, Any]:

    origin = get_origin(cls)

    if origin is not None:

        arguments = get_args(cls)
        parameters = getattr(
            origin,
            "__parameters__",
            (),
        )

        resolved = dict(typevars)

        for parameter, argument in zip(
            parameters,
            arguments,
        ):
            if parameter is argument:
                continue

            resolved[parameter] = argument

        typevars = resolved
        cls = origin

    if (
        not isinstance(cls, type)
        or not dataclasses.is_dataclass(cls)
    ):
        raise TypeError(
            f"Expected a dataclass type, got {cls!r}."
        )

    data = {
        normalize(name): value
        for name, value in data.items()
    }

    fields = {
        field.name: field
        for field in dataclasses.fields(cls)
        if field.init
    }

    unknown = data.keys() - fields.keys()

    if unknown:
        raise TypeError(
            "Unexpected config "
            f"{cls.__name__}: "
            f"{', '.join(sorted(unknown))}"
        )

    hints = get_type_hints(cls)
    values: dict[str, Any] = {}

    for name, value in data.items():

        # None represents an unspecified CLI argument.
        if value is None:
            continue

        values[name] = _partial_value(
            hints[name],
            value,
            typevars,
        )

    return values

def _partial_value(
    annotation: Any,
    value: Any,
    typevars: dict[TypeVar, Any],
) -> Any:

    if value is None:
        return None

    annotation = resolve_typevar(
        annotation,
        typevars,
    )

    origin = get_origin(annotation)
    arguments = get_args(annotation)

    # Union / Optional
    if origin in (Union, types.UnionType):

        if isinstance(value, dict):

            for argument in arguments:

                if argument is type(None):
                    continue

                resolved = resolve_typevar(
                    argument,
                    typevars,
                )

                resolved_origin = get_origin(resolved)
                resolved_type = resolved_origin or resolved

                if (
                    isinstance(resolved_type, type)
                    and dataclasses.is_dataclass(resolved_type)
                ):
                    return _partial(
                        resolved,
                        cast(dict[str, Any], value),
                        typevars,
                    )

        for argument in arguments:

            if argument is type(None):
                continue

            return _partial_value(
                argument,
                value,
                typevars,
            )

        return cast(Any, value)

    # Generic dataclass
    if (
        origin is not None
        and isinstance(origin, type)
        and dataclasses.is_dataclass(origin)
    ):
        if not isinstance(value, dict):
            raise TypeError(
                f"Expected a dict for {annotation!r}."
            )

        return _partial(
            annotation,
            cast(dict[str, Any], value),
            typevars,
        )

    # Nested dataclass
    if (
        isinstance(annotation, type)
        and dataclasses.is_dataclass(annotation)
    ):
        if not isinstance(value, dict):
            raise TypeError(
                f"Expected a dict for {annotation.__name__}."
            )

        return _partial(
            annotation,
            cast(dict[str, Any], value),
            typevars,
        )

    # Dictionary
    if origin is dict:

        if not isinstance(value, dict):
            raise TypeError(
                f"Expected a dict for {annotation!r}."
            )

        key_type, value_type = arguments

        result: dict[Any, Any] = {}

        for key, item in cast(dict[Any, Any], value).items():

            result[
                _partial_value(
                    key_type,
                    key,
                    typevars,
                )
            ] = _partial_value(
                value_type,
                item,
                typevars,
            )

        return result

    # List
    if origin is list:

        if not isinstance(value, list):
            raise TypeError(
                f"Expected a list for {annotation!r}."
            )

        item_type = arguments[0]

        return [
            _partial_value(
                item_type,
                item,
                typevars,
            )
            for item in cast(list[Any], value)
        ]

    # Tuple
    if origin is tuple:

        if not isinstance(value, (list, tuple)):
            raise TypeError(
                f"Expected a tuple or list for {annotation!r}."
            )

        items = cast(list[Any] | tuple[Any, ...], value)

        if len(arguments) == 2 and arguments[1] is Ellipsis:

            return tuple(
                _partial_value(
                    arguments[0],
                    item,
                    typevars,
                )
                for item in items
            )

        if len(items) != len(arguments):
            raise ValueError(
                f"Expected {len(arguments)} tuple items, "
                f"got {len(items)}."
            )

        return tuple(
            _partial_value(
                item_type,
                item,
                typevars,
            )
            for item_type, item in zip(arguments, items)
        )

    # Enum
    if (
        isinstance(annotation, type)
        and issubclass(annotation, enum.Enum)
    ):
        return annotation(value)

    # Primitive types
    if annotation is int:
        return int(cast(str | int | float | bool, value))

    if annotation is float:
        return float(cast(str | int | float | bool, value))

    if annotation is str:
        return str(value)

    if annotation is Path:
        return Path(cast(str, value))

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
