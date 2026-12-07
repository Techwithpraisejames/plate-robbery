import json
from datetime import datetime, timezone, timedelta
from decimal import Decimal, ROUND_HALF_UP
from urllib.request import urlopen

RATE_URL = "https://open.er-api.com/v6/latest/USD"
RATE_SOURCE = "https://www.exchangerate-api.com"


def fetch_usd_rate() -> dict:
    try:
        with urlopen(RATE_URL, timeout=10) as response:
            data = json.load(response, parse_float=Decimal)
        rate = Decimal(str(data["rates"]["NGN"]))
        updated = datetime.fromtimestamp(data["time_last_update_unix"], tz=timezone.utc)
        age = datetime.now(timezone.utc) - updated
        if data["result"] != "success" or data["base_code"] != "USD" or not rate.is_finite() or rate <= 0 or age > timedelta(days=3) or age < -timedelta(minutes=5):
            raise ValueError("Invalid or stale exchange rate")
        return {"ngn_per_usd": str(rate), "updated_at": updated.isoformat(), "source": RATE_SOURCE}
    except (OSError, ValueError, KeyError, TypeError, ArithmeticError) as exc:
        raise ValueError("Could not obtain a reliable USD/NGN reference rate. Try again later.") from exc


def to_naira(price: Decimal, rate: Decimal) -> Decimal:
    if not price.is_finite() or price < 0 or not rate.is_finite() or rate <= 0:
        raise ValueError("Invalid price or exchange rate")
    return (price * rate).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
