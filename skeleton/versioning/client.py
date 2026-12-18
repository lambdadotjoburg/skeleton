from typing import Any

from ..context.context import CLIContext

from .types import Version

from .resolve import resolve

from .target import client_targets

# ---------------------------------------------------------------------------
# Client version bump
# ---------------------------------------------------------------------------

def bump_client(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    dry = values.get("dry", False) is True
    verbose = values.get("verbose", False) is True
    sync = values.get("sync", False) is True
    force = values.get("force", False) is True

    targets = client_targets(
        values=values,
        context=context,
    )

    if not targets:
        print("No version files available to bump!")
        return 0

    # -----------------------------------------------------------------------
    # Read versions
    # -----------------------------------------------------------------------

    current: dict[str, Version] = {}

    for target in targets:

        version = target.read(target.path)

        if version is None:
            return 1

        current[target.name] = version

    # -----------------------------------------------------------------------
    # Resolve versions
    # -----------------------------------------------------------------------

    updated: dict[str, Version] = {}

    if sync:

        common_version = resolve(
            max(current.values()),
            values=values,
        )

        for target in targets:
            updated[target.name] = common_version

    else:

        for target in targets:

            updated[target.name] = resolve(
                current[target.name],
                values=values,
            )

    # -----------------------------------------------------------------------
    # Display resolved versions
    # -----------------------------------------------------------------------

    for target in targets:

        old = current[target.name]
        new = updated[target.name]

        print(
            f"{target.name}: "
            f"{'.'.join(map(str, old))}"
            " -> "
            f"{'.'.join(map(str, new))}"
        )

    if dry:
        print("DRY RUN: no files modified!")
        return 0

    if not force:

        from ..cmd.confirm import confirm

        if not confirm("Confirm version update?"):
            print("Version update cancelled!")
            return 0

    # -----------------------------------------------------------------------
    # Write versions
    # -----------------------------------------------------------------------

    for target in targets:

        version = updated[target.name]

        if verbose:
            print(f"Updating: {target.path}")

        if not target.write(target.path, version):
            return 1

        print(f"{target.name}:", version)

    return 0