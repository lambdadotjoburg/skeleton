from ..cmd.types import Rules

from .rules.directory import directory

PLUGINS_RULES: Rules = {
    "dir": [directory("dir")],
}