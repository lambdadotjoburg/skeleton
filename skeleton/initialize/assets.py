import json

from typing import Any

from ..layout.workspace import WorkspaceLayout

from ..template.render import render

from ..template.asset import Asset, Template

# ---------------------------------------------------------------------------
# Workspace assets
# ---------------------------------------------------------------------------

def workspace_workspaces(
    workspace: WorkspaceLayout,
) -> list[str]:

    configured = list(
        workspace.config.workspaces
    )

    packages = f"{workspace.config.dir}/*"

    if packages not in configured:
        configured.append(packages)

    # Preserve order while removing duplicates.
    return list(dict.fromkeys(configured))

def workspace_package_content(
    *,
    workspace: WorkspaceLayout,
    boilerplate: Any,
    variables: dict[str, Any],
) -> str:

    source = boilerplate.package.read_text(encoding="utf-8")

    content = render(source, variables=variables)

    manifest = json.loads(content)

    if not isinstance(manifest, dict):
        raise ValueError("Workspace package boilerplate must contain a JSON object!")

    manifest["workspaces"] = workspace_workspaces(workspace)

    return json.dumps(
        manifest,
        indent=4,
    ) + "\n"

def workspace_tsconfig_content(
    *,
    workspace: WorkspaceLayout,
    boilerplate: Any,
) -> str:

    # Preserve an existing root configuration where possible.
    if workspace.tsconfig.is_file():

        content = workspace.tsconfig.read_text(encoding="utf-8")

    else:

        content = boilerplate.tsconfig.read_text(encoding="utf-8")

    tsconfig = json.loads(content)

    if not isinstance(tsconfig, dict):
        raise ValueError("Workspace tsconfig.json must contain a JSON object!")

    tsconfig["references"] = workspace.references()

    return json.dumps(
        tsconfig,
        indent=4,
    ) + "\n"

def add_workspace_assets(
    *,
    workspace: WorkspaceLayout,
    boilerplate: Any,
    variables: dict[str, Any],
    files: list[Asset],
    templates: list[Template],
) -> None:

    # -----------------------------------------------------------------------
    # Root package.json
    # -----------------------------------------------------------------------

    templates.append(
        Template(
            source=boilerplate.package,
            destination=workspace.package,
            content=workspace_package_content(
                workspace=workspace,
                boilerplate=boilerplate,
                variables=variables,
            ),
        )
    )

    # -----------------------------------------------------------------------
    # Root tsconfig.base.json
    # -----------------------------------------------------------------------

    files.append(
        Asset(
            source=boilerplate.base,
            destination=workspace.base,
        )
    )

    # -----------------------------------------------------------------------
    # Root tsconfig.json
    # -----------------------------------------------------------------------

    templates.append(
        Template(
            source=boilerplate.tsconfig,
            destination=workspace.tsconfig,
            content=workspace_tsconfig_content(
                workspace=workspace,
                boilerplate=boilerplate,
            ),
        )
    )