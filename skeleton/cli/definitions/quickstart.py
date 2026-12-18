from typing import Any

from ...cmd.command import Command

from ...context.roles import Role
from ...context.context import CLIContext

from ...decorators.command import command

from ..implementations.quickstart import (
    quickstart as execute_quickstart
)

from ._config.metadata import metadata

# skeleton --quickstart \ 
#   --verbose
#   --profile solid \
#   metadata \
#        --title "Skeleton Project" \
#        --name "skeleton-project" \
#        --version 1.2.3 \
#        --description "Skeleton + FastAPI + SolidJS + Webpack!"
@command(

    roles=[Role.CLIENT],

    factory=lambda context: Command.Definition(

        name="quickstart",
        
        description=(
            "quick start an application, "
            "--config + --init + --install"
        ),

        flags=[
            "dry",
            "verbose",

            "no-frontend",
            "no-backend",
            "no-plugins",
            # "no-workspace",
        ],

        arguments={

            "profile": sorted(
                context.FRAMEWORK
                .BOILERPLATE.profiles
            ),
        },

        scopes={

            "metadata": metadata(),
        }
    ),
)
def quickstart(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    return execute_quickstart(
        values=values,
        context=context,
    )