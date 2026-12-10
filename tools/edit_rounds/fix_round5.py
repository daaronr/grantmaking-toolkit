import sys
P = "/Users/yosemite/githubs/grantmaking-toolkit/index.html"
s = open(P, encoding="utf-8").read()
R = [
# EV tab: outcome-based long shot consistent with the aid example
("""        <tr><td>Probability it works</td><td><input id="evP" type="number" step="0.01" value="0.08"></td></tr>
        <tr><td><span data-tip="Stylised example: shifting $30M a year of aid for 3 years to programmes three times as cost-effective, so the gain is 30M × (3 − 1) × 3 = $180M in 'baseline-aid dollars'.">Value if it works ($-equivalent)</span></td><td><input id="evV" type="number" value="180000000"></td></tr>""",
 """        <tr><td><span data-tip="The extra chance of success because of your grant, not the overall chance the policy changes.">Probability it works (because of you)</span></td><td><input id="evP" type="number" step="0.01" value="0.08"></td></tr>
        <tr><td><span data-tip="In the outcome you care about. Default: the cost-effectiveness tab's health-aid advocacy example. $90M of protected health aid × 200 deaths averted per $1M × 0.5 for marginal versus average aid = 9,000 deaths averted if it works. Sources in that example's notes.">Outcomes if it works (e.g. deaths averted)</span></td><td><input id="evV" type="number" value="9000"></td></tr>"""),
("""const e=p*v*c;$('evOut').textContent=`Expected value ${money(e)}; ${fmt(e/k)} per dollar.`;""",
 """const e=p*v*c;$('evOut').textContent=`Expected outcomes ${fmt(e)}; cost per expected outcome ${money(k/e)}. Compare with a benchmark such as about $5,500 per life (Benchmarks tab).`;"""),
# MC: shares drawn logit-normal
("""const ps=MCF.filter(f=>f[1]>0&&f[2]>0).map(f=>{const a=Math.log(f[1]),b=Math.log(f[2]);return[(a+b)/2,Math.abs(b-a)/(2*1.645)]});""",
 """const lg=x=>Math.log(x/(1-x));const ps=MCF.filter(f=>f[1]>0&&f[2]>0).map(f=>{const lo=Math.min(f[1],f[2]),hi=Math.max(f[1],f[2]);const share=hi<1;const a=share?lg(Math.max(lo,1e-6)):Math.log(lo),b=share?lg(Math.min(hi,0.999999)):Math.log(hi);return[(a+b)/2,(b-a)/(2*1.645),share]});"""),
("""for(const[m,s]of ps)p*=Math.exp(m+s*(a1*c+a2*randn()));""",
 """for(const[m,s,sh]of ps){const z=m+s*(a1*c+a2*randn());p*=sh?1/(1+Math.exp(-z)):Math.exp(z)}"""),
("""          <li><b>Shares near 1.</b> Every factor is lognormal, so a share whose range is close to 1 can exceed 1 in some draws. Keep share ranges inside 0–1 or read the tail as approximate.</li>""",
 """          <li><b>Shares stay between 0 and 1.</b> A factor whose whole range is below 1 is treated as a share and drawn from a logit-normal distribution, so it never exceeds 1. Other factors are lognormal. A share range that reaches exactly 1 is treated as a count, so enter 0.99 instead.</li>"""),
("""          <li>Each range is read as the 5th and 95th percentiles of a lognormal distribution, so values must be positive and the median is the geometric mean of the two ends.</li>""",
 """          <li>Each range is read as the 5th and 95th percentiles: lognormal for counts and effects (values must be positive; the median is the geometric mean of the two ends), logit-normal for shares below 1.</li>"""),
]
miss = [a[:80] for a, b in R if a not in s]
if miss:
    print("NOT FOUND", *miss, sep="\n"); sys.exit(1)
for a, b in R:
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8").write(s)
print("ok")
