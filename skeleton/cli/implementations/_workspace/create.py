from typing import Any

from datetime import date, datetime

from ....context.context import CLIContext

# MOVE THIS TO WorkspaceLayout!
def create_package(
    *,
    name: Any,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    client = context.CLIENT
    assert client is not None

    # Resolve workspace.
    workspace = client.workspace
    assert workspace is not None

    dry = values.get("dry", False) is True
    verbose = values.get("verbose", False) is True

    if not isinstance(name, str) or not name.strip():
            raise ValueError(
                "A valid package name must be supplied to --create!"
            )
    
    name = name.strip()

    # Resolve package.
    package = workspace.member(name)

    if package.root.exists():
        raise FileExistsError(
            f"Workspace package already exists: {package.root}"
        )

    # Resolve metadata defaults.
    from ....payload.metadata import Metadata
    from ....config.construct import construct

    defaults = construct(

        Metadata, {

            "title": name,
            "name": name,

            "org": client.skeleton.config.metadata.org,

            "description": f"{name.capitalize()} Package",
        }
    )

    metadata_values: dict[str, Any] = {

        "date": date.today().isoformat(),
        "title": defaults.name,
        "name": defaults.name,
        "org": defaults.org,

        "author": values.get("author", defaults.author),
        "version": values.get("version", defaults.version),
        "license": values.get("license", defaults.license),

        "description": values.get("description", f"{defaults.description}"),
    }

    # Determine metadata input mode.
    fields = (
        "author",
        "version",
        "license",
        "description",
    )

    supplied = any(
        field in values
        for field in fields
    )

    if not supplied:

        from .interactive import interactive

        metadata_values = interactive(

            name=name,

            defaults={

                "date": date.today().isoformat(),
                "org": client.skeleton.config.metadata.org,
                
                **{
                    field: getattr(defaults, field)
                    for field in fields
                }
            } 
        )

    variables: dict[str, Any] = {

        **metadata_values,

        "year": str(datetime.now().year),

        "base": workspace.config.base,
    }

    from ....template.render import render
    from ....template.generate import generate
    
    from ....template.plan import ProjectPlan
    from ....template.asset import Asset, Template
    
    # Resolve package boilerplate.
    boilerplate = context.FRAMEWORK.BOILERPLATE.PACKAGE

    # Render package templates.
    templates: list[Template] = [

        Template(
            source=boilerplate.package,
            destination=package.package,
            content=render(
                boilerplate.package.read_text(
                    encoding="utf-8"
                ),
                variables=variables,
            ),
        ),

        Template(
            source=boilerplate.tsconfig,
            destination=package.tsconfig,
            content=render(
                boilerplate.tsconfig.read_text(
                    encoding="utf-8"
                ),
                variables=variables,
            ),
        ),

        Template(
            source=boilerplate.readme,
            destination=package.readme,
            content=render(
                boilerplate.readme.read_text(
                    encoding="utf-8"
                ),
                variables=variables,
            ),
        ),

        Template(
            source=boilerplate.license,
            destination=package.license,
            content=render(
                boilerplate.license.read_text(
                    encoding="utf-8"
                ),
                variables=variables,
            ),
        ),
    ]

    # Resolve package assets.
    folders: list[Asset] = [
        Asset(
            source=boilerplate.src,
            destination=package.src,
        ),
    ]

    # Construct package plan.
    plan = ProjectPlan(
        root=package.root,
        files=[],
        folders=folders,
        templates=templates,
    )

    # Generate package.
    generate(
        plan,
        verbose=verbose,
        dry=dry,
    )

    # Register package in
    # workspace TypeScript
    # references.
    import json

    tsconfig = workspace.tsconfig

    if not tsconfig.is_file():
        raise FileNotFoundError(
            f"Workspace TypeScript configuration not found: {tsconfig}"
        )

    reference_path = (
        package.root
        .relative_to(tsconfig.parent)
        .as_posix()
    )

    reference = { "path": f"./{reference_path}", }

    if dry:

        print(
            "Workspace TypeScript reference will be added: "
            f"{reference['path']}"
        )

    else:

        config: dict[str, Any] = json.loads(tsconfig.read_text(encoding="utf-8"))

        references: list[dict[str, Any]] = config.get("references", [])

        if reference not in references:

            references.append(reference)

            config["references"] = references

            tsconfig.write_text(
                json.dumps(config, indent=4) + "\n",
                encoding="utf-8",
            )

            if verbose:
                print(
                    "Added workspace TypeScript reference: "
                    f"{reference['path']}"
                )

    return 0