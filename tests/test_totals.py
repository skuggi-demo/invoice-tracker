from datetime import date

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


def test_invoice_due_later_is_not_overdue():
    invoice = make_invoice([], due_on=date(2026, 12, 31))
    assert not is_overdue(invoice, today=date(2026, 12, 10))


def test_paid_invoice_past_its_due_date_is_not_overdue():
    invoice = make_invoice([], due_on=date(2026, 12, 1), paid=True)
    assert not is_overdue(invoice, today=date(2026, 12, 10))


def test_paid_invoice_due_today_is_not_overdue():
    invoice = make_invoice([], due_on=date(2026, 12, 10), paid=True)
    assert not is_overdue(invoice, today=date(2026, 12, 10))
