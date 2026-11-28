from abc import ABC, abstractmethod
from enum import Enum


class PolicyStatus(Enum):
    DRAFT = "Draft"
    ACTIVE = "Active"
    LAPSED = "Lapsed"
    CANCELLED = "Cancelled"


class Policy(ABC):
    def __init__(self, policy_number: str, holder_name: str, status: PolicyStatus) -> None:
        self.policy_number = policy_number
        self.holder_name: str = holder_name
        self.status: PolicyStatus = status

    @property
    def policy_number(self) -> str:
        return self._policy_number

    @policy_number.setter
    def policy_number(self, value: str) -> None:
        if not value.startswith("POL-") or len(value) < 8:
            raise ValueError("Policy number must begin with 'POL-' and contain an identifier.")
        self._policy_number: str = value

    @abstractmethod
    def calculate_premium(self) -> float:
        pass

    def policy_type(self) -> str:
        return self.__class__.__name__.replace("Policy", "")


class MotorPolicy(Policy):
    def __init__(self, policy_number: str, holder_name: str, status: PolicyStatus, vehicle_value: float, driver_age: int) -> None:
        super().__init__(policy_number, holder_name, status)
        self.vehicle_value: float = vehicle_value
        self.driver_age: int = driver_age

    def calculate_premium(self) -> float:
        age_charge: float = 500.0 if self.driver_age < 25 else 0.0
        return (self.vehicle_value * 0.02) + age_charge


class HealthPolicy(Policy):
    def __init__(self, policy_number: str, holder_name: str, status: PolicyStatus, age: int, dependents: int) -> None:
        super().__init__(policy_number, holder_name, status)
        self.age: int = age
        self.dependents: int = dependents

    def calculate_premium(self) -> float:
        return 3000.0 + (self.age * 150.0) + (self.dependents * 1000.0)


class TravelPolicy(Policy):
    def __init__(self, policy_number: str, holder_name: str, status: PolicyStatus, trip_days: int, coverage_amount: float) -> None:
        super().__init__(policy_number, holder_name, status)
        self.trip_days: int = trip_days
        self.coverage_amount: float = coverage_amount

    def calculate_premium(self) -> float:
        return (self.trip_days * 150.0) + (self.coverage_amount * 0.001)


class HomePolicy(Policy):
    def __init__(self, policy_number: str, holder_name: str, status: PolicyStatus, property_value: float) -> None:
        super().__init__(policy_number, holder_name, status)
        self.property_value: float = property_value

    def calculate_premium(self) -> float:
        return 700.0 + (self.property_value * 0.001)
