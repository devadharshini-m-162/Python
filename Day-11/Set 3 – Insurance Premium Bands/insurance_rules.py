def calculate_bmi(weight_kg: float, height_m: float) -> float:
    """Calculate BMI from kilograms and metres."""
    bmi: float = weight_kg / (height_m ** 2)
    return bmi


def classify_bmi_and_loading(bmi: float, smoker: bool) -> tuple[str, float]:
    """Use nested if statements to classify BMI and select loading."""
    bmi_category: str
    loading_percent: float

    if bmi < 18.5:
        bmi_category = "Underweight"
        if smoker:
            loading_percent = 15.0
        else:
            loading_percent = 5.0
    elif bmi < 25:
        bmi_category = "Normal"
        if smoker:
            loading_percent = 20.0
        else:
            loading_percent = 0.0
    elif bmi < 30:
        bmi_category = "Overweight"
        if smoker:
            loading_percent = 30.0
        else:
            loading_percent = 10.0
    else:
        bmi_category = "Obese"
        if smoker:
            loading_percent = 45.0
        else:
            loading_percent = 25.0

    return bmi_category, loading_percent


def get_base_premium(age: int, policy_term: int) -> float:
    """Use match/case guards for age bands and policy terms."""
    base_premium: float

    match age, policy_term:
        case applicant_age, term if 18 <= applicant_age <= 30 and 1 <= term <= 10:
            base_premium = 5000.0
        case applicant_age, term if 18 <= applicant_age <= 30 and 11 <= term <= 30:
            base_premium = 6500.0
        case applicant_age, term if 31 <= applicant_age <= 45 and 1 <= term <= 10:
            base_premium = 7000.0
        case applicant_age, term if 31 <= applicant_age <= 45 and 11 <= term <= 30:
            base_premium = 8500.0
        case applicant_age, term if 46 <= applicant_age <= 60 and 1 <= term <= 10:
            base_premium = 10000.0
        case applicant_age, term if 46 <= applicant_age <= 60 and 11 <= term <= 30:
            base_premium = 12000.0
        case applicant_age, term if 61 <= applicant_age <= 70 and 1 <= term <= 20:
            base_premium = 16000.0
        case _:
            base_premium = 0.0

    return base_premium


def calculate_final_premium(
    age: int, weight_kg: float, height_m: float, smoker: bool, policy_term: int
) -> tuple[bool, float, str, float, float]:
    """Return eligibility, BMI, category, loading, and the final premium."""
    eligible: bool = 18 <= age <= 70 and 1 <= policy_term <= 30 and height_m > 0 and weight_kg > 0
    bmi: float = 0.0
    bmi_category: str = "Invalid"
    loading_percent: float = 0.0
    final_premium: float = 0.0

    if eligible:
        bmi = calculate_bmi(weight_kg, height_m)
        bmi_category, loading_percent = classify_bmi_and_loading(bmi, smoker)
        base_premium: float = get_base_premium(age, policy_term)

        # `and` is evaluated before `or`; parentheses make this discount rule easy to read.
        discount_allowed: bool = (not smoker and bmi_category == "Normal") or policy_term >= 20
        discount: float = base_premium * 0.05 if discount_allowed else 0.0
        smoker_charge: float = base_premium * 0.20 if smoker else 0.0

        # Parentheses calculate the percentage loading before it is added to the base premium.
        final_premium = base_premium + (base_premium * loading_percent / 100) + smoker_charge - discount

    return eligible, bmi, bmi_category, loading_percent, final_premium
