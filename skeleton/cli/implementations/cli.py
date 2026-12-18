import json

from typing import Any

from pathlib import Path

from ...context.context import CLIContext

def cli(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    client = context.CLIENT

    if client is None:
        raise RuntimeError("Client layout is unavailable!")

    template = values.get("template", False) is True

    if template:

        configuration = (
            context.FRAMEWORK
            .BOILERPLATE
            .app
            .skeleton
            .data
        )

    else:

        configuration = client.skeleton.data

    # -----------------------------------------------------------------------
    # Resolve selected scopes
    # -----------------------------------------------------------------------

    available = (
        "mode",
        "metadata",
        "frontend",
        "backend",
        "gateway",
        "plugins",
        "workspace",
    )

    scopes = [
        scope
        for scope in available
        if scope in values
    ]

    if not scopes:

        target = configuration.copy()

    else:

        target = {
            scope: configuration[scope]
            for scope in scopes
            if scope in configuration
        }

    # -----------------------------------------------------------------------
    # Generate output
    # -----------------------------------------------------------------------

    from ...config.render import render

    format = values["format"]

    if format == "json":

        output: str | list[str] | dict[str, Any] = target

    else:

        from ...config.translator import translate

        config = context.REGISTRY.get("config")

        assert config is not None

        definition = config.definition

        assert definition is not None

        representation = translate(
            configuration=target,
            definition=definition,
        )

        output = render(
            node=representation,
            format=format,
            command="skeleton --config",
        )

    # -----------------------------------------------------------------------
    # Serialize output
    # -----------------------------------------------------------------------

    if isinstance(output, (dict, list)):

        content = json.dumps(
            output,
            indent=4,
        )

    else:

        content = output

    # -----------------------------------------------------------------------
    # Write output
    # -----------------------------------------------------------------------

    write = values.get("write")

    if write is not None:

        path = Path(write)

        if not path.is_absolute():
            path = client.root / path

        path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        path.write_text(
            content,
            encoding="utf-8",
        )

        print(f"CLI output written to: {path}")

    else:

        print(content)

    return 0