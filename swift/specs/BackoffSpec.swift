// tinytoast:spec name=Backoff.isWithinCap args=attempt:u32(0..20),capMs:u32(100..5000)
enum BackoffSpec {
    static func requires(attempt: Int, capMs: Int) -> Bool {
        return attempt >= 0 && capMs >= 100
    }

    static func invoke(attempt: Int, capMs: Int) -> Bool {
        return Backoff.isWithinCap(attempt: attempt, capMs: capMs)
    }

    static func ensures(attempt: Int, capMs: Int, accepted: Bool) -> Bool {
        return accepted
    }
}
