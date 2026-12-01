from attendance_models import AttendanceRecord, Course, Learner


def parse_attendance_line(line: str) -> AttendanceRecord | None:
    parts: list[str] = [part.strip() for part in line.strip().split("|")]
    if len(parts) != 4:
        print(f"Malformed line: {line!r} - expected four fields.")
        return None

    learner_id: str = parts[0]
    learner_name: str = parts[1]
    attendance_date: str = parts[2]
    status: str = parts[3].upper()

    if not Learner.is_valid_learner_id(learner_id):
        print(f"Malformed line: {line!r} - invalid learner ID.")
        return None
    if learner_name == "" or len(attendance_date) != 10 or status not in {"P", "A"}:
        print(f"Malformed line: {line!r} - invalid name, date, or status.")
        return None

    return AttendanceRecord(learner_id, learner_name, attendance_date, status)


lines: list[str] = [
    "L101|Asha|2024-03-01|P",
    "L102|Bala|2024-03-01|A",
    "L103|Charan|2024-03-01|P",
    "101|Divya|2024-03-01|P",
    "L104|Esha|2024-03-01|X",
    "L105|Farhan|2024-03-01",
]
records: list[AttendanceRecord] = []

print(f"{'ATTENDANCE LINE VALIDATION':^72}")
for line in lines:
    record: AttendanceRecord | None = parse_attendance_line(line)
    if record is not None:
        records.append(record)
        print(f"Valid line: {record.learner_id} for {record.learner_name}")

attendance_counts: dict[Learner, int] = {}
for record in records:
    learner: Learner = Learner(record.learner_id, record.learner_name)
    attendance_counts[learner] = attendance_counts.get(learner, 0) + (1 if record.status == "P" else 0)

courses: dict[Course, str] = {
    Course("PY101", "Python Fundamentals"): "Morning Batch",
    Course("SQL201", "SQL Essentials"): "Evening Batch",
}

sample_learner: Learner = Learner.from_dictionary({"learner_id": "L101", "name": "Asha"})
same_learner: Learner = Learner("L101", "Asha Sharma")
present_count: int = attendance_counts[same_learner]
total_days: int = 1
percentage: float = (present_count / total_days) * 100

print(f"\n{'BATCH ATTENDANCE REPORT':^72}")
print(f"{'Learner ID'.ljust(12)}{'Name'.ljust(18)}{'Present'.rjust(10)}{'Total'.rjust(8)}{'Attendance'.rjust(16)}")
print(f"{'-' * 64}")
for learner, present in sorted(attendance_counts.items(), key=lambda item: item[0].learner_id):
    rate: float = (present / total_days) * 100
    row: str = "{}{}{}{}{}".format(
        learner.learner_id.ljust(12),
        learner.name.ljust(18),
        str(present).rjust(10),
        str(total_days).rjust(8),
        f"{rate:.2f}%".rjust(16),
    )
    print(f"{row}")

print(f"\n{'DICTIONARY KEY DEMONSTRATION':^72}")
print(f"Classmethod learner: {sample_learner}")
print(f"Different name, same ID finds the same key: {present_count} present day(s)")
for course, batch in courses.items():
    print(f"{course} -> {batch}")

immutable_record: AttendanceRecord = records[0]
try:
    immutable_record.status = "A"
except Exception as error:
    print(f"\nFrozen record change blocked: {type(error).__name__}")

print(f"Learner ID valid: {Learner.is_valid_learner_id('L101')}")
print(f"Learner ID invalid: {Learner.is_valid_learner_id('101')}")
