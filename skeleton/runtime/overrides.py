import dataclasses
from pathlib import Path

from .service import Service

from .mode import RuntimeMode

from ..payload.tls import TLS

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class NetworkOverride:

    host: str | None = None
    port: int | None = None

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class RuntimeNetworks:

    gateway: NetworkOverride = dataclasses.field(
        default_factory=NetworkOverride,
    )

    frontend: NetworkOverride = dataclasses.field(
        default_factory=NetworkOverride,
    )

    backend: NetworkOverride = dataclasses.field(
        default_factory=NetworkOverride,
    )

    def resolve(self, service: Service) -> NetworkOverride:

        match service:

            case Service.GATEWAY:
                return self.gateway
            
            case Service.FRONTEND:
                return self.frontend
            
            case Service.BACKEND:
                return self.backend

        raise ValueError(f"Unsupported service: {service!r}")

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class RuntimeOverrides:

    cwd: Path
    
    mode: RuntimeMode | None = None

    network: RuntimeNetworks = dataclasses.field(
        default_factory=RuntimeNetworks,
    )

    tls: TLS | None = None