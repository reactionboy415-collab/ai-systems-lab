```python
import random, time, uuid

def safe_process(task_id, attempt=0):
    # Idempotency check: prevent duplicate execution
    if storage.has(f"task:{task_id}"): return

    try:
        perform_work()
        storage.set(f"task:{task_id}", "COMPLETED")
    except Exception:
        # Exponential backoff: delay = random(0, min(cap, base * 2^attempt))
        wait_time = min(30, 1 * (2 ** attempt))
        time.sleep(random.uniform(0, wait_time))
        task_queue.push(task_id, attempt + 1)

# Example dispatch with idempotency key
safe_process(str(uuid.uuid4()))
```
