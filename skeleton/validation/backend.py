from ..cmd.types import Rules

from .rules.identifier import identifier

from .rules.file import file
from .rules.directory import directory

BACKEND_LIB_RULES: Rules = {

    "src": [directory("src")],
    "main": [file("main")],
    "app": [identifier],
}

BACKEND_BUILD_RULES: Rules = {

    "outdir": [directory("outdir")],
}

BACKEND_RULES: Rules = {
    "dir": [directory("dir")],
    "venv": [directory("venv")],
    # "pyproject": [file("pyproject")],
}