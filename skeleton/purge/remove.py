import shutil

from pathlib import Path

# ---------------------------------------------------------------------------
# Remove targets
# ---------------------------------------------------------------------------

def remove(
    *,
    targets: list[Path],
    dry: bool,
) -> None:

    if dry:
        return

    for path in targets:

        if path.is_symlink() or path.is_file():

            path.unlink()

        elif path.is_dir():

            shutil.rmtree(path)