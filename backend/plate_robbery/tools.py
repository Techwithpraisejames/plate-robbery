from decimal import Decimal
from agents import function_tool
from .affordability import financial_damage, price_premium


@function_tool
def calculate_damage(price: str, monthly_income: str) -> dict:
    """Calculate affordability in NGN using the supplied monthly income benchmark."""
    return financial_damage(Decimal(price), Decimal(monthly_income))


@function_tool
def compare_prices(price: str, comparable_prices: list[str]) -> dict:
    """Compare an NGN price against prices from distinct comparable restaurants."""
    return price_premium(Decimal(price), [Decimal(p) for p in comparable_prices])
