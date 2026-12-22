# E-ledger explainer

An interactive explainer of E-ledger carbon accounting (Kaplan & Ramanna): E-assets, E-liabilities, a jurisdictional consumption ledger and the geological carbon equity (GCE), shown as T-accounts with every debit and credit. It walks through nine transactions, including a reversal when stored CO₂ leaks.

The explainer has three versions:

- **Standard**: follows the E-asset proto-standard v1.2.5, with tradable and nettable E-assets and contra accounts for netting.
- **Nettable only** (not the standard): one E-asset class, recognised only once CO₂ is stored.
- **Simplified** (not the standard): no contra accounts, plus an "E-liabilities transferred out" account.

A second tab, "What it adds to the standard", lists where the explainer fills gaps in the proto-standards and what each simplified version gives up.

Illustrative figures only.

## Run it

```
pip install -r requirements.txt
streamlit run app.py
```

On Windows you can double-click `run_app.bat`. `python cli.py` opens either page straight in your browser.

## Files

- `app.py`: Streamlit app showing the two pages as tabs
- `explainer.html`, `notes.html`: the two pages (self-contained HTML)
- `cli.py`: opens a page in the default browser
- `run_app.bat`: Windows launcher for the Streamlit app

## Sources

E-liability proto-standard v2 (SSRN, September 2025); E-asset proto-standard v1.2.5 (June 2026); Kaplan & Ramanna, E-ledgers carbon accounting (2025, 2026).
