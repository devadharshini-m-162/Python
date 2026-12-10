from datetime import datetime
from unittest.mock import MagicMock, patch

import pytest

from booking_service import BookingError, BookingRequest, BookingService


@pytest.fixture
def request() -> BookingRequest:
    return BookingRequest("Asha", "AI101", "12A", 4500.0)


@pytest.fixture
def dependencies() -> tuple[MagicMock, MagicMock]:
    dao: MagicMock = MagicMock()
    gateway: MagicMock = MagicMock()
    return dao, gateway


def test_success_saves_booking_once(request: BookingRequest, dependencies: tuple[MagicMock, MagicMock]) -> None:
    dao, gateway = dependencies
    dao.seat_available.return_value = True
    gateway.charge.return_value = "PAY-1"
    dao.save.return_value = "BOOK-1"
    frozen_time: datetime = datetime(2026, 12, 10, 10, 0)
    with patch("booking_service.datetime") as clock:
        clock.now.return_value = frozen_time
        result: str = BookingService(dao, gateway).book(request)
    assert result == "BOOK-1"
    dao.save.assert_called_once_with(request, frozen_time)
    gateway.charge.assert_called_once_with(4500.0)


def test_unavailable_seat_does_not_charge(request: BookingRequest, dependencies: tuple[MagicMock, MagicMock]) -> None:
    dao, gateway = dependencies
    dao.seat_available.return_value = False
    with pytest.raises(BookingError, match="unavailable"):
        BookingService(dao, gateway).book(request)
    gateway.charge.assert_not_called()
    dao.save.assert_not_called()


def test_payment_failure_does_not_save(request: BookingRequest, dependencies: tuple[MagicMock, MagicMock]) -> None:
    dao, gateway = dependencies
    dao.seat_available.return_value = True
    gateway.charge.side_effect = BookingError("gateway down")
    with pytest.raises(BookingError, match="gateway"):
        BookingService(dao, gateway).book(request)
    dao.save.assert_not_called()


def test_database_failure_propagates(request: BookingRequest, dependencies: tuple[MagicMock, MagicMock]) -> None:
    dao, gateway = dependencies
    dao.seat_available.return_value = True
    gateway.charge.return_value = "PAY-2"
    dao.save.side_effect = TimeoutError("database timeout")
    with pytest.raises(TimeoutError):
        BookingService(dao, gateway).book(request)


@pytest.mark.parametrize("available, expected", [(True, "BOOK-1"), (False, "Seat is unavailable")])
def test_seat_availability_rule(request: BookingRequest, dependencies: tuple[MagicMock, MagicMock], available: bool, expected: str) -> None:
    dao, gateway = dependencies
    dao.seat_available.return_value = available
    gateway.charge.return_value = "PAY-1"
    dao.save.return_value = "BOOK-1"
    if available:
        assert BookingService(dao, gateway).book(request) == expected
    else:
        with pytest.raises(BookingError, match=expected):
            BookingService(dao, gateway).book(request)
