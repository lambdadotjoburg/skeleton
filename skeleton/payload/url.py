from __future__ import annotations

import dataclasses

from enum import StrEnum

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class URL:

    host: str
    port: int

    class Scheme(StrEnum):
        HTTP = "http"
        HTTPS = "https"

    scheme: URL.Scheme = dataclasses.field(
        default_factory=(
            lambda: URL.Scheme.HTTP
        )
    )

    def resolve(self) -> str:
        return (
            f"{self.scheme.value}://"
            f"{self.host}:{self.port}"
        )