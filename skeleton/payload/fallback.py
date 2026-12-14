import dataclasses

from .url import URL

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class Fallback:
    
    url: URL

    prefix: str = "/"

    strip: bool = False
