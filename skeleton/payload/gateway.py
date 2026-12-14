import dataclasses

from .core import CoreConfig
from .portal import GatewayDocs
from .portal import GatewayPortal

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class GatewayConfig(CoreConfig):

    portal: GatewayPortal = dataclasses.field(
        default_factory=lambda: GatewayPortal(
            open=True,
            docs=GatewayDocs(
                enabled=True,
                open=False,
            )
        )
    )
