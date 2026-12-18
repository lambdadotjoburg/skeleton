from typing import Any

from ...cmd.command import Command

from ...context.roles import Role
from ...context.context import CLIContext

from ...runtime.mode import RuntimeMode

from ._config.plugins import plugins
from ._config.metadata import metadata
from ._config.workspace import workspace
from ._config.frontend import frontend
from ._config.backend import backend
from ._config.gateway import gateway

from ...decorators.command import command

from ..implementations.config import config as execute_config

@command(
        
    roles=[Role.CLIENT],

    factory=lambda context: (

        Command.Definition(

            name="config",
            
            description="Generate skeleton.json per-service/scope config!",
            
            flags=["dry", "verbose"],

            arguments={
                "mode": [                    
                    mode.value
                    for mode
                    in RuntimeMode
                ],
            },
        
            scopes={        
                "metadata": metadata(),

                "frontend": frontend(context),
                "backend": backend(),
                "gateway": gateway(),

                "plugins": plugins(),
                "workspace": workspace(),
            },
        )
    )
)
def config(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    return execute_config(
        values=values,
        context=context,
    )