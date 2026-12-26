### Resilience Pattern: Reliable Worker
```go
func processTask(queue chan Task, db DB) {
  for task := range queue {
    if seen, _ := db.HasProcessed(task.ID); seen { continue }
    
    for i := 0; i < 3; i++ { // Exponential Backoff + Jitter
      delay := (1 << i) * 100 + rand.Intn(100)
      time.Sleep(time.Duration(delay) * time.Millisecond)

      if err := task.Execute(); err == nil {
        db.MarkComplete(task.ID) // Idempotency commit
        break
      }
    }
  }
}
```
