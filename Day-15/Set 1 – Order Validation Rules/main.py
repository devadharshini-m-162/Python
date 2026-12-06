from collections.abc import Callable
from dataclasses import dataclass
from datetime import date
from functools import partial, reduce

from order_models import Order


Rule = Callable[[Order], bool]
REFERENCE_DATE: date = date(2026, 12, 6)
ALLOWED_PAYMENT_MODES: frozenset[str] = frozenset({"card", "upi", "cod"})


@dataclass(frozen=True)
class Result:
    success: bool
    message: str


def has_positive_amount(order: Order) -> bool:
    return order.amount > 0


def has_valid_pincode(order: Order) -> bool:
    return order.pincode.isdigit() and len(order.pincode) == 6


def has_stock(order: Order) -> bool:
    return order.stock_available


def has_valid_coupon(order: Order) -> bool:
    return order.coupon_expiry is None or order.coupon_expiry >= REFERENCE_DATE


def has_allowed_payment_mode(order: Order) -> bool:
    return order.payment_mode.casefold() in ALLOWED_PAYMENT_MODES


def and_(*rules: Rule) -> Rule:
    return lambda order: all(rule(order) for rule in rules)


def or_(*rules: Rule) -> Rule:
    return lambda order: any(rule(order) for rule in rules)


def negate(rule: Rule) -> Rule:
    return lambda order: not rule(order)


def calculate_tax(amount: float, tax_rate: float) -> float:
    return amount * tax_rate


def find_order_by_id(orders: list[Order], order_id: str) -> Order | None:
    return next((order for order in orders if order.order_id == order_id), None)


def validate_order(order: Order, rule: Rule) -> Result:
    if not rule(order):
        return Result(False, f"Order {order.order_id} failed validation")
    return Result(True, f"Order {order.order_id} passed validation")


orders: list[Order] = [
    Order("ORD-101", 1250.0, "600001", True, None, "card"),
    Order("ORD-102", 0.0, "600002", True, None, "upi"),
    Order("ORD-103", 875.0, "60003", True, None, "upi"),
    Order("ORD-104", 2000.0, "600004", False, None, "card"),
    Order("ORD-105", 1500.0, "600005", True, date(2026, 12, 5), "upi"),
    Order("ORD-106", 900.0, "600006", True, date(2026, 12, 20), "cash"),
    Order("ORD-107", 3200.0, "600007", True, None, "cod"),
    Order("ORD-108", 640.0, "600008", True, None, "UPI"),
    Order("ORD-109", -50.0, "600009", True, None, "card"),
    Order("ORD-110", 1800.0, "600010", True, None, "card"),
]

all_rules: Rule = and_(has_positive_amount, has_valid_pincode, has_stock, has_valid_coupon, has_allowed_payment_mode)
payment_or_stock_issue: Rule = or_(negate(has_stock), negate(has_allowed_payment_mode))
valid_orders: list[Order] = list(filter(all_rules, orders))
payable_amounts: list[float] = list(map(lambda order: order.amount, valid_orders))
total_payable: float = reduce(lambda total, amount: total + amount, payable_amounts, 0.0)
highest_order: float = reduce(lambda highest, amount: max(highest, amount), payable_amounts, 0.0)

tax_tamil_nadu: Callable[[float], float] = partial(calculate_tax, tax_rate=0.18)
tax_karnataka: Callable[[float], float] = partial(calculate_tax, tax_rate=0.12)
tax_kerala: Callable[[float], float] = partial(calculate_tax, tax_rate=0.05)

assert len(valid_orders) == 4
assert total_payable == 6890.0
assert highest_order == 3200.0
assert find_order_by_id(orders, "ORD-107") is not None
assert find_order_by_id(orders, "ORD-999") is None

print(f"{'ORDER VALIDATION TEST CASES':^74}")
print(f"{'Order':<10} {'Amount':>12} {'Valid':<8} {'Issue Check':<12} {'Result':<30}")
print(f"{'-' * 74}")
for order in orders:
    result: Result = validate_order(order, all_rules)
    issue_found: bool = payment_or_stock_issue(order)
    print(f"{order.order_id:<10} ₹{order.amount:>10,.2f} {str(result.success):<8} {str(issue_found):<12} {result.message}")

print(f"\n{'MAP AND REDUCE':^74}")
print(f"Valid orders: {len(valid_orders)}")
print(f"Total payable: ₹{total_payable:,.2f}")
print(f"Highest order value: ₹{highest_order:,.2f}")

print(f"\n{'PARTIAL TAX CALCULATORS ON ₹1,000':^74}")
print(f"Tamil Nadu tax: ₹{tax_tamil_nadu(1000.0):,.2f}")
print(f"Karnataka tax: ₹{tax_karnataka(1000.0):,.2f}")
print(f"Kerala tax: ₹{tax_kerala(1000.0):,.2f}")

print(f"\n{'NONE HANDLING':^74}")
if found_order := find_order_by_id(orders, "ORD-107"):
    print(f"Found with walrus operator: {found_order.order_id} for ₹{found_order.amount:,.2f}")
if missing_order := find_order_by_id(orders, "ORD-999"):
    print(f"Found: {missing_order.order_id}")
else:
    print(f"Guard clause result: ORD-999 was not found")
