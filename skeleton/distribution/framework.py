import sys

from typing import Any
from ..context.context import CLIContext

from ..utils.display import display
from ..environment.runner import run

# ---------------------------------------------------------------------------
# Framework distribution
# ---------------------------------------------------------------------------

def dist_framework(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    framework = context.FRAMEWORK

    dry = bool(values.get("dry", False))
    verbose = bool(values.get("verbose", False))

    command = [
        sys.executable,
        "-m",
        "build",
        "--outdir",
        str(framework.outdir),
    ]

    description = "Build Skeleton framework dist"

    if dry:

        display(
            description=description,
            command=command,
            cwd=framework.root,
            outdir=framework.outdir,
        )

        print("DRY RUN")

        return 0

    result = run(
        command,
        cwd=framework.root,
        verbose=verbose,
        check=False,
        description=description,
    )

    if result != 0:
        return result

    print("Skeleton framework dist built successfully!")

    return 0