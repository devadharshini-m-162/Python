from collections import defaultdict
from functools import reduce
from itertools import chain, groupby, islice
from pathlib import Path

from log_analytics import LogRecord, read_log_records


base_path: Path = Path(__file__).parent
malformed_lines: list[str] = []
records: list[LogRecord] = list(read_log_records(base_path / "sample.log", malformed_lines))
errors: list[LogRecord] = [record for record in records if record.level == "ERROR"]
errors_by_hour: dict[str, int] = {
    hour.strftime("%Y-%m-%d %H:00"): len(list(group))
    for hour, group in groupby(sorted(errors, key=lambda record: record.timestamp.replace(minute=0, second=0)), key=lambda record: record.timestamp.replace(minute=0, second=0))
}
first_ten_errors: list[LogRecord] = list(islice(chain(errors, errors), 10))
errors_by_service: defaultdict[str, list[LogRecord]] = defaultdict(list)
for error in errors:
    errors_by_service[error.service].append(error)
average_response_by_service: dict[str, float] = {
    service: sum(record.response_ms for record in service_records) / len(service_records)
    for service, service_records in defaultdict(list, {service: [record for record in records if record.service == service] for service in {record.service for record in records}}).items()
}
max_with_reduce: int = reduce(lambda maximum, record: max(maximum, record.response_ms), records, 0)
max_with_builtin: int = max(record.response_ms for record in records)

large_records: list[LogRecord] = list(islice((record for _ in range(5000) for record in records), 100000))
comprehension_errors: list[LogRecord] = [record for record in large_records if record.level == "ERROR"]
loop_errors: list[LogRecord] = []
for record in large_records:
    if record.level == "ERROR":
        loop_errors.append(record)

print(f"{'SERVER LOG ANALYTICS':^72}")
print(f"Records parsed: {len(records)}")
print(f"Malformed lines skipped: {len(malformed_lines)}")
for message in malformed_lines:
    print(f"{message}")

print(f"\n{'ERROR COUNTS BY HOUR':^72}")
for hour, count in errors_by_hour.items():
    print(f"{hour}: {count} error(s)")

print(f"\n{'FIRST 10 ERRORS WITH CHAIN AND ISLICE':^72}")
for record in first_ten_errors:
    print(f"{record.timestamp:%H:%M:%S} {record.service:<10} {record.response_ms:>4} ms {record.message}")

print(f"\n{'ERRORS BY SERVICE':^72}")
for service, service_errors in sorted(errors_by_service.items()):
    print(f"{service}: {len(service_errors)} error(s)")

print(f"\n{'AVERAGE RESPONSE TIME BY SERVICE':^72}")
for service, average in sorted(average_response_by_service.items()):
    print(f"{service}: {average:.2f} ms")
print(f"Maximum response with reduce: {max_with_reduce} ms")
print(f"Maximum response with max(): {max_with_builtin} ms")

print(f"\n{'100,000-LINE COMPARISON':^72}")
print(f"Comprehension error count: {len(comprehension_errors)}")
print(f"Explicit loop error count: {len(loop_errors)}")
