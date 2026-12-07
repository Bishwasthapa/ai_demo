from src.api.review_cart import calculate_cart_total


def test_calculate_cart_total_for_regular_order() -> None:
    items = [
        {"unit_price": 20.0, "quantity": 2},
        {"unit_price": 5.0, "quantity": 1},
    ]
    assert calculate_cart_total(items, percent_off=10, coupon_amount=3) == 37.5
