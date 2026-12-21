### Distributed Resiliency Pattern

```python
import time, random

def enqueue_with_retry(task_id, attempt=0):
    try:
        # Idempotency key ensures side effects happen exactly once
        idempotency_key = f"task_resubmission_{task_id}"
        return queue.push(task_id, key=idempotency_key)
    except TransientFailure:
        if attempt < 5:
            # Exponential backoff (2^n) + Full Jitter to avoid collisions
            sleep_time = random.uniform(0, 2 ** attempt)
            time.sleep(sleep_time)
            return enqueue_with_retry(task_id, attempt + 1)
        raise MaxRetriesExceeded()
```
