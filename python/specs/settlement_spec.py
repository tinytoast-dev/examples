from tinytoast import spec
from src.settlement import MAX_FEE_BPS, settle_net_cents

@spec(
    name="settle_net_cents",
    args={
        "gross_cents": {"kind": "cents", "min": 0, "max": 100000},
        "fee_bps": {"kind": "i32", "min": -50, "max": 2000},
    },
    requires=lambda req: req["gross_cents"] >= 0,
    ensures={
        "net_within_gross": lambda req, net: 0 <= net <= req["gross_cents"],
        "fee_respects_cap": lambda req, net: net >= req["gross_cents"] - (req["gross_cents"] * MAX_FEE_BPS) // 10_000,
    },
)
def settlement_contract(req):
    return settle_net_cents(req["gross_cents"], req["fee_bps"])
