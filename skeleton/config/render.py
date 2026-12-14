from .types import Representation

from .renderers.shell import shell
from .renderers.tokens import tokens

def render(
    node: Representation,
    *,
    format: str = "shell",
    command: str | None = None,
) -> str | list[str]:

    if format == "shell":
        return shell(node, command=command)

    if format == "tokens":
        return tokens(node, command=command)

    raise ValueError(
        "Unsupported output format: "
        f"{format}"
    )