```python
import time, random

def execute_with_retry(task_id, idempotency_key, attempt=0):
    if state_store.has(idempotency_key):
        return state_store.get(idempotency_key)
    try:
        # Execute core logic
        result = worker_queue.process(task_id)
        state_store.save(idempotency_key, result)
        return result
    except transient_errors as e:
        if attempt > 5: raise e
        # Exponential backoff with full jitter: random(0, 2^attempt)
        wait = random.uniform(0, (2 ** attempt))
        time.sleep(wait)
        return execute_with_retry(task_id, idempotency_key, attempt + 1)
```
