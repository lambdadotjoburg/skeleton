from dataclasses import dataclass

from fastapi import Request
# from fastapi import WebSocket

from .protocol import Protocol

@dataclass(frozen=True, kw_only=True)
class RouteContext:
    name: str
    prefix: str # /api or /ws or /
    target: str # frontend/backend
    strip: bool # weather to strip prefixes
    protocol: Protocol = Protocol.HTTP # http or ws

@dataclass(frozen=True, kw_only=True)
class UpstreamContext:
    path: str # composed path/...
    target: str # resolved
    protocol: Protocol # http or ws

@dataclass(frozen=True, kw_only=True)
class UpstreamRequest:
    target: str
    request: Request