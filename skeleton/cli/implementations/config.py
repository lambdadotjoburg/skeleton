import json

from typing import Any
from typing import cast

from ...context.context import CLIContext

def merge(
    existing: dict[str, Any],
    configured: dict[str, Any],
) -> dict[str, Any]:

    result = existing.copy()

    for key, value in configured.items():

        current = result.get(key)

        if (
            isinstance(current, dict)
            and isinstance(value, dict)
        ):
            result[key] = merge(
                cast(dict[str, Any], current),
                cast(dict[str, Any], value),
            )

        else:
            result[key] = value

    return result

def config(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    dry = values.pop("dry", False) is True
    verbose = values.pop("verbose", False) is True

    client = context.CLIENT

    if client is None:
        raise RuntimeError("Client layout unavailable!")

    incoming: dict[str, Any]

    if not values:

        from ._config.interactive import interactive

        config = context.REGISTRY.get("config")
        assert config is not None

        definition = config.definition
        assert definition is not None

        scopes = definition.scopes
        assert scopes is not None

        metadata = scopes.get("metadata")
        assert metadata is not None

        frontend = scopes.get("frontend")
        assert frontend is not None

        arguments = metadata.arguments
        profiles = frontend.arguments.get("profile")
        default = frontend.defaults.get("profile")

        assert arguments is not None
        assert profiles is not None

        current = client.profile

        validators = {
            name: metadata.validators.get(name, [])
            for name in arguments
        }

        incoming = interactive(
            source=client.skeleton.data,
            arguments=arguments,
            profiles=list(profiles),
            current_profile=current,
            default_profile=str(default),
            validators=validators,
        )

    else:

        incoming = values

    from ...config.partial import partial
    from ...config.serialize import serialize
    from ...config.skeleton import SkeletonConfig

    incoming = partial(SkeletonConfig, incoming)

    updated = merge(
        client.skeleton.data,
        incoming,
    )

    updated = serialize(updated)

    output = json.dumps(updated, indent=4)

    if dry:
        print(output)
        return 0

    path = client.skeleton.SKELETON

    path.write_text(
        output + "\n",
        encoding="utf-8",
    )

    if verbose:
        print(f"config written: {path}")

    return 0