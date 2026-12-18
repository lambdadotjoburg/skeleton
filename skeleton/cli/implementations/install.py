from typing import Any

from ...context.context import CLIContext

from ...layout.package import PackageLayout

# ---------------------------------------------------------------------------
# Installation
# ---------------------------------------------------------------------------

def install(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    layout = context.CLIENT

    if layout is None:
        raise RuntimeError("Client layout is unavailable!")

    dry = values.get("dry", False) is True
    verbose = values.get("verbose", False) is True

    from ...layout.frontend import FrontendLayout
    from ...layout.backend import BackendLayout
    from ...layout.workspace import WorkspaceLayout

    from ...versioning.scope import package_scope
    from ...versioning.workspace import select_workspace_packages

    config = layout.skeleton.config

    # -----------------------------------------------------------------------
    # Resolve requested targets
    # -----------------------------------------------------------------------

    install_backend = "backend" in values
    install_frontend = "frontend" in values
    install_workspace = "workspace" in values
    install_packages = "packages" in values

    requested = any(
        (
            install_backend,
            install_frontend,
            install_workspace,
            install_packages,
        )
    )

    # No explicit selection: install all configured targets.

    if not requested:
        install_backend = config.backend is not None
        install_frontend = config.frontend is not None
        install_workspace = config.workspace is not None

    # -----------------------------------------------------------------------
    # Validate requested targets
    # -----------------------------------------------------------------------

    if install_backend and config.backend is None:
        raise ValueError("Backend service is not configured!")

    if install_frontend and config.frontend is None:
        raise ValueError("Frontend service is not configured!")

    if install_workspace and config.workspace is None:
        raise ValueError("Workspace is not configured!")

    if install_packages and config.workspace is None:
        raise ValueError("Workspace is not configured!")

    # -----------------------------------------------------------------------
    # Resolve layouts
    # -----------------------------------------------------------------------

    backend: BackendLayout | None = (
        layout.backend
        if install_backend
        else None
    )

    frontend: FrontendLayout | None = (
        layout.frontend
        if install_frontend
        else None
    )

    workspace: WorkspaceLayout | None = (
        layout.workspace
        if config.workspace is not None
        else None
    )

    # -----------------------------------------------------------------------
    # Resolve workspace installation targets
    # -----------------------------------------------------------------------

    # A full workspace installation includes all configured workspace
    # members, so individual package selections are unnecessary!

    workspace_selectors: list[str] = []

    frontend_is_member = (
        frontend is not None
        and workspace is not None
        and workspace.is_member(frontend.root)
    )

    install_frontend_separately = (
        frontend is not None
        and not frontend_is_member
    )

    # -----------------------------------------------------------------------
    # Selected packages
    # -----------------------------------------------------------------------

    if install_packages and not install_workspace:

        if workspace is None:
            raise RuntimeError("Workspace layout is unavailable!")

        selection = package_scope(values)

        packages: list[PackageLayout] = select_workspace_packages(
            workspace=workspace,
            selection=selection,
        )

        workspace_selectors.extend(

            package.root.relative_to(
                workspace.root
            ).as_posix()

            for package in packages
        )

    # -----------------------------------------------------------------------
    # Frontend workspace member
    # -----------------------------------------------------------------------

    if frontend_is_member and not install_workspace:

        if workspace is None or frontend is None:
            raise RuntimeError("Workspace layout is unavailable!")

        workspace_selectors.append(
            frontend.root.relative_to(
                workspace.root
            ).as_posix()
        )

    # -----------------------------------------------------------------------
    # Backend
    # -----------------------------------------------------------------------

    if backend is not None:

        result = backend.install(
            description="Installing backend dependencies",
            editable=values.get("editable", False) is True,
            dry=dry,
            verbose=verbose,
        )

        if result != 0:
            return result

    # -----------------------------------------------------------------------
    # Workspace
    # -----------------------------------------------------------------------

    if install_workspace:

        if workspace is None:

            raise RuntimeError(
                "Workspace layout is unavailable."
            )

        result = workspace.install(
            description="Installing workspace dependencies",
            dry=dry,
            verbose=verbose,
        )

        if result != 0:
            return result

    elif workspace_selectors:

        if workspace is None:

            raise RuntimeError("Workspace layout is unavailable!")

        # -----------------------------------------------------------------------
        # Selected workspace members
        # -----------------------------------------------------------------------

        selectors = list(dict.fromkeys(workspace_selectors))

        result = workspace.install(
            description="Installing selected workspace dependencies",
            dry=dry,
            verbose=verbose,
            workspaces=selectors,
        )

        if result != 0:
            return result

    # -----------------------------------------------------------------------
    # Standalone frontend
    # -----------------------------------------------------------------------

    if install_frontend_separately:

        if frontend is None:
            raise RuntimeError("Frontend layout is unavailable!")

        result = frontend.install(
            description="Installing frontend dependencies",
            dry=dry,
            verbose=verbose,
        )

        if result != 0:
            return result

    # -----------------------------------------------------------------------
    # Completion
    # -----------------------------------------------------------------------

    if dry:

        print("\nDRY RUN: No dependencies installed!")

    return 0
