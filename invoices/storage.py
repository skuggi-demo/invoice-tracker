"""Load invoices from a JSON file."""

import json
from datetime import date
from pathlib import Path

from invoices.models import Invoice, LineItem

DEFAULT_PATH = Path(__file__).resolve().parent.parent / "data" / "invoices.json"


def load_invoices(path: Path = DEFAULT_PATH) -> list[Invoice]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    return [
        Invoice(
            number=entry["number"],
            customer=entry["customer"],
            issued_on=date.fromisoformat(entry["issued_on"]),
            due_on=date.fromisoformat(entry["due_on"]),
            paid=entry.get("paid", False),
            items=[LineItem(**item) for item in entry["items"]],
        )
        for entry in raw
    ]
