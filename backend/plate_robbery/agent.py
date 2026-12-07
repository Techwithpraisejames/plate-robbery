import json
from agents import Agent, Runner, WebSearchTool
from .config import MODEL, MONTHLY_INCOME
from .schemas import Menu
from .prompts import DETECTIVE_PROMPT
from .tools import calculate_damage, compare_prices


def investigate(menu: Menu, location: str) -> str:
    if menu.currency.upper() != "NGN":
        raise ValueError("This version requires confirmed NGN prices. If the menu is in naira, rerun with --currency NGN.")
    if not menu.items:
        raise ValueError("No readable menu items found.")
    agent = Agent(
        name="Plate Robbery",
        model=MODEL,
        instructions=DETECTIVE_PROMPT,
        tools=[WebSearchTool(), calculate_damage, compare_prices],
    )
    case = {
        "location": location,
        "monthly_income_ngn": str(MONTHLY_INCOME),
        "menu": menu.model_dump(mode="json"),
    }
    result = Runner.run_sync(agent, json.dumps(case), max_turns=12)
    return result.final_output
