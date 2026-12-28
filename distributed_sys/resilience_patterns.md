## Distributed Resilience: Retry Strategy
### Exponential Backoff & Jitter
```python
import random, time
def execute_with_backoff(fn, attempt, max_attempts=5):
    try: return fn()
    except Exception:
        if attempt >= max_attempts: raise
        wait = random.uniform(0, min(60, 2 ** attempt))
        time.sleep(wait)
        return execute_with_backoff(fn, attempt + 1)
```
### Idempotency Keys
To ensure safety in worker queues, every task must be indexed by a 
unique `idempotency_key`. Workers check the persistence layer (Redis/Postgres)
to see if the key is 'COMPLETED' before executing logic. This allows
aggressive retries without risking duplicate side effects.
