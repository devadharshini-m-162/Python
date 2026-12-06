from collections.abc import Callable
from dataclasses import dataclass


@dataclass(frozen=True)
class StudentFee:
    student_name: str
    base_fee: float
    early_bird: bool
    sibling_count: int
    scholarship_percent: float


class DiscountRule:
    def __init__(
        self,
        name: str,
        rate_provider: Callable[[StudentFee], float],
        condition: Callable[[StudentFee], bool],
    ) -> None:
        self.name: str = name
        self.rate_provider: Callable[[StudentFee], float] = rate_provider
        self.condition: Callable[[StudentFee], bool] = condition

    def __call__(self, fee: float, student: StudentFee) -> tuple[float, str]:
        applies: bool = self.condition(student)
        if not applies:
            return fee, f"{self.name}: not applied"
        discount: float = fee * self.rate_provider(student)
        return fee - discount, f"{self.name}: -₹{discount:,.2f}"


@dataclass(frozen=True)
class CourseLabel:
    name: str
