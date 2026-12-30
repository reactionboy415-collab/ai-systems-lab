// ProcessTask handles queue messages with backoff and idempotency
func ProcessTask(db *DB, queue *Queue, task Task) {
    if !db.ClaimIdempotencyKey(task.ID) { return } // Already processed

    for i := 0; i < MaxRetries; i++ {
        err := execute(task)
        if err == nil {
            db.MarkSuccess(task.ID)
            return
        }
        // Exponential backoff with full jitter
        delay := min(MaxDelay, (1 << i) * BaseDelay)
        jitter := rand.Intn(delay)
        time.Sleep(time.Duration(jitter) * time.Millisecond)
    }
    queue.MoveToDeadLetterQueue(task)
}
