# Research notes: SMS vaccination reminders and teacher coaching (10 Dec 2026)

Prepared by a Claude research agent for the "SMS vaccination reminders" and "Teacher coaching" examples, after David Reinstein asked in Hypothes.is comments for narrower references, real benchmarks, and clarity on whether the coaching example was based on a real study. Figures were read in the source (full text or abstract) unless marked [SNIPPET] (search-result summary only). pp = percentage points. These notes fed the examples' "Why these numbers" text; open the source before quoting any figure.

## A. SMS vaccination reminders

### Trials
- **Gibson et al. 2017, M-SIMU, Kenya.** Lancet Glob Health 5:e428–38, https://doi.org/10.1016/S2214-109X(17)30072-4 (full text, Table 2, https://pmc.ncbi.nlm.nih.gov/articles/PMC5348605/). Full immunisation by 12 months, n = 1,600: control 82%; SMS only 86% (RR 1.04, 0.97–1.12, p = 0.29); SMS + 75 KES 86%; SMS + 200 KES 90% (RR 1.09, 1.02–1.16). Timely full immunisation, SMS only: RR 1.18 (1.01–1.39). High baseline left little room to move.
- **Bangure et al. 2015, Kadoma, Zimbabwe.** BMC Public Health 15:137, https://doi.org/10.1186/s12889-015-1470-6. n = 304. Coverage at 14 weeks 95% vs 75% (risk difference 16.3%, 95% CI 12.5–28.0). Single urban site, small: likely an upper bound.
- **Domek et al. 2019, Guatemala.** Vaccine, https://doi.org/10.1016/j.vaccine.2019.08.046 (abstract). n = 720. Timeliness, not coverage: on-time visit 2, 42.2% vs 30.7%.
- Not checked: Uddin et al. (Bangladesh); the Oyo-Ita Cochrane review.

### Meta-analyses
- **Eze, Lawani & Acharya 2021.** BMJ Glob Health 6:e005035, https://doi.org/10.1136/bmjgh-2021-005035 (Table 2). 19 comparisons, n = 32,712: coverage RR 1.16 (1.10–1.21), I² 90.4%; RCTs only RR 1.13 (1.06–1.20). By income group: low-income (1 study) 1.39; lower-middle 1.19; upper-middle 1.01 (0.96–1.06).
- **Mekonnen et al. 2019.** Syst Rev, https://doi.org/10.1186/s13643-019-1054-0 (abstract). RR 1.11 (1.05–1.17).
- **GiveWell intervention report (Aug 2024)**, https://www.givewell.org/international/technical/programs/sms-reminders-for-vaccination. Own meta-analysis of 16 LMIC RCTs: +19% uptake, i.e. 34% fewer unvaccinated children; after −45% internal-validity and −20% external-validity adjustments, 15% fewer unvaccinated (25th–75th: 5–25%). About +5pp at their 65% Nigeria baseline.

### Deaths averted per extra vaccinated child (derived from stated parameters)
- GiveWell, Nigeria: 2.7% risk of a vaccine-preventable death before 5 among unvaccinated children (range 1.4–4.0%, includes ×1.75 all-cause adjustment) × 52% reduction (38–68%) ≈ 0.014. Matches their table (26 deaths ÷ ~1,800 extra children). Their cost per under-5 death averted ≈ $3,800.
- GiveWell Suvita grant (Apr 2023), https://www.givewell.org/research/grants/suvita-sms-reminders-ambassadors-immunization-april-2023: unvaccinated under-5 mortality 1.2% Bihar, 0.4% Maharashtra; vaccines cut it 90% → ≈ 0.011 and 0.0036.
- New Incentives: ~9.2 deaths averted per 1,000 infants in programme areas [SNIPPET]; per infant in the area, not per extra vaccinated child.

### Cost per child
- GiveWell generic programme ≈ $2.90 per child reached (range $1.5–3.5). Suvita: $0.39 (Maharashtra), $1.71 (Bihar). Bangure: ≈ $0.39 in messages per child, plus staff time.

### Values used in the example
| | Pessimistic | Base | Optimistic |
|---|---|---|---|
| Deaths averted per extra vaccinated child | 0.004 (Suvita Maharashtra) | 0.014 (GiveWell Nigeria) | 0.027 (GiveWell upper ends together: extreme) |
| Cost per child reached | | $2.90 | |

Effect before discounts set at +10pp (Eze RR 1.16 at a 65% baseline); discounts mirror GiveWell's. Check: $2.90 ÷ (0.05 × 0.014) ≈ $4,100 per death, close to GiveWell's ~$3,800. Low-coverage settings have both larger SMS effects and higher mortality, so take both from the same setting.

## B. Teacher coaching and structured pedagogy

### Effect sizes
- **Kraft, Blazar & Hogan 2018.** Rev Educ Res 88(4):547–88, https://doi.org/10.3102/0034654318759268 (full PDF). 60 studies, mostly US. Achievement 0.18 SD (31 studies); state tests 0.12; programmes with 100+ teachers 0.10 (under 100: 0.28).
- **Snilstveit et al. 2016, 3ie review**, https://3ieimpact.org/sites/default/files/2019-05/srs7-education-report.pdf (Fig. 7). Structured pedagogy: language ≈ 0.23 SD, maths ≈ 0.14 SD. Figure text extracted badly; check before quoting.
- **Evans & Yuan 2022.** EEPA 44(3), https://doi.org/10.3102/01623737221079646. Median LMIC learning RCT ≈ 0.10 SD.
- **Piper et al. 2018, Tusome**, https://doi.org/10.1007/s10833-018-9325-4: 0.6–1.0 SD [SNIPPET]. Very low baselines: a ceiling, not typical.
- **Sandefur et al. 2023, CGD WP668**, https://www.cgdev.org/publication/phonics-and-foreign-aid-can-america-teach-world-read (PDF). USAID structured-pedagogy portfolio, 27 evaluations: ≈ 0.3 SD (authors call SD here "dubious") at ≈ $200 per pupil → ≈ $670 per pupil-SD.

### Cost-effectiveness
- **Angrist et al. 2020** (CGD WP558 / World Bank PRWP 9450) and **2023 update** (BSG-WP-2023/057, Table B1, https://www.bsg.ox.ac.uk/sites/default/files/2023-12/BSG-WP-2023-057%20How%20to%20Improve%20Education%20Outcomes%20Most%20Efficiently.pdf). Learning-adjusted years of schooling (LAYS) per $100: Tusome 4.9; PRIMR 8.21; government-led Teaching at the Right Level (India) 0.86; teacher training for structured pedagogy (Papua New Guinea) 0.93. Text: targeted instruction or structured lesson plans give "around 3 additional LAYS per $100".
- **J-PAL TaRL policy insight**, https://www.povertyactionlab.org/policy-insight/tailoring-instruction-students-learning-levels-increase-learning: six India evaluations 0.07–0.70 SD.

### Rich vs poor countries
Kraft's pooled effect (0.18 SD; 0.10 at scale) is similar to LMIC structured pedagogy and the LMIC median, but rich-country coaching costs far more per pupil, so cost-effectiveness is much lower.

## Gaps
Full GEEAP 2023 "Smart Buys" report and the Tusome full text were bot-blocked; Uddin and the Cochrane review not read; New Incentives figure snippet-only.
