# Gateway-wide and per-client HTTP admission class:

import time
import asyncio

from .bucket import TokenBucket
from .reservation import AdmissionReservation

from ...payload.settings import Settings

class HTTPAdmissionController:

    def __init__(
        self,
        settings: Settings.HTTP.Connection,
    ) -> None:

        self.settings = settings

        self.global_bucket = TokenBucket(
            capacity=settings.burst,
            refill_rate=settings.requests_per_second,
        )

        self.client_buckets: dict[str, tuple[TokenBucket, float]] = {}

        self.active_requests = 0

        self.lock = asyncio.Lock()
        self.started = False

    async def startup(self) -> None:

        async with self.lock:

            self.global_bucket = TokenBucket(
                capacity=self.settings.burst,
                refill_rate=self.settings.requests_per_second,
            )

            self.client_buckets.clear()
            self.active_requests = 0
            self.started = True

    async def shutdown(self) -> None:

        async with self.lock:

            self.started = False
            self.client_buckets.clear()
            self.active_requests = 0

    def _prune_clients(self, now: float) -> None:

        expired = [
            client
            for client, (_, last_seen) in self.client_buckets.items()
            if now - last_seen > self.settings.idle_timeout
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
                    "HTTP admission controller has not been started."
                )

            now = time.monotonic()

            self._prune_clients(now)

            # Enforce the gateway-wide concurrency limit first.
            if self.active_requests >= self.settings.max_concurrent:
                return None

            entry = self.client_buckets.get(client)

            if entry is None:

                client_bucket = TokenBucket(
                    capacity=self.settings.burst,
                    refill_rate=self.settings.requests_per_second,
                )

            else:
                client_bucket, _ = entry

            # Refill both buckets using the same timestamp.
            self.global_bucket.refill(now)
            client_bucket.refill(now)

            # Both buckets must have a token.
            if (
                not self.global_bucket.available
                or not client_bucket.available
            ):
                return None

            # Consume both only after both checks succeed.
            self.global_bucket.consume()
            client_bucket.consume()

            self.client_buckets[client] = (client_bucket, now)

            self.active_requests += 1

        return AdmissionReservation(
            release=lambda: self.release(),
        )

    async def release(self) -> None:

        async with self.lock:

            if self.active_requests > 0:
                self.active_requests -= 1
