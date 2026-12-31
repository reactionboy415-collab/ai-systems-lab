### Reliable Task Pattern
```python
def process_task(key, fn, retries=5):
    if kv_store.get(f"idemp:{key}"): return "Success"
    
    for i in range(retries):
        try:
            res = fn()
            kv_store.set(f"idemp:{key}", "done", ttl=3600)
            return res
        except TransientError:
            # Full Jitter: sleep = random(0, base * 2^i)
            sleep_time = random.uniform(0, min(30, 2 ** i))
            time.sleep(sleep_time)
            
    raise ProcessingError("Max retries reached")
```
