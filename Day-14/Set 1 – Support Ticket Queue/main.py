import heapq
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from operator import attrgetter

from ticket_models import Ticket, UnresolvedTicketIterator


def format_ticket(ticket: Ticket) -> str:
    status: str = "Resolved" if ticket.resolved else "Open"
    return f"#{ticket.ticket_number:03d} | P{ticket.priority} | {ticket.created_at:%Y-%m-%d %H:%M} | {ticket.user:<7} | {ticket.category:<10} | {status:<8} | {ticket.summary}"


def keep_earliest_tickets(tickets: list[Ticket]) -> list[Ticket]:
    seen_keys: set[tuple[str, str]] = set()
    earliest_first: list[Ticket] = sorted(tickets, key=attrgetter("created_at", "ticket_number"))
    unique_tickets: list[Ticket] = []

    for ticket in earliest_first:
        duplicate_key: tuple[str, str] = (ticket.user.casefold(), ticket.summary.casefold())
        if duplicate_key not in seen_keys:
            seen_keys.add(duplicate_key)
            unique_tickets.append(ticket)

    return unique_tickets


base_time: datetime = datetime(2026, 12, 1, 9, 0)
ticket_data: list[tuple[str, str, int, int, str, bool]] = [
    ("Asha", "Cannot reset password", 3, 0, "Access", False),
    ("Bala", "Printer not responding", 2, 5, "Hardware", False),
    ("Charan", "VPN connection failed", 4, 10, "Network", False),
    ("Divya", "Update billing address", 1, 15, "Account", True),
    ("Esha", "Email delivery delayed", 3, 20, "Email", False),
    ("Farhan", "Laptop battery issue", 2, 25, "Hardware", True),
    ("Gita", "Cannot reset password", 3, 30, "Access", False),
    ("Hari", "VPN connection failed", 4, 35, "Network", False),
    ("Indu", "Software installation request", 1, 40, "Software", False),
    ("Jai", "Database report error", 5, 45, "Database", False),
    ("Asha", "Cannot reset password", 3, 50, "Access", False),
    ("Bala", "Printer not responding", 2, 55, "Hardware", True),
    ("Charan", "New monitor request", 1, 60, "Hardware", False),
    ("Divya", "Email delivery delayed", 3, 65, "Email", False),
    ("Esha", "Account locked", 4, 70, "Access", False),
    ("Farhan", "VPN connection failed", 4, 75, "Network", True),
    ("Gita", "Database report error", 5, 80, "Database", False),
    ("Hari", "Software installation request", 1, 85, "Software", False),
    ("Indu", "Laptop battery issue", 2, 90, "Hardware", False),
    ("Jai", "Account locked", 4, 95, "Access", True),
    ("Asha", "New monitor request", 1, 100, "Hardware", False),
    ("Bala", "Update billing address", 1, 105, "Account", False),
    ("Charan", "Email delivery delayed", 3, 110, "Email", True),
    ("Divya", "Printer not responding", 2, 115, "Hardware", False),
    ("Esha", "Cannot reset password", 3, 120, "Access", False),
    ("Farhan", "Database report error", 5, 125, "Database", False),
    ("Gita", "VPN connection failed", 4, 130, "Network", True),
    ("Hari", "Laptop battery issue", 2, 135, "Hardware", False),
    ("Indu", "Software installation request", 1, 140, "Software", False),
    ("Jai", "Account locked", 4, 145, "Access", False),
]
tickets: list[Ticket] = [
    Ticket(number, user, summary, priority, base_time + timedelta(minutes=minutes), category, resolved)
    for number, (user, summary, priority, minutes, category, resolved) in enumerate(ticket_data, start=1)
]
unique_tickets: list[Ticket] = keep_earliest_tickets(tickets)

print(f"{'ORIGINAL TICKETS: 30 RECORDS':^112}")
for ticket in tickets:
    print(f"{format_ticket(ticket)}")

print(f"\n{'DUPLICATE REMOVAL: EARLIEST TICKET KEPT':^112}")
print(f"Tickets before: {len(tickets)}")
print(f"Tickets after: {len(unique_tickets)}")
for ticket in unique_tickets:
    print(f"{format_ticket(ticket)}")

sorted_tickets: list[Ticket] = sorted(
    unique_tickets,
    key=lambda ticket: (-ticket.priority, *attrgetter("created_at", "ticket_number")(ticket)),
)
print(f"\n{'SORTED: PRIORITY DESCENDING, CREATED TIME, TICKET NUMBER':^112}")
for ticket in sorted_tickets:
    print(f"{format_ticket(ticket)}")

work_queue: list[tuple[int, datetime, int, Ticket]] = []
for ticket in unique_tickets:
    heapq.heappush(work_queue, (-ticket.priority, ticket.created_at, ticket.ticket_number, ticket))

print(f"\n{'HEAP WORK QUEUE: NEXT TICKET FIRST':^112}")
while work_queue:
    _, _, _, next_ticket = heapq.heappop(work_queue)
    print(f"{format_ticket(next_ticket)}")

category_counts: Counter[str] = Counter(ticket.category for ticket in unique_tickets)
tickets_by_user: defaultdict[str, list[Ticket]] = defaultdict(list)
for ticket in unique_tickets:
    tickets_by_user[ticket.user].append(ticket)

print(f"\n{'REPORTS WITH COUNTER AND DEFAULTDICT':^112}")
for category, count in sorted(category_counts.items()):
    print(f"Category {category:<10}: {count} ticket(s)")
for user, user_tickets in sorted(tickets_by_user.items()):
    print(f"User {user:<7}: {len(user_tickets)} ticket(s)")

print(f"\n{'CUSTOM ITERATOR: UNRESOLVED TICKETS ONLY':^112}")
for ticket in UnresolvedTicketIterator(unique_tickets):
    print(f"{format_ticket(ticket)}")
