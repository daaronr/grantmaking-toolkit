import sys
P = "/Users/yosemite/githubs/grantmaking-toolkit/index.html"
s = open(P, encoding="utf-8").read()
L = s.splitlines(keepends=True)
A = lambda u, t: f'<a href="{u}">{t}</a>'
def idx(prefix):
    return next(i for i, l in enumerate(L) if l.startswith(prefix))

GW_AMF = "https://www.givewell.org/charities/amf"
GW_ITN = "https://www.givewell.org/international/technical/programs/insecticide-treated-nets"
PRYCE = "https://doi.org/10.1002/14651858.CD000363.pub3"
SIM = "https://rethinkpriorities.org/research-area/corporate-campaigns-affect-9-to-120-years-of-chicken-life-per-dollar-spent/"
WFP = "https://welfarefootprint.org/research-projects/laying-hens/"
THL = "https://thehumaneleague.org/article/2025-cage-free-fulfillment-report"
RPW = "https://rethinkpriorities.org/research-area/welfare-range-estimates/"
RPF = "https://rethinkpriorities.org/research-area/farmed-fish-corporate-commitments/"
ACE = "https://animalcharityevaluators.org/charity-review/animal-welfare-observatory/"
WFT = "https://doi.org/10.1038/s41598-025-04272-1"
GWWC = "https://www.givingwhatwecan.org/impact"
GWWC24 = "https://www.givingwhatwecan.org/impact/2023-2024-impact-evaluation"
KW = "https://doi.org/10.1016/j.socec.2016.05.005"
CAV = "https://doi.org/10.1126/sciadv.ade7987"
CG = "https://coefficientgiving.org/research/increasing-our-2026-allocation-to-givewells-recommendations-to-1-billion/"

presets = {
" 'Bednet-style health programme':": (
 " 'Bednets (AMF-style, Uganda parameters)':{unit:'under-5 death averted',cost:[1000000,1000000,1000000],reach:[45600,89000,112000],effect:[0.00198,0.0041,0.00563],iv:[0.9,0.95,1],ev:[0.64,0.85,0.91],im:[1,1,1],cf:[0.07,0.05,0.03],fu:[0.6,0.45,0.2],fv:[0.3,0.3,0.3],dpo:[28.5,28.5,28.5],bench:[5500,5500,5500],",
 "Built from GiveWell's malaria-net model, using its Uganda figures. "
 "<b>Reach:</b> under-5 child-years under a net per $1M: about 89,000 ($4.25 per net, 1.8 people per net, 63% of nets used, 17% of people under 5, about two years of protection); range 45,600–112,000 across countries and net lifetimes ("
 + A(GW_ITN, "GiveWell net report, 2023–24") + "). "
 "<b>Effect:</b> malaria deaths among users fall about 64% before adjustments (Cochrane: 45% fewer cases at 70% trial usage; all-cause child deaths rate ratio 0.83, "
 + A(PRYCE, "Pryce et al. 2018") + "), applied to under-5 malaria mortality of 0.64% a year (0.31–0.88%). "
 "<b>External validity 0.64 / 0.85 / 0.91:</b> GiveWell's −5% plus insecticide resistance (−33% / −11% / −4%; the trials ran before resistance spread). Usage is already in the reach figure, so implementation is 1: don't count it twice. "
 "<b>Would happen anyway 3–7%:</b> nets people already have. "
 "<b>Funging:</b> other funders (Global Fund, PMI, governments) would cover part of the gap; with their freed money valued at 30% of this, the net factor is 0.58 / 0.68 / 0.86, matching GiveWell's −42% / −32% / −14% ("
 + A(GW_AMF, "GiveWell AMF review") + "). "
 "<b>Check:</b> base about $5,200 per under-5 death, near GiveWell's ~$5,500 per life for AMF. This counts only under-5 deaths; GiveWell also counts older people and income gains, so the full programme looks better than this."),
" 'Cage-free campaign':": (
 " 'Cage-free campaign':{unit:'hen-year out of cages',cost:[300000,300000,300000],reach:[1500000,2200000,2800000],effect:[6,12,25],iv:[0.8,0.9,1],ev:[0.2,0.4,0.8],im:[0.48,0.7,0.92],cf:[0.32,0.25,0.18],fu:[0.2,0,0],dpo:[0.01,0.15,0.4],bench:[0.1,0.1,0.1],",
 "A hypothetical campaign, scaled from Rethink Priorities' review of 2005–18 cage-free campaigns ("
 + A(SIM, "Šimčikas 2019") + "). "
 "<b>Reach:</b> hens covered by the commitments it wins: past campaigns covered about 7 hens per dollar ($300k → about 2.2 million). "
 "<b>Effect:</b> years the switch is brought forward per hen (Šimčikas: 4–36, mean 15). "
 "<b>Internal validity 0.8–1:</b> whether cage-free really is better for hens. Welfare Footprint estimates at least 275 hours of disabling pain averted per hen ("
 + A(WFP, "laying hens") + "); a review questions the link to keel fractures. "
 "<b>External validity 0.2 / 0.4 / 0.8:</b> a new campaign is a marginal one, not the historical average. Some think marginal farm-animal grants are about a fifth as cost-effective, and 2019–20 reforms were 2–3× less cost-effective than 2016–18 (both cited in "
 + A(RPF, "Shah 2024") + "). "
 "<b>Implementation 0.48 / 0.7 / 0.92:</b> follow-through. Šimčikas assumed 48–85%; for pledges due by 2024, 92% had been met by July 2025 (self-reported, by commitment not by hen; "
 + A(THL, "The Humane League 2025") + "). "
 "<b>Would happen anyway 18–32%:</b> Šimčikas's US and non-US shares. "
 "<b>Benchmark:</b> $0.10 per hen-year, the low end of Šimčikas's 9.6–120 chicken-years per dollar. "
 "<b>DALY-equivalents (contentious):</b> 0.15 per hen-year at base, from Welfare Footprint's pain hours, pain-intensity weights and Rethink Priorities' median chicken welfare range of 0.33 ("
 + A(RPW, "Fischer 2023") + "; 5th–95th 0.002–0.87). See the note on common units below the table."),
" 'Humane fish slaughter':": (
 " 'Humane fish slaughter (stunning commitments)':{unit:'fish slaughtered more humanely',cost:[250000,250000,250000],reach:[500000,2500000,9000000],effect:[1,1,1],iv:[0.3,0.6,0.9],ev:[0.7,0.9,1],im:[1,1,1],cf:[0.5,0.3,0.1],fu:[0.2,0,0],dpo:[2.7e-8,4.4e-7,4.5e-6],bench:[0.0032,0.0032,0.0032],",
 "Based on Rethink Priorities' prospective model of retailer stunning commitments in France, Italy and Spain ("
 + A(RPF, "Shah 2024") + "): about €250k per country buys 2–36 fish per dollar, after the chance of success (15–35%), market share, years of impact and implementation. So reach already includes those, and implementation is 1. "
 "<b>Internal validity 0.3 / 0.6 / 0.9:</b> whether stunning actually reduces suffering. Animal Charity Evaluators notes evidence that electrical stunning of sea bass, sea bream and trout may help only marginally or even harm; Welfare Footprint finds air asphyxia causes about 10 minutes of moderate-to-intense pain per trout, and stunning performance is variable ("
 + A(WFT, "Welfare Footprint 2025") + "). "
 "<b>Would happen anyway 10–50%:</b> EU rules on slaughter are pending, with a long phase-in. Credit is also shared with other campaigning groups; that is not modelled here. "
 "<b>Benchmark (weak):</b> about $0.0032 per fish, from ACE's rough estimate of 309 fishes helped per dollar for Animal Welfare Observatory's EU policy work, which ACE says it puts very little credence in, and which is not a stunning estimate ("
 + A(ACE, "ACE review") + "). "
 "<b>DALY-equivalents (contentious):</b> each fish benefits for only 5–40 minutes, so RP finds $10.4k to $114M per DALY-equivalent, far above human health bars. The row uses minutes × share of the welfare range improved × RP's salmon welfare range."),
" 'Effective-giving campaign':": (
 " 'Effective-giving campaign (pledges)':{unit:'counterfactual dollar to high-impact charities',cost:[100000,100000,100000],reach:[23,50,159],effect:[17000,46000,60000],iv:[0.6,0.85,1],ev:[0.5,0.7,1],im:[1,1,1],cf:[0.8,0.67,0.5],fu:[0.2,0,0],dpo:[0,0,0],bench:[0.4,0.4,0.4],",
 "A hypothetical $100k campaign recruiting 10% pledgers, built from Giving What We Can's 2025 impact evaluation ("
 + A(GWWC, "GWWC impact") + "). "
 "<b>Reach:</b> pledges. Cost per pledge $4,363 / $2,000 / $628 (One for the World reports $628 for undergraduates to $4,363 for medical students; a new campaign probably costs more than an established one). "
 "<b>Effect:</b> discounted lifetime giving to high-impact charities per pledge: GWWC estimates $105k lifetime giving, about 70% to high-impact charities, about $46k after discounting at 3.5% a year. "
 "<b>Would happen anyway 50–80%:</b> GWWC attributes about a third to itself ($15.1k per pledge); One for the World counts only 44% of its money moved as counterfactual. "
 "<b>Internal validity 0.6–1:</b> self-reported giving and attrition: only 25–30% of 10% pledgers still record donations five years in ("
 + A(GWWC24, "GWWC 2023–24") + "). <b>External validity 0.5–1:</b> a new audience may give less than GWWC's. "
 "Messaging evidence is mixed: adding impact information to fundraising letters had no average effect ("
 + A(KW, "Karlan &amp; Wood 2017") + "); bundling raised effective giving in online experiments ("
 + A(CAV, "Caviola &amp; Greene 2023") + "). "
 "<b>Benchmark:</b> $0.40 per counterfactual dollar (2.5×), the top of the range Coefficient Giving treats as marginal. GWWC's own average is about 7× ($0.14); 1× ($1) is break-even against giving the money directly. Base here is about 4.5×."),
}
for prefix, (head, why) in presets.items():
    i = idx(prefix)
    assert L[i + 1].startswith("  why:'"), prefix
    L[i] = head + "\n"
    L[i + 1] = "  why:'" + why.replace("'", "\\'") + "'},\n"
s = "".join(L)
R = [
(" ['dpo','DALYs per outcome (0 to skip)','n','Converts outcomes to disability-adjusted life years. A young child\\'s death averted is often counted as roughly 28–30 discounted life-years at 3% (65 years at 3% ≈ 28.5). Set 0 for non-health outcomes.'],",
 " ['dpo','DALYs (or DALY-equivalents) per outcome','n','Converts outcomes to disability-adjusted life years so different causes can be compared. A young child\\'s death averted is often counted as roughly 28–30 discounted life-years at 3% (65 years at 3% ≈ 28.5). For animals the animal examples give DALY-equivalents using pain-hours and Rethink Priorities\\' welfare ranges; these are contentious (see the note on common units). Set 0 to skip.'],"),
("""        <p>Keep the adjustments separate rather than one overall discount,""",
 """        <p><b>Common units across causes (contentious).</b> The DALY row lets you compare causes in one unit. For people this is standard: a child's death averted ≈ 28.5 discounted DALYs; GiveWell instead uses its own moral weights (an under-5 malaria death = 116 units, where doubling one person's consumption for a year = 1; <a href="https://www.givewell.org/how-we-work/our-criteria/cost-effectiveness/moral-weights">GiveWell moral weights</a>). Coefficient Giving's bar is about $100 per healthy life-year (<a href="https://coefficientgiving.org/research/increasing-our-2026-allocation-to-givewells-recommendations-to-1-billion/">Coefficient Giving, Jul 2026</a>). For animals, the examples convert hours of pain averted, weighted by intensity, then multiply by Rethink Priorities' welfare range for the species (<a href="https://rethinkpriorities.org/research-area/welfare-range-estimates/">medians: chicken 0.33, salmon 0.056</a>; the authors call them placeholders). The answer depends heavily on the intensity weights and on whether you use medians or means of very skewed distributions; a welfare range is not a moral weight; and applying a human health bar to animals is a value judgement. Treat these figures as a way to see what you would have to believe, not as a measurement.</p>
        <p>Keep the adjustments separate rather than one overall discount,"""),
]
miss = [a[:80] for a, b in R if a not in s]
if miss:
    print("NOT FOUND", *miss, sep="\n"); sys.exit(1)
for a, b in R:
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8").write(s)
print("ok")
