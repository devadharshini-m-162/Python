from collections.abc import Callable
from functools import reduce

from fee_models import CourseLabel, DiscountRule, StudentFee


def apply_discounts_procedural(student: StudentFee) -> float:
    fee: float = student.base_fee
    if student.early_bird:
        fee -= fee * 0.10
    if student.sibling_count >= 1:
        fee -= fee * 0.05
    if student.scholarship_percent > 0:
        fee -= fee * (student.scholarship_percent / 100)
    return fee


def apply_discounts_refactored(student: StudentFee, rules: list[DiscountRule]) -> float:
    final_fee: float = reduce(lambda current_fee, rule: rule(current_fee, student)[0], rules, student.base_fee)
    return final_fee


def scholarship_students_procedural(students: list[StudentFee]) -> list[str]:
    student_names: list[str] = []
    for student in students:
        if student.scholarship_percent > 0:
            student_names.append(student.student_name)
    return student_names


scholarship_students_refactored: Callable[[list[StudentFee]], list[str]] = (
    lambda students: [student.student_name for student in students if student.scholarship_percent > 0]
)


class StudentNameFormatter:
    def sort_key(self, student: StudentFee) -> str:
        return student.student_name.casefold()


early_bird_rule: DiscountRule = DiscountRule("Early bird", lambda student: 0.10, lambda student: student.early_bird)
sibling_rule: DiscountRule = DiscountRule("Sibling", lambda student: 0.05, lambda student: student.sibling_count >= 1)
scholarship_rule: DiscountRule = DiscountRule("Scholarship", lambda student: student.scholarship_percent / 100, lambda student: student.scholarship_percent > 0)
rules: list[DiscountRule] = [early_bird_rule, sibling_rule, scholarship_rule]

students: list[StudentFee] = [
    StudentFee("Anita", 50000.0, True, 1, 20.0),
    StudentFee("Bala", 50000.0, False, 0, 0.0),
    StudentFee("Charan", 50000.0, True, 0, 10.0),
    StudentFee("Divya", 50000.0, False, 2, 25.0),
]
formatter: StudentNameFormatter = StudentNameFormatter()
ordered_students: list[StudentFee] = sorted(students, key=formatter.sort_key)
course_labels: list[CourseLabel] = list(map(CourseLabel, ["Mathematics", "Science", "English"]))
dispatch: dict[str, Callable[[StudentFee], float]] = {
    "procedural": apply_discounts_procedural,
    "refactored": lambda student: apply_discounts_refactored(student, rules),
}

assert dispatch["procedural"](students[0]) == dispatch["refactored"](students[0])
assert dispatch["procedural"](students[1]) == dispatch["refactored"](students[1])
assert dispatch["procedural"](students[2]) == dispatch["refactored"](students[2])
assert dispatch["procedural"](students[3]) == dispatch["refactored"](students[3])
assert scholarship_students_procedural(students) == scholarship_students_refactored(students)

late_binding_functions: list[Callable[[], int]] = [lambda: number for number in range(3)]
fixed_binding_functions: list[Callable[[], int]] = [lambda number=number: number for number in range(3)]

print(f"{'FEE AND DISCOUNT ENGINE':^74}")
print(f"{'Student':<12} {'Base Fee':>14} {'Final Fee':>14} {'Applied in Order'}")
print(f"{'-' * 74}")
for student in ordered_students:
    fee: float = student.base_fee
    steps: list[str] = []
    for rule in rules:
        fee, step = rule(fee, student)
        steps.append(step)
    print(f"{student.student_name:<12} ₹{student.base_fee:>12,.2f} ₹{fee:>12,.2f} {'; '.join(steps)}")

print(f"\n{'PROCEDURAL AND REFACTORED COMPARISON':^74}")
for student in students:
    original_fee: float = dispatch["procedural"](student)
    refactored_fee: float = dispatch["refactored"](student)
    print(f"{student.student_name:<12} Original: ₹{original_fee:>10,.2f} Refactored: ₹{refactored_fee:>10,.2f}")
print(f"Scholarship students with loop: {scholarship_students_procedural(students)}")
print(f"Scholarship students with comprehension: {scholarship_students_refactored(students)}")

print(f"\n{'BOUND METHODS, CONSTRUCTORS, AND DISPATCH':^74}")
print(f"Sorted with bound method: {', '.join(student.student_name for student in ordered_students)}")
print(f"Constructors passed to map: {', '.join(label.name for label in course_labels)}")
print(f"Dispatch result for Anita: ₹{dispatch['refactored'](students[0]):,.2f}")

print(f"\n{'CLOSURE LATE BINDING':^74}")
print(f"Late-binding values: {[function() for function in late_binding_functions]}")
print(f"Fixed values: {[function() for function in fixed_binding_functions]}")
