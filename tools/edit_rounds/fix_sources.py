import sys
P = "/Users/yosemite/githubs/grantmaking-toolkit/index.html"
s = open(P, encoding="utf-8").read()
R = [
# header fold: tag meanings
("""<li>Benchmarks and sources are tagged: <span class="tag">read</span> means the source page was read when compiling (Dec 2026); <span class="tag">snippet</span> means only a search-result snippet was seen; <span class="tag">recalled</span> means recalled from the published literature without re-checking. Open the link before quoting a figure.</li>""",
 """<li>Sources were checked on 10 Dec 2026 and are tagged: <span class="tag">read</span> means the source page or paper abstract was read; <span class="tag">snippet</span> means only a search snippet or a secondary source was seen. Open the link before quoting a figure.</li>"""),
("const TAGS={read:'Source page read when compiling (Dec 2026).',snippet:'Seen only in a search-result snippet; verify on the source page before quoting.',recalled:'Recalled from the published literature without re-checking; verify before quoting.'};",
 "const TAGS={read:'Source page or paper abstract read (checked 10 Dec 2026).',snippet:'Seen only in a search snippet or a secondary source; verify on the source page before quoting.'};"),
# EVID lead
("""<p class="lead">Published evidence behind the usual discounts. Rows tagged <span class="tag">recalled</span> are well-known papers recalled without re-checking; open the link before quoting a figure.</p>""",
 """<p class="lead">Published evidence behind the usual discounts. Figures checked against the papers' abstracts on 10 Dec 2026; open the link before quoting.</p>"""),
# EVID rows
("['Replication (psychology)','About 36% of 100 replications significant; replication effects about half the original on average','Open Science Collaboration, Science 2015','recalled',",
 "['Replication (psychology)','36% of 100 replications significant (97% of originals were); replication effects about half the original on average','Open Science Collaboration, Science 2015','read',"),
("['Replication (experimental economics)','11 of 18 replicated; replication effects about two-thirds of original','Camerer et al., Science 2016','recalled',",
 "['Replication (experimental economics)','11 of 18 lab experiments (61%) replicated; replication effects averaged 66% of the original','Camerer et al., Science 2016','read',"),
("['Replication (social science in Nature and Science)','13 of 21 replicated; effects about half of original on average','Camerer et al., Nature Human Behaviour 2018','recalled',",
 "['Replication (social science in Nature and Science)','13 of 21 (62%) replicated; replication effects averaged about 50% of the original','Camerer et al., Nature Human Behaviour 2018','read',"),
("['Exaggeration in economics','Median statistical power about 18%; most reported effects exaggerated, typically about twofold','Ioannidis, Stanley & Doucouliagos, Economic Journal 2017','recalled',",
 "['Exaggeration in economics','Median statistical power 18% or less; nearly 80% of reported effects exaggerated, typically about twofold','Ioannidis, Stanley & Doucouliagos, Economic Journal 2017','read',"),
("['Scale-up and implementer','Nudge-unit trials averaged about 1.4 percentage points versus about 8.7 in academic journals for similar interventions','DellaVigna & Linos, Econometrica 2022','recalled',",
 "['Scale-up and publication','126 nudge-unit trials averaged 1.4 percentage points versus 8.7 in published academic nudge trials; selective publication explains about 70% of the gap','DellaVigna & Linos, Econometrica 2022','read',"),
("['Government versus NGO delivery','A contract-teacher programme raised test scores when an NGO ran it, with no effect when government ran it','Bold et al., Journal of Public Economics 2018','recalled','https://doi.org/10.1016/j.jpubeco.2018.07.006'],",
 "['Government versus NGO delivery','Contract teachers raised test scores when an NGO hired them; government-hired teachers on identical contracts had zero impact','Bold et al., Journal of Public Economics 2018','read','https://doi.org/10.1016/j.jpubeco.2018.08.007'],"),
("['Transfer to new settings','Impact-evaluation results vary widely across settings; predictions for a new site are much less precise than any single study suggests','Vivalt, Journal of the European Economic Association 2020','recalled',",
 "['Transfer to new settings','Large heterogeneity in effects across settings, and smaller effects in government-run programmes; a single study is a weak guide to the effect at a new site','Vivalt, Journal of the European Economic Association 2020','read',"),
("['Persistence','Effects of many education interventions fade substantially within a few years','Bailey et al., Psychological Science in the Public Interest 2020','recalled',",
 "['Persistence','Fade-out of education intervention effects is widespread, though it often coexists with some persistence','Bailey et al., Psychological Science in the Public Interest 2020','read',"),
("['Shrinking noisy estimates','Combine an estimate with a prior; the noisier the estimate, the more it should move toward the prior','Karnofsky, GiveWell blog 2011','recalled',",
 "['Shrinking noisy estimates','Combine an estimate with a prior; the noisier the estimate, the more it should move toward the prior','Karnofsky, GiveWell blog 2011','snippet',"),
("['How GiveWell does it','Explicit internal- and external-validity adjustments, plus adjustments for leverage and funging, in each cost-effectiveness model','GiveWell, How we produce impact estimates','read','https://www.givewell.org/impact-estimates'],",
 "['How GiveWell does it','Explicit internal- and external-validity adjustments in its cost-effectiveness models, plus leverage and funging adjustments where other funders\\' spending is affected','GiveWell, Glossary of key terms','snippet','https://www.givewell.org/how-we-work/key-terms'],"),
("['Corporate pledges (animals)','Assumed follow-through 48–84% for cage-free and about 24% for broiler pledges; 92% of cage-free pledges due by 2024 met',",
 "['Corporate pledges (animals)','Assumed follow-through 48–84% for cage-free and 1–94% (mean about 24%) for broiler pledges; 92% of cage-free pledges due by 2024 met',"),
# BENCH
("['All','GiveWell funding bar: 6× its benchmark (was 8× earlier in 2026); GiveDirectly cash now rated about 3–4× that benchmark','snippet','https://www.givewell.org/node/2376'],",
 "['All','GiveWell funding bar: 6× its benchmark as of May 2026 (8× as of Nov 2025); the benchmark is now doubling consumption at the $2.15/day poverty line, and GiveDirectly\\'s flagship cash programme is rated about 3–4× it','read','https://www.givewell.org/how-we-work/our-criteria/cost-effectiveness/cost-effectiveness-models'],"),
("['All','Coefficient Giving\\'s bar is about 1,000×, which it describes as a year of healthy life for about $100 (halved from about 2,000×)','read',",
 "['All','Coefficient Giving\\'s bar is about 1,000× (a year of healthy life for about $100), lowered from about 2,000×; it says this is roughly 4.5× in GiveWell\\'s units','read',"),
("['Global health','Cost per life saved (GiveWell averages, 2022–24 grants): Helen Keller vitamin A $3,500; Malaria Consortium $4,000; New Incentives $4,500; Against Malaria Foundation $5,500','snippet','https://www.givewell.org/node/3505'],",
 "['Global health','Cost per life saved (GiveWell averages, 2022–24 grants): Helen Keller vitamin A $3,500; Malaria Consortium $4,000; New Incentives $4,500; Against Malaria Foundation $5,500','read','https://www.givewell.org/charities/top-charities'],"),
("['Global health','About $7 to protect a child with seasonal malaria chemoprevention; about $6 per bednet','snippet','https://www.givewell.org/node/3505'],",
 "['Global health','About $7 to protect a child with seasonal malaria chemoprevention (four high-transmission months); about $6 per bednet','read','https://www.givewell.org/charities/top-charities'],"),
("['Global health','GiveWell moral weights: doubling consumption for a year = 1; an under-5 malaria death averted = 116; a year lived with disability averted = 2.3','read','https://www.givewell.org/node/4196'],",
 "['Global health','GiveWell moral weights: doubling consumption for a year = 1; an under-5 malaria death averted = 116; a year lived with disability averted = 2.3','snippet','https://www.givewell.org/node/4196'],"),
("['Aid policy','Development assistance for health about $39B in 2025, down 21%','snippet','https://www.eurekalert.org/news-releases/1091210'],",
 "['Aid policy','Development assistance for health about $39B in 2025, down 21% from 2024 and 51% from the 2021 peak (IHME preliminary estimates)','read','https://www.thinkglobalhealth.org/article/state-global-health-funding-august-2025'],"),
("['Grant practice','Nonprofit operating reserves: 3–6 months is the common norm','snippet',",
 "['Grant practice','Nonprofit operating reserves: 3–6 months of expenses is a commonly used goal (Propel Nonprofits, quoted by Candid)','read',"),
# META
("['Self-reported multipliers run much higher: Effektiv Spenden has reported about 41–56× for 2019–22.','snippet',",
 "['Gross and counterfactual figures differ a lot: Effektiv Spenden reported about 41–56× gross money moved per €1 of costs (2019–21 and 2020–22), with a best-guess counterfactual multiplier of 13–18×.','read',"),
("['High Impact Professionals reported 50+ career transitions in 2025 with 1.6 staff and claims 16×;",
 "['High Impact Professionals reported 50+ career transitions in 2025 with 1.6 staff and claims a 16.2× multiplier;"),
("['An external review of Animal Advocacy Careers estimated about $2.6 of value per $1.','snippet',",
 "['A Charity Entrepreneurship research-training review of Animal Advocacy Careers, replicating its own method, estimated about $2.6 of value per $1, and flagged sensitivity to counterfactual and duration assumptions.','read',"),
# CEA presets
("Benchmark: Animal Charity Evaluators estimated roughly 309 fishes helped per dollar for one organisation\\'s farmed-fish policy work (2025 review; snippet), about $0.0032 per fish. Units differ across estimates; compare with care.",
 "Benchmark: Animal Charity Evaluators\\' quick estimate for Animal Welfare Observatory\\'s EU fish-welfare policy work was about 309 fishes helped per dollar (about $0.0032 per fish); ACE says it puts very little credence in such quick figures. Units differ across estimates; compare with care."),
("Benchmark: about $5,500 per life saved (Against Malaria Foundation, GiveWell 2022–24 average; snippet).",
 "Benchmark: about $5,500 per life saved (Against Malaria Foundation, GiveWell 2022–24 average)."),
# EV tab
("""<span data-tip="GiveWell discounts benefits at 4% a year on log consumption. The Unjournal's evaluation of Rethink Priorities' review of that rate found this equals roughly 7% in levels, high relative to peers.">GiveWell uses 4%</span>""",
 """<span data-tip="GiveWell discounts consumption benefits at 4% a year (health benefits at about 1.4%, per Rethink Priorities' review). In The Unjournal's evaluation of that review, one evaluator argued that 4% on log consumption equals over 7% on levels, above most peers.">GiveWell uses 4% for consumption</span>"""),
# FRAME Gates
("'Gates provided about 12% of GAVI\\'s lifetime funding; GAVI has moved $60B+',",
 "'Gavi example: Gates was the founding funder (initial $750M) and largest private donor; Gavi has received about $30B since 2000, about $43B including COVAX (KFF, May 2026)',"),
]
missing = [a[:70] for a, b in R if a not in s]
if missing:
    print("NOT FOUND:", *missing, sep="\n")
    sys.exit(1)
for a, b in R:
    s = s.replace(a, b)
open(P, "w", encoding="utf-8").write(s)
print("applied", len(R))
