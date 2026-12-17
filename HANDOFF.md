# Handover: grantmaking toolkit (2026-12-10)

Checked as of 10 Dec 2026, about 1pm EST. For a new AI session or a person picking this up. Read this, then [provenance/PROVENANCE.md](provenance/PROVENANCE.md) (what David Reinstein asked for versus what the AI did) and [provenance/REVIEW_fable.md](provenance/REVIEW_fable.md) (an independent model review).

## Goal
A public, transparent toolkit for evaluating grants quickly: calculators with every adjustment explicit, sourced benchmarks and discount evidence, and an honest record of how it was made. David Reinstein (economist, co-director of [The Unjournal](https://www.unjournal.org)) wants to keep improving it in the open and be able to show others how it was built with AI help, step by step.

## Where things stand
- **Live:** https://grantmaking-toolkit.netlify.app/ (Netlify site `grantmaking-toolkit`, team `daaronr`; deployed from this folder by CLI, not built from GitHub).
- **Repo:** https://github.com/daaronr/grantmaking-toolkit, public, `main`, clean and pushed (last commit "Form confirmation note; make advocacy credit split explicit").
- **Page:** 12 tabs in one `index.html`: cost-effectiveness (8 sourced examples plus Blank), Monte Carlo, size & structure, weighted factors, meta charities, EV & discounting (incl. value of information), benchmarks, discount evidence (incl. shrinkage helper), frameworks, tools elsewhere, Reinstein & The Unjournal, How this was made.
- **Form:** Netlify form `estimates` (registered; detection on). Each submission emails contact@unjournal.org (Netlify email hook). Submitters who give an address get a fixed-text confirmation from contact@, sent by `netlify_form_receipts.py` in David's private `claude_code_misc_work` repo (launchd, every 15 min while his Mac is awake). The site is on the daily Netlify spam-audit watch list.
- **Spreadsheet:** `grantmaking_templates.xlsx`, built by `tools/make_xlsx.py`, matches the page. The [Google Sheet copy](https://docs.google.com/spreadsheets/d/1LrFLNqiBxi9_19PfT9zY7oer6BjG4DS8IUdeDuCWQzE/edit) lags.
- **Hypothes.is:** David's 19 comments (17 on 10 Dec, 2 on 15 Dec) are all applied and answered ([provenance/hypothesis_threads.md](provenance/hypothesis_threads.md)). Ten "Claude: [Fable review]" suggestions are on the page, not yet responded to. No live annotation session is running.

## Decided
- Every figure carries a source link and a tag: *read* (source opened) or *snippet* (search summary only). Examples say which numbers are sourced and which are judgement. (David, 10 Dec)
- Each input's pessimistic, base and optimistic values are its 5th percentile, median and 95th percentile, judged on its own. Each column's result moves all inputs together, so the pessimistic and optimistic results are extreme bounds, not percentiles of the result. The cost per expected outcome (simulated, inputs independent since 15 Dec) is shown beneath the base case. Correlation is handled, roughly, in the Monte Carlo. (13 Dec, after David chose "Start with 1". His comment 14 had suggested 20th/80th; 5th/95th was used so the Monte Carlo reads the same numbers. Comment 12 for the correlation.)
- Funging credits what the other funder does with the money you free up, on both the cost-effectiveness and meta-charity tabs. (David's comment 13) Since 15 Dec, on the cost-effectiveness tab that value is set relative to the benchmark and converted at the benchmark rate (review finding 12). It is additive, so the simulation draws it separately; since 17 Dec the Monte Carlo tab has its own funging and leverage rows, drawn the same way, so both tabs give identical figures. Examples whose benchmark is far from the programme need their own value (fish: 0.01). Leverage (since 15 Dec) is funging in reverse and uses the same value for what pulled-in money would otherwise do. Persistence and leverage default to 1 and 0, and neutral rows are skipped in the simulation so the seeded results don't shift. The benchmark row is a range (strictest / best guess at the margin / most lenient); freed and leveraged money are converted at the base benchmark in every column, and the column's own benchmark is used only for the comparison.
- Life-years convention: a child's death averted = 28.5 DALYs (65 years at 3%). Per-year bars in GiveWell's units (e.g. Coefficient's $100) are compared with a second figure at about 50 healthy years per child death (GiveWell moral weights 116 ÷ 2.3), shown for death-based examples. (15 Dec, review item 4)
- The range table under the result uses independent inputs as the benchmark case, with correlation 0.3 and the all-at-once bounds beside it. (David's comment, 15 Dec)
- The outcome name is locked except under Blank. (David's comment 11)
- Advocacy example: 4–15% is the whole coalition's added chance of success; 15–40% is this campaign's share. Count each once. (10 Dec, after Fable flagged a possible double count)
- The provenance tab credits Elevate Philanthropy's approach and Joey Savoie's essays as influences. It does not mention any application or programme, and should not. (David, 10 Dec)
- Animal examples show DALY-equivalents, with a prominent caveat that the conversion is contentious. (David asked for extensions "with public caveats and notes")

## Open: waiting on someone
- Google Sheet: re-import `grantmaking_templates.xlsx` into it (David, by hand; the Drive connector can't replace sheet contents).
- Two test submissions in Netlify → Forms → estimates can be deleted (David).
- Whether to answer or act on the ten Fable suggestions posted on the page (David).

## Next steps
1. Work through [REVIEW_fable.md](provenance/REVIEW_fable.md) section 5. Items 1–8 are done (10–17 Dec), except item 5's check by a person. Next: item 9 (weighted factors: the smallest weight change that flips the winner, per rival), then 10.
2. A person (David) opens the links in [provenance/SPOTCHECK_item5.md](provenance/SPOTCHECK_item5.md) and ticks each row, GiveWell first (scripts can't fetch GiveWell, so that row is tagged *snippet*). Then change tags or wording where a figure doesn't hold. Sources in a data row can be one URL or a list of [label, URL] pairs (`srcLinks`).
3. Keep `provenance/PROVENANCE.md` current: quote David's new requests and comments, and add each scripted edit to `tools/edit_rounds/`.
4. If David wants a narrative "how this was built" write-up for others, draft it from PROVENANCE.md, the commit log and the Hypothes.is threads.

## Don't
- Don't mention David's job applications, application programmes or private study notes anywhere public: page, repo, commits, annotations.
- Don't name The Unjournal's evaluators.
- Don't publish, email or post on David's behalf without his OK. Hypothes.is replies to his own comments on this page are fine; reply to other people's comments only with his approval.
- Don't change the receipt email text or the notification setup without telling David; it sends from contact@unjournal.org.
- Don't commit tokens (`hypothesis_PAT` lives in a local `.env`, never in the repo).

## Gotchas
- Deploy: `netlify deploy --prod --site grantmaking-toolkit --dir . --no-build`, then check the live page. Run `netlify_forms_check.py --site grantmaking-toolkit` after touching the form markup.
- Page tools don't run on a `file://` preview; use a draft deploy (`netlify deploy` without `--prod`) and test in a browser.
- GiveWell blocks automated fetches and shows a captcha. Wayback `id_` snapshots (`web.archive.org/web/<timestamp>id_/<url>`) worked; the r.jina.ai proxy now returns 401. Cite the canonical givewell.org URL.
- Hypothes.is replies must set `permissions.read` to the parent's group, or only the poster can see them. Scripts: `tools/hyp_list.py`, `tools/hyp_reply.py`, `tools/hyp_export.py`.
- Preset `why` text is HTML inside single-quoted JS strings: escape apostrophes as `\'`.
- `simulate()` and `ceaFactors()` are shared by the cost-effectiveness and Monte Carlo tabs; the seed is fixed (20261213), so the same inputs give the same draws. Monte Carlo rows are `[name, 5th, median, 95th]`; a blank median uses the middle of the range.
- To test page code from the browser tool, use `document.getElementById` and DOM events: the page's `$` and functions are not visible to the tool's script context.
- Example inputs accept commas (`num()` strips them); share-type Monte Carlo factors are logit-normal only when the whole range is below 1.

## Key files and links
- `index.html`: the whole site. Data arrays near the bottom: `CEA_ROWS`, `PRESETS`, `MCF`, `META`, `BENCH`, `EVID`, `FRAME`, `TOOLS`, `MINE`.
- `provenance/PROVENANCE.md`: David's inputs (quoted) versus the AI's work; influences; limits.
- `provenance/hypothesis_threads.md` / `.json`: all comment threads.
- `provenance/research_notes/`: research agents' source notes.
- `provenance/REVIEW_fable.md`: independent review, 29 findings, 10 suggestions.
- `tools/`: spreadsheet builder, Hypothes.is scripts, every scripted edit (`edit_rounds/`).
- https://github.com/daaronr/grantmaking-toolkit/commits/main: full change history.
