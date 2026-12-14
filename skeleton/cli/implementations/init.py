from typing import Any

from pathlib import Path

from datetime import datetime

from ...context.context import CLIContext

def init(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    #%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

    layout = context.CLIENT

    if layout is None:
        raise RuntimeError("Client layout is unavailable.")

    boilerplate = context.FRAMEWORK.BOILERPLATE

    dry = values.get("dry", False) is True
    verbose = values.get("verbose", False) is True

    #%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

    # resolve services!

    from ...layout.frontend import FrontendLayout
    from ...layout.backend import BackendLayout
    from ...layout.profile import ProfileLayout

    config = layout.skeleton.config

    init_backend = values.get("backend", False) is True
    init_frontend = values.get("frontend", False) is True
    init_plugins = values.get("plugins", False) is True

    requested = any(
        (
            init_backend,
            init_frontend,
            init_plugins,
        )
    )

    # No explicit service selection:
    # initialize whatever the client has configured.

    if not requested:

        init_frontend = config.frontend is not None
        init_backend = config.backend is not None
        init_plugins = config.plugins is not None

    # Validate explicitly requested services.

    if init_frontend and config.frontend is None:
        raise ValueError(
            "Frontend service is not configured!"
        )

    if init_backend and config.backend is None:
        raise ValueError(
            "Backend service is not configured!"
        )

    if init_plugins and config.plugins is None:
        raise ValueError(
            "Plugins are not configured!"
        )

    # Resolve configured layouts.

    frontend: FrontendLayout | None = (
        layout.frontend
        if init_frontend
        else None
    )

    backend: BackendLayout | None = (
        layout.backend
        if init_backend
        else None
    )

    plugins: Path | None = (
        layout.plugins
        if init_plugins
        else None
    )

    # Resolve frontend profile.

    profile: ProfileLayout | None = (
        boilerplate.profile(
            frontend.profile(layout.profiles)
        ) if frontend is not None else None
    )

    index: str | None = None
    package: str | None = None

    main: str | None = None
    pyproject: str | None = None

    #%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

    try:
        metadata = config.metadata

        #%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

        from dataclasses import asdict

        from ...utils.normalize import (
            kebab_case_to_snake_case
            as snake
        )

        variables: dict[str, Any] = {

            **asdict(metadata),

            "_normalized_name": snake(metadata.name),

            "year": str(datetime.now().year),
        }

        if frontend is not None:

            assert profile is not None

            variables.update(
                {
                    "profile": profile.name,

                    "frontend": frontend.dir,
                }
            )

        if backend is not None:

            variables.update(
                {
                    "backend": backend.dir,
                                
                    "app": backend.app,
                    
                    "venv": backend
                        .venv.relative_to(
                            backend.root
                        ).as_posix(),
        
                    "venv_python": backend
                        .venv_python.relative_to(
                            backend.root
                        ).as_posix(),
                }
            )

        #%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

        # validate the client's config value!

        from ._init.validate import (
            validate_init as validate
        )

        errors = validate(
            values=asdict(config),
            frontend=frontend is not None,
            backend=backend is not None,
            plugins=plugins is not None,
        )

        if errors:
            for error in errors:
                print(error)

            return 1

        #%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

        from ...template.render import render

        # client/README.md
        readme = render(
            boilerplate.app.readme
            .read_text(encoding="utf-8"),
            variables=variables
        )

        # client/LICENSE.md
        license = render(
            boilerplate.app.license
            .read_text(encoding="utf-8"),
            variables=variables
        )

        if frontend is not None:

            assert profile is not None
    
            # client/frontend/src/index.html
            index = render(
                boilerplate.app.index
                .read_text(encoding="utf-8"),
                variables=variables,
            )

            package = render(
                profile.package.read_text(
                    encoding="utf-8"
                ),
                variables=variables,
            )

        if backend is not None:

            # client/backend/src/main.py
            main = render(
                boilerplate.app.main
                .read_text(encoding="utf-8"),
                variables=variables
            )

            pyproject = render(
                boilerplate.app.pyproject.read_text(
                    encoding="utf-8"
                ),
                variables=variables,
            )
            
        #%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

        # construct project plan!

        from ...template.plan import ProjectPlan
        from ...template.asset import Asset, Template

        files=[

            # source => target
            Asset(
                source=boilerplate.app.gitignore,
                destination=layout.gitignore,
            )
        ]

        folders: list[Asset] = []

        if plugins is not None:

            folders.append(
                Asset(
                    source=boilerplate.PLUGINS,
                    destination=plugins,
                )
            )

        if backend is not None:

            folders.extend(
                [
                    Asset(
                        source=boilerplate.app.backend,
                        destination=backend.root,
                    ),
                ]
            )

        if frontend is not None:

            assert profile is not None

            folders.extend(
                [
                    # Frontend
                    Asset(
                        source=boilerplate.app.frontend,
                        destination=frontend.root,
                    ),
            
                    # Profile
                    Asset(
                        source=profile.frontend,
                        destination=frontend.root,
                    ),
                ]
            )

        templates=[

            Template(
                source=boilerplate.app.readme,
                destination=layout.readme,
                content=readme,
            ),

            Template(
                source=boilerplate.app.license,
                destination=layout.license,
                content=license,
            ),
        ]

        if frontend is not None:

            assert profile is not None

            templates.extend(
                [
                    # frontend templates/assets
                    Template(
                        source=boilerplate.app.index, # ignore source
                        destination=frontend.index,
                        content=index,
                    ),
        
                    Template(
                        source=profile.package, # ignore source
                        destination=frontend.package,
                        content=package,
                    ),
                ]
            )

        if backend is not None:

            templates.extend(
                [
                    # backend templates/assets
                    Template(
                        source=boilerplate.app.main, # ignore source
                        destination=backend.main,
                        content=main,
                    ),
        
                    Template(
                        source=boilerplate.app.pyproject, # ignore source
                        destination=backend.pyproject,
                        content=pyproject,
                    ),
                ]
            )

        #%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

        # construct the client's project plan!
        
        plan = ProjectPlan(
            root=layout.root,
            files=files,
            folders=folders,
            templates=templates,
        )

        #%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

        from ...template.generate import generate

        # create the client's actual project!
        generate(plan, verbose=verbose, dry=dry)

        if backend is not None:
            
            # create backend .venv!
            environment = backend.venv
            
            if not environment.exists():

                if dry:
                    print(f"Virtual environment will be created: {environment}")
                else:

                    if verbose:
                        print(f"Creating virtual environment: {environment}")

                    from ...environment.upgrade import upgrade
                    from ...environment.venv import create_venv

                    create_venv(target=environment)

                    result = upgrade(
                        python=backend.venv_python,
                        cwd=backend.root,
                        verbose=verbose,
                    )

                    if result != 0:
                        return 1

        if dry:
            print("\nDRY RUN: No modifications during project init!")
        else:
            print("\nInit complete!")
            print("Run skeleton --install")

        return 0

        #%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

    except (
        OSError,
        KeyError,
        ValueError,
    ) as error:

        print(
            "Failed to inspect "
            "project initialization: "
            f"{error}"
        )

        return 1
    