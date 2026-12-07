from decimal import Decimal
import pytest
from pydantic import ValidationError
from plate_robbery.schemas import MenuItem


@pytest.mark.parametrize("raw,expected", [
    ("36,800", "36800"),
    ("276,000", "276000"),
    ("1,234.50", "1234.50"),
    ("36800", "36800"),
    (36800, "36800"),
])
def test_normalize_price(raw, expected):
    assert MenuItem(name="Pasta", price=raw).price == Decimal(expected)


@pytest.mark.parametrize("raw", ["36,80", "1,2,3", "0", "-100", "NaN", "Infinity", "unknown"])
def test_invalid_price(raw):
    with pytest.raises(ValidationError):
        MenuItem(name="Pasta", price=raw)
