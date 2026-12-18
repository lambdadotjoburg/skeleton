from typing import Any

from ...runtime.config import RuntimeConfig

from ...context.context import CLIContext

from ...layout.client import ClientLayout

def validate(client: ClientLayout) -> bool:

    from ...runtime.mode import RuntimeMode

    if client.skeleton.config.frontend is not None:

        frontend = client.frontend

        if not frontend.root.is_dir():
            print("Client frontend dir not found!")
            return False

        if not frontend.package.is_file():
            print("Frontend package.json not found!")
            return False

        if client.mode == RuntimeMode.DEV:

            if not frontend.webpack.cli.is_file():
                print(
                    "webpack cli not installed!\n"
                    "Run --install."
                )
                return False

        if client.mode == RuntimeMode.DEV:
            if not frontend.webpack.runtime.is_file():
                print(
                    f"webpack runtime config not found: "
                    f"{frontend.webpack.runtime}"
                )
                return False
    
        elif client.mode == RuntimeMode.PREVIEW:
            if not frontend.outdir.is_dir():
                print(
                    "Frontend dist not found: "
                    f"{frontend.outdir}"
                )
                return False

    if client.skeleton.config.backend is not None:

        backend = client.backend

        if not backend.root.is_dir():
            print("Client backend dir not found!")
            return False

        if not backend.venv_python.is_file():
            print(
                "Client backend venv not found!\n" \
                "Run --init."
            )
            return False

        if not backend.pyproject.is_file():
            print(
                "Client pyproject not found!\n" \
                "Run --init."
            )
            return False

    return True

def start(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    #%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

    client = context.CLIENT

    if client is None:
        raise RuntimeError("Client layout is unavailable.")

    #%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

    from ...config.construct import construct
    from ...runtime.overrides import RuntimeOverrides

    skeleton = client.skeleton

    framework = context.FRAMEWORK

    mode = values.pop("mode", None)

    tls_values: dict[str, str | None] = {
        "ssl-certfile": values.pop("ssl-certfile", None),
        "ssl-keyfile": values.pop("ssl-keyfile", None),
    }

    tls = (
        tls_values
        if any(
            value is not None
            for value in
            tls_values.values()
        ) else None
    )

    overrides = construct(
        RuntimeOverrides,
        {
            "cwd": client.root,
            "mode": mode,
            "tls": tls,
            "network": { **values },
        }
    )

    #%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

    from ...layout.gateway import GatewayLayout
    from ...repository.project import ProjectRepository

    repository = ProjectRepository(

        gateway = GatewayLayout(
            root=(
                framework.root
                / "skeleton"
                / "server"
            ),
            project=skeleton.config.gateway,
        ),

        frontend=(
            client.frontend
            if skeleton.config.frontend
            is not None else None
        ),

        backend=(
            client.backend
            if skeleton.config.backend
            is not None else None
        ),
    )

    config = RuntimeConfig(
        profile=client.profile,
        mode=client.mode,
        cwd=client.root,
        root=framework.root,
        repository=repository,
    ).resolve(overrides)

    # %*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

    if not validate(client):
        return 1

    #%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

    from ...engine.engine import Engine
    
    return Engine(config=config).run()

    #%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#