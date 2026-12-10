# Grantmaking toolkit

Live: https://grantmaking-toolkit.netlify.app/

A single static page (`index.html`, vanilla JS, no build step) with calculators, benchmarks and sources for quick, transparent grant evaluation: cost-effectiveness with explicit adjustments, Monte Carlo ranges, grant sizing and exit, weighted factor models, meta-charity multipliers, discounting, long shots and the value of an evaluation.

- `grantmaking_templates.xlsx`: the cost-effectiveness and other calculators as a spreadsheet with live formulas (also as a [Google Sheet](https://docs.google.com/spreadsheets/d/1LrFLNqiBxi9_19PfT9zY7oer6BjG4DS8IUdeDuCWQzE/edit), updated by hand).
- Some example numbers are sourced, others stylised; each example's note says which. Source tags: `read` (source opened, Dec 2026), `snippet` (search summary only).
- Comments via Hypothes.is on the live page, or the "Send us your estimate" form (Netlify form `estimates`).

**How it was made, and what was David Reinstein's input versus the AI's:** [provenance/PROVENANCE.md](provenance/PROVENANCE.md). **To continue the work:** [HANDOFF.md](HANDOFF.md).

## Deploy

Netlify site `grantmaking-toolkit` (team `daaronr`), deployed from this folder with the CLI:

```bash
netlify deploy --prod --site grantmaking-toolkit --dir . --no-build
```

Form detection is on and the `estimates` form is registered. After changing the form markup, re-run the Netlify form check.

David Reinstein ([The Unjournal](https://www.unjournal.org)), built with Claude Code, December 2026.
