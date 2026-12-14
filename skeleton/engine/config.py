import json

from typing import Any

from ..config.serialize import serialize
from ..payload.fallback import Fallback
from ..runtime.config import RuntimeConfig

def dump_runtime_config(config: RuntimeConfig) -> None:

    gateway = config.repository.gateway
    frontend = config.repository.frontend
    backend = config.repository.backend

    core: dict[str, Any] = {

        "portal": serialize(gateway.portal),

        "network": serialize(gateway.network),

        "settings": serialize(gateway.settings),

        "fallback": (
            serialize(Fallback(url=frontend.url))
            if frontend is not None else None
        ),

        "tls": (
            serialize(gateway.tls)
            if gateway.tls is not None else None
        )
    }

    services: dict[str, Any] = {}

    if backend is not None:

        services["backend"] = {
            
            "network": serialize(
                backend.project.network
            ),

            "schema": serialize(
                backend.project.schema
            ),
        }

    config.core.write_text(
        json.dumps(core, indent=4),
        encoding="utf-8",
    )

    config.services.write_text(
        json.dumps(services, indent=4),
        encoding="utf-8",
    )

from ..runtime.webpack import WebpackConfig

def dump_webpack_config(config: WebpackConfig) -> None:
    
    config.target.write_text(
        json.dumps(
            serialize(config),
            indent=4,
        ),
        encoding="utf-8",
    )