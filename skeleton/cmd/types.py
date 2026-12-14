from __future__ import annotations

from typing import Any

from collections.abc import Callable
from collections.abc import Mapping

from typing import (
    Literal,
    TypeVar,
    TypeAlias,
    Protocol,
    Union
)

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .command import Command

Value: TypeAlias = (
    str
    | int
    | float
    | bool
    | list[str]
    | dict[str, "Value"]
    | None
)

Values: TypeAlias = dict[str, Value]

Argument: TypeAlias = list[str] | Literal["*"]
Arguments: TypeAlias = Argument # | list[Argument]

# TODO: Introduce defaults type alias:
# Defaults: dict[str, Value] | Literal["*"]

ContextT = TypeVar("ContextT")

DefinitionT: TypeAlias = Union[
    "Command.Definition[ContextT]",
    "Command.Definition.Scope[ContextT]"
]

class AuthProtocol(Protocol[ContextT]):

    def authorize(self, command: Command[ContextT]) -> None: ...

    def permits(self, command: Command[ContextT]) -> bool: ...

DefinitionFactory: TypeAlias = Callable[
    [ContextT],
    "Command.Definition[ContextT]"
]

ScopeFactory: TypeAlias = Callable[
    [ContextT],
    "Command.Definition.Scope[ContextT]"
]

ParserContextT = TypeVar("ParserContextT")

class DefinitionParserProtocol(Protocol[ParserContextT]):

    def __call__(
        self,
        definition: "Command.Definition[ParserContextT]",
        tokens: list[str],
    ) -> Values: ...

class ScopeParserProtocol(Protocol[ParserContextT]):

    def __call__(
        self,
        definition: "Command.Definition.Scope[ParserContextT]",
        tokens: list[str],
    ) -> Values: ...

ValidationError: TypeAlias = str | None

Validator: TypeAlias = Callable[
    [Mapping[str, Any]],
    ValidationError,
]

Validators: TypeAlias = list[Validator]

Rules: TypeAlias = Mapping[str, Validators]