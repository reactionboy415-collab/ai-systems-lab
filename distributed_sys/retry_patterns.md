### Resilient Task Processing

```python
def process_with_retry(task, attempt=0):
    # Idempotency: Guard against duplicate execution
    if redis.exists(task.idempotency_key): return
    try:
        process_job(task)
        redis.set(task.idempotency_key, "done", ex=86400)
    except TransientError:
        if attempt < 5:
            # Full Jitter backoff prevents thundering herds
            sleep_time = random.uniform(0, min(30, 2 ** attempt))
            worker_queue.push(task, attempt + 1, delay=sleep_time)
        else:
            dlq.push(task)
```
