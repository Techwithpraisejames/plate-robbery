from decimal import Decimal
from pydantic import BaseModel, Field


class MenuItem(BaseModel):
    name: str = Field(min_length=1)
    price: Decimal = Field(gt=0)
    description: str = ""


class Menu(BaseModel):
    restaurant: str | None = None
    currency: str = "NGN"
    items: list[MenuItem]
    unreadable_items: list[str] = Field(default_factory=list)
