### Reliable Retry Strategy

```python
import random, time

def process_task(task_id, attempt=0):
    # Check idempotency key in distributed cache (e.g., Redis)
    try:
        if random.random() < 0.7: raise ConnectionError("Transient")
        return f"Success: {task_id}"
    except Exception as e:
        if attempt > 4: raise e
        # Jittered Backoff: (2^attempt) + random_offset
        wait_time = (2 ** attempt) + random.random()
        time.sleep(wait_time)
        return process_task(task_id, attempt + 1)
```
