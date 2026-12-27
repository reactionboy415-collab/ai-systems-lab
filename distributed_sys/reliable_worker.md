### Reliable Queue Worker Pattern
```python
def process_task(queue, task):
    # 1. Check idempotency key to prevent double-processing
    if cache.get(task.idempotency_key):
        return

    try:
        execute_business_logic(task.data)
        cache.set(task.idempotency_key, "PROCESSED", ttl=86400)
    except TransientError:
        # 2. Exponential backoff: 2^retry_count
        # 3. Jitter: random.uniform(0, 1) to desynchronize
        delay = (2 ** task.retry_count) + random.uniform(0, 1)
        queue.push(task.retry_inc(), delay=min(delay, 3600))
```
