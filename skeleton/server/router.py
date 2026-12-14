from fastapi import HTTPException

from .table import RouteTable

from .schemas import RouteContext
from .schemas import UpstreamContext

from .protocol import Protocol

class ProxyRouter:

    def __init__(
        self,
        *,
        table: RouteTable,
        fallback: RouteContext | None,
    ) -> None:

        self.table = table
        self.fallback = fallback

    @staticmethod
    def matches(
        path: str,
        route: RouteContext,
    ) -> bool:

        prefix = route.prefix.rstrip("/") or "/"

        if prefix == "/":
            return True

        return (
            path == prefix
            or path.startswith(prefix + "/")
        )

    @staticmethod
    def provider(
        path: str,
        route: RouteContext,
    ) -> UpstreamContext:

        prefix = route.prefix.rstrip("/") or "/"

        if route.strip and prefix != "/":
            path = path.removeprefix(prefix)

        if not path:
            path = "/"

        return UpstreamContext(
            path=path,
            target=route.target,
            protocol=route.protocol,
        )

    def resolve(
        self,
        path: str,
        protocol: Protocol,
    ) -> UpstreamContext:

        matches = [
            route
            for route in self.table.routes
            if (
                route.protocol == protocol
                and self.matches(path, route)
            )
        ]

        if matches:

            route = max(
                matches,
                key=lambda item: len(
                    item.prefix.rstrip("/") or "/"
                ),
            )

            return self.provider(path, route)

        if (
            self.fallback is not None
            and self.fallback.protocol == protocol
        ):
            return self.provider(
                path,
                self.fallback,
            )

        raise HTTPException(
            status_code=503,
            detail=(
                f"No matching {protocol.value.upper()} "
                "route or fallback configured."
            ),
        )