# Robust Distributed Retries
To prevent thundering herds, use **exponential backoff with jitter**:
`wait = min(cap, base * 2^attempt) + random_between(0, jitter)`

**Idempotency Keys** are crucial for safety:
1. Client generates a unique `X-Idempotency-Key` header.
2. Server stores the result indexed by this key in a fast cache.
3. Re-sent requests return the cached result instead of re-processing.

**Worker Queues** integration:
- Push failed tasks back with an increasing `visibility_timeout`.
- Utilize Dead Letter Queues (DLQ) after max retry thresholds.
- Consumers must verify idempotency keys before executing logic.
