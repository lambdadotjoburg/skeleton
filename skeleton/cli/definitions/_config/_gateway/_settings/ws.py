from ......cmd.command import Command

from ......context.context import CLIContext

def ws() -> Command.Definition.Scope[CLIContext]:

    return Command.Definition.Scope(

        scopes={

            "connection": Command.Definition.Scope(
                arguments={
                    "burst": "*",
                    "max-connections": "*",
                    "max-connections-per-client": "*",
                    "connections-per-second": "*",
                },
                defaults={
                    "burst": None,
                    "max-connections": None,
                    "max-connections-per-client": None,
                    "connections-per-second": None,
                },
            ),

            "timeout": Command.Definition.Scope(
                arguments={
                    "open-timeout": "*",
                    "close-timeout": "*",
                },
                defaults={
                    "open-timeout": None,
                    "close-timeout": None,
                },
            ),

            "ping": Command.Definition.Scope(
                arguments={
                    "ping-interval": "*",
                    "ping-timeout": "*",
                },
                defaults={
                    "ping-interval": None,
                    "ping-timeout": None,
                },
            ),

            "limits": Command.Definition.Scope(
                arguments={
                    "max-queue": "*",
                    "max-size": "*",
                    "write-limit": "*",
                },
                defaults={
                    "max-queue": None,
                    "max-size": None,
                    "write-limit": None,
                },
            ),

            "secutiry": Command.Definition.Scope(
                # arguments={},
                # defaults={},
            ),
        }
    )