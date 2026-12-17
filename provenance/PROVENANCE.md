# Provenance: how the grantmaking toolkit was made

*Written by Claude (Opus 5.5, in Claude Code) on 10 Dec 2026 at David Reinstein's request; checked against the conversation log and commit history. Corrections welcome.*

The [grantmaking toolkit](https://grantmaking-toolkit.netlify.app/) is a set of calculators and sourced reference material for evaluating grants transparently. It was built in about two days, almost entirely by an AI model, steered by David Reinstein's requests and his comments on the live page. This document separates **what David contributed** from **what the AI did**, so readers can judge each part.

## 1. David Reinstein's input

Quoted from his messages and comments, lightly trimmed. Square brackets mark Claude's paraphrase or a redaction of private context.

### 1.1 Original request (9 Dec 2026)
> "[Help me have] available an interface and tools ... spreadsheets, calculators, dashboards, linked references and tools for common methods and justifications e.g., for various discounting of effect sizes, comparative examples... ... my previous writings and work."

The first version was a private working page, built alongside private study notes on grantmaking practice. Those notes are not published.

### 1.2 Making it public (10 Dec 2026)
> "Cockpit page is cool, but let's 1. Host it on Netlify, 2. [remove references to the private context it was built in], 3. Use tooltips more to give fuller explanations and attributions/provenance throughout, folding boxes a bit more too, 4. add the hypothesis plugin and signposting, 5. link some gsheets/and or other interactive transparent shareable tools, 6. "Your work" should refer to David Reinstein/The Unjournal", 7. a few more "Cost-effectiveness with adjustments" examples, 8. some discussion/mention of the meta-charity implementations"

> "GitHub repo yes good. Verify unverified sources and claims. Move google sheet to [David's personal] account if possible"

> "old page should link new one"

### 1.3 Seventeen comments on the live page (Hypothes.is, 10 Dec 2026)
All public. Full text with Claude's replies: [hypothesis_threads.md](hypothesis_threads.md) (machine-readable: [hypothesis_threads.json](hypothesis_threads.json)).

| # | David's comment (shortened) | What changed |
|---|---|---|
| 1 | Make the aim explicit: "all adjustment and discount factors explicit and justified/referenced" (as a tooltip) | Tooltip on the header |
| 2 | "Put up some of the research work and discussion on substitution in charitable giving" | Reinstein 2011 and the crowding-out preregistration added; substitution pitfall on the Meta charities tab |
| 3 | "These have not all been checked by hand. They are being checked by hand" | Status wording changed throughout |
| 4 | Aid example: "super vague ... missing the correspondence to the outcome of interest" | Rebuilt to count deaths averted |
| 5 | Invite "corrections and suggestions, both stylistic and substantive" | Wording changed |
| 6 | Benchmark "not really an ultimate outcome. It's very vague" | Same rebuild as 4; CGD and advocacy-leverage benchmarks added |
| 7 | Teacher coaching "before-after study" suggests a particular study; make that prominent | Renamed "hypothetical, low-income country"; "Why these numbers" opens by default |
| 8 | Coaching benchmark "very hypothetical ... rich country or a poor country?" | Sourced discount and benchmark; rich vs poor note |
| 9 | "engineer a way to export this to a spreadsheet and also import" | CSV download and import |
| 10 | SMS example: "Give narrower references, links, and more tooltip explanation" | Rebuilt on a meta-analysis, a trial and GiveWell parameters |
| 11 | Don't let users rename the outcome without changing the content: "a potential failure mode" | Outcome name fixed except under Blank |
| 12 | What are the three columns? "assuming complete independence ... perhaps ... a sort of correlated model" | Column tooltips; correlation input in the Monte Carlo |
| 13 | Funging "assuming that there's zero value of the money that the funder would have spent on something else" | New input: value of the freed money |
| 14 | Let people add "notes on these rows and perhaps also some measure of confidence"; define pessimistic and optimistic | Notes column; tooltips say the columns are extreme bounds, not percentiles |
| 15 | Commas in large numbers | Thousands separators |
| 16 | Internal validity: "Link or provide benchmarks ... a calculator that could take inputs" | Benchmarks in tooltip; shrinkage helper |
| 17 | Monte Carlo independence text "rather ad hoc ... I also don't think this works for all outcomes. It seems specific to vaccinations" | Fuller, franker notes; load any example into the Monte Carlo |

Comment 12 and comment 13 changed the method, not just the presentation.

### 1.4 Extensions, provenance and review (10 Dec 2026)
After Claude listed weak spots and possible extensions, David wrote:
> "Fix what you can now based on your above comments. Extensions as you suggested with public caveats and notes. Allow people to submit their estimates with perhaps feedback embedded as you say in a [Netlify] form ... for us to continue improving this. Prepare a handoff/export of everything that was used to create this ... clearly document the PROVENANCE and how it was created on the page and in linked resources. ... queue an agent to run a critical and constructive look at these tools ... with Claude Fable and make obvious adjustments and comment on suggested improvements ... make it clear and highlight what things were specifically my input either in the initial prompt or within the successive feedback with hypothesis"

### 1.5 Acting on the review (13 Dec 2026)
A new Claude Code session (Opus 5.5) gave David an orientation and three suggested next steps, drawn from section 5 of [REVIEW_fable.md](REVIEW_fable.md). He replied:
> "Start with 1"

Item 1 was: say what "base", "pessimistic" and "optimistic" mean, and report the mean as well as the median (Fable findings 1, 5, 14, 26). Claude chose the details:
- Each column is now each input's 5th percentile, median and 95th percentile, judged on its own. David's comment 14 had suggested "Perhaps 20th and 80th percentile outcomes". Claude used 5th and 95th instead, so that the Monte Carlo reads the same numbers; the page says so.
- The cost-effectiveness tab shows the cost per expected outcome (simulated, correlation 0.3) beneath the base case, and flags when the two fall on opposite sides of the benchmark. It does so for the bednet example: base case 1.05× better than the benchmark, expected value 1.02× worse.
- The Monte Carlo has a median column, loads each example's base value as the median, and starts from the first example. Both tabs use the same seeded draws, so they agree.

Edit script: [tools/edit_rounds/fix_round9.py](../tools/edit_rounds/fix_round9.py), plus small wording edits in the same commit.

### 1.6 Freed money, ranges, formatting (15 Dec 2026)
David asked:
> "Do item 3 and [run one pass over the Hypothes.is comments] just once"

Item 3 of the review's section 5 was: value the other funder's freed money against the benchmark, not the programme (finding 12). His two new comments on the page (full text in [hypothesis_threads.md](hypothesis_threads.md)):
> On "Optimistic bound": "every input at 95% is NOT a good 95th percentile -- OK this is already caveated [. If these are uncorrelated (or negatively correlated), this is way too optimistic (similar for pessimistic bound).] Add a version of the 5% and 95% with the a reasonable statistical approach here, using uncorrelated as a benchmark, but note that we should an even more appropriate approach allowing correlation and 'underlying factors/vectors' in a consistent, evidenced way"

> On the SMS example's notes: "these paragraphs need better formatting"

What Claude did, and the choices it made:
- **Freed money.** It is now valued per dollar relative to the benchmark and converted into the programme's outcome at the benchmark's cost per outcome: outcomes × (1 − covered) + covered × cost × value ÷ benchmark. The readout says how many outcome-equivalents that adds. Because the credit is now added rather than multiplied, the simulation draws the two funging inputs separately. The Monte Carlo tab, which only multiplies, takes funging as a fixed base-case ratio and says so.
- **Consequences for the examples.** When a programme is far worse than the benchmark, funging can now add outcomes. That is the point of finding 12, but it needed per-example values:
  - Bednets: freed money set at 0.4× the benchmark. That gives a net −33% in the base case, against GiveWell's −32%. The base case moves from about $5,200 to $5,400 per under-5 death.
  - Fish: freed money set at 0.01× the benchmark, because that benchmark is weak and about 80× better than the programme. Without this the pessimistic column came out cheaper than the base case.
- **Ranges (David's comment).** Under the result there is now a table of the 5th percentile, median, 95th percentile and cost per expected outcome. It has three rows: inputs independent (the benchmark case, as he asked), correlation 0.3, and all inputs at once (the bounds). Beneath it is a note that a better model would build correlation from shared underlying factors with evidenced effects. The headline cost per expected outcome now uses independent inputs.
- **Formatting (David's comment).** Every example's notes now render as a short intro plus one bullet per labelled point. The advocacy note gained labels so it formats like the others.

Edit scripts: [fix_round10.py](../tools/edit_rounds/fix_round10.py) and [fix_round10b.py](../tools/edit_rounds/fix_round10b.py), plus small edits in the same commit.

### 1.7 One life-years convention (15 Dec 2026)
Offered the review's fourth suggestion next, David replied:
> "Yes, item 4"

Item 4 was: use one life-years convention in any DALY or common-unit conversion, state it, and drop or qualify the comparison with Coefficient Giving's $100 per healthy life-year (finding 8). What Claude did:
- **Stated the convention.** The examples count a young child's death averted as 28.5 DALYs (65 years discounted at 3%). The note on common units, the DALY row's tooltip and the "$ per DALY" tooltip now say so.
- **Found the gap behind finding 8.** Two GiveWell moral weights already on the Benchmarks tab (*read* tags): an under-5 death is worth 116 units, and a year lived with disability averted is worth 2.3. Together they imply about 50 healthy years per child death (116 ÷ 2.3). Coefficient's $100 bar is in GiveWell's units, so it is comparable only on that count.
- **Added a figure.** For examples whose outcome is a child's death, the readout now also shows the cost per healthy year on GiveWell's count: SMS about $93, bednets about $106. A $5,500 top charity comes to about $110. That removes the apparent paradox Fable flagged: about $190 per DALY at 28.5 seemed to fail a bar that GiveWell's own 6× bar exceeds.
- **Qualified the Benchmarks row** for Coefficient Giving in the same way.
- **Did not verify one claim.** A search summary said Coefficient Giving (then Open Philanthropy) aligned its count of DALYs per death with GiveWell's moral weights, at about 51 years. Claude could not open the source: the Forum rate-limited, Coefficient's site refused the fetch, and an archive fetch was not permitted. The page therefore uses only the 116 ÷ 2.3 figures.

Edit script: [tools/edit_rounds/fix_round11.py](../tools/edit_rounds/fix_round11.py).

### 1.8 Deep links and source checks (15 Dec 2026)
Offered the review's fifth suggestion next, David replied:
> "Yes, item 5"

Item 5 was: deep-link every figure to the page that contains it, and have a person spot-check the rows in finding 24 first. What Claude did:
- **A second AI check.** Three Claude agents looked for each figure in finding 24 on its source and quoted the wording. Every figure was found, though some only through search excerpts.
- **Rows can cite several sources.** A row now links each figure to its own page (Meta charities, Benchmarks and Discount evidence tabs, and the example notes).
- **Wording corrected where the check showed it was loose.**
  - The Giving What We Can multipliers each name their evaluation (30× is the best guess; 9× is the conservative figure).
  - Five-year retention is "about 30%" in the 2023–24 evaluation; the 2025 evaluation says about 25% and still falling.
  - One for the World's 44% is derived from its report rather than stated, and its $4,363 figure rests on two pledges.
  - The 45.7% cage-free share is for June 2025 and comes from a separate Humane League article.
  - The CGD 0.3 SD figure now links to the working paper page, with the authors' own caveat.
  - Grant sizes are now averages for named periods, one source per funder.
- **The GiveWell row is now tagged *snippet*.** GiveWell's pages return a bot check to scripts, so its figures rest on search excerpts.
- **Not done: a person's check.** Item 5 asks for one. The rows to open by hand are listed in [SPOTCHECK_item5.md](SPOTCHECK_item5.md), GiveWell first.

Edit script: [tools/edit_rounds/fix_round12.py](../tools/edit_rounds/fix_round12.py).

### 1.9 Persistence, leverage and what is not modelled (15 Dec 2026)
Offered the review's sixth suggestion next, David replied:
> "Yes, item 6"

Item 6 was: add duration or persistence, and leverage, as inputs, and list what is not modelled (finding 16). What Claude did:
- **Persistence / duration (× as measured)**, default 1. A multiplicative row for how long a benefit lasts compared with what the study effect covers. Its tooltip says to treat the benchmark the same way.
- **Leverage (× your grant)**, default 0. This is other funders' money pulled in by the grant, treated as funging in reverse:
  - The extra money buys outcomes at this programme's rate.
  - It loses what it would otherwise have done, valued with the existing "value of their freed money" input.
  - Formula: outcomes = before funging × (1 − covered + leverage) + (covered − leverage) × cost × value ÷ benchmark.
  - The readout says how much leverage adds.
- **Both rows are neutral by default, so no example's result changes.**
  - A first version shifted the simulated "per expected" figures slightly, because neutral rows still drew random numbers. Neutral rows are now skipped, and every example reproduces its earlier figures (SMS $4,885, bednets $5,957).
  - Hand checks: leverage 0.5 on SMS gives $3,661 per death averted; persistence 0.5 doubles the cost to $9,416.
- **Example notes.**
  - Teacher coaching keeps persistence at 1. Learning gains fade, but the benchmark is also an end-of-programme measure, so both sides would need adjusting.
  - The advocacy example keeps leverage at 0, because the aid at stake is already in its reach.
- **"What this does not model"** under "How the calculation works": costs borne by others, diminishing returns, chance the organisation fails, other benefits, harms, shared credit, timing, and uncertainty about values. Each says which existing row can stand in, if any.
- **Elsewhere.** The simulation, the Monte Carlo loader (whose fixed row now covers funging and leverage together), the copied table, CSV import (older files get the defaults) and the spreadsheet template all include both rows.

Edit scripts: [tools/edit_rounds/fix_round13.py](../tools/edit_rounds/fix_round13.py), [fix_round13b.py](../tools/edit_rounds/fix_round13b.py).

### 1.10 Benchmarks as ranges; what drives the teacher example (15 Dec 2026)
Offered the review's seventh suggestion next, David replied:
> "Yes, item 7"

Item 7 was: benchmarks as ranges, with average against marginal stated, and say that the teacher-coaching result is driven by the assumed cost (findings 11, 15). What Claude did:
- **The benchmark row holds a range.** Its three columns are the strictest plausible alternative (the cheapest cost per outcome), the best guess of what the money would do at the margin, and the most lenient. Base values are unchanged, so no base result or simulated figure changes. The readout adds "Against the benchmark range": the base case against both ends.
- **Ranges chosen** (the reasoning is in each example's note):

  | Example | Benchmark range (strictest / base / most lenient) | Basis |
  |---|---|---|
  | Deaths (SMS, bednets, advocacy) | $3,500 / $5,500 / $5,500 | GiveWell's 2022–24 top-charity averages run $3,500–5,500. These are averages; a marginal dollar today probably does less, since GiveWell lowered its bar from 8× to 6× (a *snippet*-tagged row). So the base keeps $5,500, the dearest average, and the strict end uses $3,500. |
  | Teacher coaching | $113 / $670 / $670 | $113 pairs USAID's size-weighted cost of about $34 per pupil with the same 0.3 SD. That pairing is the page's assumption, so it is added to the spot-check list. |
  | Cage-free | $0.0083 / $0.10 / $0.10 | The ends of Šimčikas's 9.6–120 per dollar |
  | Pledges | $0.14 / $0.40 / $0.67 | GWWC's 7× average, then 2.5× and 1.5× |
  | Fish | one weak figure | Unchanged |

- **Effect on the verdicts:** SMS goes from 1.35× worse to 1.17× better than the benchmark across its range; cage-free from 7.2× worse to 1.7× better.
- **One fix along the way.** At first, freed money was converted at each column's own benchmark. That made the pessimistic bound *less* pessimistic (SMS $33,694 → $27,845), because a cheaper benchmark makes the other funder's money worth more. Conversion now uses the base benchmark in every column, so the bounds are back to their earlier values.
- **Average against marginal** is explained under "How the calculation works", in the benchmark row's tooltip and in the Benchmarks tab's intro.
- **Teacher coaching note** now says:
  - The result rests mostly on cost: the kept effect (about 0.06 SD per pupil) is a fifth of the benchmark's, and the programme wins only because it is assumed to be about 22 times cheaper.
  - It breaks even at about $37 per pupil, and at $200 per pupil it is about 4 times worse.
  - Summing pupil-SDs across pupils is a strong assumption, and the benchmark makes it too.
- **Spreadsheet template** follows: the SMS benchmark range is 3,500 / 5,500 / 5,500, and freed money is converted at the base value.

Edit scripts: [tools/edit_rounds/fix_round14.py](../tools/edit_rounds/fix_round14.py), [fix_round14b.py](../tools/edit_rounds/fix_round14b.py).

### 1.11 The two simulation tabs agree (17 Dec 2026)
Offered the review's eighth suggestion next, David replied:
> "Yes, item 8"

Item 8 was: a three-point Monte Carlo input generated from the selected example, so the two tabs agree (findings 5, 26). The three-point input and the example-based default rows were done on 13 Dec (§1.5). What was left, and what Claude did:
- **The gap.** The Monte Carlo tab only multiplies factors, so it took funging as a fixed base-case ratio. The cost-effectiveness tab draws funging as uncertain. So for any example with funging in any column (all seven, through their pessimistic columns), the two tabs gave different simulated figures.
- **The fix.** The Monte Carlo tab now has its own "Funging and leverage (added, not multiplied)" rows: share covered, value of their freed money, and leverage, each with a 5th percentile, median and 95th percentile. They are drawn exactly as on the cost-effectiveness tab, through the same simulation code. Loading an example fills them, and the fixed ratio row is gone.
- **Check.** For all seven examples, at correlation 0 and 0.3, the Monte Carlo tab now gives the same 5th percentile, median, 95th percentile and cost per expected outcome as the range table on the cost-effectiveness tab.

Edit script: [tools/edit_rounds/fix_round15.py](../tools/edit_rounds/fix_round15.py).

## 2. What the AI did

- **Model and tool.** Claude Opus 5.5 in Claude Code (Anthropic), working in this repository. It wrote all page code, calculators, the spreadsheet template ([tools/make_xlsx.py](../tools/make_xlsx.py)) and wording, and chose the example numbers.
- **Research.** Background Claude agents searched and read sources: one for source verification across the Benchmarks and Discount evidence tabs, one for the SMS and teacher-coaching examples ([research_notes/](research_notes/)), one for the remaining examples and the extensions. Figures were checked against the paper, abstract or page and tagged *read* or *snippet* on the page.
- **Live editing.** For each Hypothes.is comment: edit ([tools/edit_rounds/](../tools/edit_rounds/) has every scripted edit), deploy to Netlify, check the live page in a browser, reply "Claude: ..." from The Unjournal's Hypothes.is account ([tools/hyp_list.py](../tools/hyp_list.py), [tools/hyp_reply.py](../tools/hyp_reply.py)).
- **Review.** A review by Claude Fable 5.2 (a different Claude model, fresh context: it saw the public page and this repository, not the building conversation) was done on 10 Dec. Its findings, the fixes it made (branch `fable-review`) and its suggestions are in [REVIEW_fable.md](REVIEW_fable.md). It is an AI review, not a human check.
- **Every change** is in the [commit history](https://github.com/daaronr/grantmaking-toolkit/commits/main).

## 3. Influences

- **Elevate Philanthropy** and **Joey Savoie's essays** (Measured Life) shaped the framing: explicit discounts, sizing a grant by the grantee's dependence on you, exit rules, and non-grant levers. Specific essays are cited where used. Neither has reviewed or endorsed the page.
- GiveWell's published cost-effectiveness methods; Charity Entrepreneurship / Ambitious Impact's weighted factor models; Rethink Priorities, Giving What We Can and Animal Charity Evaluators reports; The Unjournal's public evaluations.
- David Reinstein's own research on substitution in charitable giving.

## 4. Known limits

- Not yet checked line by line by a person. Example numbers mix sourced figures and judgement; each example's note says which.
- The Monte Carlo correlation is a single shared shock; the value-of-information calculator is a simplified yes/no decision. Both say so on the page.
- The Google Sheet copy is maintained by hand and may lag the page; the Excel template is regenerated by `tools/make_xlsx.py`.

## 5. Files

| Path | What it is |
|---|---|
| `index.html` | The whole site (static HTML and JavaScript) |
| `grantmaking_templates.xlsx` | Spreadsheet template, built by `tools/make_xlsx.py` |
| `provenance/PROVENANCE.md` | This file |
| `provenance/SPOTCHECK_item5.md` | Figures awaiting a check by a person, with where each sits on its source |
| `provenance/hypothesis_threads.md` / `.json` | David's page comments and Claude's replies |
| `provenance/research_notes/` | Research agents' notes with sources |
| `provenance/REVIEW_fable.md` | Review by a second AI model (Claude Fable 5.2), 10 Dec 2026 |
| `tools/` | Build, Hypothes.is and edit scripts |
| `HANDOFF.md` | How to continue the work (for a person or a new AI session) |
