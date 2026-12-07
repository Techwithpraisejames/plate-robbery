import pytest
from plate_robbery.schemas import Menu


@pytest.mark.parametrize("value", ["NGN", "ngn", "₦", "Naira", "Nigerian naira", "N"])
def test_naira_aliases(value):
    assert Menu(currency=value, items=[]).currency == "NGN"


def test_unknown_currency():
    assert Menu(items=[]).currency == "UNKNOWN"


def test_foreign_currency():
    assert Menu(currency="USD", items=[]).currency == "USD"

from decimal import Decimal
from plate_robbery.currency import resolve_currency
from plate_robbery.exchange import to_naira


def make_menu(prices, currency="UNKNOWN"):
    return Menu(currency=currency, items=[{"name": f"Dish {i}", "price": p} for i, p in enumerate(prices)])


def test_infer_naira():
    result = resolve_currency(make_menu([5800, 38600, 276000]), "Victoria Island, Lagos, Nigeria")
    assert result.currency == "NGN"
    assert not result.requires_confirmation


@pytest.mark.parametrize("prices", [[20, 45, 60], [38600], []])
def test_ambiguous_menu(prices):
    assert resolve_currency(make_menu(prices), "Lagos").requires_confirmation


def test_location_required_for_inference():
    assert resolve_currency(make_menu([5800, 38600, 276000]), "New York").requires_confirmation


def test_explicit_currency():
    assert resolve_currency(make_menu([20, 45, 60], "USD"), "Lagos").currency == "USD"


def test_conflicting_currency():
    assert resolve_currency(make_menu([5800, 38600, 276000], "USD"), "Lagos").requires_confirmation


def test_manual_override():
    result = resolve_currency(make_menu([20, 45, 60], "NGN"), "Lagos", "USD")
    assert result.currency == "USD"
    assert not result.requires_confirmation


def test_usd_conversion():
    assert to_naira(Decimal("25.50"), Decimal("1500")) == Decimal("38250.00")


def test_invalid_rate():
    with pytest.raises(ValueError):
        to_naira(Decimal("25"), Decimal("0"))


def test_fetch_rate(monkeypatch):
    import io
    import json
    import time
    from plate_robbery import exchange

    payload = {"result": "success", "base_code": "USD", "rates": {"NGN": 1500}, "time_last_update_unix": int(time.time())}
    monkeypatch.setattr(exchange, "urlopen", lambda *a, **kw: io.BytesIO(json.dumps(payload).encode()))
    assert exchange.fetch_usd_rate()["ngn_per_usd"] == "1500"


def test_stale_rate(monkeypatch):
    import io
    import json
    from plate_robbery import exchange

    payload = {"result": "success", "base_code": "USD", "rates": {"NGN": 1500}, "time_last_update_unix": 0}
    monkeypatch.setattr(exchange, "urlopen", lambda *a, **kw: io.BytesIO(json.dumps(payload).encode()))
    with pytest.raises(ValueError):
        exchange.fetch_usd_rate()
