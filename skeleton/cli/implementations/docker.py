from typing import Any

from ...context.context import CLIContext

# FROM python:3.13-slim
# ...
# WORKDIR /app
# ...
# COPY . .
# ...
# RUN skeleton --config mode \
# ...
# RUN skeleton --config metadata \
#  ...
# RUN skeleton --config frontend \
# ...
# RUN skeleton --config backend \
# 
# RUN skeleton --config gateway \
# ...
# RUN skeleton --init
# 
# RUN skeleton --install
# 
# EXPOSE 8000
# ...
# CMD ["skeleton", "--start"]

from typing import Any

from ...context.context import CLIContext

def docker(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    # %*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

    dry = values.pop("dry", None)

    client = context.CLIENT

    if client is None:
        raise RuntimeError(
            "Client layout is unavailable."
        )

    gateway = client.skeleton.config.gateway

    if gateway.tls is None or not gateway.tls.configured:
        print(
            "Warning: Gateway TLS is not configured. "
            "The generated deployment will use HTTP. "
            "Consider configuring TLS or terminating "
            "TLS at an external reverse proxy."
        )

    # %*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

    import copy
    
    import dataclasses

    from ...config.construct import construct

    from ...runtime.overrides import NetworkOverride

    # Read deployment options.

    host = values.pop("host", None)
    port = values.pop("port", None)

    # Apply production defaults.
    # Explicit CLI arguments always take precedence.

    if host is None:
        host = "0.0.0.0"
        
    if (
        port is None
        and gateway.tls is not None
        and gateway.tls.configured
    ):
        port = 443

    # Construct network overrides.

    network_overrides = construct(
        NetworkOverride,
        {
            "host": host,
            "port": port,
        },
    )

    # Resolve the effective deployment network.

    gateway = client.skeleton.config.gateway

    deployment_network = gateway.network.resolve(
        overrides=network_overrides,
    )

    # Create an effective gateway configuration.

    deployment_gateway = dataclasses.replace(
        gateway,
        network=deployment_network,
    )

    # %*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

    # generate Dockerfile instructions!

    port = deployment_network.port

    name = client.skeleton.config.metadata.name

    instructions = [
        "# Build docker image:",
        f"docker build -t {name} .",
        "",
        "# Start container (adjust host port, if necessary!):",
        f"docker run --rm -p {port}:{port} {name}",
        "",
    ]

    # %*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

    from ...config.serialize import serialize

    configuration = copy.deepcopy(
        client.skeleton.data
    )
    
    configuration["mode"] = "production"

    configuration["gateway"] = serialize(
        deployment_gateway
    )

    config = context.REGISTRY.get("config")

    assert config is not None

    definition = config.definition

    assert definition is not None

    # %*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

    from ...config.translator import translate
    from ...config.render import render

    scopes = [
        "mode",
        "metadata",
        "frontend",
        "backend",
        "gateway",
    ]

    commands: list[str] = []

    for name in scopes:

        if name not in configuration:
            continue

        target = {
            name: configuration[name],
        }

        representation = translate(
            configuration=target,
            definition=definition,
        )

        output = render(
            node=representation,
            format="shell",
            command="skeleton --config",
        )

        commands.append(f"RUN {output}")
        commands.append("")

    # %*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

    root = client.root

    # Continue with the remaining Docker instructions.
    port = deployment_network.port

    lines = [
        *instructions,
        "FROM python:3.13-slim",
        "",
        f"WORKDIR /{root.name}",
        "",
        "COPY . .",
        "",
        *commands,
        "",
        "RUN skeleton --init",
        "",
        "RUN skeleton --install",
        "",
        f"EXPOSE {port}",
        "",
        'CMD ["skeleton", "--start"]',
    ]

    output = "\n".join(lines)

    # %*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

    from pathlib import Path

    path = Path(root) / "Dockerfile"

    if dry:

        print(f"writing docker file: {path}")
        print("docker file content: \n")
        print(output)

        return 0

    path.write_text(
        output + "\n",
        encoding="utf-8",
    )

    # %*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

    return 0