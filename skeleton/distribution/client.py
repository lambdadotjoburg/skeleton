import sys
import shutil

from typing import Any

from .jsonc import object_dict
from .workspace import dist_workspace
from .workspace import select_workspace_packages

from ..runtime.mode import RuntimeMode
from ..context.context import CLIContext

from ..utils.display import display
from ..environment.runner import run

# ---------------------------------------------------------------------------
# Client distribution
# ---------------------------------------------------------------------------

def dist_client(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    client = context.CLIENT

    if client is None:
        raise RuntimeError(
            "Client context is unavailable!"
        )

    dry = bool(values.get("dry", False))
    verbose = bool(values.get("verbose", False))

    config = client.skeleton.config
    workspace = client.workspace

    # -----------------------------------------------------------------------
    # Target selection
    # -----------------------------------------------------------------------

    targets = {
        "backend",
        "frontend",
        "workspace",
        "packages",
    }

    explicit = any(
        target in values
        for target in targets
    )

    # Without explicit targets, build every configured project.
    backend_selected = (
        "backend" in values
        if explicit
        else config.backend is not None
    )

    frontend_selected = (
        "frontend" in values
        if explicit
        else config.frontend is not None
    )

    workspace_selected = (
        "workspace" in values
        if explicit
        else workspace is not None
    )

    packages_selected = (
        "packages" in values
        if explicit
        else workspace is not None
    )

    # -----------------------------------------------------------------------
    # Target validation
    # -----------------------------------------------------------------------

    if backend_selected and config.backend is None:
        raise ValueError(
            "Cannot build backend: no backend configured!"
        )

    if frontend_selected and config.frontend is None:
        raise ValueError(
            "Cannot build frontend: no frontend configured!"
        )

    if (
        workspace_selected or packages_selected
    ) and workspace is None:
        raise ValueError(
            "Cannot build workspace targets: no workspace configured!"
        )

    # -----------------------------------------------------------------------
    # Package selection
    # -----------------------------------------------------------------------

    package_selection: dict[str, object] = {}

    if packages_selected:

        package_selection = object_dict(
            values.get("packages", {}),
            description="workspace package selection",
        )

    # -----------------------------------------------------------------------
    # Resolve workspace package metadata before starting any build.
    # -----------------------------------------------------------------------

    if workspace is not None:

        if workspace_selected or packages_selected:

            select_workspace_packages(
                workspace,
                package_selection,
            )

    # -----------------------------------------------------------------------
    # Backend
    # -----------------------------------------------------------------------

    if backend_selected:

        backend = client.backend

        if not backend.root.is_dir():
            raise FileNotFoundError(
                f"Backend project does not exist: {backend.root}"
            )

        command = [
            sys.executable,
            "-m",
            "build",
            "--outdir",
            str(backend.outdir),
        ]

        description = "Build backend dist"

        if dry:

            display(
                description=description,
                command=command,
                cwd=backend.root,
                outdir=backend.outdir,
            )

        else:

            result = run(
                command,
                cwd=backend.root,
                verbose=verbose,
                check=False,
                description=description,
            )

            if result != 0:
                return result

    # -----------------------------------------------------------------------
    # Workspace / packages
    # -----------------------------------------------------------------------

    if (
        workspace is not None and
        (workspace_selected or packages_selected)
    ):

        frontend_layout = (
            client.frontend
            if config.frontend is not None
            else None
        )

        result = dist_workspace(
            workspace=workspace,
            selection=package_selection,
            frontend=frontend_layout,
            dry=dry,
            verbose=verbose,
        )

        if result != 0:
            return result

    # -----------------------------------------------------------------------
    # Frontend
    # -----------------------------------------------------------------------

    if frontend_selected:

        frontend = client.frontend

        if not frontend.root.is_dir():
            raise FileNotFoundError(
                f"Frontend project does not exist: {frontend.root}"
            )

        webpack = frontend.webpack

        if not webpack.cli.is_file():
            raise FileNotFoundError(
                f"Webpack CLI does not exist: {webpack.cli}"
            )

        if client.profile is None:
            raise ValueError(
                "Frontend profile is not configured!"
            )

        config = webpack.resolve(
            profile=client.profile,
            mode=RuntimeMode.PROD,
        )

        skeleton = config.target.parent
        created = not skeleton.exists()

        try:

            skeleton.mkdir(
                parents=True,
                exist_ok=True,
            )

            if not skeleton.is_dir():
                raise NotADirectoryError(
                    f"Invalid runtime directory: {skeleton}"
                )

            # dump_webpack_config(config)
            config.dump()

            command = [
                str(frontend.node),
                str(webpack.cli),
                "--config",
                str(webpack.runtime),
                "--env",
                f"config={config.target}",
            ]

            description = "Build frontend dist"

            if dry:

                display(
                    description=description,
                    command=command,
                    cwd=frontend.root,
                    outdir=frontend.outdir,
                )

            else:

                result = run(
                    command,
                    cwd=frontend.root,
                    verbose=verbose,
                    check=False,
                    description=description,
                )

                if result != 0:
                    return result

        finally:

            if created:
                shutil.rmtree(
                    skeleton,
                    ignore_errors=True,
                )

    # -----------------------------------------------------------------------
    # Completion
    # -----------------------------------------------------------------------

    if dry:
        print("DRY RUN")
    else:
        print("Distribution built successfully!")

    return 0