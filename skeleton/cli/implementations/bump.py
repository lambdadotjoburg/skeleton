from typing import Any

from ...context.mode import Mode
from ...context.context import CLIContext

from ...versioning.read import read_pyproject_version
from ...versioning.read import read_package_version
from ...versioning.read import read_skeleton_version

from ...versioning.resolve import resolve_version

from ...versioning.write import write_pyproject_version
from ...versioning.write import write_package_version
from ...versioning.write import write_skeleton_version

def bump_framework(
    *, 
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    dry = values.get("dry", False) is True
    verbose = values.get("verbose", False) is True

    force = values.get("force", False) is True

    pyproject = context.FRAMEWORK.pyproject

    py_version = read_pyproject_version(pyproject)

    if py_version is None:
        return 1

    framework_version = resolve_version(
        py_version,
        major=values["major"],
        minor=values["minor"],
        patch=values["patch"],
    )

    print(
        f"{'.'.join(map(str, py_version))}"
        f" -> "
        f"{'.'.join(map(str, framework_version))}"
    )

    if dry:
        print("DRY RUN: No files modified!")
        return 0

    if not force:

        from ...cmd.confirm import confirm

        if not confirm("Confirm version update?"):
            print("Version update cancelled!")
            return 0

    if verbose:
        print(f"Updating: {pyproject}")

    if not write_pyproject_version(
        pyproject,
        framework_version,
    ):
        return 1

    print("Version:", framework_version)

    return 0

def bump_client(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    client = context.CLIENT

    if client is None:
        raise RuntimeError("Client layout is unavailable.")

    dry = values.get("dry", False) is True
    verbose = values.get("verbose", False) is True

    backend = values.get("backend", False) is True
    frontend = values.get("frontend", False) is True
    skeleton = values.get("skeleton", False) is True

    sync = values.get("sync", False) is True
    force = values.get("force", False) is True

    # Resolve available version files

    backend_path = None
    frontend_path = None

    if client.skeleton.config.backend is not None:
        backend_path = client.backend.pyproject

    if client.skeleton.config.frontend is not None:
        frontend_path = client.frontend.package

    skeleton_path = client.skeleton.SKELETON

    # Check which targets actually exist

    backend_available = (
        backend_path is not None
        and backend_path.is_file()
    )

    frontend_available = (
        frontend_path is not None
        and frontend_path.is_file()
    )

    skeleton_available = skeleton_path.is_file()

    # Select targets

    if sync or not any((backend, frontend, skeleton)):
        backend = backend_available
        frontend = frontend_available
        skeleton = skeleton_available

    else:
        backend = backend and backend_available
        frontend = frontend and frontend_available
        skeleton = skeleton and skeleton_available

    if not any((backend, frontend, skeleton)):
        print("No version files available to bump!")
        return 0

    py_version = None
    package_version = None
    skeleton_version = None

    backend_version: tuple[int, int, int] | None = None
    frontend_version: tuple[int, int, int] | None = None
    client_version: tuple[int, int, int] | None = None

    # Read existing versions

    if backend:
        assert backend_path is not None

        py_version = read_pyproject_version(backend_path)

        if py_version is None:
            return 1

    if frontend:
        assert frontend_path is not None

        package_version = read_package_version(frontend_path)

        if package_version is None:
            return 1

    if skeleton:
        skeleton_version = read_skeleton_version(skeleton_path)

        if skeleton_version is None:
            return 1

    # Resolve new versions

    if sync:

        versions = [
            version
            for version in (
                py_version,
                package_version,
                skeleton_version,
            )
            if version is not None
        ]

        current_version = max(versions)

        synced_version = resolve_version(
            current_version,
            major=values["major"],
            minor=values["minor"],
            patch=values["patch"],
        )

        if backend:
            backend_version = synced_version

        if frontend:
            frontend_version = synced_version

        if skeleton:
            client_version = synced_version

    else:

        if backend:
            assert py_version is not None

            backend_version = resolve_version(
                py_version,
                major=values["major"],
                minor=values["minor"],
                patch=values["patch"],
            )

        if frontend:
            assert package_version is not None

            frontend_version = resolve_version(
                package_version,
                major=values["major"],
                minor=values["minor"],
                patch=values["patch"],
            )

        if skeleton:
            assert skeleton_version is not None

            client_version = resolve_version(
                skeleton_version,
                major=values["major"],
                minor=values["minor"],
                patch=values["patch"],
            )

    # Display resolved versions

    if backend:
        assert py_version is not None
        assert backend_version is not None

        print(
            "Backend: "
            f"{'.'.join(map(str, py_version))}"
            " -> "
            f"{'.'.join(map(str, backend_version))}"
        )

    if frontend:
        assert package_version is not None
        assert frontend_version is not None

        print(
            "Frontend: "
            f"{'.'.join(map(str, package_version))}"
            " -> "
            f"{'.'.join(map(str, frontend_version))}"
        )

    if skeleton:
        assert skeleton_version is not None
        assert client_version is not None

        print(
            "Skeleton: "
            f"{'.'.join(map(str, skeleton_version))}"
            " -> "
            f"{'.'.join(map(str, client_version))}"
        )

    if dry:
        print("DRY RUN: no files modified!")
        return 0

    if not force:

        from ...cmd.confirm import confirm

        if not confirm("Confirm version update?"):
            print("Version update cancelled!")
            return 0

    # Write resolved versions

    if backend:
        assert backend_path is not None
        assert backend_version is not None

        if verbose:
            print(f"Updating: {backend_path}")

        if not write_pyproject_version(
            backend_path,
            backend_version,
        ):
            return 1

        print("Backend:", backend_version)

    if frontend:
        assert frontend_path is not None
        assert frontend_version is not None

        if verbose:
            print(f"Updating: {frontend_path}")

        if not write_package_version(
            frontend_path,
            frontend_version,
        ):
            return 1

        print("Frontend:", frontend_version)

    if skeleton:
        assert client_version is not None

        if verbose:
            print(f"Updating: {skeleton_path}")

        if not write_skeleton_version(
            skeleton_path,
            client_version,
        ):
            return 1

        print("Skeleton:", client_version)

    return 0

def bump(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    if context.mode == Mode.FRAMEWORK:
        return bump_framework(
            values=values,
            context=context,
        )

    return bump_client(
        values=values,
        context=context,
    )