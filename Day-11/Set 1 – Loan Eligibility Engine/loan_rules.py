def evaluate_applicant(applicant):
    if applicant['age']<21 or applicant['age']>60:
        return "Applicant is not applicable due to age restrictions."
    elif applicant['credit_score'] < 600 or applicant['credit_score'] > 900:
        return "Applicant is not applicable due to credit score restrictions."
    
def get_credit_band(credit_score: int) -> str:
    """Return a simple credit-score category."""
    band: str

    if 750 <= credit_score <= 900:
        band = "Excellent"
    elif 700 <= credit_score < 750:
        band = "Good"
    elif 650 <= credit_score < 700:
        band = "Fair"
    else:
        band = "Poor"

    return band


def get_product_and_rate(credit_band: str) -> tuple[str, float]:
    """Use match/case to choose a loan product and interest rate."""
    product: str
    interest_rate: float

    match credit_band:
        case "Excellent":
            product = "Premium Personal Loan"
            interest_rate = 8.5
        case "Good":
            product = "Personal Loan"
            interest_rate = 10.0
        case "Fair":
            product = "Basic Personal Loan"
            interest_rate = 12.5
        case _:
            product = "No Loan Product"
            interest_rate = 0.0

    return product, interest_rate


def evaluate_applicant(
    age: int,
    monthly_income: float,
    monthly_emi: float,
    credit_score: int,
    employment_type: str,
    existing_loans: int,
) -> tuple[str, str, float, str, float]:
    """Apply the loan rules and return decision details."""
    decision: str
    reason: str
    emi_ratio: float = 0.0
    credit_band: str = "Invalid"
    product: str = "No Loan Product"
    interest_rate: float = 0.0

    # Edge-case checks come before any calculation.
    if age < 0:
        decision = "Invalid"
        reason = "Age cannot be negative"
    elif monthly_income <= 0:
        decision = "Invalid"
        reason = "Income must be greater than zero"
    elif credit_score < 300 or credit_score > 900:
        decision = "Invalid"
        reason = "Credit score must be from 300 to 900"
    else:
        emi_ratio = (monthly_emi / monthly_income) * 100

        # Rule 1: age band.
        if 21 <= age <= 60:
            age_ok: bool = True
        else:
            age_ok = False

        # Rule 2: income-to-EMI ratio.
        if emi_ratio <= 30:
            emi_ok: bool = True
        elif emi_ratio <= 40:
            emi_ok = True
        else:
            emi_ok = False

        # Rule 3: credit-score band.
        credit_band = get_credit_band(credit_score)
        if credit_band == "Excellent" or credit_band == "Good":
            score_ok: bool = True
        elif credit_band == "Fair":
            score_ok = True
        else:
            score_ok = False

        # Rule 4: employment type.
        if employment_type == "Salaried":
            employment_ok: bool = True
        elif employment_type == "Self-Employed":
            employment_ok = True
        else:
            employment_ok = False

        # Rule 5: existing-loan limit.
        if existing_loans <= 2:
            loans_ok: bool = True
        else:
            loans_ok = False

        # Rule 6: final decision using nested conditions.
        if age_ok:
            if emi_ok:
                if score_ok:
                    if employment_ok:
                        if loans_ok:
                            decision = "Approved"
                            reason = "All eligibility rules passed"
                            product, interest_rate = get_product_and_rate(credit_band)
                        else:
                            decision = "Rejected"
                            reason = "Too many existing loans"
                    else:
                        decision = "Rejected"
                        reason = "Employment type is not accepted"
                else:
                    decision = "Rejected"
                    reason = "Credit score is too low"
            else:
                decision = "Rejected"
                reason = "EMI ratio is above 40 percent"
        else:
            decision = "Rejected"
            reason = "Age must be between 21 and 60"

    return decision, reason, emi_ratio, product, interest_rate
