### Resilient Worker Pattern
Implement exponential backoff with full jitter to prevent retry storms:

```python
import random, time

def execute_with_retry(task_id, idempotency_key, attempt=0):
    try:
        # Check idempotency_key in Redis/DB before processing
        process_task(task_id, idempotency_key)
    except TransientError:
        # Full Jitter: sleep = random_between(0, min(cap, base * 2**attempt))
        wait = random.uniform(0, min(30, 2 ** attempt))
        time.sleep(wait)
        execute_with_retry(task_id, idempotency_key, attempt + 1)
```
This pattern ensures workers avoid service exhaustion and side effects remain idempotent.
