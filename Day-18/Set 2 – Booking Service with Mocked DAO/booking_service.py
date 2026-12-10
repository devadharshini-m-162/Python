from dataclasses import dataclass
from datetime import datetime
from typing import Protocol


class BookingError(Exception):
    pass


@dataclass(frozen=True)
class BookingRequest:
    customer: str
    flight: str
    seat: str
    amount: float


class BookingDAO(Protocol):
    def seat_available(self, flight: str, seat: str) -> bool: ...
    def save(self, booking: BookingRequest, created_at: datetime) -> str: ...


class PaymentGateway(Protocol):
    def charge(self, amount: float) -> str: ...


class BookingService:
    def __init__(self, dao: BookingDAO, gateway: PaymentGateway, clock: object = datetime) -> None:
        self.dao: BookingDAO = dao
        self.gateway: PaymentGateway = gateway
        self.clock: object = clock

    def book(self, request: BookingRequest) -> str:
        if not self.dao.seat_available(request.flight, request.seat):
            raise BookingError("Seat is unavailable")
        payment_id: str = self.gateway.charge(request.amount)
        if not payment_id:
            raise BookingError("Payment failed")
        created_at: datetime = self.clock.now()  # type: ignore[attr-defined]
        return self.dao.save(request, created_at)
