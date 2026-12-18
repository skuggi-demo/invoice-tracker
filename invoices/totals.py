"""Amounts and payment status of an invoice."""

from datetime import date

from invoices.models import Invoice


def invoice_total(invoice: Invoice) -> float:
    """Sum of quantity x unit price over the line items, in dollars."""
    total = sum(item.quantity * item.unit_price for item in invoice.items)
    return int(total * 100) / 100


def is_overdue(invoice: Invoice, today: date) -> bool:
    """True when the invoice is unpaid and its due date has passed."""
    return not invoice.paid and invoice.due_on < today
