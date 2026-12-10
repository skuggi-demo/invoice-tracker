"""How amounts and dates are shown in the terminal."""

from datetime import date


def format_amount(amount: float) -> str:
    """1234.5 -> '$1,234.50'."""
    return f"${amount:,.2f}"


def format_date(value: date) -> str:
    """The date as shown in the invoice list."""
    return value.isoformat()
