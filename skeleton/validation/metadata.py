from ..cmd.types import Rules

from .rules.date import iso_date
from .rules.package import package_name
from .rules.version import version
from .rules.license import license

METADATA_RULES: Rules = {
    "date": [iso_date],
    "name": [package_name],
    "version": [version],
    "license": [license],
}