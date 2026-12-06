from collections import Counter
from pathlib import Path

from payment_ingestion import InvalidAmountError, Payment, PaymentError, PaymentFileSession, ReconciliationError, ValidationError, parse_payment, read_rows


base_path: Path = Path(__file__).parent
input_path: Path = base_path / "payments.csv"
audit_path: Path = base_path / "audit_log.txt"
report_path: Path = base_path / "error_summary_report.txt"
payments: list[Payment] = []
failures: list[str] = []

with PaymentFileSession(input_path, audit_path) as (input_file, audit_file):
    for line_number, row in enumerate(read_rows(input_file), start=2):
        try:
            payment: Payment = parse_payment(row, line_number)
            payments.append(payment)
            audit_file.write(f"ACCEPTED {payment.payment_id} ₹{payment.amount:.2f}\n")
        except InvalidAmountError as error:
            failures.append(f"InvalidAmountError: {error}")
            audit_file.write(f"REJECTED {error}\n")
        except ValidationError as error:
            failures.append(f"ValidationError: {error}")
            audit_file.write(f"REJECTED {error}\n")
        except ValueError as error:
            failures.append(f"ValueError: Line {line_number}: {error}")
            audit_file.write(f"REJECTED Line {line_number}: {error}\n")
        except KeyError as error:
            failures.append(f"KeyError: Line {line_number}: missing column {error.args[0]}")
            audit_file.write(f"REJECTED Line {line_number}: missing column {error.args[0]}\n")
        except PaymentError as error:
            failures.append(f"PaymentError: {error}")
            audit_file.write(f"REJECTED {error}\n")
        else:
            continue
        finally:
            pass

try:
    if len(payments) != 195:
        raise ReconciliationError(f"Expected 195 valid payments, found {len(payments)}")
except ReconciliationError as error:
    failures.append(f"ReconciliationError: {error}")

failure_types: Counter[str] = Counter(failure.split(":", maxsplit=1)[0] for failure in failures)
amount_by_mode: dict[str, float] = {
    mode: sum(payment.amount for payment in payments if payment.payment_mode == mode)
    for mode in sorted({payment.payment_mode for payment in payments})
}

with report_path.open("w", encoding="utf-8") as report_file:
    report_file.write(f"PAYMENT FILE INGESTION REPORT\n")
    report_file.write(f"Rows accepted: {len(payments)}\n")
    report_file.write(f"Rows rejected: {len(failures)}\n")
    report_file.write(f"Failures by error type:\n")
    for error_type, count in sorted(failure_types.items()):
        report_file.write(f"{error_type}: {count}\n")
    report_file.write(f"Total amount by payment mode:\n")
    for mode, amount in amount_by_mode.items():
        report_file.write(f"{mode}: ₹{amount:,.2f}\n")

print(f"Payments accepted: {len(payments)}")
print(f"Payments rejected: {len(failures)}")
for error_type, count in sorted(failure_types.items()):
    print(f"{error_type}: {count}")
for mode, amount in amount_by_mode.items():
    print(f"{mode}: ₹{amount:,.2f}")
