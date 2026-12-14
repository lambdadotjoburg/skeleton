import dataclasses

from ..payload.schema import Schema
from ..payload.service import ServiceConfig

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class ServiceRepository:

    services: dict[str, ServiceConfig[Schema]]

    def service(
        self,
        service: str,
    ) -> ServiceConfig[Schema]:

        try:
            return self.services[service]

        except KeyError:
            raise ValueError(
                f"Service not configured: {service}"
            ) from None