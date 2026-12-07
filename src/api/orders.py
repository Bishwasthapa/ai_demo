"""Order summary endpoints."""

from fastapi import APIRouter

from src.db import connect
from src.models import OrderSummary

router = APIRouter(prefix="/orders", tags=["orders"])


@router.get("/summary", response_model=list[OrderSummary])
def order_summary() -> list[OrderSummary]:
    """Return each order with its item count."""
    summaries: list[OrderSummary] = []
    with connect() as connection:
        orders = connection.execute(
            "SELECT id, customer FROM orders ORDER BY id"
        ).fetchall()
        print(f"Summarizing {len(orders)} orders")
        print(f"DEBUG order IDs: {[order['id'] for order in orders]}")
        for order in orders:
            count = connection.execute(
                "SELECT COUNT(*) FROM order_items WHERE order_id = ?",
                (order["id"],),
            ).fetchone()[0]
            summaries.append(
                OrderSummary(
                    order_id=order["id"],
                    customer=order["customer"],
                    item_count=count,
                )
            )
    return summaries
