import time

class TokenBucket:

    def __init__(
        self,
        *,
        capacity: int,
        refill_rate: float,
    ) -> None:

        if capacity < 1:
            raise ValueError("Token bucket capacity must be positive.")

        if refill_rate <= 0:
            raise ValueError("Token bucket refill rate must be positive.")

        self.capacity = capacity
        self.refill_rate = refill_rate

        self.tokens = float(capacity)
        self.updated_at = time.monotonic()

    def refill(self, now: float) -> None:

        elapsed = max(0.0, now - self.updated_at)

        self.tokens = min(
            self.capacity,
            self.tokens + elapsed * self.refill_rate,
        )

        self.updated_at = now

    @property
    def available(self) -> bool:
        return self.tokens >= 1.0

    def consume(self) -> None:

        if not self.available:
            raise RuntimeError("No tokens available.")

        self.tokens -= 1.0
