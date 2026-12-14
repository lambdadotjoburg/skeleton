from ..cmd.types import Rules

from .rules.file import file

TLS_RULES: Rules = {
    "ssl-certfile": [file("ssl-certfile")],
    "ssl-keyfile": [file("ssl-keyfile")],
}