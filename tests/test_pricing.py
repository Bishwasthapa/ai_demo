"""Pricing behavior tests with one intentional demo failure."""

import pytest

from src.api.pricing import apply_discounts


@pytest.mark.parametrize(
    ("subtotal", "percent", "flat", "expected"),
    [
        (100.00, 10, 5.00, 85.00),
        (20.00, 0, 2.50, 17.50),
        (9.99, 0, 0, 9.99),
    ],
)
def test_apply_discounts_baseline(
    subtotal: float, percent: float, flat: float, expected: float
) -> None:
    assert apply_discounts(subtotal, percent, flat) == expected


def test_discount_total_has_zero_floor() -> None:
    # Planted edge case: current implementation returns a negative total.
    assert apply_discounts(5.00, 0, 7.00) == 0.00
