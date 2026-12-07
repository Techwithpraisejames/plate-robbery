import pytest
from plate_robbery.schemas import Menu


@pytest.mark.parametrize("value", ["NGN", "ngn", "₦", "Naira", "Nigerian naira", "N"])
def test_naira_aliases(value):
    assert Menu(currency=value, items=[]).currency == "NGN"


def test_unknown_currency():
    assert Menu(items=[]).currency == "UNKNOWN"


def test_foreign_currency():
    assert Menu(currency="USD", items=[]).currency == "USD"
