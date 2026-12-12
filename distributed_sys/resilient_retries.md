### Resilient Task Processing

- **Idempotency**: Use unique keys to avoid duplicate work.
- **Backoff**: Wait longer between retries: `base * 2^n`.
- **Jitter**: Randomize delay to prevent thundering herds.

```python
import random

def get_sleep(attempt, cap=60):
    # Full Jitter backoff strategy
    wait = min(cap, 2 ** attempt)
    return random.uniform(0, wait)

def run_task(job):
    # Atomic check-and-set for idempotency
    if redis.set(job.id, "lock", nx=True, ex=3600):
        return job.execute()
```
