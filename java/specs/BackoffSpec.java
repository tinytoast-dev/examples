// tinytoast:spec name=RetryBackoff.delayMs args=attempt:u32(0..20),capMs:u32(100..5000)
public class BackoffSpec {
    public static boolean requires(int attempt, int capMs) { return attempt >= 0 && capMs >= 100; }
    public static int invoke(int attempt, int capMs) { return RetryBackoff.delayMs(attempt, capMs); }
    public static boolean ensures(int attempt, int capMs, int out) { return out >= 100 && out <= capMs; }
}
