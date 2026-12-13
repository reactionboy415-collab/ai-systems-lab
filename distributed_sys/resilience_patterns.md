### Distributed Resilience Patterns

```python
import random, time

def reliable_execute(task_fn, idempotency_key, storage):
    """Executes a task with jittered backoff and idempotency checks."""
    for attempt in range(5):
        if storage.exists(idempotency_key):
            return storage.get(idempotency_key)
        try:
            result = task_fn()
            storage.set(idempotency_key, result)
            return result
        except Exception:
            # Full Jitter: min(cap, base * 2^attempt) * random()
            wait = random.uniform(0, min(32, 2 ** attempt))
            time.sleep(wait)
    raise TimeoutError("Max retries exceeded")
```
