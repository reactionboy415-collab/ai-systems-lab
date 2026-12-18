### Distributed Reliability Pattern

```python
import time, random

def process_task(task, idempotency_key, attempt=0):
    if cache.exists(idempotency_key): return  # Prevent duplicate side-effects

    try:
        result = task.execute()
        cache.store(idempotency_key, result)
    except RetriableError:
        # Exponential backoff with jitter: (2^attempt) + random(0, 1)
        wait_time = min(32, (2 ** attempt)) + random.random()
        time.sleep(wait_time)
        return process_task(task, idempotency_key, attempt + 1)
```
This pattern ensures that worker queues do not overwhelm downstream services
during recovery while maintaining strict exactly-once execution logic.
