// tinytoast:spec name=fee_cents args=amountCents:cents(0..50000),bps:u32(0..15000)
pub fn requires(amount_cents: i32, bps: i32) -> bool { amount_cents >= 0 && bps >= 0 }
pub fn invoke(amount_cents: i32, bps: i32) -> i32 { fee_cents(amount_cents, bps) }
pub fn ensures(amount_cents: i32, _bps: i32, fee: i32) -> bool { fee >= 0 && fee <= amount_cents }
