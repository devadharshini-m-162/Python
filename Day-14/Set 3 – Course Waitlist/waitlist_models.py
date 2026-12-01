from dataclasses import dataclass
from datetime import datetime
from functools import total_ordering


@dataclass
class Registration:
    learner_id: str
    name: str
    course: str
    score: float
    is_senior: bool
    registered_at: datetime
    completed_courses: set[str]


@total_ordering
@dataclass
class RosterEntry:
    learner_id: str
    name: str
    course: str
    score: float

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, RosterEntry):
            return NotImplemented
        return (self.course, self.score, self.name.casefold()) == (other.course, other.score, other.name.casefold())

    def __lt__(self, other: "RosterEntry") -> bool:
        return (self.course, -self.score, self.name.casefold()) < (other.course, -other.score, other.name.casefold())
