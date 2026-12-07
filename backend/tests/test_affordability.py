from decimal import Decimal as D
import pytest
from plate_robbery.affordability import financial_damage, price_premium


def test_damage():
    assert financial_damage(D("35000"), D("70000")) == {
        "income_percent": 50.0, "working_days": 11.0, "income_remaining": "35000"
    }


def test_invalid_income():
    with pytest.raises(ValueError):
        financial_damage(D("1000"), D("0"))


def test_insufficient_evidence():
    assert price_premium(D("30000"), [D("15000")])["verdict"] == "Insufficient evidence"


def test_premium():
    result = price_premium(D("30000"), [D("14000"), D("15000"), D("16000")])
    assert result["premium_percent"] == 100.0
    assert result["verdict"] == "Daylight robbery"


def test_fair_price():
    assert price_premium(D("14000"), [D("14000"), D("15000"), D("16000")])["verdict"] == "Acquitted"
