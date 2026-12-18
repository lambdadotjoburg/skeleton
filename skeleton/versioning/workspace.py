from typing import Any

from ..layout.package import PackageLayout
from ..layout.workspace import WorkspaceLayout

# ---------------------------------------------------------------------------
# Package selection
# ---------------------------------------------------------------------------

def select_workspace_packages(
    *,
    workspace: WorkspaceLayout,
    selection: dict[str, Any],
) -> list[PackageLayout]:

    available = workspace.discover()

    # An empty packages scope means all discovered packages.
    if not selection:
        return available

    packages: dict[str, PackageLayout] = {
        package.root.name: package
        for package in available
    }

    selected: list[PackageLayout] = []

    for name in selection:

        package = packages.get(name)

        if package is None:
            raise ValueError(
                f"Workspace package not found: {name}"
            )

        selected.append(package)

    return selected

# ---------------------------------------------------------------------------
# Command implementation
# ---------------------------------------------------------------------------