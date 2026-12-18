from typing import Any

from pathlib import Path

from dataclasses import asdict

from ...context.context import CLIContext

from ...layout.frontend import FrontendLayout
from ...layout.backend import BackendLayout
from ...layout.profile import ProfileLayout
from ...layout.workspace import WorkspaceLayout

from ...template.generate import generate

from ...initialize.plan import build_project_plan
from ...initialize.variables import build_variables

from ...initialize.target import (
    resolve_targets,
    validate_targets,
)

from ...initialize.init import (
    initialize_backend_environment,
    initialize_workspace_directory,
)

# ---------------------------------------------------------------------------
# Initialization
# ---------------------------------------------------------------------------

def init(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    layout = context.CLIENT

    if layout is None:
        raise RuntimeError(
            "Client layout is unavailable!"
        )

    boilerplate = context.FRAMEWORK.BOILERPLATE

    dry = values.get("dry", False) is True
    verbose = values.get("verbose", False) is True

    config = layout.skeleton.config

    try:

        # -------------------------------------------------------------------
        # Resolve targets
        # -------------------------------------------------------------------

        targets = resolve_targets(
            values=values,
            config=config,
        )

        validate_targets(
            targets=targets,
            config=config,
        )

        frontend: FrontendLayout | None = (
            layout.frontend
            if targets.frontend
            else None
        )

        backend: BackendLayout | None = (
            layout.backend
            if targets.backend
            else None
        )

        plugins: Path | None = (
            layout.plugins
            if targets.plugins
            else None
        )

        workspace: WorkspaceLayout | None = (
            layout.workspace
            if targets.workspace
            else None
        )

        # -------------------------------------------------------------------
        # Resolve frontend profile
        # -------------------------------------------------------------------

        profile: ProfileLayout | None = None

        if frontend is not None:

            profile = boilerplate.profile(
                frontend.profile(layout.profiles)
            )

        # -------------------------------------------------------------------
        # Validate client configuration
        # -------------------------------------------------------------------

        from ._init.validate import validate_init

        errors = validate_init(
            values=asdict(config),
            frontend=frontend is not None,
            backend=backend is not None,
            plugins=plugins is not None,
            workspace=workspace is not None,
        )

        if errors:

            for error in errors:
                print(error)

            return 1

        # -------------------------------------------------------------------
        # Template variables
        # -------------------------------------------------------------------

        variables = build_variables(
            layout=layout,
            frontend=frontend,
            backend=backend,
            profile=profile,
            workspace=workspace,
        )

        # -------------------------------------------------------------------
        # Project plan
        # -------------------------------------------------------------------

        plan = build_project_plan(
            layout=layout,
            boilerplate=boilerplate,
            variables=variables,
            frontend=frontend,
            backend=backend,
            profile=profile,
            plugins=plugins,
            workspace=workspace,
        )

        # -------------------------------------------------------------------
        # Generate project
        # -------------------------------------------------------------------

        generate(
            plan,
            verbose=verbose,
            dry=dry,
        )

        # -------------------------------------------------------------------
        # Workspace directory
        # -------------------------------------------------------------------

        if workspace is not None:

            initialize_workspace_directory(
                workspace=workspace,
                dry=dry,
                verbose=verbose,
            )

        # -------------------------------------------------------------------
        # Backend virtual environment
        # -------------------------------------------------------------------

        if backend is not None:

            result = initialize_backend_environment(
                backend=backend,
                dry=dry,
                verbose=verbose,
            )

            if result != 0:
                return result

        # -------------------------------------------------------------------
        # Completion
        # -------------------------------------------------------------------

        if dry:

            print(
                "\nDRY RUN: No modifications made during init!"
            )

        else:

            print("\nInit complete!")
            print("Run skeleton --install")

        return 0

    except (
        OSError,
        KeyError,
        ValueError,
    ) as error:

        print(f"Failed to init: {error}")

        return 1