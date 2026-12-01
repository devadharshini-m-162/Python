from dataclasses import dataclass
from datetime import datetime


@dataclass
class Ticket:
    ticket_number: int
    user: str
    summary: str
    priority: int
    created_at: datetime
    category: str
    resolved: bool


class UnresolvedTicketIterator:
    def __init__(self, tickets: list[Ticket]) -> None:
        self.tickets: list[Ticket] = tickets
        self.index: int = 0

    def __iter__(self) -> "UnresolvedTicketIterator":
        return self

    def __next__(self) -> Ticket:
        while self.index < len(self.tickets):
            ticket: Ticket = self.tickets[self.index]
            self.index += 1
            if not ticket.resolved:
                return ticket
        raise StopIteration
