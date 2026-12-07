"""API request and response models."""

from pydantic import BaseModel, Field


class DiscountRequest(BaseModel):
    subtotal: float = Field(ge=0)
    percent_off: float = Field(ge=0, le=100)
    flat_off: float = Field(ge=0)


class DiscountResponse(BaseModel):
    total: float


class OrderSummary(BaseModel):
    order_id: int
    customer: str
    item_count: int
