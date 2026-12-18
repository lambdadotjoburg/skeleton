from typing import Any

from ..context.context import CLIContext

from .types import VersionTarget

from .read import read_pyproject_version
from .write import write_pyproject_version

from .resolve import resolve

# ---------------------------------------------------------------------------
# Framework
# ---------------------------------------------------------------------------

def bump_framework(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    dry = values.get("dry", False) is True
    verbose = values.get("verbose", False) is True
    force = values.get("force", False) is True

    target = VersionTarget(
        name="Framework",
        path=context.FRAMEWORK.pyproject,
        read=read_pyproject_version,
        write=write_pyproject_version,
    )

    current = target.read(target.path)

    if current is None:
        return 1

    updated = resolve(current, values=values)

    print(
        f"{'.'.join(map(str, current))}"
        f" -> "
        f"{'.'.join(map(str, updated))}"
    )

    if dry:
        print("DRY RUN: No files modified!")
        return 0

    if not force:

        from ..cmd.confirm import confirm

        if not confirm("Confirm version update?"):
            print("Version update cancelled!")
            return 0

    if verbose:
        print(f"Updating: {target.path}")

    if not target.write(target.path, updated):
        return 1

    print("Version:", updated)

    return 0