from pathlib import Path

from .jsonc import read_json
from .jsonc import object_list
from .jsonc import object_dict

from .dist import PackageDistribution

from ..layout.package import PackageLayout

# ---------------------------------------------------------------------------
# Package distribution
# ---------------------------------------------------------------------------

def resolve_package_distribution(
    package: PackageLayout,
) -> PackageDistribution:

    manifest = read_json(package.package)
    tsconfig = read_json(package.tsconfig)

    compiler_options = object_dict(
        tsconfig.get("compilerOptions"),
        description=f"compilerOptions in {package.tsconfig}",
    )

    outdir = compiler_options.get("outDir")

    if not isinstance(outdir, str) or not outdir.strip():
        raise ValueError(
            f"Missing compilerOptions.outDir in {package.tsconfig}"
        )

    output = Path(outdir)

    if output.is_absolute() or ".." in output.parts:
        raise ValueError(
            f"Invalid TypeScript output directory in {package.tsconfig}: "
            f"{outdir}"
        )

    files = object_list(
        manifest.get("files"),
        description=f"files in {package.package}",
    )

    included_files: list[str] = []

    for item in files:

        if not isinstance(item, str):
            raise ValueError(
                f"Invalid files entry in {package.package}"
            )

        included_files.append(item.rstrip("/"))

    if output.as_posix().rstrip("/") not in included_files:
        raise ValueError(
            f"The package manifest must include '{output.as_posix()}' "
            f"in its files array: {package.package}"
        )

    return PackageDistribution(
        layout=package,
        outdir=package.root / output,
    )