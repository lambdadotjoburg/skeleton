import dataclasses

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class Lib:
    src: str = "src"
    main: str = "main"

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class BackendLib(Lib):
    app: str = "app"

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class FrontendLib(Lib):
    index: str = "index"
    static: str = "static"