from ..layout.backend import BackendLayout
from ..layout.workspace import WorkspaceLayout

# ---------------------------------------------------------------------------
# Post-generation setup
# ---------------------------------------------------------------------------

def initialize_workspace_directory(
    *,
    workspace: WorkspaceLayout,
    dry: bool,
    verbose: bool,
) -> None:

    packages = workspace.path

    if packages.is_dir():
        return

    if dry:

        print(f"Workspace directory will be created: {packages}")

        return

    if verbose:

        print(f"Creating workspace directory: {packages}")

    packages.mkdir(
        parents=True,
        exist_ok=True,
    )

def initialize_backend_environment(
    *,
    backend: BackendLayout,
    dry: bool,
    verbose: bool,
) -> int:

    environment = backend.venv

    if environment.exists():
        return 0

    if dry:

        print(f"venv will be created: {environment}")

        return 0

    if verbose:

        print(f"Creating venv: {environment}")

    from ..environment.upgrade import upgrade
    from ..environment.venv import create_venv

    create_venv(target=environment)

    return upgrade(
        python=backend.venv_python,
        cwd=backend.root,
        verbose=verbose,
    )