from ..cmd.types import Rules

from .rules.directory import directories
from .rules.extension import extensions

RELOAD_RULES: Rules = {
    "directories": [directories("directories")],
    "extensions": [extensions("extensions")],
}