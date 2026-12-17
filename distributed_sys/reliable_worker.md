### Reliable Worker Pattern
```go
func processJob(job Job) error {
    if !idempotencyStore.Claim(job.ID) { return nil }
    for i := 0; i < maxRetries; i++ {
        err := execute(job)
        if err == nil {
            idempotencyStore.SetSuccess(job.ID)
            return nil
        }
        // Exponential Backoff with Jitter: (2^i + rand)
        delay := time.Duration(math.Pow(2, float64(i))) * time.Second
        jitter := time.Duration(rand.Intn(1000)) * time.Millisecond
        time.Sleep(delay + jitter)
    }
    return fmt.Errorf("job %s failed after retries", job.ID)
}
```
