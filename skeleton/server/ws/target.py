from urllib.parse import (
    urljoin,
    urlsplit,
    urlunsplit
)

def create_websocket_target(
    target: str,
    path: str,
    query: str = "",
) -> str:

    url = urljoin(target, path)

    parsed = urlsplit(url)

    schemes = {
        "http": "ws",
        "https": "wss",
        "ws": "ws",
        "wss": "wss",
    }

    scheme = schemes.get(parsed.scheme)

    if scheme is None:
        raise ValueError(
            f"Unsupported WebSocket target scheme: "
            f"{parsed.scheme!r}"
        )

    return urlunsplit(
        (
            scheme,
            parsed.netloc,
            parsed.path,
            query or parsed.query,
            "",
        )
    )