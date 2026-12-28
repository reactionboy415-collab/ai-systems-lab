# Resilient Queue Processing
To prevent thundering herds and ensure consistency, use this pattern:

```python
def process_with_retry(task, attempt=0):
    try:
        if cache.get(task.id_key): return
        task.execute()
        cache.set(task.id_key, "done", ex=3600)
    except TransientError:
        # Exponential backoff with jitter
        delay = (2 ** attempt) + random.random()
        queue.push(task, delay=delay, attempt=attempt + 1)
```

1. **Idempotency**: Prevents duplicate side effects during retries.
2. **Jitter**: Decorrelates retry timings to protect downstream services.
