# Customer Behaviour Analysis (WIP)

Analysing the **Online Retail** Excel dataset — cleaning invoices, RFM scoring, simple cohort table, revenue by country.

```bash
pip install -r requirements.txt
python run_all.py
```

Outputs in `output/`. Data: `data/Online Retail.xlsx`.

## caveats
- cancellations removed (InvoiceNo starting with C)
- rows without CustomerID dropped

_Last updated autumn 2026 — not production code_
