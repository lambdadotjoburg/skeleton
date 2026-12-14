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

    title: str = "Skeleton Project"
    name: str = "Skeleton Project"
    
    author: str = "client"

    version: str = "0.0.0"

    description: str = "Skeleton + FastAPI + Webpack client project"

    license: str = "MIT"