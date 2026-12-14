import dataclasses

from .tls import TLS

from .network import Network

from .fallback import Fallback

from .service import ServiceConfig

from .settings import Settings

from ..payload.portal import CorePortal

# internal server's config!
@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class CoreConfig(ServiceConfig[None]):

    portal: CorePortal | None = None

    fallback: Fallback | None = None

    tls: TLS | None = dataclasses.field(
        default_factory=TLS
    )

    settings: Settings = dataclasses.field(
        default_factory=Settings
    )

    network: Network = dataclasses.field(
        default_factory=lambda: Network(
            host = "127.0.0.1", # 0.0.0.0 only with docker
            port = 80, # 443 if tls configured!
        )
    )