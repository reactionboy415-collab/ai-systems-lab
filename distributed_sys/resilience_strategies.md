### Distributed Resilience Patterns

**1. Exponential Backoff with Jitter**
To prevent resource exhaustion during outages, use full jitter:
```python
def get_wait_time(retry_attempt):
    base_delay = min(30, 1 * 2 ** retry_attempt)
    return random.uniform(0, base_delay)
```

**2. Idempotency Keys**
Ensure operations are side-effect free when retried:
- Client generates a unique `idempotency_key` (UUIDv4).
- Server uses `SET idempotency_key {val} NX EX 86400` in Redis.
- If key exists, return the original response without re-processing.

**3. Worker Queue Integration**
- Decouple ingestion from execution via persistent queues.
- Workers acknowledge messages only after database state commit.
- Move failing tasks to a Dead Letter Queue (DLQ) after N retries.
