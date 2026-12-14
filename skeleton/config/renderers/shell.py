
import shlex

from ...config.types import Representation

def shell(
    node: Representation,
    *,
    command: str | None = None,
    indent: int = 0,
) -> str:

    lines: list[str] = []

    level = indent + (1 if command is not None else 0)

    prefix = " " * 4 * level

    if command is not None:
        lines.append(command)

    for name, value in node["arguments"].items():

        if isinstance(value, list):
            values = " ".join(
                shlex.quote(str(item))
                for item in value
            )

        else:
            values = shlex.quote(str(value))

        lines.append(
            f"{prefix}--{name} {values}"
        )

    for name in node["flags"]:
        lines.append(
            f"{prefix}--{name}"
        )

    for name, nested in node["scopes"].items():

        lines.append(
            f"{prefix}{name}"
        )

        output = shell(
            nested,
            indent=level + 1,
        )

        if output:
            lines.append(output)

    return " \\\n".join(lines)
