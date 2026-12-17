# Review of the grantmaking toolkit by Claude Fable 5.2

*10 Dec 2026. Written by Claude Fable 5.2 (an AI model, different from the Claude Opus 5.5 that built the page), at David Reinstein's request. I started from the public page and this repository only, with no access to the conversation in which the page was built. This is an AI review, not a human check. I read all of `index.html`, `PROVENANCE.md`, `HANDOFF.md`, the research notes and the Hypothes.is thread export; ran the page locally in a browser and exercised each calculator; and opened 14 sources (listed in section 4). I did not review `grantmaking_templates.xlsx`, `tools/make_xlsx.py` or the Google Sheet. I did not edit the four examples being rebuilt on `main` (bednet, cage-free, humane fish, effective-giving campaign), or any other example's numbers.*

## 1. Verdict

The calculators do what their formulas say. I found no arithmetic error in the cost-effectiveness chain, the Monte Carlo (the logit-normal shares and the one-factor correlation are implemented correctly), the shrinkage helper, the value-of-information tool (my closed-form check of the default case gives about $84,000 for perfect information, matching the simulation), present value or retention. The problems were at the edges: inputs silently dropped, labels that said slightly the wrong thing, a dangling reference, and no validation. Those are fixed on the `fable-review` branch.

The larger issues are method and framing, and they are judgement calls I have left for David:

1. The headline figures are medians or products of best guesses, while a funder comparing with a benchmark usually wants expected outcomes per dollar. In the default Monte Carlo the median cost per death averted is about $6,700 (worse than the $5,500 benchmark) and the cost per expected death averted is about $4,300 (better). The page showed only the first; it now shows both, but the cost-effectiveness tab still has no stated convention for what "base" means.
2. Three places discount the same thing twice, or can: the long-shot credit share, "would happen anyway" against internal validity in the teacher-coaching example, and the shrinkage helper applied to a pooled estimate.
3. The "value of their freed money" is defined relative to the programme being assessed, which makes it move with the answer. It would be steadier defined against the benchmark.
4. Sourcing is good for a two-day build, and every figure I could open matched (10 of 14 pages fully; 4 pages did not contain all the figures attributed to them). But "read" tags mean an AI agent read the source, and several rows cite a landing page for a figure that sits elsewhere.

Overall: useful as a teaching and first-pass tool, and honest about being AI-built. It should not yet be used to produce a number that goes into a real grant decision without a person checking the inputs, and the page says roughly that.

## 2. Findings

Severity: **bug** (code does something wrong or misleading), **claim** (wrong or unsupported), **method**, **clarity**. Locations are function names or data arrays in `index.html`.

| # | Severity | Where | What is wrong | Done / suggested |
|---|---|---|---|---|
| 1 | method | `mcRun`, Monte Carlo readout | Only the median cost per outcome was reported. With skewed uncertainty, cost ÷ mean outcomes is much lower (default: about $4,300 against a median of about $6,700), and it is the figure a risk-neutral funder should compare with a benchmark. "42% of draws beat the benchmark" and "expected value beats the benchmark" are both true of the default case; showing one alone misleads. | **Fixed**: "Cost per expected outcome" added to the readout and the copied summary, with a tooltip. Suggest the page take a position on which to lead with. |
| 2 | bug | `mcRun` | Factors with a blank, zero or negative end were silently left out (treated as 1). Loading the Blank example, or clearing one cell, gave a confident-looking result from fewer factors. | **Fixed**: a red line says how many factors were left out; also in the copied text. |
| 3 | bug | `mcLoad` | "Load from cost-effectiveness example" loaded shares whose optimistic value is 1 (external validity, implementation, not happening anyway, funging) as lognormal factors that exceed 1 in about 5% of draws, against the page's own advice ("enter 0.99 instead"). | **Fixed**: such ranges load with 0.99 as the top. Values are also rounded (was 0.8600000000000001). |
| 4 | clarity | `mcCopy`, Monte Carlo lead | Copied text said "each factor lognormal" (shares are logit-normal). Lead said "Factors are multiplied, then divided by cost" (it is cost divided by the product). | **Fixed**. |
| 5 | method | `mcLoad`, method note | The loaded median is the midpoint of pessimistic and optimistic on the log scale, not the base value, so the Monte Carlo median does not match the base case it was loaded from (SMS: effect median 0.00104 against base 0.0014). | **Noted** in the method text. Suggest a three-point input (5th, median, 95th) so the base value is used. |
| 6 | bug | `ceaCalc` | No validation. A share typed as 20 (for 20%) or a "removed" share above 1 gave negative outcomes and text such as "-0.045× worse than the benchmark". | **Fixed**: warnings for shares outside 0–1, non-positive outcomes, and a pessimistic column that is cheaper than base (or optimistic dearer). |
| 7 | clarity | `ceaCopy` | Markdown row read "Counterfactual death averteds", "pupil-SD of learnings". The benchmark multiple was not in the copied table. | **Fixed**. |
| 8 | claim | `ceaCalc` KPI tooltip ("$ per DALY") | Invited comparison with Coefficient Giving's "$100 per healthy life-year". The two use different life-years per death: at the 28.5 discounted years used here, a GiveWell top charity at $5,500 per life is about $190 per DALY and would fail a $100 bar, yet Coefficient says that bar is about 4.5× in GiveWell's units, below GiveWell's 6×. | **Fixed**: tooltip now says not to compare directly and why. Suggest the common-unit conversion under discussion state its life-years convention up front. |
| 9 | method | EV tab `evCalc`; "Advocacy to protect health aid" example | "Probability it works (because of you)" is defined as the extra chance from your grant, and is then multiplied by "your share of the credit". If the probability is already your marginal contribution, the credit share discounts it a second time. The advocacy example does this (8% "due to this campaign" × 25% credit): without the credit share its base case is about $560 per death rather than $2,222. | **Tooltips fixed** to say use one or the other. The example is unchanged: David should decide whether 8% is the campaign's or the coalition's. |
| 10 | method | "Teacher coaching" example; `CEA_ROWS` cf | Internal validity (0.4) is justified by "part of the gain is normal learning", i.e. what would have happened anyway, and the example then also removes 10% for "would happen anyway". Possible double count. More generally "would happen anyway" names "government, other providers", which overlaps with funging. | **Tooltip added** on how to count each once. Example unchanged; suggest setting its "would happen anyway" to 0 or explaining what it adds. |
| 11 | method | "Teacher coaching" example, benchmark | The base case comes out about 3.8× better than the USAID benchmark. That is driven by the assumed $9 per pupil against the benchmark's $200, not by anything about coaching. The benchmark ($670 per pupil-SD) divides $200 by 0.3 SD; the linked CGD page reports the effect as about 3 words per minute, and the research notes record that the authors call the SD figure "dubious". Summing SDs across pupils (0.05 SD for 20 pupils = 1 SD for one) is also a strong assumption. | Not changed. Suggest saying in the note that the result is mostly the cost assumption, and carrying the "dubious" caveat onto the page. |
| 12 | method | `ceaScen`, funging term | "Value of their freed money" is relative to this programme, so the right value depends on the answer: if the other funder's alternative is the benchmark, the value is (programme cost per outcome ÷ benchmark), which the tool already computes, and it can exceed 1. A fixed default of 0.3 / 0.5 / 0.7 is too low for a programme that is worse than the benchmark and too high for one much better. Also, the added-back value is reported in the programme's outcome units ("deaths averted") though it is some other good. | Not changed. Suggest asking for the freed money's value in benchmark units and converting, and labelling the result "outcome-equivalents" when funging is above 0. |
| 13 | method | `mtCalc` (Meta charities) | Funging here removes the covered share with no credit for the freed money, unlike the cost-effectiveness tab. This is the gap David's comment 13 raised, still open on this tab. | **Tooltip added**. Suggest adding the same "value of freed money" input. |
| 14 | method | Cost-effectiveness tab, three columns | "Pessimistic" and "optimistic" have no stated probability. David's comment 14 suggested 20th and 80th percentiles; the page chose "extreme bounds" and the Monte Carlo then reads them as 5th and 95th. A user cannot know how extreme to be. "Base" is not said to be a median or a mean, and a product of medians is not the expected value. | Not changed. Suggest: define the columns as 5th / median / 95th for each input taken alone, keep the warning that the columns are not joint percentiles, and point to the Monte Carlo for the joint range and the mean. |
| 15 | method | Benchmarks used in examples | "$5,500 per life (Against Malaria Foundation)" is the dearest of the four GiveWell figures listed ($3,500 to $5,500), an average over past grants, and GiveWell's own bar has since moved (8× to 6×). Using it flatters the grant being assessed. | Not changed (examples). Suggest a range ($3,500–5,500) or the marginal figure, and a sentence on average against marginal. |
| 16 | method | Whole cost-effectiveness tab: what is missing | No input for: how long benefits last or fade (the evidence tab cites fade-out but nothing uses it); costs borne by others (government staff, beneficiaries' time); crowding in (leverage), which GiveWell models alongside funging; diminishing returns to more money at this grantee; chance the organisation fails; benefits other than the main outcome; harms. | Not changed. Suggest at least a "duration / persistence" row and a "leverage" row, and a short "not modelled" list under "How the calculation works". |
| 17 | claim | `viCalc` help text | "see Claxton 1999 in the Discount evidence tab's sources": there is no such row. | **Fixed**: links to the paper (DOI checked via Crossref). |
| 18 | clarity | `viCalc` | Only the width of the 90% range is used; a range lopsided around the median is silently re-centred. The decision uses the mean (1.73 for a median of 1.2 with the default range), which surprises. | **Fixed**: tooltip and a bullet say so. |
| 19 | bug | `wfmCalc` | The sensitivity test moved 15 absolute points, which is the whole weight if weights sum to 10. It tests one pair of criteria only. | **Fixed**: 15% of total weight; lead says it is one test. Suggest reporting, for each rival, the smallest weight change that makes it win. |
| 20 | bug | `shCalc`, `shUse` | A prior of opposite sign, or further from zero than the estimate, gives a "kept share" below 0 or above 1, which was offered as an internal-validity value without comment. The button changes a field on another tab with little feedback. | **Fixed**: explained, not applied outside 0–1, clearer toast. |
| 21 | method | Shrinkage helper | Shrinking toward a meta-analytic mean when the study effect is already that pooled estimate (as in the SMS example) would discount twice. The output is entirely driven by the prior, with no default source for tau. | **Caution added**. Suggest a small table of prior means and spreads by field. |
| 22 | bug | `szCalc` | Blank or zero budget showed band "over 50%" and staged-exit advice. Offer and budget may cover different periods. | **Fixed**: shows "–"; offer labelled per year with a tooltip. |
| 23 | claim | Size tab, "Where the bands come from" | The essay gives 20% and 50% as examples ("e.g.") of the funder's share of the grantee's funding, with overlapping edges; the page presented them as rules. | **Fixed**: one sentence added. |
| 24 | claim | `BENCH`, `META`, `EVID`: figures not on the linked page | Tagged "read" but I could not find the figure on the linked page: Giving What We Can 6× (2023–24), 30× (2020–22) and "about 30% of pledgers still record donations after five years" (the /impact page gives only the 2025 figures; the others are presumably in the linked reports); "45.7% of US hens cage-free" (not in The Humane League's fulfilment report; the 92% is); 0.3 SD for USAID programmes (the CGD landing page gives words per minute; the SD is in the PDF); "8× as of Nov 2025" (on the Coefficient page, not the GiveWell link). "Typical grant sizes" for five funders links only to ambitiousimpact.com. | **Tag tooltip changed** to say what "read" means. Figures unchanged (I could not show any is wrong). Suggest deep links to the page that holds each figure, and one source per funder in the grant-sizes row. |
| 25 | claim | `BENCH` row 1 | "the benchmark is now doubling consumption at the $2.15/day poverty line" is loose. GiveWell says the benchmark is the value of giving cash to people in poverty, counting only the consumption gain, with baseline consumption assumed at $2.15 a day (2017 PPP). | Not changed; suggest rewording. |
| 26 | clarity | Monte Carlo defaults (`MCF`) | The default rows are described as "the vaccination-reminder example" but differ from it (children reached 90,000–110,000 against a fixed 100,000; "not happening anyway" 0.85–0.99 against 0.9–1). | Not changed. Suggest generating the defaults from the example. |
| 27 | clarity | Layout | On a narrow screen the Monte Carlo factor names are cut to a few letters ("Units rea", "Study eff"). Inputs are not saved or shareable by link, so a reload loses work (CSV export exists only on the first tab). | Not changed. Suggest a wider name column and state in the URL hash or localStorage. |
| 28 | clarity | "How this was made" tab | Accurate in substance; the quotes I checked match the thread export. Three points: (a) "super vague ... not really an ultimate outcome" joins two separate comments (4 and 6) as one quote; (b) "This led to every source in the Benchmarks and Discount evidence tabs being re-read and tagged" is stronger than finding 24 supports, and "re-read" means by an AI agent; (c) David's suggestion that the columns be 20th and 80th percentiles (comment 14) was not adopted, which the tab does not say. The page header says "Built by David Reinstein ... with Claude Code" while the provenance file says "almost entirely by an AI model"; the second is the more accurate. | **Updated** the review bullet only. Suggest fixing (a)–(c) and aligning the header with the provenance file. |
| 29 | clarity | Footer and header | "David Reinstein · The Unjournal" at the foot could be read as an Unjournal product or as Unjournal-evaluated. | Not changed. Suggest "a personal project; not evaluated by The Unjournal" if that is the case. |

Things I checked and found correct: the cost-effectiveness chain and break-even cost; SMS base case ($4,708 = $290,000 ÷ 61.6); the one-factor correlation (pairwise correlation rho on the latent normal scale; all factors enter as "more is better", so one positive correlation is coherent); logit-normal shares; quantile and "share of draws that beat" calculations; normal–normal updating in the shrinkage helper and in the value-of-information tool, including its decision rule on the posterior mean and its comparison of value with cost in benchmark dollars; the annuity formula (65 years at 3% = 28.45); expected lifetime 1 ÷ (1 − retention); CSV export and import, including quoted fields; the Netlify form's `res.ok` check and honeypot name.

## 3. Changes made (branch `fable-review`)

| Commit | What |
|---|---|
| `043680e` | Findings 1–4, 6–10 (tooltips only for 9 and 10), 13 (tooltip), 17–23; method-note text for 5; review status on the About tab and in `PROVENANCE.md` |
| `8948433` | Finding 24: what the "read" tag means |
| (this file's commit) | `provenance/REVIEW_fable.md` |

No example numbers were changed. The four examples being rebuilt on `main` were not touched; the other `PRESETS` lines were also left alone to avoid merge conflicts, so findings 9–11 and 15 need David's decision. Tested locally (served with `python -m http.server`, driven in a browser): default results unchanged ($4,708; 1.17× better), each new warning triggered and cleared, no console errors.

## 4. Sources opened for this review

Opened on 10 Dec 2026, with the figure found on the page unless noted.

| Source | Figures on the toolkit | Result |
|---|---|---|
| GiveWell, SMS reminders report (Aug 2024) | $2.90 per child; −45% and −20%; 2.7% × 52%; ~$3,800 per death; moral weight 116 | All match. GiveWell's $3,800 is before its −9% and −12% funding adjustments; the example's base case has no funging either, so the comparison is like for like |
| Eze, Lawani & Acharya 2021 (abstract via Europe PMC) | RR 1.16 (1.10–1.21), I² 90.4%, 32,712 infants | Match. RCT-only 1.13 is in a table I did not open |
| GiveWell, top charities | $3,500 / $4,000 / $4,500 / $5,500; $7; $6 | All match (2022–24 averages) |
| GiveWell, cost-effectiveness models | 6× bar as of May 2026; $2.15; GiveDirectly 3–4× | Match; see finding 25 on wording; "8×" is not on this page |
| Coefficient Giving, 2026 allocation | ~1,000× from ~2,000×; $100 per healthy life-year; ~4.5× in GiveWell units; one-off | Match. $427M not checked |
| CGD, Kenny & Sandefur (16 Dec 2025) | $3,457 per life; weighted average; "ballpark"; gross | Match |
| Giving What We Can, impact | 7×, $16M, $2.3M, $15,000, $100,000 | Match. 6×, 30× and "30% after five years" not on this page |
| Šimčikas 2019 (Rethink Priorities) | 9–120 years per dollar; 48–84%; 1–94%, mean 24% | Match (first two-thirds of the page read) |
| The Humane League, 2025 fulfilment report | 92% | Match. 45.7% not on this page |
| OECD press release (Apr 2026) | $174B; −23%; US $29B, −57%; ~6% | Match (174.3; 23.1%; 29.0; 56.9%; 5.8%) |
| Savoie, "How To Cut Your Funding" (Jul 2026) | 20% / 50% bands; thirds; 50% exit grant | Match, given as examples (finding 23) |
| The Unjournal, evaluation summary of the discount-rate review | 4% on log consumption = over 7% on levels | Match ("above most peers": the page says about the 67th percentile) |
| Sandefur et al. 2023 (CGD landing page) | $200 per pupil; 27 evaluations | Match. 0.3 SD not on this page |
| Claxton 1999 (Crossref record) | Reference only | Exists; link added |

Not opened (consistent with what I know of them, but unverified here): Open Science Collaboration 2015; Camerer et al. 2016 and 2018; Ioannidis et al. 2017; DellaVigna & Linos 2022; Bold et al. 2018; Vivalt 2020; Bailey et al. 2020; Kraft et al. 2018; Evans & Yuan 2022; Gibson et al. 2017; the animal-welfare, aid-policy (other than OECD) and meta-charity rows; all Effective Altruism Forum links (rate-limited).

## 5. Suggested improvements, in priority order

1. **Say what "base", "pessimistic" and "optimistic" mean, and report the mean as well as the median** (findings 1, 5, 14). This changes the answer in the page's own default case.
   *Status, added 13 Dec 2026 by Claude Opus 5.5 (not part of the review): done, along with findings 5 and 26. See PROVENANCE.md §1.5. Item 2 below was done on 10 Dec (commits `15aef5e` and `e21ef5d`), and so was the meta-charities half of item 3.*
2. **Remove the double discounts**: decide the credit-share convention and fix the advocacy example; fix or explain "would happen anyway" in the teacher-coaching example (findings 9, 10).
3. **Define the value of freed money against the benchmark**, not the programme, and add it to the Meta charities calculator (findings 12, 13).
   *Status, added 15 Dec 2026 by Claude Opus 5.5: done. See PROVENANCE.md §1.6.*
4. **Use one life-years convention** in any DALY or common-unit conversion and state it; drop or qualify the $100 comparison (finding 8).
   *Status, added 15 Dec 2026 by Claude Opus 5.5: done. GiveWell's moral weights (116 ÷ 2.3) imply about 50 healthy years per child death, which resolves the gap this finding inferred. See PROVENANCE.md §1.7.*
5. **Deep-link every figure to the page that contains it**, and have a person spot-check the rows in finding 24 first.
   *Status, added 15 Dec 2026 by Claude Opus 5.5: deep links done for the finding-24 rows after a second AI check, which found each figure and tightened some wording. The person's check is still to do: see SPOTCHECK_item5.md and PROVENANCE.md §1.8.*
6. **Add duration or persistence, and leverage, as inputs**, and list what is not modelled (finding 16).
   *Status, added 15 Dec 2026 by Claude Opus 5.5: done. Both rows are neutral by default; leverage is modelled as funging in reverse. See PROVENANCE.md §1.9.*
7. **Benchmarks as ranges, with average against marginal stated**; say that the teacher-coaching result is driven by the assumed cost (findings 11, 15).
   *Status, added 15 Dec 2026 by Claude Opus 5.5: done. The $5,500 base is kept as a rough marginal figure, with $3,500 as the strict end; see PROVENANCE.md §1.10.*
8. **A three-point Monte Carlo input** generated from the selected example, so the two tabs agree (findings 5, 26).
   *Status, added 17 Dec 2026 by Claude Opus 5.5: done. The three-point input came on 13 Dec. On 17 Dec the Monte Carlo tab got its own funging and leverage rows, so the two tabs give identical figures for every example. See PROVENANCE.md §1.11.*
9. **Weighted factors: report the smallest weight change that flips the winner**, per rival (finding 19).
10. **Tidy the provenance tab** (finding 28) and make the header match it; save inputs across reloads (finding 27).

The ten points above (in slightly different groupings) are also posted as public Hypothes.is annotations on the live page, each starting "Claude: [Fable review]" and tagged `fable-review`, from The Unjournal's Hypothes.is account: [list](https://hypothes.is/search?q=tag%3Afable-review+url%3Ahttps%3A%2F%2Fgrantmaking-toolkit.netlify.app%2F).

## 6. What I am unsure about

- Whether Coefficient Giving's life-years per death differ from 28.5 by the amount finding 8 implies: I inferred it from their statement that $100 per healthy life-year is about 4.5× in GiveWell's units, not from their valuation document.
- Whether the Giving What We Can and cage-free figures in finding 24 are wrong or merely on another page. I think the latter.
- Whether "cost per expected outcome" should lead. It depends on believing the upper tail of the ranges entered, and extreme-bound inputs loaded as 90% ranges overstate that tail.
- I reasoned about, but did not test, the spreadsheet template.
