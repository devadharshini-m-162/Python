from abc import ABC, abstractmethod
from enum import Enum


class VehicleType(Enum):
    CAR = "Car"
    BIKE = "Bike"
    VAN = "Van"


class Vehicle(ABC):
    def __init__(self, registration_number: str, mileage: float, vehicle_type: VehicleType) -> None:
        self.registration_number = registration_number
        self.mileage = mileage
        self.vehicle_type: VehicleType = vehicle_type

    @property
    def registration_number(self) -> str:
        return self.__registration_number

    @registration_number.setter
    def registration_number(self, value: str) -> None:
        if len(value.strip()) < 5:
            raise ValueError("Registration number must contain at least five characters.")
        self.__registration_number: str = value.upper()

    @property
    def mileage(self) -> float:
        return self.__mileage

    @mileage.setter
    def mileage(self, value: float) -> None:
        if value < 0:
            raise ValueError("Mileage cannot be negative.")
        self.__mileage: float = value

    @abstractmethod
    def daily_rate(self) -> float:
        pass

    @abstractmethod
    def late_fee(self, days: int) -> float:
        pass


class Car(Vehicle):
    def __init__(self, registration_number: str, mileage: float) -> None:
        super().__init__(registration_number, mileage, VehicleType.CAR)

    def daily_rate(self) -> float:
        return 2000.0

    def late_fee(self, days: int) -> float:
        return days * 400.0


class Bike(Vehicle):
    def __init__(self, registration_number: str, mileage: float) -> None:
        super().__init__(registration_number, mileage, VehicleType.BIKE)

    def daily_rate(self) -> float:
        return 500.0

    def late_fee(self, days: int) -> float:
        return days * 100.0


class Van(Vehicle):
    def __init__(self, registration_number: str, mileage: float) -> None:
        super().__init__(registration_number, mileage, VehicleType.VAN)

    def daily_rate(self) -> float:
        return 3500.0

    def late_fee(self, days: int) -> float:
        return days * 700.0


class Customer:
    def __init__(self, customer_id: int, name: str) -> None:
        self.customer_id: int = customer_id
        self.name: str = name


class Rental:
    def __init__(self, rental_id: int, vehicle: Vehicle, customer: Customer, days: int, late_days: int = 0) -> None:
        if days <= 0 or late_days < 0:
            raise ValueError("Rental days must be positive and late days cannot be negative.")
        self.rental_id: int = rental_id
        self.vehicle: Vehicle = vehicle
        self.customer: Customer = customer
        self.days: int = days
        self.late_days: int = late_days

    def rental_amount(self) -> float:
        return (self.vehicle.daily_rate() * self.days) + self.vehicle.late_fee(self.late_days)


class ReceiptPrinter:
    def print_rental(self, rental: Rental) -> None:
        amount: float = rental.rental_amount()
        print(f"{rental.rental_id:<8} {rental.customer.name:<12} {rental.vehicle.vehicle_type.value:<8} {rental.vehicle.registration_number:<12} {rental.days:>4} {rental.late_days:>5} Rs. {amount:>9.2f}")
