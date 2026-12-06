from collections import defaultdict
from datetime import date
from statistics import mean

from sales_analytics import DataQualityError, Sale, partition_by_value, repeat_customers, revenue_per_category, sales_by_month, top_customers, validate_sale


raw_sales: list[Sale] = [
    Sale("ORD-01", "Alice", "Electronics", 1200.0, date(2026, 1, 10), "North", "Chennai"),
    Sale("ORD-02", "Bala", "Home", 400.0, date(2026, 1, 18), "North", "Chennai"),
    Sale("ORD-03", "Alice", "Home", 300.0, date(2026, 2, 5), "South", "Madurai"),
    Sale("ORD-04", "Charan", "Electronics", 950.0, date(2026, 2, 22), "South", "Coimbatore"),
    Sale("ORD-05", "Bala", "Stationery", 150.0, date(2026, 3, 3), "North", "Chennai"),
    Sale("ORD-06", "Divya", "Home", 700.0, date(2026, 3, 14), "West", "Mumbai"),
    Sale("ORD-07", "Alice", "Electronics", 1100.0, date(2026, 3, 25), "North", "Delhi"),
    Sale("ORD-08", "Esha", "Stationery", 250.0, date(2026, 4, 2), "West", "Pune"),
    Sale("ORD-09", "Charan", "Home", 500.0, date(2026, 4, 19), "South", "Coimbatore"),
    Sale("ORD-10", "Farhan", "Electronics", None, date(2026, 4, 21), "North", "Chennai"),
]
valid_sales: list[Sale] = []
quality_errors: list[str] = []
for sale in raw_sales:
    try:
        valid_sales.append(validate_sale(sale))
    except DataQualityError as error:
        quality_errors.append(str(error))

category_revenue: dict[str, float] = revenue_per_category(valid_sales)
top_three: list[tuple[str, float]] = top_customers(valid_sales, 3)
high_value, low_value = partition_by_value(valid_sales, 800.0)
monthly_sales: dict[str, float] = sales_by_month(valid_sales)
repeats: dict[str, int] = repeat_customers(valid_sales)
average_basket: float = mean(sale.price for sale in valid_sales if sale.price is not None)
regions: set[str] = {sale.region for sale in valid_sales}
region_city_counts: dict[str, dict[str, int]] = {
    region: {
        city: sum(1 for sale in valid_sales if sale.region == region and sale.city == city)
        for city in sorted({sale.city for sale in valid_sales if sale.region == region})
    }
    for region in sorted(regions)
}

assert len(valid_sales) == 9
assert category_revenue == {"Electronics": 3250.0, "Home": 1900.0, "Stationery": 400.0}
assert average_basket == 5550.0 / 9

print(f"{'SALES ANALYTICS':^70}")
print(f"Valid sales: {len(valid_sales)}")
for error in quality_errors:
    print(f"Data quality error handled: {error}")

print(f"\n{'REVENUE PER CATEGORY':^70}")
for category, revenue in category_revenue.items():
    print(f"{category:<14} ₹{revenue:>10,.2f}")

print(f"\n{'TOP 3 CUSTOMERS':^70}")
for customer, revenue in top_three:
    print(f"{customer:<14} ₹{revenue:>10,.2f}")

print(f"\n{'HIGH AND LOW VALUE PARTITION':^70}")
print(f"High-value orders: {', '.join(sale.order_id for sale in high_value)}")
print(f"Low-value orders: {', '.join(sale.order_id for sale in low_value)}")

print(f"\n{'MONTH-WISE SALES':^70}")
for month, revenue in monthly_sales.items():
    print(f"{month}: ₹{revenue:,.2f}")
print(f"Repeat customers: {repeats}")
print(f"Average basket: ₹{average_basket:,.2f}")

print(f"\n{'REGION TO CITY ORDER COUNTS':^70}")
for region, cities in region_city_counts.items():
    print(f"{region}: {cities}")
