from datetime import date
from decimal import Decimal

from invoices.models import Invoice, LineItem
from invoices.totals import invoice_total, is_overdue


def make_invoice(items, due_on=date(2026, 12, 31), paid=False):
    return Invoice("INV-TEST", "Test customer", date(2026, 12, 1), due_on, paid, items)


def test_total_sums_every_line():
    invoice = make_invoice([LineItem("Design", 2, 100.0), LineItem("Print", 1, 50.0)])
    assert invoice_total(invoice) == 250.0


def test_total_of_an_empty_invoice_is_zero():
    assert invoice_total(make_invoice([])) == 0


def test_unpaid_invoice_past_its_due_date_is_overdue():
    invoice = make_invoice([], due_on=date(2026, 12, 1))
    assert is_overdue(invoice, today=date(2026, 12, 10))


def test_total_is_the_penny_exact_sum_of_lines():
    # Regression for issue #25: 297.00 + 15.15 truncated to 312.14.
    items = [
        LineItem("Website maintenance (hours)", 3, 99.0),
        LineItem("Domain renewal", 1, 15.15),
    ]
    assert invoice_total(make_invoice(items)) == 312.15


def test_total_equals_sum_of_exact_line_amounts():
    lines = [(3, 99.0), (1, 15.15), (7, 0.05), (11, 19.99), (25, 18.5)]
    items = [LineItem(f"item {i}", q, p) for i, (q, p) in enumerate(lines)]
    expected = sum((Decimal(str(p)) * q for q, p in lines), Decimal(0))
    assert invoice_total(make_invoice(items)) == float(expected)


def test_invoice_due_later_is_not_overdue():
    invoice = make_invoice([], due_on=date(2026, 12, 31))
    assert not is_overdue(invoice, today=date(2026, 12, 10))
