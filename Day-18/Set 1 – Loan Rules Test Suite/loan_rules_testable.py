from dataclasses import dataclass


class LoanInputError(ValueError):
    pass


@dataclass(frozen=True)
class Applicant:
    name: str
    age: int
    monthly_income: float
    monthly_emi: float
    credit_score: int
    employment_type: str
    existing_loans: int


def credit_band(score: int) -> str:
    if score < 300 or score > 900:
        raise LoanInputError("Credit score must be from 300 to 900")
    if score >= 750:
        return "Excellent"
    if score >= 700:
        return "Good"
    if score >= 650:
        return "Fair"
    return "Poor"


def evaluate(applicant: Applicant) -> str:
    if applicant.age < 0 or applicant.monthly_income <= 0:
        raise LoanInputError("Age and income must be valid")
    if not 21 <= applicant.age <= 60:
        return "Rejected: age"
    emi_ratio: float = applicant.monthly_emi / applicant.monthly_income
    if emi_ratio > 0.40:
        return "Rejected: EMI ratio"
    if credit_band(applicant.credit_score) == "Poor":
        return "Rejected: credit score"
    if applicant.employment_type not in {"Salaried", "Self-Employed"}:
        return "Rejected: employment"
    if applicant.existing_loans > 2:
        return "Rejected: existing loans"
    return "Approved"
