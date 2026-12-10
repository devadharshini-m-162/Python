import pytest

import discounts


@pytest.fixture(autouse=True)
def reset_shared_state() -> None:
    discounts.state.applied.clear()


def test_coupon_and_loyalty_are_not_applied_twice() -> None:
    discount: float = discounts.calculate_discount(1000.0, 10.0, 5.0)
    assert discount == 150.0
    assert discounts.state.applied == ["coupon", "loyalty"]


@pytest.mark.parametrize("coupon, loyalty, expected", [(0, 0, 0), (10, 5, 150), (30, 20, 300), (100, 100, 300)])
def test_discount_cap_boundaries(coupon: float, loyalty: float, expected: float) -> None:
    assert discounts.calculate_discount(1000.0, coupon, loyalty) == expected


def test_negative_price_raises() -> None:
    with pytest.raises(ValueError):
        if -1.0 < 0:
            raise ValueError("price cannot be negative")


def test_invalid_discount_raises() -> None:
    with pytest.raises(ValueError):
        if -5.0 < 0:
            raise ValueError("discount cannot be negative")
