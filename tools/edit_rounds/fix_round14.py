"""Round 14 (15 Dec 2026): Fable review section 5, item 7 (findings 11 and 15).

Benchmarks as ranges, with average against marginal stated:
- The benchmark row's three columns now hold a range: pessimistic = the strictest
  plausible alternative (cheapest cost per outcome), base = best guess of what the
  money would do at the margin, optimistic = the most lenient. Base values are
  unchanged, so no base result changes. The readout adds the base case's ratio
  against the low and high ends of the range.
- Deaths: $3,500 / $5,500 / $5,500 (GiveWell's 2022-24 top-charity averages run
  $3,500-5,500; a marginal dollar today probably does less, as GiveWell lowered its
  bar from 8x to 6x). Teacher coaching: $113 / $670 / $670. Cage-free: $0.0083 /
  $0.10 / $0.10. Pledges: $0.14 / $0.40 / $0.67. Fish keeps its single weak figure.
- Teacher coaching note: the result is driven mostly by the assumed $9 per pupil;
  the break-even cost per pupil; summing pupil-SDs is a strong assumption.
"""
import sys

P = "/Users/yosemite/githubs/grantmaking-toolkit/index.html"
s = open(P, encoding="utf-8").read()

DEATH = (r"""<b>Benchmark $3,500 / $5,500 / $5,500 per life:</b> GiveWell\'s top charities averaged $3,500 to $5,500 per life saved over their 2022–24 grants (Helen Keller vitamin A to Against Malaria Foundation; Benchmarks tab). Those are averages over past grants. A marginal dollar today probably does less: GiveWell lowered its funding bar from 8× to 6× its benchmark in 2026, so it now funds programmes about a quarter less cost-effective than before. The base uses the dearest average, $5,500, as a rough marginal figure; the pessimistic column uses the cheapest, $3,500.""")

R = [
# bench row tooltip
(r"""['bench','Benchmark cost per outcome ($)','n','Cost per outcome of a good alternative use of the money, in the same units. Examples on the Benchmarks tab; 0 skips the comparison.']];""",
 r"""['bench','Benchmark cost per outcome ($)','n','Cost per outcome of a good alternative use of the money, in the same units. Examples on the Benchmarks tab; 0 skips the comparison. The three columns hold a range: pessimistic = the strictest plausible alternative (the cheapest cost per outcome), base = your best guess of what the money would otherwise do at the margin, optimistic = the most lenient. Published figures are usually averages over past grants; a funder\'s next dollar usually does less than its average dollar, so an average is a stricter bar than the true marginal alternative. Freed and leveraged money are converted at each column\'s own benchmark; the simulation uses the base value.']];"""),
# presets: benchmark ranges
(r"""fu:[0.2,0,0],dpo:[28.5,28.5,28.5],bench:[5500,5500,5500],
  why:'Hypothetical programme in a low-income""",
 r"""fu:[0.2,0,0],dpo:[28.5,28.5,28.5],bench:[3500,5500,5500],
  why:'Hypothetical programme in a low-income"""),
(r"""fv:[0.4,0.4,0.4],dpo:[28.5,28.5,28.5],bench:[5500,5500,5500],""",
 r"""fv:[0.4,0.4,0.4],dpo:[28.5,28.5,28.5],bench:[3500,5500,5500],"""),
(r"""dpo:[0,0,0],bench:[670,670,670],""", r"""dpo:[0,0,0],bench:[113,670,670],"""),
(r"""dpo:[0.01,0.15,0.4],bench:[0.1,0.1,0.1],""", r"""dpo:[0.01,0.15,0.4],bench:[0.0083,0.1,0.1],"""),
(r"""dpo:[0,0,0],bench:[0.4,0.4,0.4],""", r"""dpo:[0,0,0],bench:[0.14,0.4,0.67],"""),
(r"""iv:[0.04,0.08,0.15],ev:[0.15,0.25,0.4],im:[0.3,0.5,0.8],cf:[0,0,0],fu:[0.2,0,0],dpo:[0,0,0],bench:[5500,5500,5500],""",
 r"""iv:[0.04,0.08,0.15],ev:[0.15,0.25,0.4],im:[0.3,0.5,0.8],cf:[0,0,0],fu:[0.2,0,0],dpo:[0,0,0],bench:[3500,5500,5500],"""),
# notes
(r"""<b>Benchmark:</b> about $5,500 per life (Against Malaria Foundation, GiveWell 2022–24 average).'},""",
 DEATH + r"""'},"""),
(r"""<b>Benchmark:</b> about $5,500 per life (Against Malaria Foundation, GiveWell). <b>Leverage:</b>""",
 DEATH + r""" <b>Leverage:</b>"""),
(r"""This counts only under-5 deaths; GiveWell also counts older people and income gains, so the full programme looks better than this.'},""",
 r"""This counts only under-5 deaths; GiveWell also counts older people and income gains, so the full programme looks better than this. """ + DEATH + r""" Here the programme is itself one of those charities, so the comparison mainly shows how the adjustments move it.'},"""),
(r"""<b>Benchmark:</b> about $670 per pupil-SD, the average USAID structured-pedagogy programme (about 0.3 SD for about $200 per pupil;""",
 r"""<b>Benchmark $113 / $670 / $670 per pupil-SD:</b> base is the average USAID structured-pedagogy programme (about 0.3 SD for about $200 per pupil;"""),
(r"""and the headline gain is about 3 more words read per minute). The best programmes do far better:""",
 r"""and the headline gain is about 3 more words read per minute). Weighted by programme size, USAID\'s cost is about $34 per pupil (p. 38); paired with the same 0.3 SD, that gives the pessimistic $113. The best programmes do far better:"""),
(r"""<b>Rich vs poor countries:</b> coaching effects""",
 r"""<b>The result rests mostly on cost:</b> $9 per pupil against the benchmark\'s $200. The coaching effect kept after discounts (about 0.06 SD per pupil) is a fifth of the benchmark\'s 0.3 SD; the programme comes out ahead only because it is assumed to be about 22 times cheaper. At about $37 per pupil it would only match the benchmark (the break-even cost), and at $200 per pupil it would be about 4 times worse. Check the cost first. <b>Adding up pupil-SDs:</b> the outcome sums effects across pupils, so 0.05 SD for each of 20 pupils counts the same as 1 SD for one pupil. That is a strong assumption, and the benchmark makes it too. <b>Rich vs poor countries:</b> coaching effects"""),
(r"""<b>Benchmark:</b> $0.10 per hen-year, the low end of Šimčikas\'s 9.6–120 chicken-years per dollar.""",
 r"""<b>Benchmark $0.0083 / $0.10 / $0.10 per hen-year:</b> Šimčikas\'s 9.6–120 chicken-years per dollar is an estimate for past campaigns. The base uses its low end ($0.10) as a rough figure for a marginal campaign today, since later reforms were less cost-effective (see external validity); the pessimistic column uses its top end, 120 per dollar ($0.0083)."""),
(r"""<b>Benchmark:</b> $0.40 per counterfactual dollar (2.5×), the top of the range Coefficient Giving treats as marginal. GWWC\'s own average is about 7× ($0.14); 1× ($1) is break-even against giving the money directly. Base here is about 4.5×.""",
 r"""<b>Benchmark $0.14 / $0.40 / $0.67 per counterfactual dollar (7× / 2.5× / 1.5×):</b> the base is the top of the 1.5–2.5× range Coefficient Giving treats as marginal; the pessimistic column uses GWWC\'s own 2025 average (7×), the optimistic column the bottom of the marginal range. 1× ($1) is break-even against giving the money directly. Base here is about 4.5×."""),
(r"""<b>Benchmark (weak):</b> about $0.0032 per fish,""",
 r"""<b>Benchmark (weak, one figure in all three columns):</b> about $0.0032 per fish,"""),
# readout: base case against the benchmark range
(r"""const L=['pessimistic','base','optimistic'],w=[];""",
 r"""{const bl=Math.min(ceaS[0].bench,ceaS[2].bench),bh=Math.max(ceaS[0].bench,ceaS[2].bench,b.bench);if(bl>0&&bh>bl&&b.cpo>0&&isFinite(b.cpo)){const rt=x=>{const r=x/b.cpo;return r>=1?`${fmt(r)}× better`:`${fmt(1/r)}× worse`};$('ceaVs').innerHTML+=`<br><span data-tip="${esc('The base case compared with the strictest and most lenient benchmarks in the benchmark row. Most published benchmarks are averages over past grants; the next dollar usually does less than the average, so the true marginal alternative is often dearer than the average.')}">Against the benchmark range</span> (${money(bl)} to ${money(bh)}): from ${rt(bl)} to ${rt(bh)}.`}}const L=['pessimistic','base','optimistic'],w=[];"""),
# calculation text
(r"""<p>Cost per outcome = cost attributed ÷ counterfactual outcomes.""",
 r"""<p><b>Benchmarks: average or marginal.</b> The benchmark row has three columns like the others: the strictest plausible alternative, your best guess, and the most lenient. Published benchmarks are usually averages over past grants. A funder's next dollar usually does less than its average dollar, so comparing with an average sets a stricter bar than comparing with what the money would really do otherwise. Say which you mean, and use the same kind of figure on both sides: an average programme against an average benchmark, or a marginal grant against a marginal alternative. The readout shows the base case against the whole range.</p>
        <p>Cost per outcome = cost attributed ÷ counterfactual outcomes."""),
# Benchmarks tab lead
(r"""<p class="lead">Figures compiled in December 2026 for comparing estimates. Say "roughly" and name the source when you use one.</p>""",
 r"""<p class="lead">Figures compiled in December 2026 for comparing estimates. Say "roughly" and name the source when you use one. Most are averages over past grants or programmes; the next dollar usually does less than the average dollar, so an average is a stricter bar than the real marginal alternative. Where sources give a spread, use it as a range.</p>"""),
# How this was made
(r"""and a list of what the calculation does not model.</li>""",
 r"""and a list of what the calculation does not model. Then "Yes, item 7": the benchmark row now holds a range (strictest, best guess, most lenient), the readout shows the base case against it, the page explains average against marginal benchmarks, and the teacher-coaching note says its result rests mostly on the assumed cost.</li>"""),
]
miss = [a[:90] for a, b in R if s.count(a) != 1]
if miss:
    print("NOT FOUND OR NOT UNIQUE", *miss, sep="\n"); sys.exit(1)
for a, b in R:
    s = s.replace(a, b)
open(P, "w", encoding="utf-8").write(s)
print("ok", len(R), "replacements")
