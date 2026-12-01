import io
import time
from collections.abc import Callable

from invoice_models import DeliveryNote, Invoice, InvoiceLine, Printable, TAX_RATE


def create_line_text(line: InvoiceLine) -> str:
    return f"{line.item_code:<10} {line.description:<24} {line.quantity:>8,} ₹{line.unit_price:>12,.2f} ₹{line.line_total:>14,.2f}\n"


def build_with_plus_equals(lines: list[InvoiceLine]) -> str:
    invoice_text: str = ""
    for line in lines:
        invoice_text += create_line_text(line)
    return invoice_text


def build_with_join(lines: list[InvoiceLine]) -> str:
    line_texts: list[str] = [create_line_text(line) for line in lines]
    return "".join(line_texts)


def build_with_string_io(lines: list[InvoiceLine]) -> str:
    buffer: io.StringIO = io.StringIO()
    for line in lines:
        buffer.write(create_line_text(line))
    return buffer.getvalue()


def timed_build(
    method_name: str, builder: Callable[[list[InvoiceLine]], str], lines: list[InvoiceLine]
) -> tuple[str, float, int]:
    start_time: float = time.perf_counter()
    output: str = builder(lines)
    elapsed_ms: float = (time.perf_counter() - start_time) * 1000
    return method_name, elapsed_ms, len(output)


invoice_lines: list[InvoiceLine] = [
    InvoiceLine(f"ITEM-{number:04d}", f"Office supply item {number}", (number % 5) + 1, 125.50 + number)
    for number in range(1, 1001)
]
invoice: Invoice = Invoice("INV-2026-001", "Aster Enterprises", invoice_lines)

plus_result: tuple[str, float, int] = timed_build("+=", build_with_plus_equals, invoice_lines)
join_result: tuple[str, float, int] = timed_build("''.join()", build_with_join, invoice_lines)
string_io_result: tuple[str, float, int] = timed_build("io.StringIO", build_with_string_io, invoice_lines)

sample_lines: str = build_with_join(invoice_lines[:5])
template: str = f"""
{'INVOICE':^76}
Invoice number : {invoice.invoice_number}
Customer       : {invoice.customer_name}
{'-' * 76}
{'Code':<10} {'Description':<24} {'Quantity':>8} {'Unit Price':>14} {'Line Total':>16}
{'-' * 76}
{sample_lines}{'-' * 76}
{'Subtotal':>59} ₹{invoice.subtotal():>14,.2f}
{'Tax (' + f'{TAX_RATE:.0%}' + ')':>59} ₹{invoice.tax_amount():>14,.2f}
{'Total':>59} ₹{invoice.total():>14,.2f}
"""

print(f"{template}")
print(f"{'STRING-BUILDING TIMING FOR 1,000 LINES':^76}")
print(f"{'Method':<16} {'Time (ms)':>14} {'Characters':>16}")
print(f"{'-' * 48}")
for result in [plus_result, join_result, string_io_result]:
    method: str = result[0]
    elapsed: float = result[1]
    character_count: int = result[2]
    print(f"{method:<16} {elapsed:>14.3f} {character_count:>16,}")

print(f"\n{'STR AND REPR':^76}")
print(f"str(invoice): {invoice}")
print(f"repr(invoice): {invoice!r}")
print(f"str(first line): {invoice_lines[0]}")
print(f"repr(first line): {invoice_lines[0]!r}")

documents: list[Printable] = [invoice, DeliveryNote("DN-1001", "Chennai Warehouse")]
print(f"\n{'PROTOCOL PRINTABLE':^76}")
for document in documents:
    print(f"{document.print_document()}")
