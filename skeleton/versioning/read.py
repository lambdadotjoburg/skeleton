import json

import tomllib

from pathlib import Path

from typing import cast

from .types import Version

from .parse import parse_version

def read_pyproject_version(pyproject: Path) -> Version | None:

    if not pyproject.is_file():
        print(f"Missing Python project file: {pyproject}")
        return None

    try:
        with pyproject.open("rb") as file:
            configuration = tomllib.load(file)

    except (OSError, tomllib.TOMLDecodeError) as error:
        print(f"Failed to read {pyproject}: {error}")
        return None

    configuration = cast(dict[str, object], configuration)

    metadata = configuration.get("project")

    if not isinstance(metadata, dict):
        print(f"Missing [project] section in {pyproject}")
        return None

    metadata = cast(dict[str, object], metadata)

    version = metadata.get("version")

    if not isinstance(version, str):
        print(f"Missing or invalid project version: {pyproject}")
        return None

    parsed = parse_version(version)

    if parsed is None:
        print(
            f"Invalid version '{version}': {pyproject}. "
            "Expected MAJOR.MINOR.PATCH."
        )

    return parsed

def read_package_version(package: Path) -> Version | None:

    if not package.is_file():
        print(f"Missing frontend package file: {package}")
        return None

    try:
        with package.open("r", encoding="utf-8") as file:
            configuration = json.load(file)

    except (OSError, json.JSONDecodeError) as error:
        print(f"Failed to read {package}: {error}")
        return None

    if not isinstance(configuration, dict):
        print(f"Invalid package config: {package}")
        return None

    configuration = cast(dict[str, object], configuration)

    version = configuration.get("version")

    if not isinstance(version, str):
        print(f"Missing or invalid version in {package}")
        return None

    parsed = parse_version(version)

    if parsed is None:
        print(
            f"Invalid version '{version}' in {package}. "
            "Expected MAJOR.MINOR.PATCH."
        )

    return parsed

def read_skeleton_version(config: Path) -> Version | None:

    if not config.is_file():
        print(f"Missing skeleton config file: {config}")
        return None

    try:
        with config.open("r", encoding="utf-8") as file:
            configuration = json.load(file)

    except (OSError, json.JSONDecodeError) as error:
        print(f"Failed to read {config}: {error}")
        return None

    if not isinstance(configuration, dict):
        print(f"Invalid skeleton configuration: {config}")
        return None

    configuration = cast(dict[str, object], configuration)

    metadata = configuration.get("metadata", {})

    if not isinstance(metadata, dict):
        print(f"Invalid metadata config!")
        return None

    metadata = cast(dict[str, object], metadata)

    version = metadata.get("version")

    if not isinstance(version, str):
        print(f"Missing or invalid version in {config}")
        return None

    parsed = parse_version(version)

    if parsed is None:
        print(
            f"Invalid version '{version}' in {config}. "
            "Expected MAJOR.MINOR.PATCH."
        )

    return parsed

def read_workspace_version(workspace: Path) -> Version | None:

    if not workspace.is_file():
        print(f"Missing workspace package file: {workspace}")
        return None

    try:
        with workspace.open("r", encoding="utf-8") as file:
            configuration = json.load(file)

    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as error:
        print(f"Failed to read {workspace}: {error}")
        return None

    if not isinstance(configuration, dict):
        print(f"Invalid workspace configuration: {workspace}")
        return None

    configuration = cast(dict[str, object], configuration)

    version = configuration.get("version")

    if not isinstance(version, str):
        print(f"Missing or invalid workspace version in {workspace}")
        return None

    parsed = parse_version(version)

    if parsed is None:
        print(
            f"Invalid version '{version}' in {workspace}. "
            "Expected MAJOR.MINOR.PATCH."
        )

    return parsed