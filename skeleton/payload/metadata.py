import dataclasses

from datetime import date

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class Metadata:

    date: str = dataclasses.field(
        default_factory=lambda: (
            date.today().isoformat()
        )
    )

    org: str = "skeleton-client"

    name: str = "skeleton-project"

    title: str = "Skeleton Project"
    
    author: str = "client"

    version: str = "0.0.0"

    license: str = "MIT"

    description: str = "Skeleton + FastAPI + Webpack client project"