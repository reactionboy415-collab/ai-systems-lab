### Distributed Resiliency Pattern

```python
def execute_with_backoff(task_id, attempt=0):
    if cache.exists(f"idempotency:{task_id}"): return

    try:
        process_task(task_id)
        cache.set(f"idempotency:{task_id}", True, expire=86400)
    except Exception as e:
        if attempt > 5: raise e
        
        # Exponential backoff (2^n) + jitter
        delay = (2 ** attempt) + random.random()
        time.sleep(delay)
        return execute_with_backoff(task_id, attempt + 1)
```
