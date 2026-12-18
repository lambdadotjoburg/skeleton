from __future__ import annotations

import dataclasses

from .plugins import Plugins
from .metadata import Metadata
from .workspace import WorkspaceConfig

from .frontend import FrontendConfig
from .backend import BackendConfig
from .gateway import GatewayConfig

from ..runtime.mode import RuntimeMode

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class SkeletonConfig:

    mode: RuntimeMode = RuntimeMode("development")

    plugins: Plugins | None = None

    metadata: Metadata = dataclasses.field(
        default_factory=Metadata
    )

    workspace: WorkspaceConfig | None = None

    frontend: FrontendConfig | None = None
    
    backend: BackendConfig | None = None

    gateway: GatewayConfig = dataclasses.field(
        default_factory=GatewayConfig
    )