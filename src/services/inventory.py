"""Inventory lookup helper."""

from src.db import connect


def stock_for(sku: str) -> int | None:
    with connect() as connection:
        row = connection.execute(
            "SELECT stock FROM inventory WHERE sku = ?", (sku,)
        ).fetchone()
    return None if row is None else int(row["stock"])
