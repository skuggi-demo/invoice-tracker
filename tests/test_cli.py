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
    assert "paid" in out
    assert "overdue" not in out
