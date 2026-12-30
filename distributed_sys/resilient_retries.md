# Resilient Retry Patterns
- **Idempotency**: Ensures exactly-once processing using unique keys.
- **Jitter**: Prevents synchronized retries by adding randomness.

```python
import random

def process_with_retry(task):
    if not redis.setnx(task.idempotency_key, "working"): return
    try:
        run_job(task)
    except Exception:
        # Exponential backoff with Full Jitter
        delay = random.uniform(0, min(300, 1 * (2 ** task.attempt)))
        queue.enqueue(task, countdown=delay)
        redis.delete(task.idempotency_key)
```
