# Grantmaking toolkit

Live: https://grantmaking-toolkit.netlify.app/

A single static page (`index.html`, vanilla JS, no build step) with calculators, benchmarks and sources for quick, transparent grant evaluation: cost-effectiveness with explicit adjustments, Monte Carlo ranges, grant sizing and exit, weighted factor models, meta-charity multipliers, discounting and long shots.

- `grantmaking_templates.xlsx`: the same calculators as a spreadsheet with live formulas (also as a [Google Sheet](https://docs.google.com/spreadsheets/d/1LrFLNqiBxi9_19PfT9zY7oer6BjG4DS8IUdeDuCWQzE/edit)).
- Example numbers are stylised. Source tags: `read` (source page read, Dec 2026), `snippet` (search snippet only), `recalled` (from the literature, not re-checked).
- Comments via Hypothes.is on the live page.

## Deploy

Netlify site `grantmaking-toolkit` (team `daaronr`), deployed from this folder with the CLI:

```bash
netlify deploy --prod --site grantmaking-toolkit --dir . --no-build
```

No forms on the page. If one is ever added, run the Netlify form-detection check first.

David Reinstein ([The Unjournal](https://www.unjournal.org)), built with Claude Code, December 2026.
