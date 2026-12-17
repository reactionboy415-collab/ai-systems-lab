# Resilient Task Processing

To ensure system stability, workers must use jitter and idempotency:

```python
import random, time

def worker_loop(task):
    for attempt in range(MAX_RETRIES):
        if is_duplicate(task.idempotency_key): return
        try:
            return process(task)
        except TransientError:
            # Exponential backoff: (2^retry) + random jitter
            wait = min(MAX_WAIT, (2 ** attempt) + random.random())
            time.sleep(wait)
    mark_failed(task)
```
