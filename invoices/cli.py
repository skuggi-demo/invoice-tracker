"""Command line: `python -m invoices list` and `python -m invoices show <number>`."""

import argparse
import sys
from datetime import date

from invoices.formatting import format_amount, format_date
from invoices.storage import load_invoices
from invoices.totals import invoice_total, is_overdue


def list_invoices(today: date) -> None:
    for invoice in load_invoices():
        status = "overdue" if is_overdue(invoice, today) else ("paid" if invoice.paid else "open")
        print(
            f"{invoice.number}  {invoice.customer:<24} "
            f"due {format_date(invoice.due_on)}  "
            f"{format_amount(invoice_total(invoice)):>12}  {status}"
        )


def show_invoice(number: str) -> int:
    for invoice in load_invoices():
        if invoice.number == number:
            print(f"Invoice {invoice.number} for {invoice.customer}")
            print(f"Issued {format_date(invoice.issued_on)}, due {format_date(invoice.due_on)}")
            for item in invoice.items:
                line = item.quantity * item.unit_price
                print(f"  {item.quantity} x {item.description:<28} {format_amount(line):>12}")
            print(f"  {'Total':<32} {format_amount(invoice_total(invoice)):>12}")
            return 0
    print(f"No invoice {number}", file=sys.stderr)
    return 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="invoices")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="list every invoice")
    show = commands.add_parser("show", help="show one invoice")
    show.add_argument("number")
    args = parser.parse_args(argv)

    if args.command == "list":
        list_invoices(date.today())
        return 0
    return show_invoice(args.number)
