from typing import Any

from pathlib import Path

from ..layout.frontend import FrontendLayout
from ..layout.backend import BackendLayout
from ..layout.profile import ProfileLayout
from ..layout.workspace import WorkspaceLayout

from ..template.render import render
from ..template.plan import ProjectPlan
from ..template.asset import Asset, Template

from .assets import add_workspace_assets

# ---------------------------------------------------------------------------
# Project plan
# ---------------------------------------------------------------------------

def build_project_plan(
    *,
    layout: Any,
    boilerplate: Any,
    variables: dict[str, Any],
    frontend: FrontendLayout | None,
    backend: BackendLayout | None,
    profile: ProfileLayout | None,
    plugins: Path | None,
    workspace: WorkspaceLayout | None,
) -> ProjectPlan:

    folders: list[Asset] = []

    files: list[Asset] = [
        Asset(
            source=boilerplate.app.gitignore,
            destination=layout.gitignore,
        ),
    ]

    templates: list[Template] = [
        Template(
            source=boilerplate.app.readme,
            destination=layout.readme,
            content=render(
                boilerplate.app.readme.read_text(
                    encoding="utf-8"
                ),
                variables=variables,
            ),
        ),

        Template(
            source=boilerplate.app.license,
            destination=layout.license,
            content=render(
                boilerplate.app.license.read_text(
                    encoding="utf-8"
                ),
                variables=variables,
            ),
        ),
    ]

    # -----------------------------------------------------------------------
    # Plugins
    # -----------------------------------------------------------------------

    if plugins is not None and not plugins.exists():

        folders.append(
            Asset(
                source=boilerplate.PLUGINS,
                destination=plugins,
            )
        )

    # -----------------------------------------------------------------------
    # Frontend
    # -----------------------------------------------------------------------

    if frontend is not None:

        assert profile is not None

        folders.extend(
            [
                Asset(
                    source=boilerplate.app.frontend,
                    destination=frontend.root,
                ),

                Asset(
                    source=profile.frontend,
                    destination=frontend.root,
                ),
            ]
        )

        templates.extend(
            [
                Template(
                    source=boilerplate.app.index,
                    destination=frontend.index,
                    content=render(
                        boilerplate.app.index.read_text(
                            encoding="utf-8"
                        ),
                        variables=variables,
                    ),
                ),

                Template(
                    source=profile.package,
                    destination=frontend.package,
                    content=render(
                        profile.package.read_text(
                            encoding="utf-8"
                        ),
                        variables=variables,
                    ),
                ),
            ]
        )

    # -----------------------------------------------------------------------
    # Backend
    # -----------------------------------------------------------------------

    if backend is not None:

        folders.append(
            Asset(
                source=boilerplate.app.backend,
                destination=backend.root,
            )
        )

        templates.extend(
            [
                Template(
                    source=boilerplate.app.main,
                    destination=backend.main,
                    content=render(
                        boilerplate.app.main.read_text(
                            encoding="utf-8"
                        ),
                        variables=variables,
                    ),
                ),

                Template(
                    source=boilerplate.app.pyproject,
                    destination=backend.pyproject,
                    content=render(
                        boilerplate.app.pyproject.read_text(
                            encoding="utf-8"
                        ),
                        variables=variables,
                    ),
                ),
            ]
        )

    # -----------------------------------------------------------------------
    # Workspace
    # -----------------------------------------------------------------------

    if workspace is not None:

        add_workspace_assets(
            workspace=workspace,
            boilerplate=boilerplate.workspace,
            variables=variables,
            files=files,
            templates=templates,
        )

    return ProjectPlan(
        root=layout.root,
        files=files,
        folders=folders,
        templates=templates,
    )