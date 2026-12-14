from ..cmd.types import Rules

from .rules.file import file
from .rules.directory import directory

FRONTEND_LIB_RULES: Rules = {

    "src": [directory("src")],
    "main": [file("main")],
    "index": [file("index")],
    "static": [directory("static")],
}

FRONTEND_BUILD_RULES: Rules = {

    "outdir": [directory("outdir")],
}

FRONTEND_RULES: Rules = {

    "dir": [directory("dir")],
    # "tsconfig": [file("tsconfig")],
    # "webpack": [file("webpack")],
    # "package": [file("package")],
}