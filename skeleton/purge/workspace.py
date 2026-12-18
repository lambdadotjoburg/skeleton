from pathlib import Path

from ..layout.package import PackageLayout
from ..layout.workspace import WorkspaceLayout

# ---------------------------------------------------------------------------
# Workspace package selection
# ---------------------------------------------------------------------------

def select_workspace_packages(
    workspace: WorkspaceLayout,
    selection: dict[str, object],
) -> list[PackageLayout]:

    discovered = {
        package.root.name: package
        for package in workspace.discover()
    }

    # An empty selection means all discovered packages.
    names = (
        list(discovered)
        if not selection
        else list(selection)
    )

    packages: list[PackageLayout] = []

    for name in names:

        package = discovered.get(name)

        if package is None:
            raise ValueError(
                f"Workspace package does not exist: {name}"
            )

        packages.append(package)

    return packages

# ---------------------------------------------------------------------------
# Workspace root artifacts
# ---------------------------------------------------------------------------

def workspace_root_artifacts(
    workspace: WorkspaceLayout,
) -> list[Path]:

    return [
        workspace.node_modules,
        workspace.root / "package-lock.json",
    ]

# ---------------------------------------------------------------------------
# Workspace package artifacts
# ---------------------------------------------------------------------------

def workspace_artifacts(
    *,
    workspace: WorkspaceLayout,
    selection: dict[str, object],
) -> list[Path]:

    packages = select_workspace_packages(
        workspace,
        selection,
    )

    return [
        artifact
        for package in packages
        for artifact in package.artifacts
    ]