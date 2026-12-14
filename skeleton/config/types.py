from __future__ import annotations

from typing import TypedDict

from ..cmd.types import Value

class Representation(TypedDict):

    arguments: dict[str, Value]

    flags: list[str]

    scopes: dict[str, Representation]

# type variable to feed construct & partial!

from typing import TypeVar

T = TypeVar("T")