# Resilient Distributed Task Processing

To prevent exhaustion and ensure safe retries:

1. **Exponential Backoff with Jitter**:
```python
def get_sleep_time(attempt, base=1, cap=32):
    temp = min(cap, base * 2 ** attempt)
    return temp / 2 + random.uniform(0, temp / 2)
```

2. **Idempotency Keys**:
- Store `idempotency_key` in Redis via atomic `SETNX`.
- Prevents duplicate execution across distributed workers.

3. **Worker Queues**:
- Move failed tasks to DLQs after exhausting max retries.
- Ensures visibility for persistent execution failures.
