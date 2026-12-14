```go
func processTask(idKey string, retry int) error {
    if isProcessed(idKey) { return nil }
    // Backoff: 2^retry + jitter
    delay := time.Duration(1<<retry)*time.Second +
             time.Duration(rand.Intn(1000))*time.Millisecond
    time.Sleep(delay)

    if err := execute(); err != nil {
        if retry < 3 {
            return processTask(idKey, retry + 1)
        }
        return err
    }
    markProcessed(idKey)
    return nil
}
```
