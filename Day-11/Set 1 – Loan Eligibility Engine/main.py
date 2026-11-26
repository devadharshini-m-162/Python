from loan_rules import evaluate_applicant


applicants: list[dict[str, str | int | float]] = [
    {"name": "Asha", "age": 28, "income": 50000.0, "emi": 10000.0, "score": 780, "employment": "Salaried", "loans": 1},
    {"name": "Bala", "age": 35, "income": 40000.0, "emi": 18000.0, "score": 720, "employment": "Self-Employed", "loans": 0},
    {"name": "Charan", "age": 19, "income": 30000.0, "emi": 5000.0, "score": 760, "employment": "Salaried", "loans": 0},
    {"name": "Divya", "age": 42, "income": 60000.0, "emi": 10000.0, "score": 680, "employment": "Salaried", "loans": 2},
    {"name": "Esha", "age": -4, "income": 45000.0, "emi": 5000.0, "score": 740, "employment": "Salaried", "loans": 1},
    {"name": "Farhan", "age": 30, "income": 0.0, "emi": 0.0, "score": 710, "employment": "Salaried", "loans": 0},
    {"name": "Gita", "age": 39, "income": 55000.0, "emi": 8000.0, "score": 950, "employment": "Salaried", "loans": 0},
    {"name": "Hari", "age": 50, "income": 70000.0, "emi": 15000.0, "score": 790, "employment": "Contract", "loans": 1},
    {"name": "Indu", "age": 31, "income": 45000.0, "emi": 25000.0, "score": 730, "employment": "Salaried", "loans": 0},
    {"name": "Jai", "age": 45, "income": 80000.0, "emi": 10000.0, "score": 770, "employment": "Salaried", "loans": 1},
]

daily_approval_limit: int = 3
approved_count: int = 0

print(f"{'Name':<10} {'EMI %':>7} {'Product':<24} {'Rate':>6} {'Decision':<10} Reason")
print(f"{'-' * 100}")

for applicant in applicants:
    name: str = str(applicant["name"])
    age: int = int(applicant["age"])
    income: float = float(applicant["income"])
    emi: float = float(applicant["emi"])
    score: int = int(applicant["score"])
    employment: str = str(applicant["employment"])
    loans: int = int(applicant["loans"])

    decision: str
    reason: str
    emi_ratio: float
    product: str
    interest_rate: float
    decision, reason, emi_ratio, product, interest_rate = evaluate_applicant(
        age, income, emi, score, employment, loans
    )

    if decision == "Invalid":
        print(f"{name:<10} Invalid record: {reason}")
        continue

    print(f"{name:<10} {emi_ratio:>6.1f}% {product:<24} {interest_rate:>5.1f}% {decision:<10} {reason}")

    if decision == "Approved":
        approved_count += 1
        if approved_count == daily_approval_limit:
            print(f"Daily approval limit of {daily_approval_limit} reached.")
            break
else:
    print(f"All applicants were processed without reaching the daily approval limit.")
