from typing import Any

def interactive(
    *,
    name: str,
    defaults: dict[str, Any],
) -> dict[str, Any]:

    from ....cmd.prompt import prompt

    metadata: dict[str, Any] = {
        "date": defaults["date"],
        "title": name,
        "name": name,
        "org": defaults["org"],
    }

    fields = (
        "author",
        "version",
        "license",
        "description",
    )

    for field in fields:

        value = prompt(
            field.capitalize(),
            str(defaults[field]),
        )

        metadata[field] = value

    return metadata