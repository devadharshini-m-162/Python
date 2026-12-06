from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

from invoice_models import Invoice


UTC: ZoneInfo = ZoneInfo("UTC")
KOLKATA: ZoneInfo = ZoneInfo("Asia/Kolkata")
NEW_YORK: ZoneInfo = ZoneInfo("America/New_York")
REFERENCE_NOW: datetime = datetime(2026, 12, 6, 12, 0, tzinfo=UTC)


def due_date(invoice: Invoice) -> date:
    return (invoice.issued_at_utc + timedelta(days=30)).date()


def overdue_days(invoice: Invoice, reference_time: datetime) -> int:
    remaining_days: int = (reference_time.date() - due_date(invoice)).days
    return max(remaining_days, 0)


def next_working_day(start_date: date, holidays: set[date]) -> date:
    candidate: date = start_date + timedelta(days=1)
    while candidate.weekday() >= 5 or candidate in holidays:
        candidate += timedelta(days=1)
    return candidate


def find_invoice(invoices: list[Invoice], invoice_id: str) -> Invoice | None:
    return next((invoice for invoice in invoices if invoice.invoice_id == invoice_id), None)


invoices: list[Invoice] = [
    Invoice("INV-101", 1200.0, datetime(2026, 10, 20, 8, 0, tzinfo=UTC)),
    Invoice("INV-102", 5400.0, datetime(2026, 11, 1, 14, 30, tzinfo=UTC)),
    Invoice("INV-103", 750.0, datetime(2026, 11, 6, 9, 15, tzinfo=UTC)),
    Invoice("INV-104", 3200.0, datetime(2026, 11, 20, 18, 45, tzinfo=UTC)),
    Invoice("INV-105", 8900.0, datetime(2026, 12, 1, 23, 30, tzinfo=UTC)),
]
holidays: set[date] = {date(2026, 12, 7), date(2026, 12, 25)}
overdue_invoices: list[Invoice] = [invoice for invoice in invoices if overdue_days(invoice, REFERENCE_NOW) > 0]
sorted_overdue: list[Invoice] = sorted(
    overdue_invoices,
    key=lambda invoice: (-overdue_days(invoice, REFERENCE_NOW), -invoice.amount),
)

assert due_date(invoices[0]) == date(2026, 11, 19)
assert overdue_days(invoices[0], REFERENCE_NOW) == 17
assert next_working_day(date(2026, 12, 4), holidays) == date(2026, 12, 8)
assert find_invoice(invoices, "INV-999") is None

print(f"{'INVOICE DUE-DATE AND TIME-ZONE CASES':^94}")
print(f"{'Invoice':<10} {'Amount':>12} {'UTC Issued':<22} {'Due Date':<12} {'Overdue':>8} {'Kolkata':<22} {'New York':<22}")
print(f"{'-' * 122}")
for invoice in invoices:
    issued_kolkata: datetime = invoice.issued_at_utc.astimezone(KOLKATA)
    issued_new_york: datetime = invoice.issued_at_utc.astimezone(NEW_YORK)
    days_overdue: int = overdue_days(invoice, REFERENCE_NOW)
    print(f"{invoice.invoice_id:<10} ₹{invoice.amount:>10,.2f} {invoice.issued_at_utc:%Y-%m-%d %H:%M %Z} {due_date(invoice):%Y-%m-%d} {days_overdue:>8} {issued_kolkata:%Y-%m-%d %H:%M %Z} {issued_new_york:%Y-%m-%d %H:%M %Z}")

print(f"\n{'WORKING-DAY CASES':^94}")
for start_date in [date(2026, 12, 3), date(2026, 12, 4), date(2026, 12, 24)]:
    print(f"Next working day after {start_date:%Y-%m-%d}: {next_working_day(start_date, holidays):%Y-%m-%d}")

print(f"\n{'OVERDUE INVOICES: DAYS THEN AMOUNT':^94}")
for invoice in sorted_overdue:
    print(f"{invoice.invoice_id}: {overdue_days(invoice, REFERENCE_NOW)} day(s) overdue, ₹{invoice.amount:,.2f}")

print(f"\n{'OPTIONAL INVOICE LOOKUP':^94}")
if invoice := find_invoice(invoices, "INV-103"):
    print(f"Found invoice: {invoice.invoice_id} for ₹{invoice.amount:,.2f}")
if invoice := find_invoice(invoices, "INV-999"):
    print(f"Found invoice: {invoice.invoice_id}")
else:
    print(f"Guard clause: INV-999 was not found")
