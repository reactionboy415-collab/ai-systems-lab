### Reliable Task Processing Pattern
To ensure system stability, worker nodes must implement three core primitives:

1. **Exponential Backoff with Jitter**: Avoid thundering herds by introducing randomness.
   `wait_time = min(cap, base * 2**attempt) + random_uniform(0, jitter)`

2. **Idempotency Keys**: Assign a unique `request_id` to every task.
   Workers must check a distributed cache (e.g., Redis) before execution:
   ```python
   if not cache.setnx(idempotency_key, "PROCESSING", expire=3600):
       return  # Already handled or in progress
   ```

3. **Worker Queues**: Decouple producers from consumers to absorb spikes.
   Use a Dead Letter Queue (DLQ) for tasks exceeding max retry thresholds.
   This prevents infinite loops and poison pill messages from stalling the fleet.
