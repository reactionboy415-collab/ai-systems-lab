# Distributed Reliability Patterns

Resilience in worker queues requires:
- **Exponential Backoff**: `min(cap, base * 2^attempt)`
- **Full Jitter**: `random(0, backoff)` to prevent thundering herds.
- **Idempotency**: Use a unique key to prevent duplicate execution.

```python
import random, time
def safe_retry(attempt, key):
    if not cache.set(key, "proc", nx=True): return
    delay = min(60, (2 ** attempt))
    time.sleep(random.uniform(0, delay))
    # execute_task()
```
