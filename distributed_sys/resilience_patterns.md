# Resilient Worker Pattern
Implement reliable processing using idempotency keys and jittered backoff.

```python
import time, random

def execute_task(task_id, idempotency_key, attempt=0):
    if db.exists(idempotency_key): return
    try:
        result = worker_logic(task_id)
        db.save(idempotency_key, result)
    except TransientError:
        # Full Jitter: sleep = random_between(0, base * 2^attempt)
        delay = random.uniform(0, min(30, 2 ** attempt))
        time.sleep(delay)
        return execute_task(task_id, idempotency_key, attempt + 1)
```
