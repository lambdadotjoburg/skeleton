from ..cmd.types import Rules

from .rules.url import url

PORTAL_RULES: Rules = {
    "url": [url("url")],
}