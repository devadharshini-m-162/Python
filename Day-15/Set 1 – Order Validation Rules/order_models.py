from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Order:
    order_id: str
    amount: float
    pincode: str
    stock_available: bool
    coupon_expiry: date | None
    payment_mode: str
