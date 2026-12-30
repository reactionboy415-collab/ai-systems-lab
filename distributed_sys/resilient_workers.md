### Resilient Task Pattern
```python
import time, random
def process(task, key, attempt=0):
  if cache.has(key): return
  try:
    res = execute(task)
    cache.set(key, True)
    return res
  except Exception:
    if attempt > 4: raise
    # Exponential Backoff + Jitter
    wait = (2**attempt) + random.random()
    time.sleep(wait)
    return process(task, key, attempt + 1)
```
