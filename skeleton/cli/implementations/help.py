from typing import Any

from ...cmd.command import Command
from ...context.context import CLIContext

def available(
    command: Command[CLIContext],
    definition: Command.Definition[CLIContext],
    context: CLIContext,
) -> bool:

    authorizer = context.REGISTRY.authorizer

    if authorizer is None:
        return not definition.roles

    return authorizer.permits(command)

def help(
    *,
    values: dict[str, Any],
    context: CLIContext,
) -> int:

    registry = context.REGISTRY

    commands = values.get("commands", [])

    print("\nSkeleton\n")

    if commands:

        for name in commands:

            command = registry.get(name)

            if command is None:
                print(f"Unknown command: --{name}")
                return 2

            definition = command.resolve(context)

            if not available(
                command,
                definition,
                context,
            ):
                print(
                    f"Command '--{name}' is not available "
                    f"in {context.mode} mode."
                )
                return 2

            print(
                f"--{command.name}\n"
                f"\t{definition.description}\n"
                f"\tUsage: {command.usage(definition)}\n"
            )

        return 0

    print("Usage:\n\tskeleton --<command> [options]\n")
    print("Commands:\n")

    for command in registry:

        definition = command.resolve(context)

        if available(
            command,
            definition,
            context,
        ):
            print(
                f"\t--{command.name}: "
                f"{definition.description}"
            )

    return 0
