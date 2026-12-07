"""Intentionally flawed cart-pricing example for MCP review demos."""

from typing import TypedDict


class CartLine(TypedDict):
    unit_price: float
    quantity: int


def calculate_cart_total(
    items: list[CartLine], percent_off: float, coupon_amount: float
) -> float:
    """Apply percent off, then one cart-level coupon; total must not be negative."""
    subtotal = sum(item["unit_price"] * item["quantity"] for item in items)
    after_percent = subtotal * (1 - percent_off / 100)
    return round(after_percent - coupon_amount, 2)
