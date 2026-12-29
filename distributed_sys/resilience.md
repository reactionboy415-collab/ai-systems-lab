### Distributed Resilience Patterns

```python
import random, time
def safe_execute(task, key, retries=5):
    if cache.exists(key): return cache.get(key)
    for i in range(retries):
        try:
            res = task()
            cache.set(key, res)
            return res
        except Exception as e:
            if i == retries - 1: raise e
            # Exponential backoff + Full Jitter
            delay = random.uniform(0, (2 ** i))
            time.sleep(delay)
```
