import json

import dataclasses

from pathlib import Path

from ..payload.network import Network

from ..runtime.mode import RuntimeMode

from ..payload.lib import FrontendLib

from ..payload.build import Build

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class WebpackConfig:

    target: Path = dataclasses.field(
        metadata={"exclude": True}
    )

    cwd: Path

    mode: RuntimeMode

    profile: str

    dir: str

    tsconfig: str

    lib: FrontendLib

    build: Build

    network: Network

    def dump(self) -> None:

        from ..config.serialize import serialize

        self.target.write_text(
            json.dumps(
                serialize(self),
                indent=4,
            ),
            encoding="utf-8",
        )
    