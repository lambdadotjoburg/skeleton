import dataclasses

from ..constants.methods import HTTP_METHODS

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class Settings:

    @dataclasses.dataclass(
        frozen=True,
        kw_only=True,
    )
    class HTTP:

        max_redirects: int = 20
        follow_redirects: bool = False

        @dataclasses.dataclass(
            frozen=True,
            kw_only=True,
        )
        class Connection:

            idle_timeout: float = 300.0
            
            # How much traffic may
            # arrive in a short burst
            burst: int = 40
            
            # How much traffic may be active
            # or connected simultaneously
            max_concurrent: int = 20

            # How quickly may new requests
            # or connections be admitted?
            requests_per_second: float = 20.0

        @dataclasses.dataclass(
            frozen=True,
            kw_only=True,
        )
        class Timeout:
            connect: float = 5.0
            read: float = 15.0
            write: float = 15.0
            pool: float = 5.0

        @dataclasses.dataclass(
            frozen=True,
            kw_only=True,
        )
        class Limits:
            max_connections: int = 100
            keepalive_expiry: float = 5.0
            max_keepalive_connections: int = 20

        @dataclasses.dataclass(
            frozen=True,
            kw_only=True,
        )
        class CORS:

            allow_credentials: bool = True
            allow_private_network: bool = False

            max_age: int = 600
            allow_origin_regex: str | None = None

            allow_origins: list[str] = dataclasses.field(
                default_factory=lambda: []
            )

            allow_methods: list[str] = dataclasses.field(
                default_factory=lambda: list(HTTP_METHODS)
            )

            allow_headers: list[str] = dataclasses.field(
                default_factory=lambda: ["*"]
            )

            expose_headers: list[str] = dataclasses.field(
                default_factory=lambda: []
            )

        @dataclasses.dataclass(
            frozen=True,
            kw_only=True,
        )
        class Security:
            pass

        connection: Connection = dataclasses.field(
            default_factory=lambda: (
                Settings.HTTP.Connection()
            )
        )

        timeout: Timeout = dataclasses.field(
            default_factory=lambda: (
                Settings.HTTP.Timeout()
            )
        )

        limits: Limits = dataclasses.field(
            default_factory=lambda: (
                Settings.HTTP.Limits()
            )
        )

        cors: CORS = dataclasses.field(
            default_factory=lambda: (
                Settings.HTTP.CORS()
            )
        )

        security: Security = dataclasses.field(
            default_factory=lambda: (
                Settings.HTTP.Security()
            )
        )

    @dataclasses.dataclass(
        frozen=True,
        kw_only=True,
    )
    class WS:

        @dataclasses.dataclass(
            frozen=True,
            kw_only=True,
        )
        class Connection:

            idle_timeout: float = 300.0

            # How much traffic may
            # arrive in a short burst                        
            burst: int = 10

            # How much traffic may be active
            # or connected simultaneously
            max_connections: int = 1000
            
            max_connections_per_client: int = 20

            # How quickly may new requests
            # or connections be admitted?
            connections_per_second: float = 5

        @dataclasses.dataclass(
            frozen=True,
            kw_only=True,
        )
        class Timeout:
            open_timeout: float = 10.0
            close_timeout: float = 10.0

        @dataclasses.dataclass(
            frozen=True,
            kw_only=True,
        )
        class Ping:
            ping_interval: float = 20.0
            ping_timeout: float = 20.0

        @dataclasses.dataclass(
            frozen=True,
            kw_only=True,
        )
        class Limits:
            max_queue: int = 16
            max_size: int = 1048576
            write_limit: int = 32768

        @dataclasses.dataclass(
            frozen=True,
            kw_only=True,
        )
        class Security:
            pass

        connection: Connection = dataclasses.field(
            default_factory=lambda: (
                Settings.WS.Connection()
            )
        )

        limits: Limits = dataclasses.field(
            default_factory=lambda: (
                Settings.WS.Limits()
            )
        )

        timeout: Timeout = dataclasses.field(
            default_factory=lambda: (
                Settings.WS.Timeout()
            )
        )

        ping: Ping = dataclasses.field(
            default_factory=lambda: (
                Settings.WS.Ping()
            )
        )

        security: Security = dataclasses.field(
            default_factory=lambda: (
                Settings.WS.Security()
            )
        )

    http: HTTP = dataclasses.field(
        default_factory=lambda: (
            Settings.HTTP()
        )
    )

    ws: WS = dataclasses.field(
        default_factory=lambda: (
            Settings.WS()
        )
    )
