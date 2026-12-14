import dataclasses

@dataclasses.dataclass
class SwaggerDocs:
    docs_url: str | None = None
    redoc_url: str | None = None
    openapi_url: str | None = None