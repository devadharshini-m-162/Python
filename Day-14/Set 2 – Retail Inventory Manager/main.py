from collections import deque

from inventory_models import Product, Repository, Supplier


def format_product(product: Product) -> str:
    return f"{product.sku:<8} {product.name:<18} {product.category:<12} {product.quantity:>6} {product.reorder_level:>9}"


inventory: dict[str, Product] = {}
activity_log: deque[str] = deque(maxlen=10)


def add_product(product: Product) -> None:
    inventory[product.sku] = product
    activity_log.append(f"Added {product.sku}: {product.name}")


def update_stock(sku: str, change: int) -> None:
    product: Product | None = inventory.get(sku)
    if product is None:
        activity_log.append(f"Update failed: {sku} was not found")
        return
    product.quantity += change
    activity_log.append(f"Updated {sku}: {change:+d}, stock is {product.quantity}")


def remove_product(sku: str) -> None:
    removed: Product | None = inventory.pop(sku, None)
    if removed is None:
        activity_log.append(f"Remove failed: {sku} was not found")
    else:
        activity_log.append(f"Removed {sku}: {removed.name}")


products: list[Product] = [
    Product("SKU-101", "Notebook", "Stationery", 45, 20),
    Product("SKU-102", "Pen Set", "Stationery", 12, 15),
    Product("SKU-103", "Desk Lamp", "Electronics", 8, 10),
    Product("SKU-104", "USB Cable", "Electronics", 30, 12),
    Product("SKU-105", "Water Bottle", "Home", 18, 10),
    Product("SKU-106", "Coffee Mug", "Home", 6, 8),
]

for product in products:
    add_product(product)

update_stock("SKU-102", 10)
update_stock("SKU-103", -3)
update_stock("SKU-104", -5)
remove_product("SKU-105")
update_stock("SKU-999", 2)

low_stock: list[Product] = [product for product in inventory.values() if product.quantity <= product.reorder_level]
sorted_products: list[Product] = sorted(
    inventory.values(),
    key=lambda product: (product.category, -product.quantity, product.name.casefold()),
)
name_ordered: list[Product] = sorted(inventory.values())

product_repository: Repository[Product] = Repository(lambda product: product.sku)
supplier_repository: Repository[Supplier] = Repository(lambda supplier: supplier.supplier_id)
for product in inventory.values():
    product_repository.add(product)
supplier_repository.add(Supplier("SUP-01", "Metro Supplies", "Chennai"))
supplier_repository.add(Supplier("SUP-02", "Prime Traders", "Bengaluru"))

small_first: int = 100
small_second: int = 100
large_first: int = int("1000")
large_second: int = int("1000")

print(f"{'INVENTORY BY SKU':^66}")
print(f"{'SKU':<8} {'Name':<18} {'Category':<12} {'Stock':>6} {'Reorder':>9}")
print(f"{'-' * 60}")
for product in inventory.values():
    print(f"{format_product(product)}")

print(f"\n{'LOW-STOCK ALERTS':^66}")
for product in low_stock:
    print(f"{product.sku}: {product.name} has {product.quantity} unit(s), reorder level {product.reorder_level}")

print(f"\n{'TUPLE-KEY SORT: CATEGORY, STOCK DESCENDING, NAME':^66}")
for product in sorted_products:
    print(f"{format_product(product)}")

print(f"\n{'TOTAL_ORDERING SORT: NAME THEN SKU':^66}")
for product in name_ordered:
    print(f"{product.sku}: {product.name}")

print(f"\n{'RECENT ACTIVITY: LAST 10 MOVEMENTS':^66}")
for activity in activity_log:
    print(f"{activity}")

print(f"\n{'GENERIC REPOSITORY':^66}")
print(f"Product repository lookup: {product_repository.get('SKU-103')}")
print(f"Supplier repository lookup: {supplier_repository.get('SUP-02')}")

print(f"\n{'INTEGER CACHING AND COMPARISON':^66}")
print(f"100 == 100: {small_first == small_second}")
print(f"100 is 100: {small_first is small_second}")
print(f"1000 == 1000: {large_first == large_second}")
print(f"1000 is 1000: {large_first is large_second}")
