# Resilient Task Processing

To ensure system stability, implement full jitter backoff and idempotent keys:

```python
import random, time

def process_task(task_id, idemp_key, fn):
    base, cap, attempt = 1, 30, 0
    while attempt < 5:
        if cache.exists(idemp_key): return
        try:
            result = fn()
            cache.set(idemp_key, True, ttl=86400)
            return result
        except Exception:
            wait = random.uniform(0, min(cap, base * 2 ** attempt))
            time.sleep(wait)
            attempt += 1
```
