# Collection Choices

- `dict[str, Product]` stores inventory by SKU, making lookup, add, update, and remove operations direct.
- `deque(maxlen=10)` keeps only the ten newest stock movements without manual trimming.
- Tuple keys sort products by category, descending quantity, and name in one expression.
- `Repository[T]` uses `Generic` and `TypeVar` so one repository design works for both products and suppliers.

`==` compares values, while `is` compares object identity. CPython commonly caches small integers, so `100 is 100` can be true. Object-identity behaviour must not be used for numeric value comparisons; use `==` instead.
