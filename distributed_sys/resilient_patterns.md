### Resilient Task Pattern
Combine backoff and idempotency for reliable worker queues:
```python
import random, time
def run_task(task_id, attempt=0):
    # Idempotency Check
    if cache.exists(task_id): return
    try:
        process(task_id)
        cache.store(task_id, "success")
    except RetryableError:
        if attempt < 5:
            # Backoff + Jitter
            wait = (2 ** attempt) + random.random()
            time.sleep(wait)
            return run_task(task_id, attempt + 1)
```
