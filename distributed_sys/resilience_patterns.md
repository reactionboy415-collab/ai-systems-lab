### Resilient Worker Pattern
```python
import random, time

def execute_with_backoff(task, attempt=0, max_retries=5):
    # Idempotency ensures safety across retries
    ikey = task['idempotency_key'] 
    try:
        return worker_queue.push(task, headers={'X-Idempotency-Key': ikey})
    except TransientError:
        if attempt >= max_retries: 
            raise MaxRetriesExceeded()
        
        # Exponential Backoff + Full Jitter
        wait = min(60, (2 ** attempt)) 
        time.sleep(random.uniform(0, wait))
        return execute_with_backoff(task, attempt + 1)
```
