MAX_FEE_BPS = 1000

def settle_net_cents(gross_cents: int, fee_bps: int) -> int:
    safe_gross = max(0, gross_cents)
    safe_bps = max(0, min(MAX_FEE_BPS, fee_bps))
    fee = (safe_gross * safe_bps) // 10_000
    return max(0, safe_gross - fee)
