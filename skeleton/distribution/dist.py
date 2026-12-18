from pathlib import Path

from dataclasses import dataclass

# ---------------------------------------------------------------------------
# Distribution metadata
# ---------------------------------------------------------------------------

from ..layout.package import PackageLayout

@dataclass(frozen=True, kw_only=True)
class PackageDistribution:

    layout: PackageLayout
    outdir: Path