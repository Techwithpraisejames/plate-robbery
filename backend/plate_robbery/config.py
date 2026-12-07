import os
from pathlib import Path
from decimal import Decimal
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

MODEL = os.getenv("OPENAI_MODEL", "gpt-6.1-terra")
MONTHLY_INCOME = Decimal(os.getenv("MONTHLY_INCOME_NGN", "70000"))
