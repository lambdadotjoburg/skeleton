from ......cmd.command import Command

from ......context.context import CLIContext

from ......constants.methods import HTTP_METHODS

def http() -> Command.Definition.Scope[CLIContext]:

    return Command.Definition.Scope(

        flags=["follow-redirects"],
        
        arguments={
            "max-redirects": "*",
        },

        defaults={
            "max-redirects": None,
        },

        scopes={

            "connection": Command.Definition.Scope(
                arguments={
                    "burst": "*",
                    "max-concurrent": "*",
                    "requests-per-second": "*",
                },
                defaults={
                    "burst": None,
                    "max-concurrent": None,
                    "requests-per-second": None,
                },
            ),

            "timeout": Command.Definition.Scope(
                arguments={
                    "connect": "*",
                    "read": "*",
                    "write": "*",
                    "pool": "*",
                },
                defaults={
                    "connect": None,
                    "read": None,
                    "write": None,
                    "pool": None,
                },
            ),

            "limits": Command.Definition.Scope(
                arguments={
                    "max-connections": "*",
                    "keepalive-expiry": "*",
                    "max-keepalive-connections": "*",
                },
                defaults={
                    "max-connections": None,
                    "keepalive-expiry": None,
                    "max-keepalive-connections": None,
                },
            ),
            
            "cors": Command.Definition.Scope(

                flags=[
                    "allow-credentials",
                    "allow-private-network",
                ],
                
                arguments={

                    "max-age": "*",
                    
                    "allow-origin-regex": "*",
                    "allow-origins": ["*"],
                    
                    "allow-methods": ["*"],
                    "allow-headers": ["*"],
                    "expose-headers": ["*"],
                },

                defaults={

                    "max-age": None,
                                                            
                    "allow-origin-regex": None,
                    "allow-origins": None,

                    "allow-headers": None,
                    "expose-headers": None,

                    "allow-methods": list(HTTP_METHODS),
                },
            ),

            "security": Command.Definition.Scope(
                # arguments={},
                # defaults={},
            ),
        }
    )