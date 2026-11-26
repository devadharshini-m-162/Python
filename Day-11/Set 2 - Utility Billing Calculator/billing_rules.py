def get_fixed_charge(category: str) -> float:
    """Return the fixed monthly charge for a consumer category."""
    fixed_charge: float

    match category.lower():
        case "domestic":
            fixed_charge = 75.00
        case "commercial":
            fixed_charge = 150.00
        case "industrial":
            fixed_charge = 300.00
        case _:
            fixed_charge = -1.00

    return fixed_charge


def calculate_energy_charge(units: float) -> float:
    """Calculate progressive slab charges using if-elif logic."""
    energy_charge: float

    if units <= 100:
        energy_charge = units * 1.50
    elif units <= 200:
        energy_charge = (100 * 1.50) + ((units - 100) * 2.50)
    elif units <= 400:
        energy_charge = (100 * 1.50) + (100 * 2.50) + ((units - 200) * 4.00)
    else:
        energy_charge = (100 * 1.50) + (100 * 2.50) + (200 * 4.00) + ((units - 400) * 6.00)

    return energy_charge


def calculate_bill(
    units: float,
    category: str,
    late_payment: bool,
    payment_method: str,
) -> tuple[float, float, float, float, float]:
    """Return energy charge, fixed charge, surcharge, rebate, and total."""
    energy_charge: float = calculate_energy_charge(units)
    fixed_charge: float = get_fixed_charge(category)

    if fixed_charge < 0:
        raise ValueError("Consumer category must be domestic, commercial, or industrial")

    base_amount: float = energy_charge + fixed_charge
    surcharge: float = base_amount * 0.10 if late_payment else 0.00

    # Parentheses make the addition happen before the 2% rebate multiplication.
    rebate: float = (base_amount + surcharge) * 0.02 if payment_method.lower() == "online" else 0.00
    final_amount: float = base_amount + surcharge - rebate

    return energy_charge, fixed_charge, surcharge, rebate, final_amount
