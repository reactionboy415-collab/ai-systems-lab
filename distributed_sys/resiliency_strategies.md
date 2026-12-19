### Distributed Task Resiliency

1. **Exponential Backoff with Full Jitter**
Avoid the 'thundering herd' by adding randomness to retry delays:
`sleep = random(0, min(cap, base * 2^attempt))`

2. **Idempotency Keys**
Ensure exactly-once semantics by tagging every task with a unique UUID:
- Check persistent store (Redis/Postgres) for the key before execution.
- Store the result upon completion to serve subsequent retries.

3. **Worker Queue Integration**
- Workers should acknowledge tasks only after idempotent state commit.
- Failed tasks are re-queued with an incremented attempt counter.
- Use a Dead Letter Queue (DLQ) after max retries are exhausted.
- Visibility timeouts must account for the longest jittered delay.
