import csv
from collections import Counter
from collections.abc import Iterator
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path


class PaymentError(Exception):
    pass


class ValidationError(PaymentError):
    pass


class InvalidAmountError(ValidationError):
    pass


class ReconciliationError(PaymentError):
    pass


@dataclass(frozen=True)
class Payment:
    payment_id: str
    amount: float
    payment_mode: str
    settlement_date: datetime


class PaymentFileSession:
    def __init__(self, input_path: Path, audit_path: Path) -> None:
        self.input_path: Path = input_path
        self.audit_path: Path = audit_path
        self.input_file: object | None = None
        self.audit_file: object | None = None

    def __enter__(self) -> tuple[object, object]:
        self.input_file = self.input_path.open("r", encoding="utf-8", newline="")
        self.audit_file = self.audit_path.open("w", encoding="utf-8")
        return self.input_file, self.audit_file

    def __exit__(self, exception_type: object, exception: object, traceback: object) -> bool:
        if self.input_file is not None:
            self.input_file.close()  # type: ignore[union-attr]
        if self.audit_file is not None:
            self.audit_file.close()  # type: ignore[union-attr]
        return False


def parse_payment(row: dict[str, str], line_number: int) -> Payment:
    payment_id: str = row["payment_id"]
    amount_text: str = row["amount"]
    payment_mode: str = row["payment_mode"]
    settlement_text: str = row["settlement_date"]

    try:
        amount: float = float(amount_text)
    except ValueError as error:
        raise InvalidAmountError(f"Line {line_number}: amount {amount_text!r} is not numeric") from error

    if amount <= 0:
        raise InvalidAmountError(f"Line {line_number}: amount must be greater than zero")

    settlement_date: datetime = datetime.strptime(settlement_text, "%Y-%m-%d")

    return Payment(payment_id, amount, payment_mode, settlement_date)


def read_rows(input_file: object) -> Iterator[dict[str, str]]:
    reader: csv.DictReader = csv.DictReader(input_file)  # type: ignore[arg-type]
    for row in reader:
        cleaned_row: dict[str, str] = {key: value for key, value in row.items() if key is not None and value is not None}
        yield cleaned_row
