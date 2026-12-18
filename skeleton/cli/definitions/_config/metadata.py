from ....cmd.command import Command

from ....context.context import CLIContext

from ....constants.licenses import LICENSES

from ....validation.metadata import METADATA_RULES

def metadata() -> Command.Definition.Scope[CLIContext]:

    return Command.Definition.Scope(

        description="Configure project metadata!",

        flags=["dry"],

        arguments={
            "org": "*",
            "name": "*",
            "title": "*",
            "author": "*",
            "version": "*",
            "description": "*",
            "license": list(LICENSES),
        },

        defaults={
            "org": None,
            "title": None,
            "name": None,
            "author": None,
            "version": None,
            "description": None,
            "license": None,
        },

        validators={
            **METADATA_RULES
        },
    )