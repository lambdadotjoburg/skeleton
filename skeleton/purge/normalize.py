from pathlib import Path

# ---------------------------------------------------------------------------
# Target normalization
# ---------------------------------------------------------------------------

def normalize_targets(
    targets: list[Path],
) -> list[Path]:

    normalized: list[Path] = []

    for path in sorted(
        targets,
        key=lambda item: len(item.parts),
    ):

        if any(
            path.is_relative_to(parent)
            for parent in normalized
        ):
            continue

        normalized.append(path)

    return normalized