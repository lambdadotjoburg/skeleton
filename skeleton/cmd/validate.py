from typing import Any, cast

from collections.abc import Mapping

from .command import Command
from .types import ContextT

from .types import Validators

def validate(
    *,
    definition: Command.Definition[ContextT],
    values: Mapping[str, Any],
) -> None:

    errors: list[str] = []

    def validate_arguments(
        validators: Mapping[str, Validators],
        supplied: Mapping[str, Any],
        prefix: str = "",
    ) -> None:

        for name, rules in validators.items():

            # if name not in supplied:
            #     continue

            # value = {
            #     name: supplied[name],
            # }

            value = (
                {name: supplied[name]}
                if name in supplied
                else {}
            )

            for rule in rules:

                error = rule(value)

                if error is not None:
                    errors.append(
                        f"{prefix}{name}: {error}"
                    )

    def resolve(
        scopes: Mapping[
            str,
            Command.Definition.Scope[ContextT],
        ],
        supplied: Mapping[str, Any],
        prefix: str = "",
    ) -> None:

        for name, scope in scopes.items():

            nested = supplied.get(name)

            if not isinstance(nested, Mapping):
                continue

            nested = cast(Mapping[str, Any], nested)

            path = f"{prefix}{name}"

            validate_arguments(
                validators=scope.validators,
                supplied=nested,
                prefix=path,
            )

            resolve(
                scopes=scope.scopes,
                supplied=nested,
                prefix=path,
            )

    validate_arguments(
        validators=definition.validators,
        supplied=values,
    )

    resolve(
        scopes=definition.scopes,
        supplied=values,
    )

    if errors:
        raise ValueError(
            "Invalid command arguments:\n"
            + "\n".join(
                f"  - {error}"
                for error in errors
            )
        )