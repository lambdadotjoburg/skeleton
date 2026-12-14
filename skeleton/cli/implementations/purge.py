import shutil

from typing import Any

from pathlib import Path

from ...context.mode import Mode
from ...context.context import CLIContext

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

def normalize_targets(targets: list[Path]) -> list[Path]:

    normalized: list[Path] = []

    for path in sorted(targets, key=lambda item: len(item.parts)):

        if any(path.is_relative_to(parent) for parent in normalized):
            continue

        normalized.append(path)

    return normalized

def remove(
    *,
    root: Path,
    targets: list[Path],
    verbose: bool,
    dry: bool,
) -> None:

    for path in targets:

        if verbose:
            action = "Would remove" if dry else "Removing"
            print(f"{action}: {path.relative_to(root)}")

        if dry:
            continue

        if path.is_symlink() or path.is_file():
            path.unlink()

        elif path.is_dir():
            shutil.rmtree(path)

def purge(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    dry = values.get("dry", False) is True
    verbose = values.get("verbose", False) is True

    backend = values.get("backend", False) is True
    frontend = values.get("frontend", False) is True

    framework = context.mode == Mode.FRAMEWORK

    collected: list[Path] = []

    if framework:

        if backend or frontend:
            raise ValueError(
                "--backend and --frontend flags "
                "are only available to clients."
            )

        layout = context.FRAMEWORK
        root = layout.root
        collected.extend(layout.artifacts)

    else:

        layout = context.CLIENT

        if layout is None:
            raise RuntimeError("Client layout is unavailable.")

        root = layout.root
        configuration = layout.skeleton.config

        if not backend and not frontend:
            backend = True
            frontend = True

        if backend and configuration.backend is not None:
            if layout.backend.root.is_dir():
                collected.extend(layout.backend.artifacts)

        if frontend and configuration.frontend is not None:
            if layout.frontend.root.is_dir():
                collected.extend(layout.frontend.artifacts)

    targets = normalize_targets(
        [
            path for path in collected
            if (path.exists() or path.is_symlink())
            and not in_virtual_environment(path)
        ]
    )

    if not targets:
        print("\nNothing to purge.")
        return 0

    print("\nThe following items will be purged:\n")

    for path in targets:
        print(f"\t {path.relative_to(root)}")

    from ...cmd.confirm import confirm

    if not confirm(
        f"Are you sure you want to purge {len(targets)} item(s) from: \n"
        f"{root}?"
    ):
        print("\nPurge cancelled.\n")
        return 0

    remove(
        root=root,
        targets=targets,
        verbose=verbose,
        dry=dry,
    )

    if dry:
        print("\nDRY RUN: No files or directories removed!")
        return 0

    return 0