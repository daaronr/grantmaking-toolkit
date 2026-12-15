"""Round 11 (15 Dec 2026): Fable review section 5, item 4 (finding 8).

One life-years convention, stated up front: the examples count a young child's death
averted as 28.5 DALYs (65 years discounted at 3%). GiveWell's moral weights, already
on the Benchmarks tab, imply about 50 healthy years (116 units for an under-5 death
/ 2.3 units per year lived with disability averted). Coefficient Giving's $100 bar is
in GiveWell's units, so it is comparable only with the ~50-year count. The $ per DALY
tooltip, the DALY row, the common-units note and the Benchmarks row now say so, and
death-based examples show a second figure: cost per healthy year on GiveWell's count.
"""
import sys

P = "/Users/yosemite/githubs/grantmaking-toolkit/index.html"
s = open(P, encoding="utf-8").read()

R = [
# common-units note
("""The DALY row lets you compare causes in one unit. For people this is standard: a child's death averted ≈ 28.5 discounted DALYs; GiveWell instead uses its own moral weights (an under-5 malaria death = 116 units, where doubling one person's consumption for a year = 1; <a href="https://www.givewell.org/how-we-work/our-criteria/cost-effectiveness/moral-weights">GiveWell moral weights</a>). Coefficient Giving's bar is about $100 per healthy life-year (<a href="https://coefficientgiving.org/research/increasing-our-2026-allocation-to-givewells-recommendations-to-1-billion/">Coefficient Giving, Jul 2026</a>).""",
 """The DALY row lets you compare causes in one unit. <b>Convention used here:</b> a young child's death averted counts as 28.5 DALYs, i.e. 65 years of life discounted at 3%. That is one common convention, not the only one. GiveWell's moral weights imply about 50 healthy years per child death: an under-5 malaria death is worth 116 units and a year lived with disability averted 2.3, where doubling one person's consumption for a year = 1 (<a href="https://www.givewell.org/how-we-work/our-criteria/cost-effectiveness/moral-weights">GiveWell moral weights</a>); 116 ÷ 2.3 ≈ 50. Coefficient Giving's bar of about $100 per healthy life-year is set in GiveWell's units (<a href="https://coefficientgiving.org/research/increasing-our-2026-allocation-to-givewells-recommendations-to-1-billion/">Coefficient Giving, Jul 2026</a>), so compare it only with a cost per year on the same count. For examples whose outcome is a child's death, the readout shows both: cost per DALY at 28.5, and cost per healthy year at about 50. A top charity at $5,500 per death is about $190 per DALY on the first count and about $110 per healthy year on the second, close to Coefficient's bar. Count life-years the same way on both sides of any comparison."""),
# DALY row tooltip
("""A young child\\'s death averted is often counted as roughly 28–30 discounted life-years at 3% (65 years at 3% ≈ 28.5).""",
 """The examples count a young child\\'s death averted as 28.5 (65 years discounted at 3%). GiveWell\\'s moral weights imply about 50 undiscounted healthy years instead; see the note on common units before comparing with any per-DALY bar."""),
# $ per DALY KPI, plus a GiveWell-count KPI for child deaths
("""['$ per DALY (base)',isFinite(b.cpd)?money(b.cpd):'n/a','Cost per disability-adjusted life year, if DALYs per outcome is set. Coefficient Giving describes its bar as roughly $100 per healthy life-year, but do not compare the two directly: funders count different numbers of life-years per death. With the 28.5 discounted years used in these examples, a GiveWell top charity at $5,500 per life comes to about $190 per DALY, yet Coefficient says its $100 bar is roughly 4.5× in GiveWell\\'s units, below GiveWell\\'s own 6× bar (Benchmarks tab). Use one convention on both sides of any comparison.'],""",
 """['$ per DALY (base)',isFinite(b.cpd)?money(b.cpd):'n/a','Cost per disability-adjusted life year, using the DALYs per outcome row (28.5 per child death in these examples: 65 years discounted at 3%). Do not compare this with Coefficient Giving\\'s $100 per healthy life-year: that bar is in GiveWell\\'s units, which count a child\\'s death as about 50 healthy years. Use the next figure for that comparison.'],...(/death/i.test(unit)&&b.dpo>0?[['$ per healthy year, GiveWell count',money(b.cpo/GW_YEARS),'Cost per death averted ÷ about 50 healthy years per child death, the count implied by GiveWell\\'s moral weights (116 units for an under-5 death ÷ 2.3 per year lived with disability averted). This is the figure to set against Coefficient Giving\\'s bar of about $100 per healthy life-year. It assumes the deaths are of young children.']]:[]),"""),
("""let ceaS=[],ceaSim=null,ceaSim3=null;""",
 """let ceaS=[],ceaSim=null,ceaSim3=null;
/* Healthy years per young child's death implied by GiveWell's moral weights: 116 units (under-5 malaria death) ÷ 2.3 units (a year lived with disability averted). */
const GW_YEARS=116/2.3;"""),
# copied table
("""if(ceaS[1].dpo>0)t+=`| Cost per DALY | ${ceaS.map(s=>money(s.cpd)).join(' | ')} | ${nt('dpo')} |\\n`;""",
 """if(ceaS[1].dpo>0)t+=`| Cost per DALY | ${ceaS.map(s=>money(s.cpd)).join(' | ')} | ${nt('dpo')} |\\n`;if(ceaS[1].dpo>0&&/death/i.test(u))t+=`| Cost per healthy year, GiveWell count (about 50 per child death) | ${ceaS.map(s=>money(s.cpo/GW_YEARS)).join(' | ')} | Compare with per-year bars set in GiveWell units, e.g. Coefficient Giving's ~$100 |\\n`;"""),
# Benchmarks row
("""['All','Coefficient Giving\\'s bar is about 1,000× (a year of healthy life for about $100), lowered from about 2,000×; it says this is roughly 4.5× in GiveWell\\'s units','read',""",
 """['All','Coefficient Giving\\'s bar is about 1,000× (a year of healthy life for about $100), lowered from about 2,000×; it says this is roughly 4.5× in GiveWell\\'s units. GiveWell\\'s units count a child\\'s death as about 50 healthy years (116 ÷ 2.3, from the moral-weights row below), not the 28.5 discounted DALYs used in the cost-effectiveness examples, so compare $100 only with a cost per year on the ~50-year count','read',"""),
]
miss = [a[:90] for a, b in R if s.count(a) != 1]
if miss:
    print("NOT FOUND OR NOT UNIQUE", *miss, sep="\n"); sys.exit(1)
for a, b in R:
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8").write(s)
print("ok")
