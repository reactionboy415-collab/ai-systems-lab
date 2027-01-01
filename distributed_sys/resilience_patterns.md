```python
import time, random, uuid

def execute_with_retry(task_queue, process_func):
    """Executes tasks with exponential backoff, jitter, and idempotency."""
    while not task_queue.empty():
        task = task_queue.get()
        key = task.get('idempotency_key', str(uuid.uuid4()))
        
        for attempt in range(1, 6):
            try:
                return process_func(task, key)
            except Exception as e:
                if attempt == 5: raise e
                # Exponential backoff: 2^attempt + full jitter
                delay = (2 ** attempt) + random.random()
                print(f"Retry {attempt} for {key} in {delay:.2f}s")
                time.sleep(delay)
```
