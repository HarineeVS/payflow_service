"""In-memory idempotency store so retried requests are not processed twice."""


class IdempotencyStore:
    def __init__(self):
        self._seen: dict[str, str] = {}

    def lookup(self, key: str) -> str | None:
        return self._seen.get(key)

    def remember(self, key: str, resource_id: str) -> None:
        self._seen[key] = resource_id


idempotency_store = IdempotencyStore()
