### Resilient Worker Pattern
1. **Idempotency Keys**: Track task state in a KV store to prevent double-processing.
2. **Exponential Backoff**: Increase wait time as 2^n to allow downstream recovery.
3. **Jitter**: Add random() variance to prevent synchronized thundering herds.

```python
def get_wait(attempt, base=1, cap=60):
    # Full jitter strategy for distributed workers
    limit = min(cap, base * (2 ** attempt))
    return random.uniform(0, limit)

def process_task(task):
    # Idempotency check using a distributed lock/cache
    if cache.setnx(f"lock:{task.id}", "active"):
        try:
            execute_business_logic(task)
        except Exception:
            retry_queue.push(task, delay=get_wait(task.retries))
```
