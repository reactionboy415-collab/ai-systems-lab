# Resilient Task Processing
To ensure reliability, worker queues should implement these core patterns:
- **Idempotency**: Use a `unique_id` to prevent duplicate side effects.
- **Backoff**: Exponentially increase delay: $2^{attempt} \times base$.
- **Jitter**: Randomize wait times to avoid synchronized retry spikes.

```python
import random, time

def safe_execute(task_id, attempt=1):
    try:
        worker.process(idempotency_key=task_id)
    except RetryableError:
        # Full Jitter: random uniform between 0 and max backoff
        backoff = min(60, (2 ** attempt))
        time.sleep(random.uniform(0, backoff))
        return safe_execute(task_id, attempt + 1)
```
