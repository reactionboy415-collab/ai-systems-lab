### Reliable Worker Pattern
```go
func startWorker(queue chan Task) {
  for task := range queue {
    delay := 100 * time.Millisecond
    for i := 0; i < 5; i++ {
      if db.KeyExists(task.IdempotencyKey) { break }
      if err := process(task); err == nil {
        db.MarkComplete(task.IdempotencyKey)
        break
      }
      // Exponential backoff with full jitter
      jitter := time.Duration(rand.Int63n(int64(delay)))
      time.Sleep(delay + jitter)
      delay *= 2
    }
  }
}
```
