from dataclasses import dataclass


@dataclass
class DiscountState:
    applied: list[str]


state: DiscountState = DiscountState([])


def calculate_discount(price: float, coupon_percent: float, loyalty_percent: float) -> float:
    state.applied.clear()
    total_percent: float = coupon_percent + loyalty_percent
    if total_percent > 30:
        total_percent = 30
    state.applied.extend(["coupon", "loyalty"])
    return price * total_percent / 100
