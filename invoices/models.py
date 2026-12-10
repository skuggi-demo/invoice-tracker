"""The invoice and its line items."""

from dataclasses import dataclass, field
from datetime import date


@dataclass
class LineItem:
    description: str
    quantity: int
    unit_price: float


@dataclass
class Invoice:
    number: str
    customer: str
    issued_on: date
    due_on: date
    paid: bool = False
    items: list[LineItem] = field(default_factory=list)
