import pytest

from loan_rules_testable import Applicant, LoanInputError, credit_band, evaluate


@pytest.fixture(scope="module")
def valid_applicant() -> Applicant:
    return Applicant("Asha", 30, 50000.0, 10000.0, 780, "Salaried", 1)


@pytest.fixture
def applicant_factory() -> dict[str, object]:
    return {"name": "Test", "age": 30, "monthly_income": 50000.0, "monthly_emi": 10000.0, "credit_score": 780, "employment_type": "Salaried", "existing_loans": 1}


@pytest.mark.smoke
def test_valid_applicant_is_approved(valid_applicant: Applicant) -> None:
    assert evaluate(valid_applicant) == "Approved"


@pytest.mark.parametrize("score, expected", [(300, "Poor"), (649, "Poor"), (650, "Fair"), (699, "Fair"), (700, "Good"), (749, "Good"), (750, "Excellent"), (900, "Excellent")])
@pytest.mark.regression
def test_credit_score_bands(score: int, expected: str) -> None:
    assert credit_band(score) == expected


@pytest.mark.parametrize("age, expected", [(20, "Rejected: age"), (21, "Approved"), (60, "Approved"), (61, "Rejected: age")])
def test_age_boundaries(applicant_factory: dict[str, object], age: int, expected: str) -> None:
    applicant_factory["age"] = age
    assert evaluate(Applicant(**applicant_factory)) == expected


def test_emi_ratio_at_limit_is_allowed(applicant_factory: dict[str, object]) -> None:
    applicant_factory["monthly_emi"] = 20000.0
    assert evaluate(Applicant(**applicant_factory)) == "Approved"


def test_emi_ratio_above_limit_is_rejected(applicant_factory: dict[str, object]) -> None:
    applicant_factory["monthly_emi"] = 20001.0
    assert evaluate(Applicant(**applicant_factory)) == "Rejected: EMI ratio"


def test_invalid_score_raises() -> None:
    with pytest.raises(LoanInputError):
        credit_band(901)


def test_zero_income_raises(applicant_factory: dict[str, object]) -> None:
    applicant_factory["monthly_income"] = 0.0
    with pytest.raises(LoanInputError):
        evaluate(Applicant(**applicant_factory))


def test_negative_age_raises(applicant_factory: dict[str, object]) -> None:
    applicant_factory["age"] = -1
    with pytest.raises(LoanInputError):
        evaluate(Applicant(**applicant_factory))


def test_unknown_employment_rejected(applicant_factory: dict[str, object]) -> None:
    applicant_factory["employment_type"] = "Contract"
    assert evaluate(Applicant(**applicant_factory)) == "Rejected: employment"


def test_existing_loan_limit_rejected(applicant_factory: dict[str, object]) -> None:
    applicant_factory["existing_loans"] = 3
    assert evaluate(Applicant(**applicant_factory)) == "Rejected: existing loans"


@pytest.mark.skipif(__import__("sys").platform == "win32", reason="Linux-focused exercise")
def test_linux_only_marker() -> None:
    assert True
