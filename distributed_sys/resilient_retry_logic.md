# Resilient Task Execution

To prevent thundering herds and double-processing in distributed queues:

1. **Idempotency**: Workers must verify a `request_id` in a global store (e.g., Redis `SETNX`) before execution to ensure exactly-once semantics.
2. **Exponential Backoff**: Increase delay between retries to allow systems to recover.
3. **Jitter**: Randomize delays to prevent synchronized retry spikes.

```python
import random, time

def execute_with_backoff(attempt, base=1, cap=32):
    # Full Jitter implementation
    v = min(cap, base * 2**attempt)
    sleep_duration = random.uniform(0, v)
    time.sleep(sleep_duration)
    return perform_task()
```

Always use a Dead Letter Queue (DLQ) after a fixed threshold (e.g., 5 attempts).
