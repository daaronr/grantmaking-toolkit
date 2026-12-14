"""Round 9 (13 Dec 2026): Fable review section 5, item 1 (findings 1, 5, 14, 26).

- Define the three columns: each input's 5th percentile, median and 95th percentile,
  judged on its own; the pessimistic and optimistic results stay extreme bounds.
- Cost-effectiveness tab: add the cost per expected outcome (simulated) beside the
  base case, and say which to compare with the benchmark.
- Monte Carlo: add a median column (two-piece distribution on the log or logit
  scale), load the example's base value as the median, seed the random numbers,
  and build the default rows from the selected example.
"""
import re
import sys

P = "/Users/yosemite/githubs/grantmaking-toolkit/index.html"
s = open(P, encoding="utf-8").read()

R = [
# --- column header tooltips
("""<span data-tip="Every input set to its pessimistic value at once. Because all inputs move together, this column is an extreme bound (it treats the factors as perfectly correlated), not a 5th percentile. For a distribution, use the Monte Carlo tab.">Pessimistic</span>""",
 """<span data-tip="For each input, its 5th percentile judged on its own: about a 1-in-20 chance the true value is worse. The column sets every input to this at once, so its result is an extreme bound, much less likely than 1 in 20 (as if every factor disappointed together).">Pessimistic</span>"""),
("""<span data-tip="Your best single guess for each input. This drives the big red figure and the chart.">Base</span>""",
 """<span data-tip="For each input, your median: as likely to be too high as too low. Multiplying medians gives roughly the median result, not the expected (average) result. This column drives the big red figure and the chart; the cost per expected outcome is shown beneath it.">Base</span>"""),
("""<span data-tip="Every input set to its optimistic value at once: an extreme bound, like the pessimistic column.">Optimistic</span>""",
 """<span data-tip="For each input, its 95th percentile judged on its own: about a 1-in-20 chance the true value is better. With every input set to this at once, the result is an extreme bound, like the pessimistic column.">Optimistic</span>"""),
# --- visible definition above the table
("""<div class="scroll" style="margin-top:10px">
        <table id="ceaTable">""",
 """<p class="note" style="margin-bottom:0">For each input, enter your <b>5th percentile</b> (pessimistic), <b>median</b> (base) and <b>95th percentile</b> (optimistic), each judged on its own.</p>
      <div class="scroll" style="margin-top:10px">
        <table id="ceaTable">"""),
# --- calculation fold: columns, and median versus mean
("""<p><b>The three columns and correlation.</b> Each column moves every input together, so pessimistic and optimistic are extreme bounds, as if all factors were perfectly correlated. Treating factors as independent goes too far the other way: in practice a weak study often comes with weak transfer and weak implementation. The Monte Carlo tab lets you set a correlation between factors and see how much it widens the range.</p>""",
 """<p><b>What the three columns mean.</b> For each input, the pessimistic value is your 5th percentile, the base value your median and the optimistic value your 95th percentile, each judged on its own: about a 1-in-20 chance the truth is worse than the pessimistic value, and the same chance it is better than the optimistic one. (David Reinstein suggested 20th and 80th percentiles; 5th and 95th are used so the Monte Carlo can read the same numbers. The examples' ranges were written as rough extreme values before this definition was set, so some may be wider than a true 5th–95th range.)</p>
        <p><b>The columns' results and correlation.</b> Each column moves every input together, so the pessimistic and optimistic results are extreme bounds, as if all factors were perfectly correlated, and much less likely than 1 in 20. Treating factors as independent goes too far the other way: in practice a weak study often comes with weak transfer and weak implementation. The Monte Carlo tab lets you set a correlation between factors and see how much it widens the range.</p>
        <p><b>Median or mean?</b> The base case multiplies medians, which gives roughly the median result. When the uncertainty is skewed, as it usually is for a product of uncertain factors, the average (expected) number of outcomes is higher than the median, so the cost per expected outcome is lower. A funder who values every expected outcome equally (risk-neutral) should compare the cost per expected outcome with the benchmark. The median says more about what will typically happen and depends less on the optimistic tails of your ranges. The page leads with the base case because it can be checked by hand, and shows the cost per expected outcome beneath it: 20,000 draws, each input drawn so that its three values are its 5th, 50th and 95th percentiles (lognormal, or logit-normal for shares, with its own spread on each side of the median), a correlation of 0.3 between inputs as on the Monte Carlo tab, and cost fixed at its base value. If the two fall on opposite sides of the benchmark, the decision turns on how far you trust the tails.</p>"""),
# --- readout label and expected-value line
("""<div class="sub">Base case: cost per <span id="ceaUnit">outcome</span></div>""",
 """<div class="sub">Base case (each input at its median): cost per <span id="ceaUnit">outcome</span></div>"""),
("""<div class="sub" id="ceaVs"></div>
      <div class="kpis" id="ceaKpis"></div>""",
 """<div class="sub" id="ceaVs"></div>
      <div class="sub" id="ceaEv" style="margin-top:8px"></div>
      <div class="kpis" id="ceaKpis"></div>"""),
# --- KPI labels
("""const K=[['Pessimistic',money(ceaS[0].cpo),'Cost per outcome using the pessimistic column.'],['Optimistic',money(ceaS[2].cpo),'Cost per outcome using the optimistic column.'],""",
 """const K=[['Pessimistic bound',money(ceaS[0].cpo),'Cost per outcome with every input at its 5th percentile at once: an extreme bound, much less likely than 1 in 20.'],['Optimistic bound',money(ceaS[2].cpo),'Cost per outcome with every input at its 95th percentile at once: an extreme bound, much less likely than 1 in 20.'],"""),
("""$('ceaKpis').innerHTML=K.map(([l,v,t])=>`<div class="kpi"><b>${v}</b><span data-tip="${esc(t)}">${l}</span></div>`).join('');""",
 """$('ceaKpis').innerHTML=K.map(([l,v,t])=>`<div class="kpi"><b>${v}</b><span data-tip="${esc(t)}">${l}</span></div>`).join('');ceaEvShow(b,unit);"""),
# --- copied table
("""t+=`\\nPessimistic and optimistic columns move all inputs together (extreme bounds, not percentiles).`;copy(t,'ceaToast')};""",
 """t+=`\\nColumns: each input's 5th percentile (pessimistic), median (base) and 95th percentile (optimistic), judged on its own. The pessimistic and optimistic results set every input at once, so they are extreme bounds, not percentiles of the result.`;if(ceaSim&&isFinite(ceaSim.cpe))t+=`\\n\\nCost per expected ${u}: ${money(ceaSim.cpe)} (cost ÷ mean outcomes over 20,000 simulated draws, correlation 0.3 between inputs). Simulated median ${money(ceaSim.med)}; 90% range ${money(ceaSim.lo)}–${money(ceaSim.hi)}${isFinite(ceaSim.beat)?`; ${Math.round(ceaSim.beat*100)}% of draws beat the benchmark`:''}.`;copy(t,'ceaToast')};"""),
# --- simulation helpers, shared by both tabs
("""let ceaS=[];""",
 """let ceaS=[],ceaSim=null;
/* Seeded random numbers, so results do not flicker as you type and the two tabs agree. */
function rngSeed(a){return()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function mkRandn(u){return()=>{let a=0,b=0;while(!a)a=u();while(!b)b=u();return Math.sqrt(-2*Math.log(a))*Math.cos(2*Math.PI*b)}}
/* One factor from [name, 5th pct, median, 95th pct]: a two-piece normal on the log scale, or on the logit scale when the whole range is below 1, so the median need not sit in the middle of the range. A blank median uses the middle. */
function mcParams(f){const lo=Math.min(f[1],f[3]),hi=Math.max(f[1],f[3]);if(!(lo>0&&hi>0))return null;const sh=hi<1,tr=sh?x=>{x=Math.min(Math.max(x,1e-6),1-1e-6);return Math.log(x/(1-x))}:Math.log;const a=tr(lo),b=tr(hi),md=parseFloat(f[2]);const m=md>0?Math.min(b,Math.max(a,tr(md))):(a+b)/2;return[m,(m-a)/1.645,(b-m)/1.645,sh]}
/* Draws: outcomes = product of factors; one shared shock gives correlation rho on the latent normal scale. */
function simulate(F,cost,bench,rho,N=20000){const ps=F.map(mcParams),used=ps.filter(Boolean),skipped=ps.length-used.length;const rn=mkRandn(rngSeed(20261213)),a1=Math.sqrt(rho),a2=Math.sqrt(1-rho);const out=new Float64Array(N);let sumP=0;for(let n=0;n<N;n++){let p=1;const c=rn();for(const[m,sL,sH,sh]of used){const z=a1*c+a2*rn(),x=m+z*(z<0?sL:sH);p*=sh?1/(1+Math.exp(-x)):Math.exp(x)}sumP+=p;out[n]=cost/p}const so=out.sort();const q=x=>so[Math.min(N-1,Math.floor(x*N))];return{med:q(.5),lo:q(.05),hi:q(.95),beat:bench>0?so.filter(v=>v<=bench).length/N:NaN,so,bench,cpe:cost/(sumP/N),skipped}}
/* The selected cost-effectiveness example as Monte Carlo factors: [name, 5th pct, median, 95th pct]. A share whose range runs up to exactly 1 would be drawn lognormal and overshoot 1, so its top (and its median, if that is 1) is capped at 0.99, the page's own advice. */
function ceaFactors(){const g=(k,i)=>num($(`cea_${k}_${i}`).value);const t=f=>{const v=[0,1,2].map(i=>+f(i).toPrecision(6));return[Math.min(v[0],v[2]),v[1],Math.max(v[0],v[2])]};const shr=f=>{const[lo,md,hi]=t(f);return lo<1&&hi>=1&&hi<=1.0000001?[lo,Math.min(md,0.99),Math.max(lo,0.99)]:[lo,md,hi]};return[['Units reached',...t(i=>g('reach',i))],['Study effect per unit',...t(i=>g('effect',i))],['Internal validity (kept)',...shr(i=>g('iv',i))],['External validity (kept)',...shr(i=>g('ev',i))],['Implementation (kept)',...shr(i=>g('im',i))],['Not happening anyway',...shr(i=>1-g('cf',i))],['After funging',...shr(i=>(1-g('fu',i))+g('fu',i)*g('fv',i))]]}
const EV_TIP='Cost ÷ the average number of outcomes over 20,000 simulated draws. Each input is drawn so that its pessimistic, base and optimistic values are its 5th, 50th and 95th percentiles (lognormal, or logit-normal for shares, with its own spread on each side of the median). Inputs share a correlation of 0.3, as on the Monte Carlo tab; cost is fixed at its base value. A risk-neutral funder should compare this figure with the benchmark, provided the ranges are believed. It leans on the optimistic tails, so check them.';
function ceaEvShow(b,unit){const el=$('ceaEv');ceaSim=null;if(!(b.cost>0)){el.innerHTML='';return}const r=simulate(ceaFactors(),b.cost,b.bench,0.3);ceaSim=r;const re=b.bench>0&&isFinite(r.cpe)?b.bench/r.cpe:NaN;const cmp=x=>x>=1?`<span class="ok">${fmt(x)}× better</span>`:`<span class="bad">${fmt(1/x)}× worse</span>`;let h=`<span data-tip="${esc(EV_TIP)}">Cost per expected ${esc(unit)}</span>: <b>${money(r.cpe)}</b>${re>0?` (${cmp(re)} than the benchmark)`:''}<br>Simulated median ${money(r.med)}; 90% range ${money(r.lo)} to ${money(r.hi)}${isFinite(r.beat)?`; ${Math.round(r.beat*100)}% of draws beat the benchmark`:''}.`;if(re>0&&b.ratio>0&&(re>=1)!==(b.ratio>=1))h+=`<br><span class="bad">The base case and the expected value fall on opposite sides of the benchmark, so the answer turns on how far you trust the tails of your ranges (see "Median or mean?" under How the calculation works).</span>`;if(r.skipped)h+=`<br><span class="bad">The simulation left out ${r.skipped} input${r.skipped>1?'s':''} whose range reaches 0 or below.</span>`;el.innerHTML=h}"""),
# --- Monte Carlo tab: lead, table head, method text
("""<p class="lead">Give each uncertain factor a 90% range. The factors are multiplied to give outcomes, and cost is divided by that product. 20,000 draws.</p>""",
 """<p class="lead">Give each uncertain factor a 90% range (5th and 95th percentiles) and, if you like, a median. The factors are multiplied to give outcomes, and cost is divided by that product. 20,000 draws.</p>"""),
("""<th>Factor</th><th class="num">5th pct</th><th class="num">95th pct</th>""",
 """<th>Factor</th><th class="num">5th pct</th><th class="num"><span data-tip="Optional. Leave blank to use the middle of the range (on the log or logit scale). Loading an example puts its base value here.">Median</span></th><th class="num">95th pct</th>"""),
("""<li>Each range is read as the 5th and 95th percentiles: lognormal for counts and effects (values must be positive; the median is the geometric mean of the two ends), logit-normal for shares below 1.</li>""",
 """<li>Each row gives a factor's 5th percentile, median and 95th percentile. Counts and effects are lognormal (values must be positive), shares below 1 logit-normal. When the median is not in the middle of the range on that scale, each side gets its own spread; a blank median uses the middle.</li>"""),
("""The default rows happen to be the vaccination-reminder example. "Load from cost-effectiveness example" copies whichever example is selected there, using its pessimistic and optimistic values as the 90% range. Those columns are extreme bounds, so this overstates the spread somewhat. The median of each loaded factor is the midpoint of its range (on the log or logit scale), not the example's base value, so the median here will not equal the base case there. A share whose range tops out at 1 is loaded with 0.99 as its top, so that it stays a share.""",
 """The default rows are the first cost-effectiveness example (SMS vaccination reminders). "Load from cost-effectiveness example" copies whichever example is selected there: its pessimistic, base and optimistic values become each factor's 5th percentile, median and 95th percentile. At a correlation of 0.3 the result matches the cost-per-expected-outcome line on that tab. A share whose range tops out at 1 is loaded with 0.99 as its top (and as its median, if that is 1), so that it stays a share."""),
# --- Monte Carlo code
("""let MCF=[['Children reached',90000,110000],['Extra share vaccinated (before discounts)',0.05,0.16],['Kept after validity discounts',0.21,0.8],['Deaths averted per extra vaccinated child',0.004,0.027],['Not happening anyway',0.85,0.99]];""",
 """let MCF=ceaFactors();"""),
("""<td><input data-i="${i}" data-k="1" type="number" step="any" value="${f[1]}" aria-label="5th percentile"></td><td><input data-i="${i}" data-k="2" type="number" step="any" value="${f[2]}" aria-label="95th percentile"></td>""",
 """<td><input data-i="${i}" data-k="1" type="number" step="any" value="${f[1]}" aria-label="5th percentile"></td><td><input data-i="${i}" data-k="2" type="number" step="any" value="${isFinite(f[2])?f[2]:''}" placeholder="middle" aria-label="Median"></td><td><input data-i="${i}" data-k="3" type="number" step="any" value="${f[3]}" aria-label="95th percentile"></td>"""),
("""MCF.push(['New factor',1,1]);""", """MCF.push(['New factor',1,NaN,1]);"""),
("""let t=`Monte Carlo (20,000 draws; each factor drawn from its 90% range, lognormal, or logit-normal if the whole range is below 1; correlation between factors ${$('mcRho').value}):\\n\\n| Factor | 5th pct | 95th pct |\\n|---|---|---|\\n`;MCF.forEach(f=>{t+=`| ${f[0]} | ${f[1]} | ${f[2]} |\\n`});""",
 """let t=`Monte Carlo (20,000 draws; each factor drawn from its 5th percentile, median and 95th percentile: lognormal, or logit-normal if the whole range is below 1; correlation between factors ${$('mcRho').value}):\\n\\n| Factor | 5th pct | Median | 95th pct |\\n|---|---|---|---|\\n`;MCF.forEach(f=>{t+=`| ${f[0]} | ${f[1]} | ${isFinite(f[2])?f[2]:'(middle)'} | ${f[3]} |\\n`});"""),
("""\nmcRender();mcRun();\n""",
 """\n$('mcCost').value=num($('cea_cost_1').value);$('mcBench').value=num($('cea_bench_1').value);mcRender();mcRun();\n"""),
]

miss = [a[:90] for a, b in R if s.count(a) != 1]
if miss:
    print("NOT FOUND OR NOT UNIQUE", *miss, sep="\n")
    sys.exit(1)
for a, b in R:
    s = s.replace(a, b, 1)

# whole-line replacements: mcRun and mcLoad
lines = s.split("\n")
done = set()
for i, l in enumerate(lines):
    if l.startswith("function mcRun(){"):
        lines[i] = ("""function mcRun(){const cost=parseFloat($('mcCost').value)||0,bench=parseFloat($('mcBench').value)||0;const rho=Math.min(0.9,Math.max(0,parseFloat($('mcRho').value)||0));mcRes=simulate(MCF,cost,bench,rho);const{beat,cpe,skipped}=mcRes;$('mcMed').textContent=money(mcRes.med);$('mcCi').innerHTML=`90% interval ${money(mcRes.lo)} to ${money(mcRes.hi)}${isFinite(beat)?`; <b>${Math.round(beat*100)}%</b> of draws beat ${money(bench)}`:''}<br><span data-tip="Total cost divided by the average number of outcomes across draws. With skewed uncertainty the average is above the median, so this is lower than the median cost per outcome. A funder who weighs outcomes equally whether they are likely or not (risk-neutral) should compare this figure, not the median, with the benchmark, provided the ranges entered are believed.">Cost per expected outcome</span> ${money(cpe)}${skipped?`<br><span class="bad">${skipped} factor${skipped>1?'s':''} left out: a range must have two values above 0.</span>`:''}`;tagTips();mcDraw()}""")
        done.add("run")
    elif l.startswith("$('mcLoad').onclick="):
        lines[i] = """$('mcLoad').onclick=()=>{MCF=ceaFactors();$('mcCost').value=num($('cea_cost_1').value);$('mcBench').value=num($('cea_bench_1').value);mcRender();mcRun()};"""
        done.add("load")
if done != {"run", "load"}:
    print("line replacements missing", done)
    sys.exit(1)
s = "\n".join(lines)
open(P, "w", encoding="utf-8").write(s)
print("ok")
