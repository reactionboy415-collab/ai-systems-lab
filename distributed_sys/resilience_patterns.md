### Resilient Worker Implementation

```python
def process_task(task, attempt=0):
    # 1. Idempotency Check: prevent duplicate execution
    if cache.has(task.idempotency_key):
        return "ALREADY_PROCESSED"

    try:
        result = execute_business_logic(task)
        cache.set(task.idempotency_key, "SUCCESS", ttl=86400)
        return result
    except TransientError:
        # 2. Exponential Backoff with Jitter
        wait = min(300, (2 ** attempt) + random.uniform(0, 1))
        queue.enqueue(task, delay=wait, attempt=attempt + 1)
        return "RETRY_SCHEDULED"
```
