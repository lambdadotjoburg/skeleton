# Gateway-wide and per-client WebSocket admission

import time
import asyncio

from .bucket import TokenBucket
from .reservation import AdmissionReservation

from ...payload.settings import Settings

class WSAdmissionController:

    def __init__(
        self,
        settings: Settings.WS.Connection,
    ) -> None:

        self.settings = settings

        self.global_bucket = TokenBucket(
            capacity=settings.burst,
            refill_rate=settings.connections_per_second,
        )

        self.client_buckets: dict[str, tuple[TokenBucket, float]] = {}

        self.active_connections = 0
        self.client_connections: dict[str, int] = {}

        self.lock = asyncio.Lock()
        self.started = False

    async def startup(self) -> None:

        async with self.lock:

            self.global_bucket = TokenBucket(
                capacity=self.settings.burst,
                refill_rate=self.settings.connections_per_second,
            )

            self.client_buckets.clear()
            self.client_connections.clear()

            self.active_connections = 0
            self.started = True

    async def shutdown(self) -> None:

        async with self.lock:

            self.started = False

            self.client_buckets.clear()
            self.client_connections.clear()

            self.active_connections = 0

    def _prune_clients(self, now: float) -> None:

        expired = [
            client
            for client, (_, last_seen) in self.client_buckets.items()
            if (
                now - last_seen > self.settings.idle_timeout
                and self.client_connections.get(client, 0) == 0
            )
        ]

        for client in expired:
            del self.client_buckets[client]

    async def acquire(
        self,
        client: str,
    ) -> AdmissionReservation | None:

        async with self.lock:

            if not self.started:
                raise RuntimeError(
                    "WebSocket admission controller has not been started."
                )

            now = time.monotonic()

            self._prune_clients(now)

            current_client_connections = self.client_connections.get(
                client,
                0,
            )

            # Enforce both active connection limits.
            if self.active_connections >= self.settings.max_connections:
                return None

            if (
                current_client_connections
                >= self.settings.max_connections_per_client
            ):
                return None

            entry = self.client_buckets.get(client)

            if entry is None:

                client_bucket = TokenBucket(
                    capacity=self.settings.burst,
                    refill_rate=self.settings.connections_per_second,
                )

            else:
                client_bucket, _ = entry

            self.global_bucket.refill(now)
            client_bucket.refill(now)

            if (
                not self.global_bucket.available
                or not client_bucket.available
            ):
                return None

            self.global_bucket.consume()
            client_bucket.consume()

            self.client_buckets[client] = (client_bucket, now)

            self.active_connections += 1

            self.client_connections[client] = (
                current_client_connections + 1
            )

        return AdmissionReservation(
            release=lambda: self.release(client),
        )

    async def release(self, client: str) -> None:

        async with self.lock:

            if self.active_connections > 0:
                self.active_connections -= 1

            count = self.client_connections.get(client, 0)

            if count <= 1:
                self.client_connections.pop(client, None)
            else:
                self.client_connections[client] = count - 1
