from typing import Any

from ...context.context import CLIContext

def workspace(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    create = values.get("create")
    remove = values.get("remove")

    client = context.CLIENT

    if client is None:
        raise RuntimeError("Client layout unavailable!")

    # Resolve workspace.
    workspace = client.workspace

    if workspace is None:
        raise ValueError("Workspace is not configured!")

    # Validate workspace initialization.
    required = (
        workspace.tsconfig,
        workspace.base,
    )

    missing = [
        path
        for path in required
        if not path.is_file()
    ]

    if missing:
        paths = "\n".join(
            f"    {path}"
            for path in missing
        )

        raise FileNotFoundError(
            "Workspace has not yet been initialized!\n"
            "The following required files are missing:\n"
            f"{paths}\n\n"
            "Run: skeleton --init workspace"
        )

    # Resolve operation.
    if create is not None and remove is not None:
        raise ValueError(
            "Cannot create and remove a package "
            "in the same operation!"
        )

    if create is None and remove is None:
        raise ValueError(
            "Specify --create or --remove!"
        )

    if create is not None:

        from ._workspace.create import create_package

        return create_package(
            name=create,
            values=values,
            context=context,
        )

    if remove is not None:

        from ._workspace.remove import remove_package

        return remove_package(
            name=remove,
            values=values,
            context=context,
        )

    return 1