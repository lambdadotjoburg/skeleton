import ssl

import dataclasses

from pathlib import Path
from typing import Self

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class TLS:
    
    ssl_certfile: Path | None = None
    ssl_keyfile: Path | None = None

    def resolve(self, root: Path) -> Self:

        return dataclasses.replace(
            
            self,

            ssl_certfile=(
                root / self.ssl_certfile
                if self.ssl_certfile is not None
                and not self.ssl_certfile.is_absolute()
                else self.ssl_certfile
            ),

            ssl_keyfile=(
                root / self.ssl_keyfile
                if self.ssl_keyfile is not None
                and not self.ssl_keyfile.is_absolute()
                else self.ssl_keyfile
            ),
        )

    @property
    def configured(self) -> bool:
        # At least one tls
        # setting supplied!
        return (
            self.ssl_certfile is not None
            or self.ssl_keyfile is not None
        )

    @property
    def complete(self) -> bool:
        # Both tls settings
        # have been supplied!
        return (
            self.ssl_certfile is not None
            and self.ssl_keyfile is not None
        )

    def validate(self) -> None:

        if not self.configured:
            return

        if not self.complete:
            raise ValueError(
                "Both TLS cert & key "
                "files must be configured!"
            )

        assert self.ssl_certfile is not None
        assert self.ssl_keyfile is not None

        context = ssl.SSLContext(
            ssl.PROTOCOL_TLS_SERVER
        )

        try:
            context.load_cert_chain(
                certfile=str(self.ssl_certfile),
                keyfile=str(self.ssl_keyfile),
            )

        except (OSError, ssl.SSLError) as exc:
            raise ValueError(
                "Unable to load " \
                "TLS cert & key!"
            ) from exc