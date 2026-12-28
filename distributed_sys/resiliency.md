# Resilient Task Execution

```python
import random, time

def worker_step(task_id, attempt=0):
    if cache.get(f"idempotency:{task_id}"): return
    try:
        process_payload(task_id)
        cache.set(f"idempotency:{task_id}", True, ttl=3600)
    except Exception:
        # Exponential backoff: (2^attempt) + random jitter
        delay = min(60, (2 ** attempt))
        jitter = random.uniform(0, delay / 2)
        time.sleep((delay / 2) + jitter)
        queue.enqueue(task_id, attempt + 1)
```
