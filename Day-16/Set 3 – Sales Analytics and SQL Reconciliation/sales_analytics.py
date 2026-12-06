from collections import Counter
from dataclasses import dataclass
from datetime import date


class DataQualityError(Exception):
    pass


@dataclass(frozen=True)
class Sale:
    order_id: str
    customer: str
    category: str
    price: float | None
    order_date: date
    region: str
    city: str


def validate_sale(sale: Sale) -> Sale:
    if sale.price is None:
        raise DataQualityError(f"Order {sale.order_id} has a missing price")
    return sale


def revenue_per_category(sales: list[Sale]) -> dict[str, float]:
    return {category: sum(sale.price or 0 for sale in sales if sale.category == category) for category in sorted({sale.category for sale in sales})}


def top_customers(sales: list[Sale], count: int) -> list[tuple[str, float]]:
    totals: Counter[str] = Counter()
    for sale in sales:
        totals[sale.customer] += sale.price or 0
    return totals.most_common(count)


def partition_by_value(sales: list[Sale], threshold: float) -> tuple[list[Sale], list[Sale]]:
    high_value: list[Sale] = [sale for sale in sales if (sale.price or 0) >= threshold]
    low_value: list[Sale] = [sale for sale in sales if (sale.price or 0) < threshold]
    return high_value, low_value


def sales_by_month(sales: list[Sale]) -> dict[str, float]:
    months: Counter[str] = Counter()
    for sale in sales:
        months[sale.order_date.strftime("%Y-%m")] += sale.price or 0
    return dict(sorted(months.items()))


def repeat_customers(sales: list[Sale]) -> dict[str, int]:
    counts: Counter[str] = Counter(sale.customer for sale in sales)
    return {customer: count for customer, count in counts.items() if count > 1}
