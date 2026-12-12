# Resilient Worker Pattern
```python
import random, time

def process_task(task_id, retries=3):
    for i in range(retries):
        # Idempotency: use task_id as unique key to prevent duplicates
        # Backoff: 2^attempt + random jitter (0-1s)
        wait = (2 ** i) + random.random()
        try:
            print(f"Processing task: {task_id}")
            # Logic for distributed worker queue goes here
            return "Success"
        except Exception as e:
            if i == retries - 1: raise e
            time.sleep(wait)
```
