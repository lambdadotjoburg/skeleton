from pathlib import Path

# ---------------------------------------------------------------------------
# Virtual environment protection
# ---------------------------------------------------------------------------

def in_virtual_environment(path: Path) -> bool:

    current = path

    while True:

        if (current / "pyvenv.cfg").is_file():
            return True

        if (current / "conda-meta").is_dir():
            return True

        if current.parent == current:
            return False

        current = current.parent