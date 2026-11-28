from hospital_models import Doctor, EmergencyVisit, InPatientVisit, OutPatientVisit, Patient, Visit


cardiologist: Doctor = Doctor("D101", "Dr. Meera", "Cardiology")
orthopedist: Doctor = Doctor("D102", "Dr. Arjun", "Orthopedics")
emergency_doctor: Doctor = Doctor("D103", "Dr. Sana", "Emergency")

visits: list[Visit] = [
    OutPatientVisit("V001", Patient("P1001", "Anita"), cardiologist, 800.0, 1200.0),
    InPatientVisit("V002", Patient("P1002", "Bala"), orthopedist, 3, 4500.0),
    EmergencyVisit("V003", Patient("P1003", "Charan"), emergency_doctor, 2500.0, 1500.0),
    OutPatientVisit("V004", Patient("P1004", "Divya"), cardiologist, 800.0, 600.0),
    InPatientVisit("V005", Patient("P1005", "Esha"), cardiologist, 2, 5500.0),
    EmergencyVisit("V006", Patient("P1006", "Farhan"), emergency_doctor, 4200.0, 1500.0),
]

total_billing: float = 0.0

print(f"{'HOSPITAL BILL SUMMARY':^86}")
print(f"{'Visit ID':<10} {'Patient ID':<12} {'Patient':<12} {'Type':<12} {'Doctor':<14} {'Bill':>16}")
print(f"{'-' * 86}")

for visit in visits:
    bill: float = visit.calculate_bill()
    total_billing += bill
    print(f"{visit.visit_id:<10} {visit.patient_identifier:<12} {visit.patient.name:<12} {visit.visit_type.value:<12} {visit.doctor.name:<14} Rs. {bill:>9.2f}")

print(f"{'-' * 86}")
print(f"{'Total billing':>69} Rs. {total_billing:>9.2f}")

department_totals: list[list[float]] = [
    [125000.0, 132000.0, 128000.0, 140000.0],
    [98000.0, 105000.0, 110000.0, 115000.0],
    [76000.0, 82000.0, 90000.0, 95000.0],
]
departments: list[str] = ["Cardiology", "Orthopedics", "Emergency"]
months: list[str] = ["Jan", "Feb", "Mar", "Apr"]

print(f"\n{'DEPARTMENT-WISE MONTHLY TOTALS':^86}")
print(f"{'Department':<14} {'Jan':>13} {'Feb':>13} {'Mar':>13} {'Apr':>13} {'Row Total':>15}")
print(f"{'-' * 86}")

for department, values in zip(departments, department_totals):
    row_total: float = sum(values)
    print(f"{department:<14} {values[0]:>13.2f} {values[1]:>13.2f} {values[2]:>13.2f} {values[3]:>13.2f} {row_total:>15.2f}")

column_totals: list[float] = []
for month_index in range(len(months)):
    column_total: float = sum(row[month_index] for row in department_totals)
    column_totals.append(column_total)

grand_total: float = sum(column_totals)
print(f"{'Column total':<14} {column_totals[0]:>13.2f} {column_totals[1]:>13.2f} {column_totals[2]:>13.2f} {column_totals[3]:>13.2f} {grand_total:>15.2f}")
