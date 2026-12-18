import json

from pathlib import Path

from typing import cast

from .types import Version

def format_version(
    version: Version,
) -> str:
    return ".".join(map(str, version))

def write_pyproject_version(
    pyproject: Path,
    version: Version,
) -> bool:

    if not pyproject.is_file():
        print(f"Missing Python project file: {pyproject}")
        return False

    import tomlkit
    
    # from tomlkit.items import Table

    from collections.abc import MutableMapping

    from tomlkit.toml_document import TOMLDocument

    from tomlkit.exceptions import TOMLKitError

    try:
        content = pyproject.read_text(encoding="utf-8")
        configuration: TOMLDocument = tomlkit.parse(content)

    except (OSError, UnicodeDecodeError, TOMLKitError) as error:

        print(f"Failed to read {pyproject}: {error}")
        return False

    document = cast(MutableMapping[str, object], configuration)

    project = document.get("project")

    if not isinstance(project, MutableMapping):
        print(f"Missing or invalid [project] section in {pyproject}")
        return False

    project = cast(MutableMapping[str, object], project)
    project["version"] = format_version(version)

    try:
        pyproject.write_text(
            tomlkit.dumps(configuration),
            encoding="utf-8",
        )

    except OSError as error:

        print(f"Failed to write {pyproject}: {error}")
        return False

    return True

def write_package_version(
    package: Path,
    version: Version,
) -> bool:

    if not package.is_file():
        print(f"Missing frontend package file: {package}")
        return False

    try:
        with package.open("r", encoding="utf-8") as file:
            configuration = json.load(file)

    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as error:

        print(f"Failed to read {package}: {error}")
        return False

    if not isinstance(configuration, dict):
        print(f"Invalid package config: {package}")
        return False

    configuration["version"] = format_version(version)

    try:
        with package.open("w", encoding="utf-8") as file:

            json.dump(
                configuration,
                file,
                indent=4,
                ensure_ascii=False,
            )

            file.write("\n")

    except OSError as error:

        print(f"Failed to write {package}: {error}")
        return False

    return True

def write_skeleton_version(
    config: Path,
    version: Version,
) -> bool:

    if not config.is_file():
        print(f"Missing skeleton config file: {config}")
        return False

    try:
        with config.open("r", encoding="utf-8") as file:
            configuration = json.load(file)

    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as error:

        print(f"Failed to read {config}: {error}")
        return False

    if not isinstance(configuration, dict):
        print(f"Invalid skeleton config: {config}")
        return False

    configuration = cast(dict[str, object], configuration)

    metadata = configuration.get("metadata")

    if not isinstance(metadata, dict):
        print(f"Missing or invalid metadata config in {config}")
        return False

    metadata = cast(dict[str, object], metadata)

    if not isinstance(metadata.get("version"), str):
        print(f"Missing or invalid version in {config}")
        return False

    metadata["version"] = format_version(version)

    try:
        with config.open("w", encoding="utf-8") as file:

            json.dump(
                configuration,
                file,
                indent=4,
                ensure_ascii=False,
            )

            file.write("\n")

    except OSError as error:

        print(f"Failed to write {config}: {error}")
        return False

    return True

def write_workspace_version(
    workspace: Path,
    version: Version,
) -> bool:

    if not workspace.is_file():
        print(f"Missing workspace package file: {workspace}")
        return False

    try:
        with workspace.open("r", encoding="utf-8") as file:
            configuration = json.load(file)

    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as error:
        print(f"Failed to read {workspace}: {error}")
        return False

    if not isinstance(configuration, dict):
        print(f"Invalid workspace configuration: {workspace}")
        return False

    configuration = cast(dict[str, object], configuration)

    if not isinstance(configuration.get("version"), str):
        print(f"Missing or invalid workspace version in {workspace}")
        return False

    configuration["version"] = format_version(version)

    try:
        with workspace.open("w", encoding="utf-8") as file:

            json.dump(
                configuration,
                file,
                indent=4,
                ensure_ascii=False,
            )

            file.write("\n")

    except OSError as error:
        print(f"Failed to write {workspace}: {error}")
        return False

    return True