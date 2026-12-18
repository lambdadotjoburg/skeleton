from __future__ import annotations

from typing import Any, TypeAlias

from .types import Values
from .types import ContextT
from .types import DefinitionT

from .command import Command

ScopeState: TypeAlias = tuple[dict[str, Any], set[str]]

def parse_default(
    definition: DefinitionT[ContextT],
    tokens: list[str],
) -> Values:

    return _parse(definition, tokens)

def parse(
    definition: DefinitionT[ContextT],
    tokens: list[str],
) -> Values:

    if isinstance(definition, Command.Definition.Scope):

        parser = definition.parser

        if parser is not None:
            return parser(definition, tokens)

    else:

        parser = definition.parser

        if parser is not None:
            return parser(definition, tokens)

    return _parse(definition, tokens)

def defaults(
    declared: dict[str, Any],
) -> Values:

    values: Values = {}

    for name, value in declared.items():

        if isinstance(value, list):
            values[name] = value.copy()

        else:
            values[name] = value

    return values

def _parse(
    definition: DefinitionT[ContextT],
    tokens: list[str],
) -> Values:

    values, index = _parse_scope(
        definition,
        tokens,
        0,
    )

    if index < len(tokens):

        raise ValueError(
            f"Unexpected token: {tokens[index]}"
        )

    return values

def _is_scope_boundary(
    token: str,
    definition: DefinitionT[ContextT],
    used_scopes: set[str],
    ancestors: tuple[ScopeState, ...],
) -> bool:

    if token.startswith("--"):
        return False

    # Current scope.
    if (
        token in definition.scopes
        and token not in used_scopes
    ):
        return True

    # Ancestor scopes.
    for ancestor_scopes, ancestor_used in ancestors:

        if (
            token in ancestor_scopes
            and token not in ancestor_used
        ):
            return True

    return False

def _parse_scope(
    definition: DefinitionT[ContextT],
    tokens: list[str],
    index: int,
    ancestors: tuple[ScopeState, ...] = (),
) -> tuple[Values, int]:

    values = defaults(definition.defaults)

    scopes = definition.scopes
    arguments = definition.arguments
    flags = definition.flags

    # Track scopes entered
    # during this invocation.
    used_scopes: set[str] = set()

    while index < len(tokens):

        token = tokens[index]

        # Enter a nested scope
        # or return to an ancestor.
        if not token.startswith("--"):

            if token in scopes:

                if token in used_scopes:

                    raise ValueError(
                        f"Scope already entered: '{token}'."
                    )

                selected = scopes[token]

                used_scopes.add(token)

                if selected.parser is not None:

                    values[token] = selected.parser(
                        selected,
                        tokens[index + 1:],
                    )

                    return values, len(tokens)

                child, index = _parse_scope(
                    selected,
                    tokens,
                    index + 1,
                    (
                        (definition.scopes, used_scopes),
                        *ancestors,
                    ),
                )

                values[token] = child
                continue

            for ancestor_scopes, ancestor_used in ancestors:

                if token in ancestor_scopes:

                    if token not in ancestor_used:
                        return values, index

                    raise ValueError(
                        f"Scope already entered: '{token}'."
                    )

            raise ValueError(
                f"Invalid scope '{token}'."
                "\n"
                "Expected one of: "
                f"{', '.join(scopes)}"
            )

        if token == "--":

            raise ValueError("Unexpected argument: --")

        name = token.removeprefix("--")

        # Current scope
        # owns this flag.
        if name in flags:

            values[name] = True
            index += 1
            continue

        # Current scope
        # owns this argument.
        if name in arguments:

            if (
                index + 1 >= len(tokens)
                or tokens[index + 1].startswith("--")
            ):
                raise ValueError(
                    f"Missing value for argument: {token}"
                )

            allowed = arguments[name]

            # Accept exactly
            # one arbitrary value.
            if allowed == "*":

                values[name] = tokens[index + 1]
                index += 2
                continue

            # Accept multiple arbitrary values.
            if allowed == ["*"]:

                index += 1
                collected: list[str] = []

                while index < len(tokens):

                    candidate = tokens[index]

                    if candidate.startswith("--"):
                        break

                    if _is_scope_boundary(
                        candidate,
                        definition,
                        used_scopes,
                        ancestors,
                    ):
                        break

                    collected.append(candidate)
                    index += 1

                values[name] = collected
                continue

            # Accept one value
            # from an explicit list.
            value = tokens[index + 1]

            if value not in allowed:

                raise ValueError(
                    f"Invalid value for {token}: {value!r}."
                    "\nExpected one of: "
                    f"{', '.join(allowed)}"
                )

            values[name] = value
            index += 2
            continue

        raise ValueError(
            f"Unknown argument or flag: {token}"
        )

    return values, index
