### Resilient Async Processing
To ensure system stability during failures, implement these three mechanics:

1. **Idempotency Keys**: Use a unique `X-Idempotency-Key` to ensure a task is processed exactly once, even if the worker fails to acknowledge and the queue redelivers the message.
2. **Exponential Backoff**: Increase delay exponentially ($2^{retry}$) to give downstream services time to recover from pressure.
3. **Jitter**: Introduce randomness to the sleep interval to prevent synchronized retry spikes.

```python
import random, time

def execute_with_backoff(task, attempt, base=1, max_delay=30):
    # Full Jitter implementation
    sleep_limit = min(max_delay, base * (2 ** attempt))
    sleep_time = random.uniform(0, sleep_limit)
    time.sleep(sleep_time)
    return task.run()
```
