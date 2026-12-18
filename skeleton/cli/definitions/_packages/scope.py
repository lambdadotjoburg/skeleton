from collections.abc import Callable

from ....context.context import CLIContext

from ....cmd.command import Command

# generic packages scope function:

def packages_scope(
    context: CLIContext,
) -> Command.Definition.Scope[CLIContext]:

    client = context.CLIENT

    packages: dict[
        str,
        Command.Definition.Scope[CLIContext],
    ] = {}

    if (
        client is not None and
        client.workspace is not None
    ):

        packages = {
            package.root.name: Command.Definition.Scope()
            for package in client.workspace.discover()
        }

    return Command.Definition.Scope(scopes=packages)

# script-specific packages scope function:

from ....cmd.command import ScopeParserProtocol

def script_packages_scope(
    parser: ScopeParserProtocol[CLIContext],
) -> Callable[
    [CLIContext],
    Command.Definition.Scope[CLIContext],
]:

    def factory(
        context: CLIContext,
    ) -> Command.Definition.Scope[CLIContext]:

        discovered = packages_scope(context)

        packages: dict[
            str,
            Command.Definition.Scope[CLIContext],
        ] = {
            name: Command.Definition.Scope(
                parser=parser,
                arguments={
                    "script": "*",
                },
            )
            for name in discovered.scopes
        }

        return Command.Definition.Scope(
            scopes=packages,
        )

    return factory