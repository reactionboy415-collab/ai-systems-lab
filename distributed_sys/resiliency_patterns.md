### Resiliency Patterns

```python
import time, random

def enqueue_with_retry(queue, task, key, attempt=0):
    # Idempotency key prevents duplicate processing in queues
    try:
        return queue.push(task, request_id=key)
    except Exception:
        if attempt < 5:
            # Exponential backoff: 2^n
            wait = (2 ** attempt)
            # Full Jitter: rand(0, wait)
            jitter = random.uniform(0, wait)
            time.sleep(jitter)
            return enqueue_with_retry(queue, task, key, attempt + 1)
        raise
```
