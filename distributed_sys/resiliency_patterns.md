# Distributed Resiliency Patterns

1. **Exponential Backoff**: Delay retries by $2^{attempt} \times base$ to allow system recovery.
2. **Jitter**: Introduce randomness (`delay + random_uniform(0, jitter)`) to prevent synchronized bursts.
3. **Idempotency Keys**: Store a unique `request_id` in a KV store (e.g., Redis) to ensure retried tasks don't duplicate side effects.
4. **Worker Queues**: Implement visibility timeouts and Dead Letter Queues (DLQ) for failed messages.

```python
import random, time

def execute_with_backoff(task, attempt):
    # Full Jitter strategy
    wait = random.uniform(0, min(300, 1 * (2 ** attempt)))
    time.sleep(wait)
    return task.run(idempotency_key=task.uuid)
```
