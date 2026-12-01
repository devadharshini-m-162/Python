from collections.abc import Callable, Iterator
from dataclasses import dataclass
from functools import total_ordering
from typing import Generic, TypeVar


@total_ordering
@dataclass
class Product:
    sku: str
    name: str
    category: str
    quantity: int
    reorder_level: int

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Product):
            return NotImplemented
        return self.sku == other.sku

    def __lt__(self, other: "Product") -> bool:
        return (self.name.casefold(), self.sku) < (other.name.casefold(), other.sku)


@dataclass
class Supplier:
    supplier_id: str
    name: str
    city: str


T = TypeVar("T")


class Repository(Generic[T]):
    def __init__(self, key_function: Callable[[T], str]) -> None:
        self.items: dict[str, T] = {}
        self.key_function: Callable[[T], str] = key_function

    def add(self, item: T) -> None:
        item_key: str = self.key_function(item)
        self.items[item_key] = item

    def get(self, item_key: str) -> T | None:
        return self.items.get(item_key)

    def remove(self, item_key: str) -> T | None:
        return self.items.pop(item_key, None)

    def all(self) -> Iterator[T]:
        return iter(self.items.values())
