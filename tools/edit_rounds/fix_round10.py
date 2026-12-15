"""Round 10 (15 Dec 2026).

- Fable review section 5, item 3 (finding 12): value the other funder's freed money
  against the benchmark, not this programme, and convert it into this outcome at the
  benchmark rate. The credited part is reported as outcome-equivalents.
- David's Hypothes.is comment on "Optimistic bound" (15 Dec): add 5th / median / 95th
  percentiles of the result with independent inputs as the benchmark, next to a
  correlation-0.3 row and the all-at-once bounds, with a note that a better model
  would build correlation from shared underlying factors.
- David's comment "these paragraphs need better formatting" (15 Dec): example notes
  render as a short intro plus one bullet per labelled point.
"""
import sys

P = "/Users/yosemite/githubs/grantmaking-toolkit/index.html"
s = open(P, encoding="utf-8").read()

EV_TIP = ("const EV_TIP='Cost ÷ the average number of outcomes over 20,000 simulated draws, treating inputs as independent. "
          "Each input is drawn so that its pessimistic, base and optimistic values are its 5th, 50th and 95th percentiles "
          "(lognormal, or logit-normal for shares, with its own spread on each side of the median); cost is fixed at its base value. "
          "A risk-neutral funder should compare this figure with the benchmark, provided the ranges are believed. "
          "It leans on the optimistic tails, so check them.';\n"
          "const RNG_TIP0='Inputs drawn independently: the benchmark case. It understates the spread when inputs share causes.';\n"
          "const RNG_TIP3='Every pair of inputs correlated at 0.3 through one shared shock, as on the Monte Carlo tab (where you can change it). A placeholder, not an estimate.';\n"
          "const RNG_TIPB='Optimistic bound, base case and pessimistic bound: every input at its 95th percentile, median or 5th percentile at once, as if perfectly correlated. Far wider than a real 90% range.';\n"
          "const RNG_NOTE='Independent inputs understate the spread when inputs share causes (a thin evidence base lowers internal and external validity together); moving every input at once overstates it. "
          "A better model would build the correlation from shared underlying factors, such as evidence quality, implementer strength and setting, each with an evidenced effect on the inputs it drives. "
          "The single correlation of 0.3 is a placeholder for that.';")

EV_SHOW = ("""function ceaEvShow(b,unit){const el=$('ceaEv');ceaSim=ceaSim3=null;if(!(b.cost>0)){el.innerHTML='';return}"""
           """const F=ceaFactors(),r0=simulate(F,b.cost,b.bench,0),r3=simulate(F,b.cost,b.bench,0.3);ceaSim=r0;ceaSim3=r3;"""
           """const re=b.bench>0&&isFinite(r0.cpe)?b.bench/r0.cpe:NaN;const cmp=x=>x>=1?`<span class="ok">${fmt(x)}× better</span>`:`<span class="bad">${fmt(1/x)}× worse</span>`;"""
           """const pc=r=>isFinite(r.beat)?Math.round(r.beat*100)+'%':'–';"""
           """const row=(l,t,c)=>`<tr><td><span data-tip="${esc(t)}">${l}</span></td>${c.map(v=>`<td class="num">${v}</td>`).join('')}</tr>`;"""
           """let h=`<span data-tip="${esc(EV_TIP)}">Cost per expected ${esc(unit)}</span>: <b>${money(r0.cpe)}</b>${re>0?` (${cmp(re)} than the benchmark)`:''}, with inputs independent.`;"""
           """h+=`<div class="scroll"><table id="ceaRng"><thead><tr><th>Cost per ${esc(unit)}</th><th class="num">5th pct</th><th class="num">Median</th><th class="num">95th pct</th><th class="num">Per expected</th><th class="num">Beat benchmark</th></tr></thead><tbody>`"""
           """+row('Inputs independent',RNG_TIP0,[money(r0.lo),money(r0.med),money(r0.hi),money(r0.cpe),pc(r0)])"""
           """+row('Correlation 0.3',RNG_TIP3,[money(r3.lo),money(r3.med),money(r3.hi),money(r3.cpe),pc(r3)])"""
           """+row('All inputs at once',RNG_TIPB,[money(ceaS[2].cpo),money(b.cpo),money(ceaS[0].cpo),'–','–'])"""
           """+`</tbody></table></div><div class="sub" style="font-size:13px;margin-top:4px">${esc(RNG_NOTE)}</div>`;"""
           """if(re>0&&b.ratio>0&&(re>=1)!==(b.ratio>=1))h+=`<span class="bad">The base case and the expected value fall on opposite sides of the benchmark, so the answer turns on how far you trust the tails of your ranges (see "Median or mean?" under How the calculation works).</span>`;"""
           """if(r0.skipped)h+=`<br><span class="bad">The simulation left out ${r0.skipped} input${r0.skipped>1?'s':''} whose range reaches 0 or below.</span>`;el.innerHTML=h}""")

R = [
# --- CSS
("""#ceaTable{min-width:640px}""",
 """#ceaTable{min-width:640px}
#ceaWhyText ul{margin:6px 0 0;padding-left:18px}
#ceaWhyText li{margin:4px 0}
#ceaRng{font-size:13px;margin-top:6px;min-width:520px}
#ceaRng td,#ceaRng th{padding:3px 6px}"""),
# --- example notes as intro + bullets
("""<p id="ceaWhyText"></p>""", """<div id="ceaWhyText"></div>"""),
("""$('ceaWhyText').innerHTML=P.why;""", """$('ceaWhyText').innerHTML=whyFmt(P.why);"""),
("""let ceaS=[],ceaSim=null;""",
 """let ceaS=[],ceaSim=null,ceaSim3=null;
/* Example notes: the text before the first bold label is the intro; each bold label starts a bullet. */
function whyFmt(h){const i=h.indexOf('<b>');if(i<0)return `<p style="margin:6px 0 0">${h}</p>`;const intro=h.slice(0,i).trim(),items=h.slice(i).split(/(?=<b>)/).map(x=>x.trim()).filter(Boolean);return (intro?`<p style="margin:6px 0 0">${intro}</p>`:'')+`<ul>${items.map(x=>`<li>${x}</li>`).join('')}</ul>`}"""),
# advocacy note: add labels so it formats like the others
(""" Deaths averted per aid dollar: 100–300 per $1M. The top""", """ <b>Effect:</b> 100–300 deaths averted per $1M of aid. The top"""),
(""" Here "internal validity" is""", """ <b>Internal and external validity:</b> here "internal validity" is"""),
(""" "Implementation" is marginal versus average aid (0.3–0.8): cuts fell""", """ <b>Implementation 0.3–0.8:</b> marginal versus average aid. Cuts fell"""),
(""" Benchmark: about $5,500 per life (Against Malaria Foundation, GiveWell). Published advocacy""", """ <b>Benchmark:</b> about $5,500 per life (Against Malaria Foundation, GiveWell). <b>Leverage:</b> published advocacy"""),
(""" DALYs left at 0 because""", """ <b>DALYs:</b> left at 0 because"""),
# --- item 3: freed money against the benchmark
("""['fv','Value of their freed money (vs this programme)','n','What the other funder\\'s displaced money achieves elsewhere, per dollar, relative to this programme: 1 = just as good, 0 = worthless. Default 0.3 / 0.5 / 0.7, assuming a reasonably good funder whose next-best use is somewhat weaker. Only matters when the row above is above 0.'],""",
 """['fv','Value of their freed money (× benchmark)','n','What the other funder does with the money your grant frees, per dollar, compared with the benchmark: 1 = as good as the benchmark, 0 = worthless; it can exceed 1. It is converted into this outcome at the benchmark\\'s cost per outcome. Default 0.3 / 0.5 / 0.7: a reasonably good funder whose next-best use is weaker than the benchmark. Only matters when the row above is above 0.'],"""),
("""<p>Counterfactual outcomes = units reached × study effect × internal validity × external validity × implementation × (1 − would happen anyway) × [(1 − another funder covers) + another funder covers × value of their freed money].</p>
        <p>The last term matters: if another funder would have paid, your grant frees their money for something else, which has some value. Set that value relative to this programme (1 = just as good, 0 = worthless).</p>""",
 """<p>Counterfactual outcomes = units reached × study effect × internal validity × external validity × implementation × (1 − would happen anyway) × (1 − another funder covers) + another funder covers × cost × value of their freed money ÷ benchmark cost per outcome.</p>
        <p>The last term matters: if another funder would have paid, your grant frees their money for something else, which has some value. Set that value relative to the benchmark (1 = as good as the benchmark, 0 = worthless), not relative to this programme: a value set against the programme would move with the answer. The tool converts it into this outcome at the benchmark rate, so that part of the total is in outcome-equivalents (good done by the other funder), and the readout says how much. With no benchmark, freed money gets no credit.</p>"""),
("""['After funging',a*s.iv*s.ev*s.im*(1-s.cf)*((1-s.fu)+s.fu*s.fv),'Removes the share another funder would have paid for, then adds back the value of what their freed money does elsewhere. This is your counterfactual impact.']];s.out=s.steps[5][1];""",
 """['After funging',a*s.iv*s.ev*s.im*(1-s.cf)*(1-s.fu)+(s.bench>0?s.fu*s.cost*s.fv/s.bench:0),'Removes the share another funder would have paid for, then adds what their freed money does elsewhere, converted into this outcome at the benchmark rate (share covered × cost × value of their freed money ÷ benchmark cost per outcome). The added part is in outcome-equivalents: good done by the other funder, not by this programme. This is your counterfactual impact.']];s.freed=s.bench>0?s.fu*s.cost*s.fv/s.bench:0;s.out=s.steps[5][1];"""),
("""if(ceaS.some(s=>s.fv<0))w.push('Value of their freed money is below 0.');""",
 """if(ceaS.some(s=>s.fv<0))w.push('Value of their freed money is below 0.');if(ceaS.some(s=>s.fu>0&&s.fv>0&&!(s.bench>0)))w.push('Set a benchmark to credit the freed money of the other funder; without one it counts as worthless.');"""),
(""" const K=[['Pessimistic bound',""",
 """ if(b.freed>0&&b.out>0)$('ceaVs').innerHTML+=`<br>Includes ${fmt(b.freed)} ${esc(unit)} equivalents (${Math.round(b.freed/b.out*100)}% of the base case) credited for what the other funder does with the money your grant frees.`;
 const K=[['Pessimistic bound',"""),
("""['After funging',...shr(i=>(1-g('fu',i))+g('fu',i)*g('fv',i))]""",
 """['After funging',...shr(i=>{const c=ceaS[i];return c&&c.steps[4][1]>0?c.steps[5][1]/c.steps[4][1]:NaN})]"""),
("""['Value of their freed money','fv',fmt]""", """['Value of their freed money (× benchmark)','fv',fmt]"""),
# --- copied table: both simulated rows
("""if(ceaSim&&isFinite(ceaSim.cpe))t+=`\\n\\nCost per expected ${u}: ${money(ceaSim.cpe)} (cost ÷ mean outcomes over 20,000 simulated draws, correlation 0.3 between inputs). Simulated median ${money(ceaSim.med)}; 90% range ${money(ceaSim.lo)}–${money(ceaSim.hi)}${isFinite(ceaSim.beat)?`; ${Math.round(ceaSim.beat*100)}% of draws beat the benchmark`:''}.`;""",
 """if(ceaSim&&ceaSim3&&isFinite(ceaSim.cpe)){t+=`\\n\\nSimulated cost per ${u} (20,000 draws; each input's three values read as its 5th percentile, median and 95th percentile; cost fixed):\\n\\n| | 5th pct | Median | 95th pct | Per expected ${u} | Draws beating benchmark |\\n|---|---|---|---|---|---|\\n`;[['Inputs independent',ceaSim],['Correlation 0.3',ceaSim3]].forEach(([l,r])=>{t+=`| ${l} | ${money(r.lo)} | ${money(r.med)} | ${money(r.hi)} | ${money(r.cpe)} | ${isFinite(r.beat)?Math.round(r.beat*100)+'%':'–'} |\\n`})}"""),
# --- explanatory text
("""a correlation of 0.3 between inputs as on the Monte Carlo tab, and cost fixed at its base value.""",
 """inputs treated as independent (the range table beneath it also shows a correlation of 0.3, the Monte Carlo default), and cost fixed at its base value."""),
("""At a correlation of 0.3 the result matches the cost-per-expected-outcome line on that tab.""",
 """At correlation 0 the result matches the "Inputs independent" row of the range table on that tab, and at 0.3 the "Correlation 0.3" row. The funging row is the ratio of outcomes after and before funging in each column: an approximation, since freed money is credited at the benchmark rate rather than as a share of this programme."""),
]

miss = [a[:90] for a, b in R if s.count(a) != 1]
if miss:
    print("NOT FOUND OR NOT UNIQUE", *miss, sep="\n")
    sys.exit(1)
for a, b in R:
    s = s.replace(a, b, 1)

lines = s.split("\n")
done = set()
for i, l in enumerate(lines):
    if l.startswith("const EV_TIP="):
        lines[i] = EV_TIP; done.add("tip")
    elif l.startswith("function ceaEvShow(b,unit){"):
        lines[i] = EV_SHOW; done.add("show")
if done != {"tip", "show"}:
    print("line replacements missing", done); sys.exit(1)
open(P, "w", encoding="utf-8").write("\n".join(lines))
print("ok")
