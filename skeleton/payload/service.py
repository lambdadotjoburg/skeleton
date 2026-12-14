import dataclasses

from typing import Generic

from .network import Network

from .schema import SchemaT

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class ServiceConfig(Generic[SchemaT]):

    network: Network

    schema: SchemaT | None = None