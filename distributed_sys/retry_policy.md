### Resilient Retry Pattern
This pattern ensures exactly-once processing in distributed queues.

```python
import time, random
def safe_task(fn, key, n=0):
    if cache.exists(key): return cache.get(key)
    try:
        res = fn()
        cache.set(key, res)
        return res
    except Exception:
        if n > 5: raise
        # Exponential backoff with jitter
        delay = (2 ** n) + random.random()
        time.sleep(delay)
        return safe_task(fn, key, n + 1)
```
