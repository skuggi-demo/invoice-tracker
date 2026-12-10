# Invoice tracker

A small command-line invoice tracker for freelancers and small shops.

```bash
python -m invoices list            # every invoice, its total and its status
python -m invoices show INV-1002   # one invoice, line by line
```

Invoices live in `data/invoices.json`. The customers are fictional.

## Development

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest
```
