# Handoff: continuing work on the grantmaking toolkit

For a person or a new AI session picking this up. Read [provenance/PROVENANCE.md](provenance/PROVENANCE.md) first: it says what David Reinstein asked for and what has been done.

## What it is
- Live site: https://grantmaking-toolkit.netlify.app/ (Netlify site `grantmaking-toolkit`, deployed from this folder by CLI; GitHub is not wired to auto-deploy).
- Repo: https://github.com/daaronr/grantmaking-toolkit (public; work on `main`).
- One file, `index.html`: tabs are `<section id=...>` blocks shown by hash (`#cea`, `#mc`, `#size`, `#wfm`, `#meta`, `#ev`, `#bench`, `#evid`, `#frame`, `#tools`, `#mine`, `#about`). Data lives in JS arrays near the bottom: `CEA_ROWS`, `PRESETS` (examples), `MCF` (Monte Carlo factors), `META`, `BENCH`, `EVID`, `FRAME`, `TOOLS`, `MINE`. Tooltips: any `data-tip` attribute.
- Spreadsheet: `grantmaking_templates.xlsx`, built by `python3 tools/make_xlsx.py <outpath>`. A Google Sheet copy (view-only link on the page) is updated by hand.

## How to deploy
```bash
netlify deploy --prod --site grantmaking-toolkit --dir . --no-build
```
Then check the live page shows the change. The site has a Netlify form (`estimates`); form detection is on. After any change to the form markup, run `netlify_forms_check.py --site grantmaking-toolkit` (in David's `claude_code_misc_work` repo) to confirm it is still registered. Submissions: Netlify dashboard → Forms → estimates. The site is on the daily spam-audit watch list.

## Conventions
- Every figure on the page needs a source link and a tag: *read* (source opened) or *snippet* (search summary only). Don't add a number you haven't checked.
- Keep each adjustment separate and explained; avoid double-counting discounts.
- Keep "Why these numbers" notes honest about what is sourced and what is judgement.
- Hypothes.is: comments from `daaronr` are David's. Reply with text starting "Claude: " from The Unjournal account (`tools/hyp_reply.py`; token `hypothesis_PAT` from a local `.env`, never committed). Replies must set `permissions.read` to the parent's group or they are invisible.
- Writing: plain, careful, no hype, no decorative emojis. Don't name The Unjournal's evaluators.
- Update `provenance/PROVENANCE.md` when David gives new direction, quoting his words.

## Open items (10 Dec 2026)
- All eight examples are now built from sources (notes in `provenance/research_notes/`), but several discounts are still judgement; a person should check each "Why these numbers" note against its links.
- The animal examples' DALY-equivalents are contentious by design; keep the caveats with them.
- Google Sheet lags the Excel template (new funging row, sourced SMS numbers): re-import `grantmaking_templates.xlsx` into it by hand.
- Estimates form: Netlify emails contact@unjournal.org on each submission (site email hook). Submitters who give an address get a fixed-text confirmation from contact@, sent by a job on David's Mac (`netlify_form_receipts.py` in `claude_code_misc_work`, every 15 minutes while the Mac is awake).
- Fable review: see `provenance/REVIEW_fable.md` for suggested improvements not yet made.
