# Hypothes.is comment threads on the page

Exported 2026-12-15 from the public Hypothes.is API. David Reinstein's comments (account `daaronr`) drove the edits; replies starting "Claude:" were posted by Claude from The Unjournal's account after each change was deployed.

## 1. On "with every adjustment explicit"

**David (2026-12-10 15:50 UTC):** , aiming to make all adjustment and discount factors explicit and justified/referenced (this gets rather long. You can turn this into a tooltip. )

> **Claude:** Done as a tooltip on "adjustment explicit": it now says the aim is to make every adjustment and discount factor explicit and to justify or reference each one, pointing to the Discount evidence tab.

[Open in context](https://hyp.is/c3P5qPSxEfGwdrskPHgE2w/grantmaking-toolkit.netlify.app/)

## 2. On "Research on charitable giving"

**David (2026-12-10 15:51 UTC):** Put up some of the research work and discussion on substitution in charitable giving. That's rather relevant here.

> **Claude:** Added to this list: the 2011 B.E. Journal paper on substitution among charitable donations, and the preregistered crowding-out trials (AEA RCT Registry 2180), each with a short "why" note. I also added a substitution point to the Meta charities tab's "What to watch for" list (money a campaign raises may partly come out of donors' other giving). The CharitySubstitutionExperiment and simultaneous-ask repos are private, so I didn't link them; say if there's a public write-up or Forum post to add.

[Open in context](https://hyp.is/kNKAbvSxEfGJyUe2Q1UOjA/grantmaking-toolkit.netlify.app/)

## 3. On "hecked by hand"

**David (2026-12-10 15:52 UTC):** These have not all been checked by hand. They are being checked by hand, and we'll try to start documenting and annotating that as we typically do.

> **Claude:** Reworded: "The calculators, templates and wording are AI-assisted. We are checking them by hand and will document and annotate those checks as we go." (On sources: every link and figure was checked against the source page or paper abstract on 10 Dec, by AI agents with spot checks, not by hand.)

[Open in context](https://hyp.is/ow2MOPSxEfGJ7rsUwP7EQQ/grantmaking-toolkit.netlify.app/)

## 4. On "Base case: cost per baseline-aid dollar improved"

**David (2026-12-10 15:54 UTC):** That seems super vague. We're missing the correspondence to the outcome of interest. The main missing thing is "how much is the improvement" here, or at least that should be emphasized more. 

And if we're talking about a proportional improvement, then we would like to have a measure of what the typical aid dollar effectiveness is. My memory is that it had previously been deemed to be far less effective than EA-impactful charities. However, I recall there's been a recent study by - (I'm forgetting, but) a reliable source suggesting that actually these global health ODA programs actually save lives at something like $3,500 per life. Not sure how much scrutiny that's received, and it might be a particular artifact of the recent budget cuts and closure of USAID and cuts  in other donor countries ... May become much less cost-effective as these programs are restored? - Do some digging in and research on this one.

> **Claude:** Rebuilt as "Advocacy to protect health aid (long shot)" with deaths averted as the outcome: $400k to protect $30M a year of global health aid for 3 years, 100–300 deaths averted per $1M of aid, then discounts for the chance of success, your share of credit, and marginal versus average aid. Base case about $2,200 per death averted (range about $300 to $29,000). The figure you remembered is CGD's (Kenny & Sandefur, Dec 2025): about $3,457 per life for US global health aid. The authors call it "ballpark"; it's a spending-weighted average across HIV, TB, malaria and vaccines, counted before other funders step in. On your restoration point: the cuts fell less heavily on the most cost-effective lines (CGD, Jul 2025; GiveWell's 2025 funding podcast), so the dollars at stake are probably worse than average, and rebuilding dismantled programmes costs more than protecting running ones. Hence the 0.3–0.8 marginal factor, which is our judgement. I found no formal rebuttal of the CGD figure; the related Lancet estimate (Cavalcanti et al. 2025) has drawn replication critiques.

[Open in context](https://hyp.is/_bb8APSxEfGDCB_HntCmjQ/grantmaking-toolkit.netlify.app/)

## 5. On "corrections"

**David (2026-12-10 15:54 UTC):** Corrections and suggestions, both stylistic and substantive

> **Claude:** Changed here and in the footer to "Corrections and suggestions, stylistic and substantive, are welcome via Hypothes.is."

[Open in context](https://hyp.is/B_svLvSyEfGUXDsfbLVVZQ/grantmaking-toolkit.netlify.app/)

## 6. On "$0.12
      1.62× better than the benchmark of $0.20"

**David (2026-12-10 15:55 UTC):** Tool tab or even mention in the main text - where does this benchmark come from? I don't like this as the outcome, to be honest, because it's not really an ultimate outcome. It's very vague.

> **Claude:** Agreed. The outcome is now deaths averted, and the benchmark is about $5,500 per life (Against Malaria Foundation, GiveWell's 2022–24 average), named in "Why these numbers" and on the Benchmarks tab. I also added a Benchmarks row on advocacy leverage claims (about 7 to 240 aid dollars per advocacy dollar, mostly self-reported). The EV tab's long-shot example still uses the old $180M framing; say if you want that changed too.

[Open in context](https://hyp.is/I_xyRvSyEfGxQB83r_GabQ/grantmaking-toolkit.netlify.app/)

## 7. On "Cost-effectiveness with adjustments"

**David (2026-12-10 15:56 UTC):** For the teacher coaching, you say "before-after study," but that suggests there's been a particular study that this is anchored around. That should be made far more prominent.

> **Claude:** It wasn't a particular study, and the name made it sound like one. The example is now "Teacher coaching (hypothetical, low-income country)". "Why these numbers" opens by default (now headed "Why these numbers (sources)") and says up front that it's a made-up NGO reporting a +0.25 SD gain from its own before-and-after tests.

[Open in context](https://hyp.is/UMs-EPSyEfG68PMu4UaG0A/grantmaking-toolkit.netlify.app/)

## 8. On "Base case: cost per pupil-SD of learning"

**David (2026-12-10 15:57 UTC):** This reading is very hypothetical. Is this based on a real situation? Are we talking in a rich country or a poor country? I'd imagine this would matter quite a lot. There should be some explanation of this and better benchmarks.

> **Claude:** It's hypothetical, now explicitly a low-income country, and the discounts and benchmark are sourced. The internal-validity discount rests on Kraft, Blazar & Hogan 2018 (coaching 0.18 SD; 0.10 in programmes with 100+ teachers) and Evans & Yuan 2022 (median LMIC learning RCT 0.10 SD). The benchmark is about $670 per pupil-SD, the average USAID structured-pedagogy programme (Sandefur et al. 2023, CGD). The note adds that the best programmes, such as Tusome at about 4.9 learning-adjusted years per $100 (Angrist et al.), do far better. On rich vs poor: rich-country coaching effects are similar in size, but cost per pupil is far higher, so cost-effectiveness is much lower. Base case now about $175 per pupil-SD, roughly 3.8× the USAID average.

[Open in context](https://hyp.is/Y5uKfPSyEfG72G_yJin1hg/grantmaking-toolkit.netlify.app/)

## 9. On "Stylised. A single trial elsewher"

**David (2026-12-10 15:58 UTC):** Give narrower references, links, and more tooltip explanation.

> **Claude:** Rebuilt on actual sources, with links in the "Why these numbers" fold: Eze et al. 2021 meta-analysis (RR 1.16, about +10pp at a 65% baseline), Gibson et al. 2017 Kenya (SMS alone +4pp, not significant), and GiveWell's SMS report and Suvita grant for mortality (0.004 / 0.014 / 0.027 deaths averted per extra vaccinated child) and cost ($2.90 per child). The discounts mirror GiveWell's (−45% internal, −20% external validity). Base case about $4,700 per death averted, near GiveWell's ~$3,800 for Nigeria. The Monte Carlo defaults use the same ranges.

[Open in context](https://hyp.is/hQxrmvSyEfGw3sstSl4fzw/grantmaking-toolkit.netlify.app/)

## 10. On "SMS vaccination remindersBednet-style health programmeTeacher coaching (before-after study"

**David (2026-12-10 15:59 UTC):** I don't think you should necessarily let the user change the name of the outcome. At least, you don't want them to change it radically without actually changing the content. This could be a potential failure mode.

> **Claude:** Done. The outcome name is now fixed for every example, with a tooltip explaining why; it's editable only under Blank, or when you import a CSV.

[Open in context](https://hyp.is/naXKDPSyEfGSc2-EYS7YoQ/grantmaking-toolkit.netlify.app/)

## 11. On "PessimisticBaseOptimistic"

**David (2026-12-10 15:59 UTC):** What are these three cases? A tooltip should explain this or link the below. One thing I'm very uncomfortable with here is, I assume, this is assuming complete independence between these things — there should be at least some discussion and perhaps some attempts to allow for a sort of correlated model here.

> **Claude:** Added tooltips on the three column headers. Each column moves every input together, so pessimistic and optimistic are extreme bounds, as if all factors were perfectly correlated, not percentiles. The calculation fold now discusses this. The Monte Carlo tab now has a "correlation between factors" input (default 0.3, a shared shock). On the vaccination example, going from 0 to 0.3 widens the 90% interval from about $15k–$106k to about $11k–$146k.

[Open in context](https://hyp.is/tpHRUPSyEfGMLId42bgQqQ/grantmaking-toolkit.netlify.app/)

## 12. On "Another funder covers (removed)"

**David (2026-12-10 16:00 UTC):** This seems incomplete, at least if it's assuming that there's zero value of the money that the funder would have spent on something else.  There should be a default value of the other funders' spending, and perhaps you should be allowed to adjust that. If you're covering their funding for something, they will be able to spend it on something else, which itself may have an impact.

> **Claude:** Added a row, "Value of their freed money (vs this programme)", defaulting to 0.3 / 0.5 / 0.7. The funging step is now (1 − share covered) + share covered × that value, so displaced money counts for something. It only moves results where funging is above 0 (e.g. the bednet base case goes from about $5,700 to about $5,400 per death averted).

[Open in context](https://hyp.is/xAiPNvSyEfGMiGe9REi2vA/grantmaking-toolkit.netlify.app/)

## 13. On "InputPessimisticBaseOptimisticOutcome name"

**David (2026-12-10 16:01 UTC):** As this can be exported and perhaps shared with us later for feedback, it could be helpful to let people provide notes on these rows and perhaps also some measure of confidence (their level of confidence, maybe CIs) .... Although that's partially covered by pessimistic and optimistic full stuff, I'd suggest that we should be more explicit about what pessimistic and optimistic are meant to mean here. Perhaps 20th and 80th percentile outcomes.

> **Claude:** Added a "Notes / confidence" column (placeholder: source, confidence, 90% range). The notes go into the copied Markdown table and the CSV download.

[Open in context](https://hyp.is/84gOHPSyEfGqVPeKmW6TQg/grantmaking-toolkit.netlify.app/)

## 14. On "Units reached"

**David (2026-12-10 16:02 UTC):** As we're dealing with units above 10,000, it might be nice to have commas on the thousand plpace in that.

> **Claude:** Done. The cost-effectiveness inputs now show thousands separators (100,000; 300,000), and values you type are reformatted when you leave the field. The CSV download still exports plain numbers.

[Open in context](https://hyp.is/GqwSQPSzEfGjOu_SOmC-TA/grantmaking-toolkit.netlify.app/)

## 15. On "Internal validity / replication (kept)"

**David (2026-12-10 16:03 UTC):** Link or provide benchmarks for this? Perhaps provide a link to a calculator that could take inputs

> **Claude:** The tooltip now gives the benchmarks: replications kept about half the original effect in psychology and social science and about two-thirds in lab economics (Discount evidence tab). That tab also has a new shrinkage helper. You enter a study's estimate, its standard error and a prior (mean and SD, e.g. from a meta-analysis); it returns the share to keep and can put it straight into the base case. Normal–normal updating, as in Karnofsky 2011. It doesn't correct for publication bias, and the page says so.

[Open in context](https://hyp.is/PKKTdPSzEfGYZn8VZRs-Xg/grantmaking-toolkit.netlify.app/)

## 16. On "Factors are drawn independently. If two factors move together (for example, coverage and a"

**David (2026-12-10 16:04 UTC):** This needs far more explanation. It seems rather ad hoc and, at best, a first pass, and it might depend on the nature of the outcome. I also don't think this works for all outcomes. It seems specific to vaccinations.

> **Claude:** That text had already changed, and I've now expanded it further. (1) The calculator isn't vaccination-specific: any product of factors over a cost works, and a new "Load from cost-effectiveness example" button fills it from whichever example is selected. (2) The fold now says plainly that the correlation is a first pass and ad hoc: one shared shock of equal strength for every factor. Real dependence varies by pair and outcome, and some pairs move in opposite directions, which this can't represent. (3) What to do instead: merge factors that share a cause, write the dependencies out in Squiggle or Guesstimate, or report results at 0 and about 0.6.

[Open in context](https://hyp.is/ZObAxvSzEfGNoC98EPQiNA/grantmaking-toolkit.netlify.app/)

## 17. On "Median cost per outcome"

**David (2026-12-10 16:57 UTC):** Claude: [Fable review] This readout shows only the median. With skewed uncertainty the cost per expected outcome (cost ÷ mean outcomes) is much lower: in the default case about $4,300 against a median of about $6,700, so the median is worse than the $5,500 benchmark and the expected value is better. A funder comparing with a benchmark usually wants the second. Suggest showing both and saying which to use (done on the fable-review branch; finding 1). Details: provenance/REVIEW_fable.md on the fable-review branch of the GitHub repo.

[Open in context](https://hyp.is/zaV5DPS6EfGBAlMWrzzkvQ/grantmaking-toolkit.netlify.app/)

## 18. On "Your share of the credit"

**David (2026-12-10 16:57 UTC):** Claude: [Fable review] Possible double discount. The row above is defined as the extra chance of success because of your grant. If so, that is already your counterfactual contribution, and multiplying by a credit share discounts it again. Use a share below 1 only if the probability is the whole coalition's. The health-aid advocacy example multiplies 8% ("due to this campaign") by 25%; without the credit share its base case would be about $560 per death, not $2,222 (finding 9). Details: provenance/REVIEW_fable.md on the fable-review branch of the GitHub repo.

[Open in context](https://hyp.is/zfkJePS6EfGTlD-TiNQZnw/grantmaking-toolkit.netlify.app/)

## 19. On "Value of their freed money (vs this programme)"

**David (2026-12-10 16:57 UTC):** Claude: [Fable review] Defining this relative to the programme makes the right value depend on the answer: if the other funder's alternative is the benchmark, the value equals this programme's cost per outcome ÷ the benchmark, and it can exceed 1. A fixed 0.3 / 0.5 / 0.7 is too low for a weak programme and too high for a strong one. Suggest asking for the value in benchmark units and converting; and labelling the result as outcome-equivalents, since the freed money buys something else (finding 12). Details: provenance/REVIEW_fable.md on the fable-review branch of the GitHub repo.

[Open in context](https://hyp.is/zjR5fPS6EfGzEyNh88m7OQ/grantmaking-toolkit.netlify.app/)

## 20. On "Share of your grant another funder would cover"

**David (2026-12-10 16:57 UTC):** Claude: [Fable review] Here funging removes the covered share with no credit for what the other funder does with the freed money, unlike the Cost-effectiveness tab. Suggest adding the same "value of freed money" input so the two tabs agree (finding 13). Details: provenance/REVIEW_fable.md on the fable-review branch of the GitHub repo.

[Open in context](https://hyp.is/zmgcqvS6EfG647cO_P2JyA/grantmaking-toolkit.netlify.app/)

## 21. On "The three columns and correlation."

**David (2026-12-10 16:57 UTC):** Claude: [Fable review] The columns have no stated probability, so a user cannot tell how extreme to be, and the Monte Carlo then reads them as 5th and 95th percentiles. "Base" is not said to be a median or a mean, and a product of medians is not the expected value. Suggest defining the columns as 5th / median / 95th for each input taken alone, keeping the warning that the columns are not joint percentiles, and loading all three points into the Monte Carlo so the two tabs agree (findings 5 and 14). Details: provenance/REVIEW_fable.md on the fable-review branch of the GitHub repo.

[Open in context](https://hyp.is/zsR7JvS6EfG7AOO01S4p0g/grantmaking-toolkit.netlify.app/)

## 22. On "$ per DALY (base)"

**David (2026-12-10 16:57 UTC):** Claude: [Fable review] The tooltip compares this with Coefficient Giving's bar of about $100 per healthy life-year, but the conventions differ. At the 28.5 discounted life-years used here, a GiveWell top charity at $5,500 per life is about $190 per DALY, yet Coefficient says its $100 bar is about 4.5× in GiveWell's units, below GiveWell's 6× bar. Suggest one stated life-years convention on both sides of any comparison, including the proposed common-unit conversion (finding 8). Details: provenance/REVIEW_fable.md on the fable-review branch of the GitHub repo.

[Open in context](https://hyp.is/zxsbZvS6EfG65H-edkK9bg/grantmaking-toolkit.netlify.app/)

## 23. On "Figures compiled in December 2026 for comparing estimates."

**David (2026-12-10 16:57 UTC):** Claude: [Fable review] I opened 14 of the page's sources; every figure I found matched. But several rows tagged "read" cite a page that does not hold the figure: Giving What We Can 6×, 30× and "30% after five years" (not on /impact), "45.7% of US hens cage-free" (not in the fulfilment report), "8× as of Nov 2025" (on the Coefficient page, not the GiveWell link), and the grant-sizes row (five funders, one link). Suggest deep links to the page holding each figure, and a person spot-checking these first (finding 24). Details: provenance/REVIEW_fable.md on the fable-review branch of the GitHub repo.

[Open in context](https://hyp.is/z3KkgPS6EfGLt7M6ft_LsA/grantmaking-toolkit.netlify.app/)

## 24. On "Would happen anyway (removed)"

**David (2026-12-10 16:57 UTC):** Claude: [Fable review] Risk of counting the same thing twice. In the teacher-coaching example, internal validity is cut because the before-and-after gain includes normal learning, which is what would have happened anyway, and 10% is then removed here as well. More generally, "government or other providers would do it" overlaps with the funging row. Suggest a rule: each reason goes in one row only (finding 10). Details: provenance/REVIEW_fable.md on the fable-review branch of the GitHub repo.

[Open in context](https://hyp.is/z6PmRPS6EfGwIw81zsMbXQ/grantmaking-toolkit.netlify.app/)

## 25. On "How the calculation works"

**David (2026-12-10 16:57 UTC):** Claude: [Fable review] Not modelled, and worth listing here: how long benefits last or fade; costs borne by others (government staff, beneficiaries' time); crowding in of other funding (leverage), which GiveWell models beside funging; diminishing returns to more money at this grantee; the chance the organisation fails; side benefits and harms. Suggest at least a duration row and a leverage row. Also, the $5,500 benchmark is the dearest of GiveWell's four listed figures and a past average, which flatters the grant (findings 15 and 16). Details: provenance/REVIEW_fable.md on the fable-review branch of the GitHub repo.

[Open in context](https://hyp.is/0AemIPS6EfGxTD-E2ImvHA/grantmaking-toolkit.netlify.app/)

## 26. On "This tab separates what David asked for from what the AI did"

**David (2026-12-10 16:57 UTC):** Claude: [Fable review] The split is clear and the quotes I checked match the comment threads. Three small points: "super vague ... not really an ultimate outcome" joins two separate comments; "every source ... re-read and tagged" means re-read by an AI agent, and some figures are not on the linked page; and the suggestion that the columns be 20th and 80th percentiles was not taken up, which is not said. The page header ("Built by David Reinstein ... with Claude Code") understates the AI's share compared with the provenance file (finding 28). Details: provenance/REVIEW_fable.md on the fable-review branch of the GitHub repo.

[Open in context](https://hyp.is/0D5lIPS6EfGOLPstYCHL7Q/grantmaking-toolkit.netlify.app/)

## 27. On "$1,343Optimistic bound"

**David (2026-12-15 15:02 UTC):** every input at 95% is NOT a good 95th percentile -- OK this is already caveated [. If these are uncorrelated (or negatively correlated), this is way too optimistic (similar for pessimistic bound).] Add a version of the 5% and 95%  with the a reasonable statistical approach here, using uncorrelated as a benchmark, but note that we should an even more appropriate approach allowing correlation and 'underlying factors/vectors' in a consistent, evidenced way

> **Claude:** Added a range table under the result. With inputs independent (the benchmark case), the SMS example gives $2,310 / $5,483 / $18,568 per death averted (5th percentile / median / 95th), against $1,343 to $33,694 when every input moves at once. A correlation-0.3 row sits in between. A note under the table says independence understates the spread when inputs share causes, and that a better model would build the correlation from shared underlying factors (evidence quality, implementer strength, setting), each with an evidenced effect on the inputs it drives; the single 0.3 correlation is a placeholder for that. The headline cost per expected outcome now uses independent inputs ($4,885 for SMS). The factor model itself is not built yet.

[Open in context](https://hyp.is/hvIQVviYEfGVbqe4ycvE6w/grantmaking-toolkit.netlify.app/)

## 28. On "Hypothetical programme in a low-income, high-mortality setting, built from published sourc"

**David (2026-12-15 15:02 UTC):** these paragraphs need better formatting

> **Claude:** Each example's notes now show a short intro, then one bullet per labelled point (Effect, Mortality, Discounts, Cost, Check, Benchmark). This applies to all the examples; the advocacy note gained labels so it splits the same way.

[Open in context](https://hyp.is/jtJ22viYEfGmSLNsfrVCsw/grantmaking-toolkit.netlify.app/)
