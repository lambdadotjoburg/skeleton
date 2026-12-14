from ...config.types import Representation

def tokens(
    node: Representation,
    *,
    command: str | None = None,
) -> list[str]:

    _tokens: list[str] = []

    for name, value in node["arguments"].items():

        _tokens.append(f"--{name}")

        if isinstance(value, list):
            _tokens.extend(str(item) for item in value)
        else:
            _tokens.append(str(value))

    for name in node["flags"]:
        _tokens.append(f"--{name}")

    for name, nested in node["scopes"].items():

        _tokens.append(name)

        _tokens.extend(tokens(nested, command=command))

    return _tokens