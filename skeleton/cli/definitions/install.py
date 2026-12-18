from typing import Any

from ...cmd.command import Command

from ...context.roles import Role
from ...context.context import CLIContext

from ...decorators.command import command

from ..implementations.install import install as execute_install

from ._packages.scope import packages_scope

# skeleton --install
# skeleton --install backend
# skeleton --install frontend
# skeleton --install workspace
# skeleton --install packages
# skeleton --install packages compiler
# skeleton --install backend packages compiler
# skeleton --install --dry workspace
@command(
    name="install",

    roles=[Role.CLIENT],

    description="Install app dependencies!",

    flags=[
        
        "dry",
        "verbose",

        "force",

        # For production builds, incorporate an explicit
        # production flag, for multi-stage docker build!

        # Also, during production,
        # backend watchfiles reload
        # must/will be False!

        # "production",
        "editable",
    ],

    scopes={

        "backend": Command.Definition.Scope(),

        "frontend": Command.Definition.Scope(),

        "workspace": Command.Definition.Scope(),

        "packages": Command.Definition.Scope(
            factory=packages_scope,
        ),
    },
)
def install(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    return execute_install(
        values=values,
        context=context,
    )