"""FastAPI application wiring."""

from fastapi import FastAPI

from src.api.orders import router as orders_router
from src.api.pricing import router as pricing_router
from src.db import initialize_database

app = FastAPI(title="Pricing and Inventory Demo")
app.include_router(orders_router)
app.include_router(pricing_router)


@app.on_event("startup")
def startup() -> None:
    initialize_database()
