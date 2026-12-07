from decimal import Decimal, ROUND_HALF_UP


def financial_damage(price: Decimal, monthly_income: Decimal, working_days: int = 22) -> dict:
    if not price.is_finite() or not monthly_income.is_finite() or price < 0 or monthly_income <= 0 or working_days <= 0:
        raise ValueError("Expected a non-negative price and positive income and working days")
    share = price / monthly_income
    return {
        "income_percent": float((share * 100).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)),
        "working_days": float((share * working_days).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)),
        "income_remaining": str(monthly_income - price),
    }


def price_premium(price: Decimal, comparable_prices: list[Decimal]) -> dict:
    from statistics import median
    if not price.is_finite() or price <= 0:
        raise ValueError("Price must be positive")
    if any(not p.is_finite() or p <= 0 for p in comparable_prices):
        raise ValueError("Comparable prices must be positive")
    if len(comparable_prices) < 3:
        return {"verdict": "Insufficient evidence", "sample_size": len(comparable_prices)}
    benchmark = median(comparable_prices)
    premium = (price / benchmark - 1) * 100
    verdict = (
        "Daylight robbery" if premium >= 75 else
        "Attempted robbery" if premium >= 40 else
        "Suspicious activity" if premium >= 20 else
        "Under surveillance" if premium >= 10 else
        "Acquitted"
    )
    return {"median_price": str(benchmark), "premium_percent": float(premium.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)), "sample_size": len(comparable_prices), "verdict": verdict}
