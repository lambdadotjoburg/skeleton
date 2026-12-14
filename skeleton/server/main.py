import sys

from pathlib import Path

from ..cmd.command import Command

#%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

CMD_DEF_SERVER: Command.Definition[None] = Command.Definition(

    name="server",

    description="start skeleton reverse proxy gateway",

    arguments={
        "root": "*", # --root C:/Users/<username>/Desktop/project/app/
        "core": "*", # --core .skeleton/core.json
        "services": "*", # --services .skeleton/services.json
    },
)

#%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

def main() -> int:

    #%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

    # get raw cli input!

    from ..cmd.parser import parse

    values = parse(
        CMD_DEF_SERVER,
        sys.argv[1:],
    )

    cwd = values["root"]

    core_config_file_path = values["core"]

    services_config_file_path = values["services"]

    #%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

    # validate raw cli input!

    if not isinstance(cwd, str):
        raise ValueError("Invalid root.")

    if not isinstance(core_config_file_path, str):
        raise ValueError("Invalid core config file path.")

    if not isinstance(services_config_file_path, str):
        raise ValueError("Invalid services config file path.")

    #%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

    # construct compatible values from raw cli input

    from typing import Any

    from ..config.loader import load

    core_data: dict[str, Any] = load(Path(core_config_file_path))

    services_data: dict[str, Any] = load(Path(services_config_file_path))

    #%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

    # reconstruct the dataclass payloads

    from ..config.construct import construct

    from ..payload.core import CoreConfig
    core = construct(CoreConfig, core_data)

    from ..payload.schema import Schema
    from ..payload.service import ServiceConfig
    
    services: dict[str, ServiceConfig[Schema]] = {
        name: construct(ServiceConfig[Schema], data)
        for name, data in services_data.items()
    }

    from ..repository.service import ServiceRepository
    repository = ServiceRepository(services=services)

    #%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

    from .app import App
    from .config import AppConfig

    config = AppConfig(
        cwd=cwd,
        core=core,
        repository=repository
    )

    app = App.create(config.resolve())

    #%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#
    
    from .server import Server, ServerContext

    network = app.context.network
    
    server = Server(
        context=ServerContext(
            app=app.fastapi,
            host=network.host,
            port=network.port,
            tls=core.tls,
        )
    )

    server.run()

    #%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%*%#

    return 0

if __name__ == "__main__":
    raise SystemExit(main())