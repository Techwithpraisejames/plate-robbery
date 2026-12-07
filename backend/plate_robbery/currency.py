import re
from statistics import median
from typing import Literal
from pydantic import BaseModel
from .schemas import Menu


class CurrencyResolution(BaseModel):
    currency: Literal["NGN", "USD"] | None = None
    detection_method: str
    confidence: Literal["high", "medium", "low"]
    requires_confirmation: bool


def resolve_currency(menu: Menu, location: str, selected: str | None = None) -> CurrencyResolution:
    if selected is not None:
        if selected not in {"NGN", "USD"}:
            raise ValueError("Select NGN or USD.")
        return CurrencyResolution(currency=selected, detection_method="user_selection", confidence="high", requires_confirmation=False)

    nigerian_location = bool(re.search(r"\b(?:nigeria|lagos|abuja|port harcourt|ibadan|kano|enugu|benin city|lekki|ikeja|victoria island|ikoyi)\b", location, re.I))
    prices = [item.price for item in menu.items]
    typical = median(prices) if prices else None

    if menu.currency in {"NGN", "USD"}:
        conflict = menu.currency == "USD" and typical is not None and typical >= 1000
        return CurrencyResolution(currency=menu.currency, detection_method="conflicting_price_pattern" if conflict else "menu_currency", confidence="low" if conflict else "high", requires_confirmation=conflict)

    if menu.currency in {"UNKNOWN", "", "UNSPECIFIED"} and nigerian_location and len(prices) >= 3:
        if typical >= 1000 and sum(p >= 500 for p in prices) / len(prices) >= 0.8:
            return CurrencyResolution(currency="NGN", detection_method="location_and_price_pattern", confidence="high", requires_confirmation=False)

    return CurrencyResolution(detection_method="ambiguous_currency", confidence="low", requires_confirmation=True)
