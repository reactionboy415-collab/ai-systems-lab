### Distributed Reliability Patterns
1. **Exponential Backoff with Jitter**:
```python
import random, time
def retry_with_jitter(attempt, base=2, cap=60):
    wait = min(cap, base * (2 ** attempt))
    time.sleep(random.uniform(0, wait))
```
2. **Idempotency Keys**:
Required to avoid duplicate processing during retries.
`SET key_uuid "LOCKED" NX EX 300` 
3. **Worker Queues**:
* Visibility timeout must exceed (Processing + Backoff).
* Implement Dead Letter Queues (DLQ) for terminal failures.
* Use `idempotency_key` in message headers for consumer safety.
