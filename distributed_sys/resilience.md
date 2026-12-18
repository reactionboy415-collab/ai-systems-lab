# Resilient Worker Patterns
```python
import time, random
def worker_loop(job):
    attempt = 0
    while attempt < 5:
        if cache.exists(job.idempotency_key):
            return
        try:
            # Exponential Backoff with Full Jitter
            delay = (2 ** attempt) * random.random()
            time.sleep(min(delay, 60))
            result = execute_task(job)
            cache.set(job.idempotency_key, "success", ttl=86400)
            return result
        except Exception:
            attempt += 1
            logging.warning(f"Retry {attempt} for {job.id}")
```
