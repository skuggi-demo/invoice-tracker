"""Amounts and payment status of an invoice."""

from datetime import date
from decimal import ROUND_HALF_UP, Decimal

from invoices.models import Invoice

CENT = Decimal("0.01")


def invoice_total(invoice: Invoice) -> float:
    """Sum of quantity x unit price over the line items, in dollars.

    The sum is computed exactly in Decimal and the *total* is quantized once,
    half-up, to the cent; individual line amounts are not rounded.
    """
    total = sum(
        (Decimal(str(item.unit_price)) * item.quantity for item in invoice.items),
        Decimal(0),
    )
    return float(total.quantize(CENT, rounding=ROUND_HALF_UP))


def is_overdue(invoice: Invoice, today: date) -> bool:
    """True when the due date has passed."""
    return invoice.due_on < today
