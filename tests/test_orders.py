"""Baseline tests for the orders summary endpoint."""

import sqlite3

from fastapi.testclient import TestClient

from src.db import DATABASE_PATH
from src.main import app


def test_order_summary_returns_counts(tmp_path, monkeypatch) -> None:
    database = tmp_path / "orders.db"
    monkeypatch.setattr("src.db.DATABASE_PATH", database)
    with sqlite3.connect(database) as connection:
        connection.executescript(
            """
            CREATE TABLE orders (id INTEGER PRIMARY KEY, customer TEXT NOT NULL);
            CREATE TABLE order_items (
                id INTEGER PRIMARY KEY,
                order_id INTEGER NOT NULL,
                sku TEXT NOT NULL,
                quantity INTEGER NOT NULL
            );
            INSERT INTO orders (id, customer) VALUES (1, 'Ada');
            INSERT INTO order_items (order_id, sku, quantity)
                VALUES (1, 'BOOK', 2), (1, 'PEN', 1);
            """
        )
    client = TestClient(app)
    response = client.get("/orders/summary")
    assert response.status_code == 200
    assert response.json() == [
        {"order_id": 1, "customer": "Ada", "item_count": 2}
    ]
