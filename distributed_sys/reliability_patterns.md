### Distributed Reliability Patterns

1. **Exponential Backoff with Full Jitter**
   Reduce network congestion using random retry delays:
   `delay = random(0, min(cap, base * 2**attempt))`

2. **Idempotency Keys**
   Ensure side-effect operations are executed exactly once:
   - Client attaches a unique key to each distinct request.
   - Server persists response state against the key.

3. **Worker Queues & Dead Letter Queues (DLQ)**
   - Workers pull messages and acknowledge upon success.
   - Unprocessable messages are moved to a DLQ after $N$ tries.
   - Isolates "poison pill" payloads for manual intervention.
