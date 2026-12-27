### Resilient Task Processing

```python
def handle_job(job_id, idempotency_key, retries=0):
    if cache.exists(idempotency_key):
        return cache.get(idempotency_key)

    try:
        response = service_call(job_id)
        cache.set(idempotency_key, response)
        return response
    except TransientFailure:
        # Backoff: 2^n + jitter (prevents thundering herds)
        wait = min(MAX_WAIT, (2 ** retries) + random.random())
        worker_queue.enqueue(job_id, idempotency_key, retries + 1, delay=wait)
    except PermanentFailure as e:
        logger.critical(f"Job {job_id} failed: {e}")
```
