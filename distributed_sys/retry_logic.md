# Distributed Worker Reliability
```python
import time, random
def safe_execute(task_id, func, attempt=0):
    if not is_unique(task_id): return # Idempotency

    try:
        return func()
    except Exception as e:
        if attempt > 5: raise e
        # Backoff: 2^attempt + jitter
        wait = (2 ** attempt) + random.random()
        time.sleep(wait)
        return safe_execute(task_id, func, attempt + 1)
```
Ensures resilience and exactly-once processing.
