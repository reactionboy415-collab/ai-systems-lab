### Reliable Worker Pattern
```go
func Worker(tasks <-chan Task) {
  for t := range tasks {
    delay := 1.0
    for i := 0; i < 5; i++ {
      if !db.Claim(t.Key) { break } // Idempotency check
      if err := Do(t); err == nil { break }

      // Exponential backoff with jitter
      wait := delay * (0.5 + rand.Float64())
      time.Sleep(time.Duration(wait) * time.Second)
      delay = math.Min(delay * 2, 60)
    }
  }
}
```
