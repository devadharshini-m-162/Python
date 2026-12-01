from dataclasses import dataclass
from typing import NamedTuple, Protocol


class Notifier(Protocol):
    def send(self, message: str) -> None:
        pass


class Customer:
    def __init__(self, full_name: str, email: str, phone: str) -> None:
        self.full_name: str = full_name
        self.email: str = self.normalise_email(email)
        self.phone: str = phone

    @staticmethod
    def normalise_email(email: str) -> str:
        return email.strip().casefold()

    @staticmethod
    def is_valid_email(email: str) -> bool:
        cleaned_email: str = Customer.normalise_email(email)
        return "@" in cleaned_email and "." in cleaned_email.split("@")[-1]

    @classmethod
    def from_csv_line(cls, line: str) -> "Customer":
        parts: list[str] = [part.strip() for part in line.split(",")]
        if len(parts) != 3:
            raise ValueError("CSV line must contain name, email, and phone.")
        return cls(parts[0], parts[1], parts[2])

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Customer):
            return NotImplemented
        return self.email == other.email

    def __hash__(self) -> int:
        return hash(self.email)

    def __repr__(self) -> str:
        return f"Customer(full_name={self.full_name!r}, email={self.email!r}, phone={self.phone!r})"

    def __str__(self) -> str:
        return f"{self.full_name} <{self.email}>"


@dataclass(frozen=True)
class FrozenCustomer:
    full_name: str
    email: str
    phone: str


class TupleCustomer(NamedTuple):
    full_name: str
    email: str
    phone: str


class EmailNotifier:
    def send(self, message: str) -> None:
        print(f"Email sent: {message}")


class SmsNotifier:
    def send(self, message: str) -> None:
        print(f"SMS sent: {message}")
