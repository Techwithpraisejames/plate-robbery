from decimal import Decimal
from plate_robbery.menu_stats import summarize_menu


def test_menu_summary():
    items = [{"name": name, "price_ngn": price} for name, price in [
        ("Steak", "110000"), ("Rice", "8000"), ("Pasta", "70000"), ("Water", "3000")
    ]]
    result = summarize_menu(items, Decimal("70000"))
    assert result["item_count"] == 4
    assert result["at_least_monthly_income_count"] == 2
    assert result["cheapest"][0]["name"] == "Water"
    assert result["most_expensive"][0]["income_percent"] == 157.1
