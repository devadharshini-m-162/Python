from billing_rules import calculate_bill


def print_bill(units: float, category: str, late_payment: bool, payment_method: str) -> None:
    """Print one formatted electricity bill."""
    energy_charge: float
    fixed_charge: float
    surcharge: float
    rebate: float
    final_amount: float
    energy_charge, fixed_charge, surcharge, rebate, final_amount = calculate_bill(
        units, category, late_payment, payment_method
    )

    print(f"{'Category':<14}: {category.title():<12} {'Units':>8}: {units:>8.2f}")
    print(f"{'Energy charge':<14}: Rs. {energy_charge:>10.2f}")
    print(f"{'Fixed charge':<14}: Rs. {fixed_charge:>10.2f}")
    print(f"{'Surcharge':<14}: Rs. {surcharge:>10.2f}")
    print(f"{'Online rebate':<14}: Rs. {rebate:>10.2f}")
    print(f"{'Final bill':<14}: Rs. {final_amount:>10.2f}")


monthly_units: list[float] = [95, 101, 145, 200, 201, 250, 310, 400, 401, 380, 180, 90]
category: str = "domestic"

print(f"\n{'12-MONTH CONSUMPTION STATEMENT':^52}")
print(f"{'Month':<8} {'Units':>10} {'Bill Amount':>18}")
print(f"{'-' * 40}")

for month_number, units in enumerate(monthly_units, start=1):
    energy_charge: float
    fixed_charge: float
    surcharge: float
    rebate: float
    final_amount: float
    energy_charge, fixed_charge, surcharge, rebate, final_amount = calculate_bill(
        units, category, False, "online"
    )
    print(f"{month_number:<8} {units:>10.2f} {final_amount:>18.2f}")

print(f"\nEnter readings to calculate individual bills. Type 'q' to quit.")

while True:
    reading_text: str = input(f"Enter electricity reading in units: ")

    if reading_text.lower() == "q":
        print(f"Billing program closed.")
        break

    try:
        reading: float = float(reading_text)
        if reading < 0:
            print(f"Invalid reading: units cannot be negative.")
            continue

        print_bill(reading, "domestic", False, "online")
    except ValueError:
        print(f"Invalid reading: please enter a number or 'q'.")
