import re
from decimal import Decimal
from pydantic import BaseModel, Field, field_validator


class MenuItem(BaseModel):
    name: str = Field(min_length=1)
    price: Decimal = Field(gt=0, allow_inf_nan=False)
    description: str = ""

    @field_validator("price", mode="before")
    @classmethod
    def normalize_price(cls, value):
        if isinstance(value, str):
            value = value.strip()
            if re.fullmatch(r"[0-9]{1,3}(?:,[0-9]{3})+(?:\.[0-9]+)?", value):
                return value.replace(",", "")
        return value


class Menu(BaseModel):
    restaurant: str | None = None
    currency: str = "UNKNOWN"
    items: list[MenuItem]
    unreadable_items: list[str] = Field(default_factory=list)

    @field_validator("currency", mode="before")
    @classmethod
    def normalize_currency(cls, value):
        if isinstance(value, str):
            value = value.strip().upper()
            if value in {"USD", "US$", "US DOLLAR", "US DOLLARS", "UNITED STATES DOLLAR"}:
                return "USD"
            if value in {"NGN", "₦", "NAIRA", "NIGERIAN NAIRA", "N"}:
                return "NGN"
        return value
