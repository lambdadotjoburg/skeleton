from pathlib import Path

from .remove import remove

# ---------------------------------------------------------------------------
# Shared purge execution
# ---------------------------------------------------------------------------

def execute_purge(
    *,
    root: Path,
    targets: list[Path],
    dry: bool,
    verbose: bool,
) -> int:

    if not targets:

        print("\nNothing to purge!")

        return 0

    print("\nThe following items will be purged:\n")

    for path in targets:

        print(
            f"\t {path.relative_to(root)}"
        )

    # -----------------------------------------------------------------------
    # Dry run: display the plan without requesting confirmation.
    # -----------------------------------------------------------------------

    if dry:

        remove(targets=targets, dry=True)

        print("\nDRY RUN: No files or directories removed!")

        return 0

    # -----------------------------------------------------------------------
    # Actual purge: require confirmation.
    # -----------------------------------------------------------------------

    from ..cmd.confirm import confirm

    if not confirm(
        f"Are you sure you want to purge "
        f"{len(targets)} item(s) from: \n"
        f"{root}?"
    ):

        print("\nPurge cancelled!\n")

        return 0

    remove(targets=targets, dry=False)

    print("\nPurge completed successfully!")

    return 0