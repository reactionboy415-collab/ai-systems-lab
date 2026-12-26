# Reliable Worker Pattern
```python
def process_with_retry(job, db, queue):
    if db.is_processed(job.idempotency_key):
        return

    try:
        perform_action(job)
        db.record_success(job.idempotency_key)
    except TransientError:
        # Exponential backoff + Full Jitter
        retries = job.metadata.get('retries', 0)
        delay = (2 ** retries) + random.uniform(0, 1)
        job.metadata['retries'] = retries + 1
        queue.push(job, delay=delay)
```
