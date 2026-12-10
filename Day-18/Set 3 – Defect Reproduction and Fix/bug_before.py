def calculate_discount(price: float, coupon_percent: float, loyalty_percent: float) -> float:
    coupon_discount: float = price * coupon_percent / 100
    loyalty_discount: float = price * loyalty_percent / 100
    total: float = price - coupon_discount - loyalty_discount
    return price - total
