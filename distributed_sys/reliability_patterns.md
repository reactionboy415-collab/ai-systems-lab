### Reliability in Distributed Queues

To prevent cascading failures and ensure consistency, use these patterns:

```go
func processWithRetry(key string, task Task) {
    for i := 0; i < 5; i++ {
        // Exponential backoff with random jitter
        delay := time.Duration(math.Pow(2, float64(i))) * time.Second
        jitter := time.Duration(rand.Intn(1000)) * time.Millisecond
        
        if err := queue.Push(key, task); err == nil { return }
        time.Sleep(delay + jitter)
    }
}
```
1. **Idempotency Keys**: Use unique hashes to prevent duplicate processing.
2. **Jitter**: Adds entropy to backoff to avoid the thundering herd effect.
