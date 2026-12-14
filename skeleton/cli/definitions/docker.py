from typing import Any

from ...context.roles import Role
from ...context.context import CLIContext

# from ...validation.host import host
# from ...validation.port import port

from ...validation.network import NETWORK_RULES

from ...decorators.command import command

from ..implementations.docker import docker as execute_docker

# Command                   Host            Port
# --docker	                existing        existing
# --docker --port 8443	    existing	    8443
# --docker --port 8443	    0.0.0.0 	    8443
# --docker --host 0.0.0.1   0.0.0.1 	    443
@command(
    name="docker",

    roles=[Role.CLIENT],

    description="Generate client's docker file!",

    flags=["dry"],

    arguments={
        "port": "*",
        "host": "*",
    },

    validators={
        # introduce remote host
        # validator function!
        **NETWORK_RULES,
    },
)
def docker(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    return execute_docker(
        values=values,
        context=context,
    )