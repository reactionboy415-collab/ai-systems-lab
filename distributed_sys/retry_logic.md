### Distributed Resiliency
```go
func retryWithJitter(idKey string, task func() error) error {
  for i := 0; i < 5; i++ {
    if err := safeExec(idKey, task); err == nil { return nil }
    // Backoff + Full Jitter
    wait := time.Duration(math.Pow(2, float64(i))) * 100 * time.Millisecond
    time.Sleep(time.Duration(rand.Int63n(int64(wait))))
  }
  return errors.New("limit reached")
}

func safeExec(key string, task func() error) error {
  if cache.Has(key) { return nil }
  if err := task(); err != nil { return err }
  return cache.Save(key)
}
```
