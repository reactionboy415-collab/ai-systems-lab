### Distributed Retry Pattern

```python
import time, random
def worker_step(job, attempt=0):
    # Idempotency guard
    if storage.has_seen(job.idempotency_key): return

    try:
        process_payload(job.data)
        storage.mark_done(job.idempotency_key)
    except RetriableError:
        # Backoff + Jitter
        delay = min(60, (2 ** attempt)) + random.random()
        time.sleep(delay)
        return worker_step(job, attempt + 1)
```
