"""Round 15 (17 Dec 2026): Fable review section 5, item 8 (findings 5, 26).

Findings 5 and 26 were fixed on 13 Dec (the loader carries medians; the default rows
come from the SMS example). What was left: the Monte Carlo tab only multiplied
factors and took funging as a fixed base-case ratio, so for any example with funging
or leverage its results differed from the cost-effectiveness tab's range table.

Now the Monte Carlo tab has its own funging and leverage inputs (covered share,
value of freed money, leverage), each with 5th / median / 95th values, drawn
exactly as on the cost-effectiveness tab and passed to the same simulate(). Loading
an example fills them, and the fixed ratio row is gone. At correlation 0 and 0.3
the two tabs now give identical figures for every example.
"""
import sys

P = "/Users/yosemite/githubs/grantmaking-toolkit/index.html"
s = open(P, encoding="utf-8").read()
R = [
# HTML: funging and leverage block
(r"""<th class="num">95th pct</th></tr></thead><tbody></tbody></table></div>
      <div class="row"><label class="sub" for="mcCost">Cost ($)</label>""",
 r"""<th class="num">95th pct</th></tr></thead><tbody></tbody></table></div>
      <details class="fold" id="mcExtFold"><summary>Funging and leverage (added, not multiplied)</summary>
        <p class="note">These adjust the product instead of multiplying it: outcomes = product × (1 − covered + leverage) + (covered − leverage) × cost × value of their freed money ÷ benchmark. Each is drawn between its three values by straight lines, independently of the factors and of the correlation, as on the cost-effectiveness tab. Leave "covered" and "leverage" at 0 to switch them off.</p>
        <div class="scroll"><table id="mcExtTable"><thead><tr><th>Input</th><th class="num">5th pct</th><th class="num">Median</th><th class="num">95th pct</th></tr></thead><tbody></tbody></table></div>
      </details>
      <div class="row"><label class="sub" for="mcCost">Cost ($)</label>"""),
# method text
(r"""When the example has no funging, the result at correlation 0 matches the "Inputs independent" row of the range table on that tab, and at 0.3 the "Correlation 0.3" row. Funging is added, not multiplied (the freed money is credited at the benchmark rate), so this tab, which only multiplies, takes it as a fixed row: the base case's ratio of outcomes after and before funging. The cost-effectiveness tab draws it properly, so the two differ when funging is uncertain.""",
 r"""Funging and leverage are added, not multiplied, so they have their own rows under "Funging and leverage", drawn the same way as on the cost-effectiveness tab. The result at correlation 0 matches the "Inputs independent" row of the range table on that tab, and at 0.3 the "Correlation 0.3" row, for every example."""),
# no fixed ratio row: the Monte Carlo tab draws funging and leverage itself
(r"""/* For the Monte Carlo tab, which only multiplies factors: funging and leverage as the base case's after/before ratio, fixed. */
function mcFactors(){const F=ceaFactors(),b=ceaS[1];if(b&&(b.fu>0||b.lev>0)&&b.steps[5][1]>0){const r=+(b.steps[6][1]/b.steps[5][1]).toPrecision(6);F.push(['After funging and leverage (base case, fixed)',r,r,r])}return F}""",
 r"""/* The Monte Carlo tab's factors: the example's multiplicative inputs. Funging and leverage go in their own rows there (mcExt), drawn as on this tab. */
function mcFactors(){return ceaFactors()}"""),
# JS: render, read and fill the funging and leverage rows
(r"""let MCF=mcFactors();""",
 r"""let MCF=mcFactors();
const MCX=[['fu','Another funder covers (share of your grant)'],['fv','Value of their freed money (× benchmark)'],['lev','Leverage: others\' money pulled in (× your grant)']];
function mcExtRender(X){$('mcExtTable').tBodies[0].innerHTML=MCX.map(([k,l])=>`<tr><td>${esc(l)}</td>${[0,1,2].map(i=>`<td><input id="mcx_${k}_${i}" type="number" step="any" value="${X[k][i]}" aria-label="${esc(l)} ${['5th percentile','median','95th percentile'][i]}"></td>`).join('')}</tr>`).join('');$('mcExtFold').open=X.fu[2]>0||X.lev[2]>0}
function mcExt(){const g=(k,i)=>parseFloat($(`mcx_${k}_${i}`).value)||0;const t=k=>{const v=[0,1,2].map(i=>g(k,i));return[Math.min(v[0],v[2]),v[1],Math.max(v[0],v[2])]};return{fu:t('fu'),fv:t('fv'),lev:t('lev'),bench:parseFloat($('mcBench').value)||0}}"""),
(r"""mcRes=simulate(MCF,cost,bench,rho);""",
 r"""mcRes=simulate(MCF,cost,bench,rho,20000,mcExt());"""),
(r"""$('mcLoad').onclick=()=>{MCF=mcFactors();$('mcCost').value=num($('cea_cost_1').value);$('mcBench').value=num($('cea_bench_1').value);mcRender();mcRun()};""",
 r"""$('mcLoad').onclick=()=>{MCF=mcFactors();$('mcCost').value=num($('cea_cost_1').value);$('mcBench').value=num($('cea_bench_1').value);mcExtRender(ceaExt());mcRender();mcRun()};"""),
(r"""$('mcCost').value=num($('cea_cost_1').value);$('mcBench').value=num($('cea_bench_1').value);mcRender();mcRun();""",
 r"""$('mcCost').value=num($('cea_cost_1').value);$('mcBench').value=num($('cea_bench_1').value);mcExtRender(ceaExt());mcRender();mcRun();"""),
# copied text
(r"""MCF.forEach(f=>{t+=`| ${f[0]} | ${f[1]} | ${isFinite(f[2])?f[2]:'(middle)'} | ${f[3]} |\n`});""",
 r"""MCF.forEach(f=>{t+=`| ${f[0]} | ${f[1]} | ${isFinite(f[2])?f[2]:'(middle)'} | ${f[3]} |\n`});{const X=mcExt();if(X.fu[2]>0||X.lev[2]>0){t+=`\nAdded, not multiplied (drawn by straight lines between the three values, independently):\n\n| Input | 5th pct | Median | 95th pct |\n|---|---|---|---|\n`;MCX.forEach(([k,l])=>{t+=`| ${l} | ${X[k].join(' | ')} |\n`})}}"""),
# How this was made
(r"""and the teacher-coaching note says its result rests mostly on the assumed cost.</li>""",
 r"""and the teacher-coaching note says its result rests mostly on the assumed cost. Then "Yes, item 8": the Monte Carlo tab got its own funging and leverage rows, drawn as on the cost-effectiveness tab, so the two tabs now give the same figures for every example.</li>"""),
]
miss = [a[:90] for a, b in R if s.count(a) != 1]
if miss:
    print("NOT FOUND OR NOT UNIQUE", *miss, sep="\n"); sys.exit(1)
for a, b in R:
    s = s.replace(a, b)
open(P, "w", encoding="utf-8").write(s)
print("ok", len(R), "replacements")
