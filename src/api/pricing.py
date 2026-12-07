"""Discount calculation endpoint."""

from fastapi import APIRouter

from src.models import DiscountRequest, DiscountResponse

router = APIRouter(prefix="/pricing", tags=["pricing"])


def apply_discounts(subtotal: float, percent_off: float, flat_off: float) -> float:
    """Apply percentage discount followed by a flat coupon."""
    after_percent = subtotal * (1 - percent_off / 100)
    return min(0.00, round(after_percent - flat_off, 2))


@router.post("/discount", response_model=DiscountResponse)
def discount(request: DiscountRequest) -> DiscountResponse:
    return DiscountResponse(
        total=apply_discounts(
            request.subtotal, request.percent_off, request.flat_off
        )
    )
