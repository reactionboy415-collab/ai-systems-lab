import time, random

def safe_worker_execute(job_fn, job_id, idempotency_key):
    # Prevent duplicate execution via atomic lock
    if not cache.set(f"idempotency:{idempotency_key}", "locked", nx=True, ex=300):
        return "Job already in progress or completed"
    
    for attempt in range(MAX_RETRIES):
        try:
            return job_fn(job_id)
        except TransientFailure:
            # Exponential backoff with decorrelated jitter
            backoff = min(MAX_WAIT, (BASE_DELAY * 2 ** attempt))
            sleep_time = random.uniform(0, backoff)
            time.sleep(sleep_time)
    
    raise MaxRetriesExceeded(f"Job {job_id} failed after {MAX_RETRIES} attempts")
