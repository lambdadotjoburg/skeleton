from .protocol import Protocol

from .table import RouteTable
from .table import RouteContext

from ..payload.url import URL

from ..repository.service import ServiceRepository

def resolve(repository: ServiceRepository) -> RouteTable:

    routes: list[RouteContext] = []

    for name, service in repository.services.items():

        network = service.network
        schema = service.schema

        if (schema is None):
            continue

        configurations = (
            (Protocol.HTTP, schema.http),
            (Protocol.WS, schema.ws),
        )

        for protocol, config in configurations:

            if config is None:
                continue

            for prefix in config.routes:

                url = URL(
                    host=network.host,
                    port=network.port,
                )

                routes.append(
                    RouteContext(
                        name=name,
                        prefix=prefix,
                        target=url.resolve(),
                        strip=config.strip,
                        protocol=protocol,
                    )
                )

    return RouteTable(routes=tuple(routes))