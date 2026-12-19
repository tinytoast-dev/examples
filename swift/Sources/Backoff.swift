enum Backoff {
    static func delayMs(attempt: Int, capMs: Int) -> Int {
        let clampedAttempt = max(0, min(attempt, 16))
        let raw = 100 << clampedAttempt
        return min(max(0, capMs), raw)
    }

    static func isWithinCap(attempt: Int, capMs: Int) -> Bool {
        let d = delayMs(attempt: attempt, capMs: capMs)
        return d >= 0 && d <= capMs
    }
}
