from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Invoice:
    invoice_id: str
    amount: float
    issued_at_utc: datetime
