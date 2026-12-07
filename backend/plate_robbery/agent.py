import json
from agents import Agent, Runner, WebSearchTool
from .config import MODEL, MONTHLY_INCOME
from .schemas import Menu
from .exchange import fetch_usd_rate, to_naira
from .menu_stats import summarize_menu
from decimal import Decimal
from .prompts import DETECTIVE_PROMPT, COMEDY_PROMPT
from .tools import calculate_damage, compare_prices


def investigate(menu: Menu, location: str) -> str:
    if menu.currency not in {"NGN", "USD"}:
        raise ValueError("Resolve menu currency before investigating.")
    if not menu.items:
        raise ValueError("No readable menu items found.")
    rate = fetch_usd_rate() if menu.currency == "USD" else None
    prices = []
    for item in menu.items:
        converted = to_naira(item.price, Decimal(rate["ngn_per_usd"])) if rate else item.price
        prices.append({**item.model_dump(mode="json"), "price_ngn": str(converted)})
    agent = Agent(
        name="Plate Robbery",
        model=MODEL,
        instructions=DETECTIVE_PROMPT,
        tools=[WebSearchTool(), calculate_damage, compare_prices],
    )
    case = {
        "location": location,
        "monthly_income_ngn": str(MONTHLY_INCOME),
        "menu": {**menu.model_dump(mode="json"), "items": prices},
        "exchange_rate": rate,
        "menu_summary": summarize_menu(prices, MONTHLY_INCOME),
    }
    result = Runner.run_sync(agent, json.dumps(case), max_turns=12)
    writer = Agent(name="Plate Robbery commentary", model=MODEL, instructions=COMEDY_PROMPT)
    commentary = Runner.run_sync(writer, json.dumps({"case": case, "findings": result.final_output}), max_turns=1)
    return f"{commentary.final_output}\n\n---\n\n## Evidence file\n\n{result.final_output}"
