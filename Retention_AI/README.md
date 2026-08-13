# Frontend — Intervention Wallet

A dependency-free (no build step) HTML/CSS/JS dashboard for retention
managers: score customers, review SHAP-driven "why," and spend a literal
**retention wallet** — a budget of credits — on interventions per customer.

Talks to the FastAPI backend (`/api/...`) when available; falls back to
realistic demo data otherwise so the UI is always presentable standalone.

## Run
Just open `index.html` in a browser, or serve it:
```bash
python -m http.server 5173
```
Set `window.API_BASE` in `js/api.js` if your backend isn't on `localhost:8000`.

## Design system
- **Ink** `#0F0E1B` background · **Panel** `#1A1830` surfaces
- **Brass** `#C9A227` — value / balance accent (the "wallet" metal)
- **Signal Coral** `#E1573F` — churn risk
- **Ledger Teal** `#33A382` — saved / positive outcomes
- Display type: Space Grotesk (condensed geometric headers)
- Body type: Inter
- Ledger/numeric type: IBM Plex Mono — every currency and probability figure
  renders in mono, so the wallet reads like a real financial ledger.
