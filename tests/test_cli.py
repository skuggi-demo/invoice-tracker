from datetime import date

from invoices import cli
from invoices.models import Invoice


def test_list_shows_paid_past_due_invoice_as_paid(capsys, monkeypatch):
    invoice = Invoice(
        number="INV-1001",
        customer="Bluebird Bakery",
        issued_on=date(2026, 11, 2),
        due_on=date(2026, 12, 2),
        paid=True,
        items=[],
    )
    monkeypatch.setattr(cli, "load_invoices", lambda: [invoice])
    cli.list_invoices(today=date(2026, 12, 18))
    out = capsys.readouterr().out
    assert "INV-1001" in out
    assert out.split()[-1] == "paid"


def test_list_shows_unpaid_past_due_invoice_as_overdue(capsys, monkeypatch):
    invoice = Invoice(
        number="INV-1002",
        customer="Harbor Lane Dental",
        issued_on=date(2026, 11, 15),
        due_on=date(2026, 12, 15),
        paid=False,
        items=[],
    )
    monkeypatch.setattr(cli, "load_invoices", lambda: [invoice])
    cli.list_invoices(today=date(2026, 12, 18))
    assert capsys.readouterr().out.split()[-1] == "overdue"
