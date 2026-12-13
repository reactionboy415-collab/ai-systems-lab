### Reliable Worker Execution Pattern

```go
func SafeExecute(id string, fn func() error) error {
    base, limit, attempt := 500*time.Millisecond, 30*time.Second, 0
    for {
        if seen, _ := cache.Exists(id); seen { return nil }
        if err := fn(); err == nil {
            return cache.Set(id, "completed", 24*time.Hour)
        }
        if attempt >= 5 { return fmt.Errorf("max retries reached") }
        
        backoff := math.Min(float64(limit), float64(base)*(1<<attempt))
        jitter := time.Duration(rand.Float64() * backoff)
        time.Sleep(jitter)
        attempt++
    }
}
```
