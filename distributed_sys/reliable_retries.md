# Reliable Distributed Retries

To ensure reliability in distributed systems, implement these three pillars:
1. **Exponential Backoff**: `wait = min(cap, base * 2^attempt)`
2. **Jitter**: `sleep = (wait / 2) + random(0, wait / 2)` to desynchronize nodes.
3. **Idempotency Keys**: Use a unique `X-Idempotency-Key` to safely retry ops.

```python
import random, time

def execute_with_backoff(task_id, attempt, key):
    if cache.has(key): return cache.get(key)
    
    wait = min(32, 1 * (2 ** attempt))
    time.sleep((wait / 2) + random.uniform(0, wait / 2))
    
    result = worker_process(task_id)
    cache.set(key, result)
    return result
```
