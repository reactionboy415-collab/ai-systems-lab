# Distributed Reliability Patterns

To handle transient failures in worker queues, use exponential backoff with jitter:
`sleep = min(cap, base * 2**attempt) + random_uniform(0, jitter)`

### Core Implementation Logic
1. **Idempotency Key**: Attach a unique `X-Idempotency-Key` to every task.
2. **Atomicity**: Worker checks key in Redis before processing.
3. **Backoff**: If failure occurs, requeue with incremented delay.
4. **Jitter**: Use "Full Jitter" to prevent thundering herds.

```python
import random, time
def get_delay(attempt, base=1, cap=60):
    # Full Jitter implementation
    temp = min(cap, base * 2 ** attempt)
    return random.uniform(0, temp)
```
