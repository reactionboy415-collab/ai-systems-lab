# Distributed Resilience

To prevent thundering herds and ensure safety:

```python
def safe_retry(task_id, key, attempt=0):
    if db.is_processed(key): return
    try:
        execute_job(task_id)
        db.mark_done(key)
    except RetriableError:
        # Exponential backoff + jitter
        delay = min(60, (2 ** attempt)) + random.random()
        queue.push_delayed(task_id, delay, attempt + 1)
```

- **Idempotency**: Unique keys prevent duplicate execution.
- **Jitter**: Random noise desynchronizes worker attempts.
