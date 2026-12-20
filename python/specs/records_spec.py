from tinytoast import spec
from src.records import Consent, ExportRequest, can_export


@spec(
    name="can_export",
    args={
        "consent": {"kind": "u32", "min": 0, "max": 1},
        "assigned": {"kind": "u32", "min": 0, "max": 1},
    },
    requires=lambda r: r["consent"] in (0, 1),
    ensures={
        "export_policy": lambda r, allowed:
            allowed == (r["consent"] == 1 and r["assigned"] == 1),
    },
)
def export_contract(r):
    return can_export(ExportRequest(
        Consent(r["consent"]), bool(r["assigned"])
    ))
