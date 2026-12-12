### Reliability Patterns
```python
import random, uuid

def safe_retry(task_id, attempt, cap=60):
    # Idempotency: skip if already processed
    if cache.get(task_id): return

    try:
        do_work(task_id)
        cache.set(task_id, "done")
    except Exception:
        # Exponential backoff + Full Jitter
        delay = random.uniform(0, min(cap, 2**attempt))
        queue.enqueue(task_id, attempt+1, delay)

# Enqueue with idempotency key
queue.push(data, task_id=str(uuid.uuid4()))
```
