from invoices.formatting import format_amount


def test_amount_has_a_dollar_sign_and_two_decimals():
    assert format_amount(1234.5) == "$1,234.50"


def test_zero_amount():
    assert format_amount(0) == "$0.00"
