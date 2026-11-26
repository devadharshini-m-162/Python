from insurance_rules import calculate_final_premium


def show_conversion_examples() -> None:
    """Demonstrate handled string-to-int and empty-input conversion errors."""
    examples: list[str] = ["forty", ""]
    for value in examples:
        try:
            converted_age: int = int(value)
            print(f"Converted age: {converted_age}")
        except ValueError:
            if value == "":
                print(f"Empty input handled: int('') raises ValueError, so the program continues.")
            else:
                print(f"Text input handled: int('{value}') raises ValueError, so the program continues.")


applicants: list[dict[str, str | int | float | bool]] = [
    {"name": "Anita", "age": 25, "weight": 55.0, "height": 1.65, "smoker": False, "term": 10},
    {"name": "Bharat", "age": 34, "weight": 82.0, "height": 1.72, "smoker": True, "term": 15},
    {"name": "Chitra", "age": 42, "weight": 48.0, "height": 1.68, "smoker": False, "term": 8},
    {"name": "Deepak", "age": 51, "weight": 98.0, "height": 1.70, "smoker": False, "term": 12},
    {"name": "Esha", "age": 29, "weight": 70.0, "height": 1.60, "smoker": True, "term": 20},
    {"name": "Farah", "age": 63, "weight": 60.0, "height": 1.70, "smoker": False, "term": 15},
    {"name": "Gopal", "age": 70, "weight": 88.0, "height": 1.75, "smoker": True, "term": 10},
    {"name": "Hari", "age": 72, "weight": 75.0, "height": 1.72, "smoker": False, "term": 10},
]

print(f"{'EIGHT-APPLICANT PREMIUM OUTPUT':^88}")
print(f"{'Name':<10} {'Age':>4} {'BMI':>7} {'Category':<13} {'Loading':>9} {'Premium':>14} {'Status':<12}")
print(f"{'-' * 88}")

for applicant in applicants:
    name: str = str(applicant["name"])
    age: int = int(applicant["age"])
    weight: float = float(applicant["weight"])
    height: float = float(applicant["height"])
    smoker: bool = bool(applicant["smoker"])
    term: int = int(applicant["term"])
    eligible: bool
    bmi: float
    bmi_category: str
    loading: float
    premium: float
    eligible, bmi, bmi_category, loading, premium = calculate_final_premium(age, weight, height, smoker, term)
    status: str = "Eligible" if eligible else "Ineligible"
    print(f"{name:<10} {age:>4} {bmi:>7.2f} {bmi_category:<13} {loading:>8.1f}% Rs. {premium:>9.2f} {status:<12}")

print(f"\nBatch validation mode:")
for applicant in applicants:
    name: str = str(applicant["name"])
    age: int = int(applicant["age"])
    term: int = int(applicant["term"])
    valid: bool = 18 <= age <= 70 and 1 <= term <= 30
    if not valid:
        print(f"Batch stopped: {name} is ineligible (age {age}, term {term}).")
        break
else:
    print(f"All applicants are valid in batch-validation mode.")

print(f"\nType conversion examples:")
show_conversion_examples()
