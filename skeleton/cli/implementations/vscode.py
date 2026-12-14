import json

from typing import Any, cast

from ...context.context import CLIContext

def as_settings(value: object) -> dict[str, Any]:

    if not isinstance(value, dict):
        return {}

    return cast(dict[str, Any], value)

def merge_settings(
    defaults: dict[str, Any],
    existing: dict[str, Any],
) -> dict[str, Any]:

    settings = defaults.copy()

    for key, value in existing.items():

        current = settings.get(key)

        if isinstance(value, dict) and isinstance(current, dict):

            settings[key] = merge_settings(
                as_settings(cast(object, current)),
                as_settings(cast(object, value)),
            )

        else:
            settings[key] = value

    return settings

def vscode(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    dry = values.get("dry", False) is True
    verbose = values.get("verbose", False) is True

    features = values.get("feature", [])

    if isinstance(features, str):
        features = [features]

    if not features:
        features = ["pylance", "markdown"]

    from ...context.mode import Mode

    framework = context.FRAMEWORK

    if context.mode == Mode.FRAMEWORK:

        layout = framework

        source = (
            framework
            .BOILERPLATE
            .VSCODE
            .settings("framework")
        )

        description = "Generating Skeleton's vscode settings ..."

    else:

        layout = context.CLIENT

        if layout is None:
            raise RuntimeError("Client layout is unavailable.")

        source = (
            framework
            .BOILERPLATE
            .VSCODE
            .settings("app")
        )

        description = "Generating vscode settings ..."

    settings: dict[str, Any] = {}

    for feature in features:

        if feature not in source:
            raise ValueError(
                f"Unknown vscode feature: {feature!r}"
            )

        feature_settings = source[feature]

        if not isinstance(feature_settings, dict):
            raise TypeError(
                f"Invalid vscode feature settings: {feature!r}"
            )

        settings.update(
            cast(dict[str, Any], feature_settings)
        )

    destination = layout.vscode

    if destination.is_file():

        existing = as_settings(
            json.loads(
                destination.read_text(encoding="utf-8")
            )
        )

    else:
        existing = {}

    settings = merge_settings(settings, existing)

    if dry:

        print(description)
        print(f"Would write settings to: {destination}")
        print(json.dumps(settings, indent=4))

        return 0

    destination.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    destination.write_text(
        json.dumps(settings, indent=4) + "\n",
        encoding="utf-8",
    )

    if verbose:
        print(description)
        print(f"Settings written to: {destination}")

    return 0