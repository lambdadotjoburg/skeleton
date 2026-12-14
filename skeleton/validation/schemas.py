from ..cmd.types import Rules

from .rules.url import urls

SCHEMA_RULES: Rules = {
    "routes": [urls("routes")],
}