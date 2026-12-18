from pathlib import Path

from ..layout.workspace import WorkspaceLayout
from ..layout.frontend import FrontendLayout

# ---------------------------------------------------------------------------
# TypeScript compiler resolution
# ---------------------------------------------------------------------------

def resolve_typescript_compiler(
    *,
    workspace: WorkspaceLayout,
    projects: list[Path],
    frontend: FrontendLayout | None,
) -> Path:

    # -----------------------------------------------------------------------
    # Known dependency installation locations
    # -----------------------------------------------------------------------

    roots: list[Path] = [workspace.node_modules]

    if frontend is not None:

        roots.extend(
            [
                frontend.node_modules,
                frontend.root / "node_modules",
            ]
        )

    # -----------------------------------------------------------------------
    # Node module resolution
    #
    # Search node_modules in the project directories and their ancestors.
    # This also accounts for npm hoisting.
    # -----------------------------------------------------------------------

    locations = [workspace.root]

    if frontend is not None:
        locations.append(frontend.root)

    locations.extend(
        project.parent
        for project in projects
    )

    for location in locations:

        roots.extend(
            parent / "node_modules"
            for parent in (
                location,
                *location.parents,
            )
        )

    # -----------------------------------------------------------------------
    # Locate TypeScript
    # -----------------------------------------------------------------------

    searched: list[Path] = []
    seen: set[Path] = set()

    for root in roots:

        if root in seen:
            continue

        seen.add(root)

        compiler = (
            root
            / "typescript"
            / "bin"
            / "tsc"
        )

        searched.append(compiler)

        if compiler.is_file():
            return compiler

    locations = "\n".join(
        f"  - {path}"
        for path in searched
    )

    raise FileNotFoundError(
        "TypeScript compiler could not be located.\n"
        "Install TypeScript in the workspace or frontend project.\n"
        f"Searched locations:\n{locations}"
    )

# ---------------------------------------------------------------------------
# TypeScript build
# ---------------------------------------------------------------------------

def typescript_command(
    workspace: WorkspaceLayout,
    projects: list[Path],
    frontend: FrontendLayout | None = None,
) -> list[str]:

    compiler = resolve_typescript_compiler(
        workspace=workspace,
        projects=projects,
        frontend=frontend,
    )

    return [
        str(workspace.node),
        str(compiler),
        "--build",
        *map(str, projects),
    ]
