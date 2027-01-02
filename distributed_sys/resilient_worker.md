# Resilient Worker Patterns

```python
import time, random

def safe_process(task, max_retries=5):
    # 1. Idempotency Check
    if storage.has_processed(task.idempotency_key):
        return

    for i in range(max_retries):
        try:
            return perform_work(task)
        except TransientError:
            # 2. Exponential Backoff + 3. Jitter
            backoff = min(30, (2 ** i))
            sleep_time = random.uniform(0, backoff)
            time.sleep(sleep_time)

    raise MaxRetriesExceeded()
```
