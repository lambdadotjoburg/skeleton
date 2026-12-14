from __future__ import annotations

import dataclasses

from typing import Any, Generic, TypeVar

from collections.abc import Callable, Mapping

from .types import Value
from .types import Values

from .types import Validators
from .types import Arguments

from .types import ScopeParserProtocol
from .types import DefinitionParserProtocol

ScopeContextT = TypeVar("ScopeContextT")
CommandContextT = TypeVar("CommandContextT")
DefinitionContextT = TypeVar("DefinitionContextT")

@dataclasses.dataclass(
    kw_only=True,
    frozen=True,
)
class Command(Generic[CommandContextT]):

    @dataclasses.dataclass(
        kw_only=True,
        frozen=True,
    )
    class Definition(Generic[DefinitionContextT]):

        @dataclasses.dataclass(
            kw_only=True,
            frozen=True,
        )
        class Scope(Generic[ScopeContextT]):

            description: str = ""

            factory: Callable[
                [ScopeContextT],
                Command.Definition.Scope[ScopeContextT],
            ] | None = None

            parser: ScopeParserProtocol[ScopeContextT] | None = None

            flags: list[str] = dataclasses.field(
                default_factory=list[str]
            )

            arguments: dict[str, Arguments] = dataclasses.field(
                default_factory=dict[str, Arguments]
            )

            scopes: dict[
                str,
                Command.Definition.Scope[ScopeContextT]
            ] = dataclasses.field(default_factory=lambda: {})

            # TODO:
            # use Defaults type alias here, with wildcard "*"
            defaults: dict[str, Value] = dataclasses.field(
                default_factory=dict[str, Value]
            )

            validators: dict[str, Validators] = dataclasses.field(
                default_factory=dict[str, Validators]
            )

        name: str

        description: str = ""

        parser: DefinitionParserProtocol[DefinitionContextT] | None = None
            
        # TODO:
        # introduce wildcard "*" for any allowed roles!
        roles: list[str] = dataclasses.field(
            default_factory=list[str]
        )

        flags: list[str] = dataclasses.field(
            default_factory=list[str]
        )

        arguments: dict[str, Arguments] = dataclasses.field(
            default_factory=dict[str, Arguments]
        )

        scopes: dict[
            str,
            Command.Definition.Scope[DefinitionContextT]
        ] = dataclasses.field(default_factory=lambda: {})

        # TODO:
        # introduce Defaults type alias here, with wildcard "*"
        defaults: dict[str, Value] = dataclasses.field(
            default_factory=dict[str, Value]
        )

        validators: dict[str, Validators] = dataclasses.field(
            default_factory=dict[str, Validators]
        )

    action: Callable[..., int]

    definition: Command.Definition[
        CommandContextT
    ] | None = None

    factory: Callable[
        [CommandContextT],
        Command.Definition[CommandContextT]
    ] | None = None

    @property
    def name(self) -> str:

        if self.definition is None:
            raise RuntimeError(
                "Command definition not resolved!"
            )

        return self.definition.name

    def metadata(
        self,
        attribute: str,
        default: Any = None,
    ) -> Any:

        return getattr(self, attribute, default)

    def resolve(
        self,
        context: CommandContextT,
    ) -> Command.Definition[CommandContextT]:

        if (
            self.definition is None
            and self.factory is None
        ):
            raise RuntimeError(
                "Command has no definition factory!"
            )

        definition = self.definition
        factory = self.factory

        if definition is None:

            if factory is None:
                raise RuntimeError(
                    "Command has no definition factory!"
                )
            
            definition = factory(context)

        definition = dataclasses.replace(
            definition,
            scopes=self._resolve_scopes(
                scopes=definition.scopes,
                context=context,
            ),
        )

        object.__setattr__(
            self,
            "definition",
            definition,
        )

        return definition

    def _resolve_scopes(
        self,
        scopes: Mapping[
            str,
            Command.Definition.Scope[CommandContextT]
        ],
        context: CommandContextT,
    ) -> dict[
        str,
        Command.Definition.Scope[CommandContextT]
    ]:

        resolved: dict[
            str,
            Command.Definition.Scope[CommandContextT]
        ] = {}

        for key, declared in scopes.items():

            scope = declared

            if declared.factory is not None:
                scope = declared.factory(context)

            nested = self._resolve_scopes(
                scopes=scope.scopes,
                context=context,
            )

            scope = dataclasses.replace(
                scope,
                description=(
                    declared.description
                    or scope.description
                ),
                factory=None,
                scopes=nested,
            )

            resolved[key] = scope

        return resolved

    def execute(
        self, *,
        values: Values,
        context: CommandContextT
    ) -> int:

        return self.action(
            values=values,
            context=context,
        )

    def usage(
        self,
        definition: Command.Definition[CommandContextT] | None = None,
    ) -> str:

        if definition is None:

            if self.definition is None:
                raise RuntimeError(
                    "Command definition not resolved!"
                )

            definition = self.definition

        def arguments(
            declared: dict[str, Arguments],
            defaults: dict[str, Value],
            flags: list[str],
        ) -> str:

            parts: list[str] = []

            for name, allowed in declared.items():

                if allowed == "*":
                    argument = f"--{name.upper()} VALUE"

                elif allowed == ["*"]:
                    argument = f"--{name.upper()} VALUE..."

                else:
                    options = " | ".join(allowed)
                    argument = f"--{name.upper()} ({options})"

                if name in defaults:
                    argument = f"[{argument}]"

                parts.append(argument)

            for flag in flags:

                parts.append(
                    f"[--{flag}]"
                )

            return " ".join(parts)

        lines: list[str] = []

        # Root command usage.
        root = f"skeleton --{definition.name}"

        root_arguments = arguments(
            declared=definition.arguments,
            defaults=definition.defaults,
            flags=definition.flags,
        )

        if root_arguments:
            root += f" {root_arguments}"

        lines.append(root)

        # Recursively display scopes.
        def scopes(
            declared: dict[str, Command.Definition.Scope[CommandContextT]],
            depth: int = 1,
        ) -> None:

            for name, scope in declared.items():

                parts = [name]

                options = arguments(
                    declared=scope.arguments,
                    defaults=scope.defaults,
                    flags=scope.flags,
                )

                if options:
                    parts.append(options)

                indentation = "  " * depth

                lines.append(
                    indentation + " ".join(parts)
                )

                if scope.scopes:
                    scopes(
                        declared=scope.scopes,
                        depth=depth + 1,
                    )

        scopes(
            declared=definition.scopes,
        )

        return "\n".join(lines)