from dataclasses import dataclass
from typing import Final, Protocol


TAX_RATE: Final[float] = 0.18


class Printable(Protocol):
    def print_document(self) -> str:
        pass


@dataclass
class InvoiceLine:
    item_code: str
    description: str
    quantity: int
    unit_price: float

    @property
    def line_total(self) -> float:
        return self.quantity * self.unit_price

    def __str__(self) -> str:
        return f"{self.description} x {self.quantity} = ₹{self.line_total:,.2f}"

    def __repr__(self) -> str:
        return f"InvoiceLine(item_code={self.item_code!r}, quantity={self.quantity!r}, unit_price={self.unit_price!r})"


class Invoice:
    def __init__(self, invoice_number: str, customer_name: str, lines: list[InvoiceLine]) -> None:
        self.invoice_number: str = invoice_number
        self.customer_name: str = customer_name
        self.lines: list[InvoiceLine] = lines

    def subtotal(self) -> float:
        return sum(line.line_total for line in self.lines)

    def tax_amount(self) -> float:
        return self.subtotal() * TAX_RATE

    def total(self) -> float:
        return self.subtotal() + self.tax_amount()

    def __str__(self) -> str:
        return f"Invoice {self.invoice_number} for {self.customer_name}: ₹{self.total():,.2f}"

    def __repr__(self) -> str:
        return f"Invoice(invoice_number={self.invoice_number!r}, customer_name={self.customer_name!r}, line_count={len(self.lines)!r})"

    def print_document(self) -> str:
        return str(self)


class DeliveryNote:
    def __init__(self, note_number: str, destination: str) -> None:
        self.note_number: str = note_number
        self.destination: str = destination

    def print_document(self) -> str:
        return f"Delivery note {self.note_number} for {self.destination}"
