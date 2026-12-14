from typing import Any

from ...context.context import CLIContext

def preview(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    client = context.CLIENT

    if client is None:
        raise RuntimeError("Client layout is unavailable.")

    outdir = client.frontend.outdir

    if not outdir.is_dir():

        print(
            "\n"
            "Cannot preview client application!"
            "\n"
            f"Frontend distribution not found: {outdir}"
            "\n\n"
            "Run skeleton: --dist (--frontend)!"
        )

        return 1

    from .start import start
    from ...runtime.mode import RuntimeMode

    return start(
        values={
            **values,
            "mode": RuntimeMode.PREVIEW.value,
        },
        context=context,
    )