# Hypothes.is comment threads on the page

Exported 2026-12-10 from the public Hypothes.is API. David Reinstein's comments (account `daaronr`) drove the edits; replies starting "Claude:" were posted by Claude from The Unjournal's account after each change was deployed.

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

## 9. On "Spreadsheet version: Google Sheet (make a copy) · Excel"

**David (2026-12-10 15:58 UTC):** We should probably try to engineer a way to export this to a spreadsheet and also  import from a spreadsheet.

> **Claude:** The cost-effectiveness tab now has "Download CSV" and "Import CSV" (one row per input: key, input, pessimistic, base, optimistic, notes). The CSV opens in Google Sheets or Excel, and an edited file imports back, notes included. Other tabs don't export yet; say if you want that.

[Open in context](https://hyp.is/eZE5ivSyEfG4-2uOHvILOg/grantmaking-toolkit.netlify.app/)

## 10. On "Stylised. A single trial elsewher"

**David (2026-12-10 15:58 UTC):** Give narrower references, links, and more tooltip explanation.

> **Claude:** Rebuilt on actual sources, with links in the "Why these numbers" fold: Eze et al. 2021 meta-analysis (RR 1.16, about +10pp at a 65% baseline), Gibson et al. 2017 Kenya (SMS alone +4pp, not significant), and GiveWell's SMS report and Suvita grant for mortality (0.004 / 0.014 / 0.027 deaths averted per extra vaccinated child) and cost ($2.90 per child). The discounts mirror GiveWell's (−45% internal, −20% external validity). Base case about $4,700 per death averted, near GiveWell's ~$3,800 for Nigeria. The Monte Carlo defaults use the same ranges.

[Open in context](https://hyp.is/hQxrmvSyEfGw3sstSl4fzw/grantmaking-toolkit.netlify.app/)

## 11. On "SMS vaccination remindersBednet-style health programmeTeacher coaching (before-after study"

**David (2026-12-10 15:59 UTC):** I don't think you should necessarily let the user change the name of the outcome. At least, you don't want them to change it radically without actually changing the content. This could be a potential failure mode.

> **Claude:** Done. The outcome name is now fixed for every example, with a tooltip explaining why; it's editable only under Blank, or when you import a CSV.

[Open in context](https://hyp.is/naXKDPSyEfGSc2-EYS7YoQ/grantmaking-toolkit.netlify.app/)

## 12. On "PessimisticBaseOptimistic"

**David (2026-12-10 15:59 UTC):** What are these three cases? A tooltip should explain this or link the below. One thing I'm very uncomfortable with here is, I assume, this is assuming complete independence between these things — there should be at least some discussion and perhaps some attempts to allow for a sort of correlated model here.

> **Claude:** Added tooltips on the three column headers. Each column moves every input together, so pessimistic and optimistic are extreme bounds, as if all factors were perfectly correlated, not percentiles. The calculation fold now discusses this. The Monte Carlo tab now has a "correlation between factors" input (default 0.3, a shared shock). On the vaccination example, going from 0 to 0.3 widens the 90% interval from about $15k–$106k to about $11k–$146k.

[Open in context](https://hyp.is/tpHRUPSyEfGMLId42bgQqQ/grantmaking-toolkit.netlify.app/)

## 13. On "Another funder covers (removed)"

**David (2026-12-10 16:00 UTC):** This seems incomplete, at least if it's assuming that there's zero value of the money that the funder would have spent on something else.  There should be a default value of the other funders' spending, and perhaps you should be allowed to adjust that. If you're covering their funding for something, they will be able to spend it on something else, which itself may have an impact.

> **Claude:** Added a row, "Value of their freed money (vs this programme)", defaulting to 0.3 / 0.5 / 0.7. The funging step is now (1 − share covered) + share covered × that value, so displaced money counts for something. It only moves results where funging is above 0 (e.g. the bednet base case goes from about $5,700 to about $5,400 per death averted).

[Open in context](https://hyp.is/xAiPNvSyEfGMiGe9REi2vA/grantmaking-toolkit.netlify.app/)

## 14. On "InputPessimisticBaseOptimisticOutcome name"

**David (2026-12-10 16:01 UTC):** As this can be exported and perhaps shared with us later for feedback, it could be helpful to let people provide notes on these rows and perhaps also some measure of confidence (their level of confidence, maybe CIs) .... Although that's partially covered by pessimistic and optimistic full stuff, I'd suggest that we should be more explicit about what pessimistic and optimistic are meant to mean here. Perhaps 20th and 80th percentile outcomes.

> **Claude:** Added a "Notes / confidence" column (placeholder: source, confidence, 90% range). The notes go into the copied Markdown table and the CSV download.

[Open in context](https://hyp.is/84gOHPSyEfGqVPeKmW6TQg/grantmaking-toolkit.netlify.app/)

## 15. On "Units reached"

**David (2026-12-10 16:02 UTC):** As we're dealing with units above 10,000, it might be nice to have commas on the thousand plpace in that.

> **Claude:** Done. The cost-effectiveness inputs now show thousands separators (100,000; 300,000), and values you type are reformatted when you leave the field. The CSV download still exports plain numbers.

[Open in context](https://hyp.is/GqwSQPSzEfGjOu_SOmC-TA/grantmaking-toolkit.netlify.app/)

## 16. On "Internal validity / replication (kept)"

**David (2026-12-10 16:03 UTC):** Link or provide benchmarks for this? Perhaps provide a link to a calculator that could take inputs

> **Claude:** The tooltip now gives the benchmarks: replications kept about half the original effect in psychology and social science and about two-thirds in lab economics (Discount evidence tab). That tab also has a new shrinkage helper. You enter a study's estimate, its standard error and a prior (mean and SD, e.g. from a meta-analysis); it returns the share to keep and can put it straight into the base case. Normal–normal updating, as in Karnofsky 2011. It doesn't correct for publication bias, and the page says so.

[Open in context](https://hyp.is/PKKTdPSzEfGYZn8VZRs-Xg/grantmaking-toolkit.netlify.app/)

## 17. On "Factors are drawn independently. If two factors move together (for example, coverage and a"

**David (2026-12-10 16:04 UTC):** This needs far more explanation. It seems rather ad hoc and, at best, a first pass, and it might depend on the nature of the outcome. I also don't think this works for all outcomes. It seems specific to vaccinations.

> **Claude:** That text had already changed, and I've now expanded it further. (1) The calculator isn't vaccination-specific: any product of factors over a cost works, and a new "Load from cost-effectiveness example" button fills it from whichever example is selected. (2) The fold now says plainly that the correlation is a first pass and ad hoc: one shared shock of equal strength for every factor. Real dependence varies by pair and outcome, and some pairs move in opposite directions, which this can't represent. (3) What to do instead: merge factors that share a cause, write the dependencies out in Squiggle or Guesstimate, or report results at 0 and about 0.6.

[Open in context](https://hyp.is/ZObAxvSzEfGNoC98EPQiNA/grantmaking-toolkit.netlify.app/)
