from typing import Any

from ...context.context import CLIContext

def quickstart(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    from .config import config
    from .init import init
    from .install import install

    dry = values.pop("dry", False) is True
    verbose = values.pop("verbose", False) is True

    # Preserve whether client
    # supplied any configuration!
    interactive = not values

    no_frontend = values.pop("no-frontend", False) is True
    no_backend = values.pop("no-backend", False) is True
    no_plugins = values.pop("no-plugins", False) is True

    has_profile = "profile" in values
    profile = values.pop("profile", "vanilla")

    if no_frontend and has_profile:
        print("--profile cannot be supplied with --no-frontend!")
        return 1

    if interactive:

        result = config(
            values={
                "dry": dry,
                "verbose": verbose,
            },
            context=context,
        )

    else:

        configured: dict[str, Any] = {}

        if "metadata" in values:
            configured["metadata"] = values.pop("metadata")

        if not no_plugins:
            configured["plugins"] = {"dir": "plugins"}

        if not no_frontend:
            configured["frontend"] = {"profile": profile}

        if not no_backend:
            configured["backend"] = {}

        result = config(
            values={
                **configured,
                "dry": dry,
                "verbose": verbose,
            },
            context=context,
        )

    if result != 0:
        print(result)
        return result

    client = context.CLIENT

    if client is None:
        raise RuntimeError("Client layout unavailable!")

    client.skeleton.invalidate()

    result = init(
        values={
            "dry": dry,
            "verbose": verbose,
        },
        context=context,
    )

    if result != 0:
        print(result)
        return result

    return install(
        values={
            "dry": dry,
            "verbose": verbose,
        },
        context=context,
    )