public class RetryBackoff {
    public static int delayMs(int attempt, int capMs) {
        int raw = 100 * (1 << Math.min(Math.max(attempt, 0), 10));
        return Math.min(capMs, Math.max(100, raw));
    }
}
