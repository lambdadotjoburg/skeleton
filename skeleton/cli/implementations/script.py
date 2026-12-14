from typing import Any

from ...context.context import CLIContext

def script(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    layout = context.CLIENT

    if layout is None:
        raise RuntimeError("Client layout is unavailable.")

    action = values["script"]

    frontend = layout.frontend

    # 1. Read package.json
    from ...config.loader import load

    package = load(frontend.package)

    # 2. Resolve and validate scripts
    scripts = package.get("scripts", {})

    if action not in scripts:
        raise ValueError(
            "\n"
            f"Script {action!r} is not defined!"
            "\n"
            f"{frontend.package}."
        )

    # 3. Execute npm run <action>
    from ...environment.runner import run

    command: list[str] = [
        frontend.npm,
        "run",
        action,
    ]

    return run(
        command,
        cwd=frontend.root,
        verbose=True,
        check=False,
    )