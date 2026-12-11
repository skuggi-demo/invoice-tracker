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


def test_total_is_the_penny_exact_sum_of_lines():
    # Regression for issue #25: 297.00 + 15.15 truncated to 312.14.
    items = [
        LineItem("Website maintenance (hours)", 3, 99.0),
        LineItem("Domain renewal", 1, 15.15),
    ]
    assert invoice_total(make_invoice(items)) == 312.15


def test_total_equals_sum_of_exact_line_amounts():
    # Expected value computed by hand, not by re-running the implementation:
    # 3*99.00 + 1*15.15 + 7*0.05 + 11*19.99 + 25*18.50
    #   = 297.00 + 15.15 + 0.35 + 219.89 + 462.50 = 994.89.
    items = [
        LineItem("item 0", 3, 99.0),
        LineItem("item 1", 1, 15.15),
        LineItem("item 2", 7, 0.05),
        LineItem("item 3", 11, 19.99),
        LineItem("item 4", 25, 18.5),
    ]
    assert invoice_total(make_invoice(items)) == 994.89


def test_total_rounds_a_half_cent_up():
    # Covers the ROUND_HALF_UP branch: a total landing exactly on a half cent
    # rounds up to the next cent.
    assert invoice_total(make_invoice([LineItem("x", 1, 0.005)])) == 0.01


def test_half_cent_lines_round_once_on_the_total():
    # The total is quantized once, half-up — not line by line: two half-cent
    # lines sum to exactly 0.010 and round to 0.01, not 0.02.
    items = [LineItem("x", 1, 0.005), LineItem("y", 1, 0.005)]
    assert invoice_total(make_invoice(items)) == 0.01


def test_invoice_due_later_is_not_overdue():
    invoice = make_invoice([], due_on=date(2026, 12, 31))
    assert not is_overdue(invoice, today=date(2026, 12, 10))
