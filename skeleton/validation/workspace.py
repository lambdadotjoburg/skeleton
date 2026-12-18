from ..cmd.types import Rules

from .rules.directory import directory
from .rules.file import file

WORKSPACE_RULES: Rules = {
    "dir": [directory("dir")],
    "package": [file("package")],
    "base": [file("base")],
    "tsconfig": [file("tsconfig")],
}