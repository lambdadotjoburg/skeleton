from .typescript import typescript_command

from ..utils.display import display
from ..environment.runner import run

from ..layout.frontend import FrontendLayout
from ..layout.workspace import WorkspaceLayout

from ..distribution.dist import PackageDistribution
from ..distribution.resolve import resolve_package_distribution

# ---------------------------------------------------------------------------
# Workspace package selection
# ---------------------------------------------------------------------------

def select_workspace_packages(
    workspace: WorkspaceLayout,
    selection: dict[str, object],
) -> list[PackageDistribution]:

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

    packages: list[PackageDistribution] = []

    for name in names:

        package = discovered.get(name)

        if package is None:
            raise ValueError(
                f"Workspace package does not exist: {name}"
            )

        packages.append(
            resolve_package_distribution(package)
        )

    return packages

def dist_workspace(
    *,
    workspace: WorkspaceLayout,
    selection: dict[str, object],
    frontend: FrontendLayout | None,
    dry: bool,
    verbose: bool,
) -> int:

    # -----------------------------------------------------------------------
    # Package discovery
    # -----------------------------------------------------------------------

    packages = select_workspace_packages(
        workspace,
        selection,
    )

    # An empty workspace is valid. There is nothing to build.
    if not packages:

        print(
            f"No workspace packages found in {workspace.path}. "
            "Skipping workspace distribution."
        )

        return 0

    # -----------------------------------------------------------------------
    # Workspace validation
    # -----------------------------------------------------------------------

    if not workspace.package.is_file():
        raise FileNotFoundError(
            f"Workspace package manifest does not exist: "
            f"{workspace.package}"
        )

    if not workspace.tsconfig.is_file():
        raise FileNotFoundError(
            f"Workspace TypeScript configuration does not exist: "
            f"{workspace.tsconfig}"
        )

    # -----------------------------------------------------------------------
    # TypeScript build
    # -----------------------------------------------------------------------

    projects = [
        package.layout.tsconfig
        for package in packages
    ]

    command = typescript_command(
        workspace,
        projects,
        frontend,
    )

    description = "Build workspace packages"

    if dry:

        display(
            description=description,
            command=command,
            cwd=workspace.root,
        )

        return 0

    return run(
        command,
        cwd=workspace.root,
        verbose=verbose,
        check=False,
        description=description,
    )