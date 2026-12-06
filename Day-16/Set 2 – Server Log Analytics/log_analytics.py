from collections.abc import Iterator
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path


@dataclass(frozen=True)
class LogRecord:
    timestamp: datetime
    service: str
    level: str
    response_ms: int
    message: str


def parse_log_line(line: str) -> LogRecord:
    parts: list[str] = line.strip().split("|")
    if len(parts) != 5:
        raise ValueError("expected five pipe-separated fields")
    timestamp: datetime = datetime.strptime(parts[0], "%Y-%m-%d %H:%M:%S")
    response_ms: int = int(parts[3])
    return LogRecord(timestamp, parts[1], parts[2], response_ms, parts[4])


def read_log_records(path: Path, malformed: list[str]) -> Iterator[LogRecord]:
    with path.open("r", encoding="utf-8") as log_file:
        for line_number, line in enumerate(log_file, start=1):
            try:
                yield parse_log_line(line)
            except ValueError as error:
                malformed.append(f"Line {line_number}: {error}")
