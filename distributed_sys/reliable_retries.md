### Resilient Worker Pattern
Implement reliability using idempotency and randomized retries:
- **Idempotency**: Use a unique key to prevent duplicate processing.
- **Backoff**: `wait = min(cap, base * 2^n) + jitter`.

```python
def handle_job(job_id, retry_count=0):
    if not kv.set(f"lock:{job_id}", "val", nx=True, ex=300): 
        return
    try:
        external_api_call()
    except RetriableError:
        delay = min(32, 2 ** retry_count) + random.uniform(0, 1)
        scheduler.push(job_id, delay=delay, retries=retry_count + 1)
```
This prevents thundering herds and ensures exactly-once-style side effects.
