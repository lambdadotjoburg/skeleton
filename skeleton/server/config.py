import dataclasses

from pathlib import Path

from .context import AppContext

from ..payload.core import CoreConfig

from ..repository.service import ServiceRepository

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class AppConfig:

    cwd: str

    core: CoreConfig

    repository: ServiceRepository

    def resolve(self) -> AppContext:

        from .resolve import resolve
        from .context import AppContext
        from .schemas import RouteContext
        from .protocol import Protocol
    
        _fallback = self.core.fallback
    
        fallback = (
            RouteContext(
                name="fallback",
                prefix=_fallback.prefix,
                target=_fallback.url.resolve(),
                strip=_fallback.strip,
                protocol=Protocol.HTTP,
            ) if _fallback is not None else None
        )

        docs = (
            self.core.portal.docs
            if self.core.portal
            is not None else None
        )

        return AppContext(
            cwd=Path(self.cwd),
            docs=docs,
            network=self.core.network,
            settings=self.core.settings,
            table=resolve(self.repository),
            fallback=fallback,
        )