import dataclasses

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class Portal:
    browser: str = "default"
    open: bool = False

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class Docs:
    open: bool = False
    url: str = "docs"

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class BackendDocs(Docs):
    pass

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class CoreDocs(Docs):
    enabled: bool = False
    interface: str = "docs"

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class GatewayDocs(CoreDocs):
    pass

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class FrontendPortal(Portal):
    pass

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class BackendPortal(Portal):
    docs: Docs | None = None

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class CorePortal(Portal):
    docs: CoreDocs | None = None

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class GatewayPortal(CorePortal):
    pass