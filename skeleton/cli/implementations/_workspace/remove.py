import json
import shutil

from typing import Any
from pathlib import Path

from ....context.context import CLIContext

# MOVE THIS TO WorkspaceLayout!
def remove_package(
    *,
    name: Any,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    if not isinstance(name, str) or not name.strip():
        raise ValueError(
            "A valid package name "
            "must be supplied to "
            "--remove!"
        )

    name = name.strip()

    # Validate package name.
    if (
        name in {".", ".."}
        or "/" in name
        or "\\" in name
        or Path(name).is_absolute()
    ):
        raise ValueError(
            "Invalid workspace package name: "
            f"{name}"
        )

    client = context.CLIENT
    assert client is not None

    # Resolve workspace.
    workspace = client.workspace
    assert workspace is not None

    dry = values.get("dry", False) is True
    verbose = values.get("verbose", False) is True

    # Resolve package.
    package = workspace.member(name)

    root = workspace.path.resolve()
    target = package.root.resolve()

    # Ensure package is a direct child of the workspace.
    if target.parent != root:
        raise ValueError(
            "Package is outside the workspace: "
            f"{package.root}"
        )

    if package.root.is_symlink():
        raise ValueError(
            f"Cannot remove a symbolic link as a workspace package: "
            f"{package.root}"
        )

    if not package.root.is_dir():
        raise FileNotFoundError(
            "Workspace package not found: "
            f"{package.root}"
        )

    # Verify that this is a valid workspace package.
    if not package.package.is_file():
        raise FileNotFoundError(
            "Workspace package manifest not found: "
            f"{package.package}"
        )

    if not package.tsconfig.is_file():
        raise FileNotFoundError(
            f"Workspace package TypeScript configuration not found: "
            f"{package.tsconfig}"
        )

    # Resolve workspace TypeScript configuration.
    tsconfig = workspace.tsconfig

    if not tsconfig.is_file():
        raise FileNotFoundError(
            "Workspace TypeScript configuration not found: "
            f"{tsconfig}"
        )

    config: dict[str, Any] = json.loads(
        tsconfig.read_text(encoding="utf-8")
    )

    references: list[dict[str, Any]] = config.get("references", [])

    # Resolve package reference.
    reference_path = (
        package.root
        .relative_to(tsconfig.parent)
        .as_posix()
    )

    reference = f"./{reference_path}"

    # Remove matching TypeScript reference.
    updated = [
        item
        for item in references
        if item.get("path") != reference
    ]

    changed = len(updated) != len(references)

    if dry:

        print(
            "Workspace package will be removed: "
            f"{package.root}"
        )

        if changed:
            print(
                "Workspace TypeScript reference will be removed: "
                f"{reference}"
            )

        return 0

    from ....cmd.confirm import confirm

    # Confirm package removal.
    if not confirm(
        f"Are you sure you want to remove workspace package '{name}'?"
    ):
        print("Workspace package removal cancelled.")
        return 0

    # Update workspace TypeScript configuration.
    if changed:

        config["references"] = updated

        tsconfig.write_text(
            json.dumps(config, indent=4) + "\n",
            encoding="utf-8",
        )

        if verbose:
            print(
                "Removed workspace TypeScript reference: "
                f"{reference}"
            )

    # Remove package directory.
    shutil.rmtree(package.root)

    if verbose:
        print(
            f"Removed workspace package: {package.root}"
        )

    return 0
