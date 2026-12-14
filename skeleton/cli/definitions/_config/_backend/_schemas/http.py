from ......cmd.command import Command

from ......context.context import CLIContext

from ......validation.schemas import SCHEMA_RULES

def http() -> Command.Definition.Scope[CLIContext]:

    return Command.Definition.Scope(
        flags=["strip"],
        arguments={
            "routes": ["*"],
        },
        defaults={
            "routes": None,
            "strip": None,
        },
        validators={
            **SCHEMA_RULES,
        }
    )