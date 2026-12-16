# Resilient Worker Pattern
Implement retries with **exponential backoff and jitter** to prevent service saturation.

```python
import time, random
def execute_task(task_id, idempotency_key, attempt=0):
    if is_duplicate(idempotency_key): return
    try:
        result = process(task_id)
        commit_idempotency(idempotency_key, result)
    except TransientError:
        # (2^attempt) + random_jitter
        delay = min(60, (2 ** attempt) + random.random())
        queue.push(task_id, delay=delay, attempt=attempt + 1)
```
Store `idempotency_key` in a TTL-enabled store like Redis to ensure atomic, exactly-once processing.
