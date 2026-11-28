from rental_models import Bike, Car, Customer, ReceiptPrinter, Rental, Van


rentals: list[Rental] = [
    Rental(101, Car("TN01AB1234", 12500.0), Customer(1, "Anita"), 3),
    Rental(102, Bike("TN02CD5678", 8800.0), Customer(2, "Bala"), 2, 1),
    Rental(103, Van("TN03EF9012", 22000.0), Customer(3, "Charan"), 5),
    Rental(104, Car("TN04GH3456", 9400.0), Customer(4, "Divya"), 1, 2),
    Rental(105, Bike("TN05IJ7890", 15000.0), Customer(5, "Esha"), 4),
    Rental(106, Van("TN06KL2468", 31000.0), Customer(6, "Farhan"), 2, 1),
]

printer: ReceiptPrinter = ReceiptPrinter()
total_revenue: float = 0.0

print(f"{'CURRENT RENTALS':^76}")
print(f"{'Rental':<8} {'Customer':<12} {'Vehicle':<8} {'Registration':<12} {'Days':>4} {'Late':>5} {'Amount':>14}")
print(f"{'-' * 76}")

for rental in rentals:
    printer.print_rental(rental)
    total_revenue += rental.rental_amount()

print(f"{'-' * 76}")
print(f"{'Total revenue':>59} Rs. {total_revenue:>9.2f}")
