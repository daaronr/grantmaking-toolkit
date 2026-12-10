import sys
P = "/Users/yosemite/githubs/grantmaking-toolkit/index.html"
s = open(P, encoding="utf-8").read()
L = s.splitlines(keepends=True)
i_sms = next(i for i, l in enumerate(L) if l.startswith(" 'SMS vaccination reminders':"))
i_tch = next(i for i, l in enumerate(L) if l.startswith(" 'Teacher coaching (before-after study)':"))
A = lambda u, t: f'<a href="{u}">{t}</a>'
sms_why = (
 "Hypothetical programme in a low-income, high-mortality setting, built from published sources. "
 "<b>Effect:</b> about +10 percentage points of children fully vaccinated per child reached, before discounts. "
 "Pooled trials in low- and middle-income countries find SMS reminders raise coverage by a relative 16% (risk ratio 1.16, 1.10–1.21; RCTs only 1.13), with very high heterogeneity: "
 + A("https://doi.org/10.1136/bmjgh-2021-005035", "Eze, Lawani &amp; Acharya 2021") + ". "
 "At a 65% baseline that is about +10pp. The best-run high-coverage trial found SMS alone +4pp (86% vs 82%), not significant: "
 + A("https://doi.org/10.1016/S2214-109X(17)30072-4", "Gibson et al. 2017, Kenya") + ". "
 "<b>Mortality:</b> 0.004 / 0.014 / 0.027 deaths averted per extra vaccinated child. Base = GiveWell's Nigeria parameters (2.7% risk of a vaccine-preventable death before age 5 × 52% reduction); "
 "pessimistic = GiveWell's Suvita grant figures for Maharashtra (0.4% × 90%); optimistic = both GiveWell parameters at their upper ends at once ("
 + A("https://www.givewell.org/international/technical/programs/sms-reminders-for-vaccination", "GiveWell SMS reminders report, 2024") + "; "
 + A("https://www.givewell.org/research/grants/suvita-sms-reminders-ambassadors-immunization-april-2023", "Suvita grant, 2023") + "). "
 "So the study effect per child reached = 0.10 × mortality. "
 "<b>Discounts:</b> internal validity 0.35 / 0.55 / 0.8 and external validity 0.6 / 0.8 / 1; GiveWell applies −45% and −20%. "
 "<b>Cost:</b> $2.90 per child reached (GiveWell's generic programme; Suvita reports $0.39–1.71). "
 "<b>Check:</b> the base case gives about $4,700 per death averted, near GiveWell's ~$3,800 for Nigeria. Low-coverage settings have both larger SMS effects and higher mortality, so take both numbers from the same setting. "
 "<b>Benchmark:</b> about $5,500 per life (Against Malaria Foundation, GiveWell 2022–24 average)."
)
tch_why = (
 "Hypothetical, not based on a particular study: an NGO coaching programme in a low-income country. It reports +0.25 SD in literacy from its own before-and-after tests, with no comparison group, so part of the gain is normal learning over the year. "
 "<b>Internal validity 0.2 / 0.4 / 0.6:</b> rigorous evaluations find much less. Teacher coaching averages 0.18 SD on achievement, and 0.10 SD in programmes with 100+ teachers ("
 + A("https://doi.org/10.3102/0034654318759268", "Kraft, Blazar &amp; Hogan 2018") + ", mostly US). "
 "The median learning RCT in low- and middle-income countries finds 0.10 SD ("
 + A("https://doi.org/10.3102/01623737221079646", "Evans &amp; Yuan 2022") + "). Kept share 0.4 × 0.25 ≈ 0.10 SD. "
 "<b>Implementation 0.7–0.85:</b> a quarter of coached teachers dropped out. <b>External validity 0.6–1:</b> scaling up to more schools. "
 "<b>Cost:</b> $180,000 for 20,000 pupils ($9 per pupil). "
 "<b>Benchmark:</b> about $670 per pupil-SD, the average USAID structured-pedagogy programme (about 0.3 SD for about $200 per pupil; "
 + A("https://www.cgdev.org/publication/phonics-and-foreign-aid-can-america-teach-world-read", "Sandefur et al. 2023, CGD") + "). "
 "The best programmes do far better: Kenya's Tusome reading programme achieves about 4.9 learning-adjusted years of schooling per $100 ("
 + A("https://www.bsg.ox.ac.uk/sites/default/files/2023-12/BSG-WP-2023-057%20How%20to%20Improve%20Education%20Outcomes%20Most%20Efficiently.pdf", "Angrist et al., 2023 update") + "). "
 "<b>Rich vs poor countries:</b> coaching effects in rich countries are similar in size (Kraft: 0.18 SD), but cost per pupil is far higher, so cost-effectiveness is much lower. These numbers assume a low-income setting."
)
L[i_sms] = " 'SMS vaccination reminders':{unit:'death averted',cost:[290000,290000,290000],reach:[100000,100000,100000],effect:[0.0004,0.0014,0.0027],iv:[0.35,0.55,0.8],ev:[0.6,0.8,1],im:[0.9,1,1],cf:[0.1,0,0],fu:[0.2,0,0],dpo:[28.5,28.5,28.5],bench:[5500,5500,5500],\n"
L[i_sms + 1] = "  why:'" + sms_why.replace("'", "\\'") + "'},\n"
L[i_tch] = " 'Teacher coaching (hypothetical, low-income country)':{unit:'pupil-SD of learning',cost:[180000,180000,180000],reach:[20000,20000,20000],effect:[0.25,0.25,0.25],iv:[0.2,0.4,0.6],ev:[0.6,0.8,1],im:[0.7,0.75,0.85],cf:[0.2,0.1,0],fu:[0.3,0.1,0],dpo:[0,0,0],bench:[670,670,670],\n"
L[i_tch + 1] = "  why:'" + tch_why.replace("'", "\\'") + "'},\n"
s = "".join(L)
R = [
("$('ceaWhyText').textContent=P.why;", "$('ceaWhyText').innerHTML=P.why;"),
("Chain steps here, e.g. 6 percentage points more vaccinated × 0.004 deaths averted per extra vaccination = 0.00024 deaths averted per infant.",
 "Chain steps here, e.g. 10 percentage points more vaccinated × 0.014 deaths averted per extra vaccinated child = 0.0014 deaths averted per child reached."),
("let MCF=[['Units reached',90000,110000],['Extra share vaccinated',0.03,0.09],['Kept after validity discounts',0.3,0.8],['Deaths averted per extra vaccination',0.002,0.007],['Not counterfactual-anyway',0.7,0.9]];",
 "let MCF=[['Children reached',90000,110000],['Extra share vaccinated (before discounts)',0.05,0.16],['Kept after validity discounts',0.21,0.8],['Deaths averted per extra vaccinated child',0.004,0.027],['Not happening anyway',0.85,0.99]];"),
("<input id=\"mcCost\" type=\"number\" value=\"300000\"", "<input id=\"mcCost\" type=\"number\" value=\"290000\""),
]
miss = [a[:80] for a, b in R if a not in s]
if miss:
    print("NOT FOUND", *miss, sep="\n"); sys.exit(1)
for a, b in R:
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8").write(s)
print("ok")
