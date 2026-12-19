### Resilient Worker Pattern
```python
import time, random

def safe_execute(task, attempt=0):
    # Use idempotency key to prevent double-processing
    if cache.exists(task.idempotency_key): return

    try:
        send_request(task.payload)
        cache.set(task.idempotency_key, "SUCCESS", expire=86400)
    except TransientError:
        # Exponential backoff + jitter to avoid thundering herd
        delay = min(60, (2 ** attempt)) * random.random()
        worker_queue.push(task, retry_count=attempt + 1, delay=delay)
```
