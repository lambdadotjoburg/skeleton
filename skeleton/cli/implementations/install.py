from typing import Any

from ...utils.display import display
from ...context.context import CLIContext

def install(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    layout = context.CLIENT

    if layout is None:
        raise RuntimeError("Client layout is unavailable.")

    dry = values.get("dry", False) is True
    verbose = values.get("verbose", False) is True

    from ...layout.frontend import FrontendLayout
    from ...layout.backend import BackendLayout

    config = layout.skeleton.config

    install_backend = values.get("backend", False) is True
    install_frontend = values.get("frontend", False) is True

    requested = any(
        (
            install_backend,
            install_frontend,
        )
    )

    # No explicit service selection:
    # install whatever the client has configured.

    if not requested:

        install_frontend = config.frontend is not None
        install_backend = config.backend is not None

    # Validate explicitly requested services.

    if install_frontend and config.frontend is None:
        raise ValueError(
            "Frontend service is not configured!"
        )

    if install_backend and config.backend is None:
        raise ValueError(
            "Backend service is not configured!"
        )

    # Resolve configured layouts.

    frontend: FrontendLayout | None = (
        layout.frontend
        if install_frontend
        else None
    )

    backend: BackendLayout | None = (
        layout.backend
        if install_backend
        else None
    )

    from ...environment.runner import run

    if backend is not None:

        python = backend.venv_python

        if not python.is_file():
            print(
                "Backend virtual environment is missing or incomplete:\n"
                f"{python}\n"
                "Run skeleton --init first."
            )
            return 1

        description = "Installing backend dependencies"

        command = [
            str(python),
            "-m",
            "pip",
            "install",
        ]

        if values.get("editable", False) is True:
            command.append("-e")

        command.append(".")

        if dry:
            display(
                description=description,
                command=command,
                cwd=backend.root,
            )

        else:
            result = run(
                command=command,
                cwd=backend.root,
                verbose=verbose,
                check=False,
                description=description,
            )

            if result != 0:
                return result

    if frontend is not None:

        package = frontend.package

        if not package.is_file():
            print(f"Frontend package.json not found:\n{package}")
            return 1

        description = "Installing frontend dependencies"

        command = [
            frontend.npm,
            "install",
        ]

        if dry:
            display(
                description=description,
                command=command,
                cwd=frontend.root,
            )

        else:
            result = run(
                command=command,
                cwd=frontend.root,
                verbose=verbose,
                check=False,
                description=description,
            )

            if result != 0:
                return result

    if dry:
        print("\nDRY RUN: No dependencies installed!")

    return 0