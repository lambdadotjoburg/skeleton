from ..cmd.types import Rules

from .rules.host import host
from .rules.port import port

NETWORK_RULES: Rules = {
    "host": [host],
    "port": [port],
}