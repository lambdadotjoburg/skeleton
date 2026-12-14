import json

from pathlib import Path

from typing import Any, cast

def exists(path: Path | str) -> bool:

    if isinstance(path, str):
        path = Path(path)

    return path.is_file()

def load(path: Path | str) -> dict[str, Any]:

    if isinstance(path, str):
        path = Path(path)

    if not exists(path):
        return {}

    path = path.resolve()

    with path.open("r", encoding="utf-8") as file:

        content = file.read()

    if not content.strip():
        return {}

    data = json.loads(content)

    if not isinstance(data, dict):
        raise ValueError(
            "Configuration must be a JSON object:"
            "\n"
            f"{path}"
        )

    return cast(dict[str, Any], data)