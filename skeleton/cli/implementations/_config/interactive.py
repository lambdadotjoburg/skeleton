import dataclasses

from typing import Any
from typing import cast

from ....cmd.types import Validators

def interactive(
    *,
    source: dict[str, Any],
    arguments: dict[str, Any],
    profiles: list[str],
    current_profile: str | None,
    default_profile: str,
    validators: dict[str, Validators]
) -> dict[str, Any]:

    from ....config.construct import construct
    from ....payload.metadata import Metadata

    from ....cmd.prompt import prompt
    from ....cmd.confirm import confirm

    defaults = construct(Metadata, {})

    raw = source.get("metadata")

    existing: dict[str, Any] = (
        cast(dict[str, Any], raw)
        if isinstance(raw, dict)
        else {}
    )

    metadata: dict[str, str] = {}

    if confirm("Configure metadata?"):

        for field in dataclasses.fields(Metadata):

            if field.name == "date":
                continue

            default = str(
                existing.get(
                    field.name,
                    getattr(defaults, field.name),
                )
            )

            choices = arguments.get(field.name)

            if choices == "*":
                choices = None

            elif isinstance(choices, list):
                choices = cast(list[str], choices)

                if default not in choices:
                    default = str(getattr(defaults, field.name))

            value = prompt(
                field.name.capitalize(),
                default,
                choices=choices,
            )

            for rule in validators.get(field.name, []):

                while error := rule({field.name: value}):

                    print(error)

                    value = prompt(
                        field.name.capitalize(),
                        default,
                        choices=choices,
                    )

            metadata[field.name] = value

    else:

        for field in dataclasses.fields(Metadata):

            if field.name == "date":
                continue

            metadata[field.name] = str(
                existing.get(
                    field.name,
                    getattr(defaults, field.name),
                )
            )

    configured: dict[str, Any] = {
        "mode": "development",
        "metadata": {
            "date": defaults.date,
            **metadata,
        },
    }

    # don't prompt client whether to configure workspace!
    # configuring a workspace is more advanced and requires
    # explicit skeleton --config workspace --dir "packages"
    # if confirm("Configure workspace?"):
    #     configured["workspace"] = {
    #         "dir": "packages",
    #     }

    if confirm("Configure plugins?"):
        configured["plugins"] = {
            "dir": "plugins",
        }

    if confirm("Configure frontend?"):

        if not profiles:
            raise RuntimeError("No frontend profiles available!")

        selected_profile = (
            current_profile
            or default_profile
            or profiles[0]
        )

        profile = prompt(
            "Frontend profile",
            selected_profile,
            choices=profiles,
        )

        configured["frontend"] = {
            "profile": profile,
        }

    if confirm("Configure backend?"):
        configured["backend"] = {}

    return configured