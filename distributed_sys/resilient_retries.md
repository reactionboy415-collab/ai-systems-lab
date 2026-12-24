### Resilient Task Execution
To prevent thundering herds, use **exponential backoff with jitter**:
```python
def safe_retry(task_id, attempt=0):
    # 1. Calculate Backoff + Full Jitter
    delay = (2 ** attempt) + random.uniform(0, 1)
    
    # 2. Verify Idempotency Key (e.g. Redis SETNX)
    if not storage.claim_idempotency(task_id):
        return "Conflict: Task handled"
        
    try:
        return process_payload(task_id)
    except TransientError:
        if attempt < MAX_RETRIES:
            time.sleep(delay)
            return safe_retry(task_id, attempt + 1)
        raise
```
