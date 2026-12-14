from collections.abc import Callable

from dataclasses import replace

from typing import Mapping, ParamSpec, TypeAlias

from ..constants.command import COMMAND_ATTRIBUTE

from ..cmd.command import Command

from ..context.roles import Role
from ..context.context import CLIContext

from ..cmd.types import Value
from ..cmd.types import Arguments
from ..cmd.types import Validators

from ..cmd.types import ScopeFactory
from ..cmd.types import DefinitionFactory

from ..cmd.types import DefinitionParserProtocol

CLIScopeFactory: TypeAlias = ScopeFactory[CLIContext]
CLIDefinitionFactory: TypeAlias = DefinitionFactory[CLIContext]

P = ParamSpec("P")

def command(
    *,
    name: str | None = None,
    description: str = "",
    roles: list[str] | None = None,
    parser: DefinitionParserProtocol[CLIContext] | None = None,
    flags: list[str] | None = None,
    scopes: Mapping[str, Command.Definition.Scope[CLIContext]] | None = None,
    arguments: Mapping[str, Arguments] | None = None,
    validators: Mapping[str, Validators] | None = None,
    defaults: Mapping[str, Value] | None = None,
    factory: CLIDefinitionFactory | None = None,
) -> Callable[[Callable[P, int]], Callable[P, int]]:

    def decorate(
        action: Callable[P, int],
    ) -> Callable[P, int]:

        declared_roles: list[str] = (
            roles
            if roles is not None
            else [Role.CLIENT]
        )

        definition_factory: CLIDefinitionFactory | None = None

        if factory is None:

            if name is None:
                raise ValueError(
                    "command name is required without a factory."
                )

            # Construct the command definition.
            definition = Command.Definition[CLIContext](
                
                name=name,
                description=description,
                roles=declared_roles,
                parser=parser,
                flags=flags or [],

                scopes=(
                    dict(scopes)
                    if scopes is not None
                    else {}
                ),

                arguments=(
                    dict(arguments)
                    if arguments is not None
                    else {}
                ),
                
                defaults=(
                    dict(defaults)
                    if defaults is not None
                    else {}
                ),

                validators=(
                    dict(validators)
                    if validators is not None
                    else {}
                ),
            )

        else:

            definition = None
            definition_builder = factory

            def build_definition(
                context: CLIContext,
            ) -> Command.Definition[CLIContext]:

                resolved = definition_builder(context)

                return replace(
                    resolved,
                    roles=declared_roles,
                    parser=(
                        parser
                        if parser is not None
                        else resolved.parser
                    ),
                    validators=(
                        dict(validators)
                        if validators is not None
                        else resolved.validators
                    ),
                )

            definition_factory = build_definition
            
        # Construct the command metadata.
        metadata = Command(
            action=action,
            definition=definition,
            factory=definition_factory,
        )

        # Attach metadata to
        # original function.
        setattr(
            action,
            COMMAND_ATTRIBUTE,
            metadata,
        )

        return action

    return decorate