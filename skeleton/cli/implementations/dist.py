import sys

from typing import Any

from ...utils.display import display
from ...context.context import CLIContext

def dist(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    from ...context.mode import Mode
    from ...environment.runner import run

    dry = values.get("dry", False) is True
    verbose = values.get("verbose", False) is True

    backend = values.get("backend", False) is True
    frontend = values.get("frontend", False) is True

    if context.mode == Mode.FRAMEWORK:

        framework = context.FRAMEWORK

        command = [
            sys.executable,
            "-m",
            "build",
            "--outdir",
            str(framework.outdir),
        ]

        if dry:
            display(
                description="Framework dist",
                command=command,
                cwd=framework.root,
                outdir=framework.outdir,
            )

        else:
            return run(
                command,
                cwd=context.root,
                verbose=verbose,
                check=False,
                description="Building Skeleton dist ...",
            )

        return 0

    if not backend and not frontend:
        backend = True
        frontend = True
    
    client = context.CLIENT

    if client is None:
        raise RuntimeError("Client layout is unavailable.")

    # ------------------------------------------------
    # Backend distribution
    # ------------------------------------------------

    if backend:

        root = client.backend.root

        if not root.is_dir():
            print("Client backend dir not found.")
            return 1

        command = [
            sys.executable,
            "-m",
            "build",
            "--outdir",
            str(client.backend.outdir),
        ]

        if dry:
            display(
                description="Backend dist",
                command=command,
                cwd=root,
                outdir=client.backend.outdir,
            )

        else:
            result = run(
                command,
                cwd=root,
                verbose=verbose,
                check=False,
                description="Building Client Backend dist ...",
            )

            if result != 0:
                return result

    # ------------------------------------------------
    # Frontend distribution
    # ------------------------------------------------

    if frontend:

        import shutil

        from ...runtime.mode import RuntimeMode
        from ...engine.config import dump_webpack_config

        root = client.frontend.root

        webpack = client.frontend.webpack

        if not root.is_dir():
            print("Client frontend dir not found.")
            return 1

        if not webpack.cli.is_file():
            print(f"Webpack CLI not found: {webpack.cli}")
            return 1

        config = webpack.resolve(
            profile=client.profile,
            mode=RuntimeMode.PROD,
        )

        skeleton = config.target.parent
        created = not skeleton.exists()

        try:
            skeleton.mkdir(parents=True, exist_ok=True)

            if not skeleton.is_dir():
                raise NotADirectoryError(
                    "Runtime config path is not a dir: "
                    f"{skeleton}"
                )

            dump_webpack_config(config)

            command = [
                client.frontend.node,
                str(webpack.cli),
                "--config", str(webpack.runtime),
                "--env", f"config={config.target}",
            ]

            if dry:
                display(
                    description="Frontend dist",
                    command=command,
                    cwd=root,
                    outdir=client.frontend.outdir,
                )

            else:
                result = run(
                    command,
                    cwd=root,
                    verbose=verbose,
                    check=False,
                    description="Building Client Frontend dist ...",
                )

                if result != 0:
                    return result

        finally:

            if created and skeleton.exists():
                shutil.rmtree(skeleton)

    if dry:
        print("\nDRY RUN: No dist artifacts generated!")
    else:
        print("\nDist built successfully!")

    return 0
