from typing import Any, TypeGuard

from typing import Any, TypeGuard, cast

from ...context.context import CLIContext

from ...layout.node import NodeLayout

# ----------------------------------------------------------------------
# Type guards
# ----------------------------------------------------------------------

def _is_string_dict(
    value: object,
) -> TypeGuard[dict[str, object]]:

    if not isinstance(value, dict):
        return False

    dictionary = cast(dict[object, object], value)

    return all(
        isinstance(key, str)
        for key in dictionary
    )

# ----------------------------------------------------------------------
# Script execution
# ----------------------------------------------------------------------

def execute_script(
    *,
    target: NodeLayout,
    action: str,
) -> int:

    # 1. Read package.json

    from ...config.loader import load

    package = load(target.package)

    # 2. Resolve and validate scripts

    scripts = package.get("scripts", {})

    if action not in scripts:
        raise ValueError(
            "\n"
            f"Script {action!r} "
            "not defined! \n"
            f"{target.package}."
        )

    # 3. Execute npm run <action>

    from ...environment.runner import run

    command: list[str] = [
        target.npm,
        "run",
        action,
    ]

    return run(
        command,
        cwd=target.root,
        verbose=True,
        check=False,
    )

# ----------------------------------------------------------------------
# Script selection
# ----------------------------------------------------------------------

def _scope_action(
    values: dict[str, Any],
    scope: str,
) -> str:

    selection: object = values.get(scope)

    if not _is_string_dict(selection):
        raise ValueError(
            "Invalid script selection for scope: "
            f"{scope}"
        )

    action = selection.get("script")

    if not isinstance(action, str):
        raise ValueError(
            "Expected a script name for scope: "
            f"{scope}"
        )

    return action

def _package_selections(
    values: dict[str, Any],
) -> dict[str, object]:

    selections: object = values.get("packages")

    if not _is_string_dict(selections):
        raise ValueError(
            "Invalid workspace package selection!"
        )

    if not selections:
        raise ValueError(
            "Select at least one workspace package!"
        )

    return selections

def _package_action(
    selection: object,
    name: str,
) -> str:

    if not _is_string_dict(selection):
        raise ValueError(
            "Invalid script selection for package: "
            f"{name}"
        )

    action = selection.get("script")

    if not isinstance(action, str):
        raise ValueError(
            "Expected a script name for package: "
            f"{name}"
        )

    return action


# ----------------------------------------------------------------------
# Command implementation
# ----------------------------------------------------------------------

def script(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    layout = context.CLIENT

    if layout is None:
        raise RuntimeError("Client layout is unavailable!")

    # 1. Workspace packages
    if "packages" in values:

        workspace = layout.workspace

        if workspace is None:
            raise ValueError("Workspace is not configured!")

        selections = _package_selections(values)

        discovered: dict[str, NodeLayout] = {
            package.root.name: package
            for package in workspace.discover()
        }

        for name, selection in selections.items():

            target = discovered.get(name)

            if target is None:
                raise ValueError(
                    "Workspace package not found: "
                    f"{name}"
                )

            action = _package_action(
                selection,
                name,
            )

            result = execute_script(
                target=target,
                action=action,
            )

            if result != 0:
                return result

        return 0

    # 2. Workspace root
    if "workspace" in values:

        target = layout.workspace

        if target is None:
            raise ValueError("Workspace is not configured!")

        action = _scope_action(values, "workspace")

    # 3. Frontend

    elif "frontend" in values:

        target = layout.frontend

        action = _scope_action(values, "frontend")

    # 4. Client root
    else:

        target = NodeLayout(
            root=layout.root,
        )

        action: object = values.get("script")

        if not isinstance(action, str):
            raise ValueError("Expected a script name!")

    return execute_script(
        target=target,
        action=action,
    )
