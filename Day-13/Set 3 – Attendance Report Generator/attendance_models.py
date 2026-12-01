from dataclasses import dataclass


class Learner:
    def __init__(self, learner_id: str, name: str) -> None:
        if not self.is_valid_learner_id(learner_id):
            raise ValueError("Learner ID must start with L followed by digits.")
        self.learner_id: str = learner_id
        self.name: str = name

    @staticmethod
    def is_valid_learner_id(learner_id: str) -> bool:
        return learner_id.startswith("L") and learner_id[1:].isdigit() and len(learner_id) >= 4

    @classmethod
    def from_dictionary(cls, data: dict[str, str]) -> "Learner":
        return cls(data["learner_id"], data["name"])

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Learner):
            return NotImplemented
        return self.learner_id == other.learner_id

    def __hash__(self) -> int:
        return hash(self.learner_id)

    def __str__(self) -> str:
        return f"{self.learner_id} - {self.name}"

    def __repr__(self) -> str:
        return f"Learner(learner_id={self.learner_id!r}, name={self.name!r})"


class Course:
    def __init__(self, course_code: str, title: str) -> None:
        self.course_code: str = course_code.strip().upper()
        self.title: str = title.strip()

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Course):
            return NotImplemented
        return self.course_code == other.course_code

    def __hash__(self) -> int:
        return hash(self.course_code)

    def __str__(self) -> str:
        return f"{self.course_code} - {self.title}"

    def __repr__(self) -> str:
        return f"Course(course_code={self.course_code!r}, title={self.title!r})"


@dataclass(frozen=True)
class AttendanceRecord:
    learner_id: str
    learner_name: str
    attendance_date: str
    status: str
