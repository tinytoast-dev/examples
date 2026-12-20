pub fn fee_cents(amount_cents: i32, bps: i32) -> i32 {
    let capped = bps.clamp(0, 10_000) as i64;
    ((amount_cents.max(0) as i64 * capped) / 10_000) as i32
}
