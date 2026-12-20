from dataclasses import dataclass
from enum import IntEnum


class Consent(IntEnum):
    REVOKED = 0
    ACTIVE = 1


@dataclass(frozen=True)
class ExportRequest:
    consent: Consent
    assigned: bool


def can_export(req: ExportRequest) -> bool:
    return (
        req.assigned
        and req.consent == Consent.ACTIVE
    )
