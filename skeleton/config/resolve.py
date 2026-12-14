from typing import Any, TypeVar

def resolve_typevar(
    annotation: Any,
    typevars: dict[TypeVar, Any],
) -> Any:

    visited: set[TypeVar] = set()

    while isinstance(annotation, TypeVar):

        if annotation in visited:
            raise TypeError(
                "Circular TypeVar resolution: "
                f"{annotation!r}."
            )

        visited.add(annotation)

        resolved = typevars.get(annotation, annotation)

        if resolved is annotation:
            break

        annotation = resolved

    return annotation