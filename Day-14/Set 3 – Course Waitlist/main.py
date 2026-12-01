import heapq
from datetime import datetime, timedelta
from typing import Iterator

from waitlist_models import Registration, RosterEntry


MANDATORY_PREREQUISITES: frozenset[str] = frozenset({"PY101", "DB101"})


def eligible_for_promotion(registration: Registration) -> bool:
    return MANDATORY_PREREQUISITES.issubset(registration.completed_courses)


def batch_iterator(entries: list[RosterEntry], batch_size: int) -> Iterator[list[RosterEntry]]:
    for start in range(0, len(entries), batch_size):
        yield entries[start : start + batch_size]


def format_registration(registration: Registration) -> str:
    senior: str = "Senior" if registration.is_senior else "Regular"
    return f"{registration.learner_id:<5} {registration.name:<10} {registration.course:<8} {registration.score:>6.1f} {senior:<8} {registration.registered_at:%H:%M}"


base_time: datetime = datetime(2026, 12, 1, 9, 0)
registrations: list[Registration] = [
    Registration("L101", "Asha", "PY201", 88.0, False, base_time + timedelta(minutes=0), {"PY101", "DB101"}),
    Registration("L102", "Bala", "PY201", 91.0, True, base_time + timedelta(minutes=5), {"PY101", "DB101"}),
    Registration("L103", "Charan", "SQL201", 85.0, False, base_time + timedelta(minutes=10), {"PY101", "DB101"}),
    Registration("L104", "Divya", "PY201", 96.0, True, base_time + timedelta(minutes=15), {"PY101", "DB101"}),
    Registration("L105", "Esha", "SQL201", 89.0, False, base_time + timedelta(minutes=20), {"PY101"}),
    Registration("L106", "Farhan", "SQL201", 77.0, True, base_time + timedelta(minutes=25), {"PY101", "DB101"}),
    Registration("L107", "Gita", "PY201", 84.0, False, base_time + timedelta(minutes=30), {"PY101", "DB101"}),
    Registration("L102", "Bala", "PY201", 91.0, True, base_time + timedelta(minutes=35), {"PY101", "DB101"}),
    Registration("L108", "Hari", "SQL201", 93.0, True, base_time + timedelta(minutes=40), {"PY101", "DB101"}),
    Registration("L109", "Indu", "PY201", 90.0, False, base_time + timedelta(minutes=45), {"PY101", "DB101"}),
    Registration("L103", "Charan", "SQL201", 85.0, False, base_time + timedelta(minutes=50), {"PY101", "DB101"}),
    Registration("L110", "Jai", "SQL201", 81.0, False, base_time + timedelta(minutes=55), {"PY101", "DB101"}),
]

seen_registrations: set[tuple[str, str]] = set()
unique_registrations: list[Registration] = []
for registration in registrations:
    registration_key: tuple[str, str] = (registration.learner_id, registration.course)
    if registration_key not in seen_registrations:
        seen_registrations.add(registration_key)
        unique_registrations.append(registration)

removed_count: int = len(registrations) - len(unique_registrations)
waitlist: list[tuple[int, datetime, str, Registration]] = []
for registration in unique_registrations:
    if eligible_for_promotion(registration):
        senior_rank: int = 0 if registration.is_senior else 1
        heapq.heappush(waitlist, (senior_rank, registration.registered_at, registration.learner_id, registration))

promoted: list[Registration] = []
while waitlist:
    _, _, _, registration = heapq.heappop(waitlist)
    promoted.append(registration)

roster: list[RosterEntry] = [
    RosterEntry(registration.learner_id, registration.name, registration.course, registration.score)
    for registration in promoted
]
key_sorted_roster: list[RosterEntry] = sorted(roster, key=lambda entry: (entry.course, -entry.score, entry.name.casefold()))
comparison_sorted_roster: list[RosterEntry] = sorted(roster)

print(f"{'ORIGINAL REGISTRATIONS':^62}")
print(f"{'ID':<5} {'Name':<10} {'Course':<8} {'Score':>6} {'Level':<8} {'Time':<5}")
print(f"{'-' * 52}")
for registration in registrations:
    print(f"{format_registration(registration)}")

print(f"\nDuplicate registrations removed: {removed_count}")
print(f"Prerequisites: {sorted(MANDATORY_PREREQUISITES)}")
for registration in unique_registrations:
    print(f"{registration.learner_id} eligible: {eligible_for_promotion(registration)}")

print(f"\n{'WAITLIST PROMOTION ORDER':^62}")
for position, registration in enumerate(promoted, start=1):
    print(f"{position:>2}. {format_registration(registration)}")

print(f"\n{'FINAL ROSTER: KEY FUNCTION':^62}")
for entry in key_sorted_roster:
    print(f"{entry.course:<8} {entry.score:>6.1f} {entry.name:<10} {entry.learner_id}")

print(f"\n{'FINAL ROSTER: TOTAL_ORDERING':^62}")
for entry in comparison_sorted_roster:
    print(f"{entry.course:<8} {entry.score:>6.1f} {entry.name:<10} {entry.learner_id}")

print(f"\n{'GENERATOR BATCHES: 3 LEARNERS EACH':^62}")
for batch_number, batch in enumerate(batch_iterator(key_sorted_roster, 3), start=1):
    names: str = ", ".join(entry.name for entry in batch)
    print(f"Batch {batch_number}: {names}")
