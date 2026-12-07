from decimal import Decimal
from .affordability import financial_damage


def summarize_menu(items: list[dict], monthly_income: Decimal) -> dict:
    ranked = sorted(items, key=lambda item: Decimal(item["price_ngn"]))
    if not ranked:
        raise ValueError("No menu items")
    def describe(item):
        return {**item, **financial_damage(Decimal(item["price_ngn"]), monthly_income)}
    return {
        "item_count": len(ranked),
        "cheapest": [describe(item) for item in ranked[:3]],
        "most_expensive": [describe(item) for item in reversed(ranked[-3:])],
        "at_least_monthly_income_count": sum(Decimal(item["price_ngn"]) >= monthly_income for item in ranked),
    }
