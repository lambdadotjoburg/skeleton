import dataclasses

from typing import Self

from ..runtime.overrides import NetworkOverride

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class Network:
    
    host: str
    port: int

    def resolve(self, overrides: NetworkOverride) -> Self:

        return dataclasses.replace(
            self, 
            host=(
                overrides.host if overrides.host
                is not None else self.host
            ),
            port=(
                overrides.port if overrides.port
                is not None else self.port
            ),
        )
    