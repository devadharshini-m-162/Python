from policy_models import HealthPolicy, HomePolicy, MotorPolicy, Policy, PolicyStatus, TravelPolicy


policies: list[Policy] = [
    MotorPolicy("POL-M-001", "Anita", PolicyStatus.ACTIVE, 600000.0, 30),
    MotorPolicy("POL-M-002", "Bala", PolicyStatus.ACTIVE, 450000.0, 22),
    HealthPolicy("POL-H-001", "Charan", PolicyStatus.ACTIVE, 35, 2),
    HealthPolicy("POL-H-002", "Divya", PolicyStatus.LAPSED, 48, 1),
    TravelPolicy("POL-T-001", "Esha", PolicyStatus.ACTIVE, 10, 500000.0),
    TravelPolicy("POL-T-002", "Farhan", PolicyStatus.DRAFT, 18, 750000.0),
    HomePolicy("POL-HM-001", "Gita", PolicyStatus.ACTIVE, 3500000.0),
    HomePolicy("POL-HM-002", "Hari", PolicyStatus.CANCELLED, 5000000.0),
]

print(f"{'POLICY PREMIUM REPORT':^78}")
print(f"{'Policy Number':<15} {'Holder':<12} {'Type':<10} {'Status':<12} {'Premium':>15}")
print(f"{'-' * 78}")

for policy in policies:
    premium: float = policy.calculate_premium()
    print(f"{policy.policy_number:<15} {policy.holder_name:<12} {policy.policy_type():<10} {policy.status.value:<12} Rs. {premium:>9.2f}")

monthly_collection: list[list[float]] = [
    [125000.0, 132000.0, 140000.0, 138000.0],
    [98000.0, 105000.0, 110000.0, 115000.0],
    [87000.0, 92000.0, 95000.0, 99000.0],
]
regions: list[str] = ["North", "South", "West"]
months: list[str] = ["Jan", "Feb", "Mar", "Apr"]

print(f"\n{'MONTHLY PREMIUM COLLECTION':^78}")
print(f"{'Region':<12} {'Jan':>12} {'Feb':>12} {'Mar':>12} {'Apr':>12} {'Row Total':>14}")
print(f"{'-' * 78}")

for region, values in zip(regions, monthly_collection):
    row_total: float = sum(values)
    print(f"{region:<12} {values[0]:>12.2f} {values[1]:>12.2f} {values[2]:>12.2f} {values[3]:>12.2f} {row_total:>14.2f}")

column_totals: list[float] = []
for month_index in range(len(months)):
    column_total: float = sum(row[month_index] for row in monthly_collection)
    column_totals.append(column_total)

grand_total: float = sum(column_totals)
print(f"{'Column total':<12} {column_totals[0]:>12.2f} {column_totals[1]:>12.2f} {column_totals[2]:>12.2f} {column_totals[3]:>12.2f} {grand_total:>14.2f}")
