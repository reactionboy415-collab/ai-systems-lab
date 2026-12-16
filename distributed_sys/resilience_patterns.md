### Resilient Task Execution

```python
import time, random

def safe_execute(idempotency_key, task_fn, max_retries=3):
    """Executes a task with exponential backoff, jitter, and idempotency."""
    for attempt in range(max_retries):
        try:
            return task_fn(idempotency_key)
        except Exception as e:
            if attempt == max_retries - 1: raise e
            # Backoff: 2^n + jitter to desynchronize retries
            delay = (2 ** attempt) + random.random()
            time.sleep(delay)

def worker_loop(queue):
    while not queue.empty():
        msg = queue.get()
        # msg['id'] serves as the Idempotency Key
        safe_execute(msg['id'], process_payload)
```
