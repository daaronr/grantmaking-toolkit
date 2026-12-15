"""Round 10b (15 Dec 2026): follow-on to round 10.

Once freed money is credited at the benchmark rate, funging is additive
(outcomes x (1 - covered) + covered x cost x value / benchmark), not a multiplier,
so it cannot be one more factor in a product. The cost-effectiveness simulation now
draws "another funder covers" and "value of their freed money" separately
(straight-line interpolation between each input's 5th percentile, median and
95th percentile, so values of 0 work). The Monte Carlo tab, which only multiplies,
gets funging as a fixed row: the base case's after/before ratio.
Bednet example: freed money valued at 0.4x the benchmark, with notes.
"""
import sys

P = "/Users/yosemite/githubs/grantmaking-toolkit/index.html"
s = open(P, encoding="utf-8").read()

R = [
# simulate(): optional additive funging term
("""function simulate(F,cost,bench,rho,N=20000){const ps=F.map(mcParams),used=ps.filter(Boolean),skipped=ps.length-used.length;const rn=mkRandn(rngSeed(20261213)),a1=Math.sqrt(rho),a2=Math.sqrt(1-rho);const out=new Float64Array(N);let sumP=0;for(let n=0;n<N;n++){let p=1;const c=rn();for(const[m,sL,sH,sh]of used){const z=a1*c+a2*rn(),x=m+z*(z<0?sL:sH);p*=sh?1/(1+Math.exp(-x)):Math.exp(x)}sumP+=p;out[n]=cost/p}""",
 """/* Quantile function through an input's [5th, median, 95th] by straight lines, flat beyond them; works when values are 0. */
function qlin(t,u){const[lo,md,hi]=t;return u<.05?lo:u<.5?lo+(md-lo)*(u-.05)/.45:u<.95?md+(hi-md)*(u-.5)/.45:hi}
/* ext (optional, cost-effectiveness tab only): {fu,fv,bench}. Outcomes = product × (1 − covered) + covered × cost × value ÷ benchmark. fu and fv are drawn independently of each other and of the shared shock. */
function simulate(F,cost,bench,rho,N=20000,ext=null){const ps=F.map(mcParams),used=ps.filter(Boolean),skipped=ps.length-used.length;const u=rngSeed(20261213),rn=mkRandn(u),a1=Math.sqrt(rho),a2=Math.sqrt(1-rho);const out=new Float64Array(N);let sumP=0;for(let n=0;n<N;n++){let p=1;const c=rn();for(const[m,sL,sH,sh]of used){const z=a1*c+a2*rn(),x=m+z*(z<0?sL:sH);p*=sh?1/(1+Math.exp(-x)):Math.exp(x)}if(ext){const fu=qlin(ext.fu,u()),fv=qlin(ext.fv,u());p=p*(1-fu)+(ext.bench>0?fu*cost*fv/ext.bench:0)}sumP+=p;out[n]=cost/p}"""),
# ceaFactors: drop the funging factor; add ceaExt and a fixed funging row for the Monte Carlo
("""['Not happening anyway',...shr(i=>1-g('cf',i))],['After funging',...shr(i=>{const c=ceaS[i];return c&&c.steps[4][1]>0?c.steps[5][1]/c.steps[4][1]:NaN})]]}""",
 """['Not happening anyway',...shr(i=>1-g('cf',i))]]}
function ceaExt(){const g=(k,i)=>num($(`cea_${k}_${i}`).value);const t=k=>{const v=[0,1,2].map(i=>g(k,i));return[Math.min(v[0],v[2]),v[1],Math.max(v[0],v[2])]};return{fu:t('fu'),fv:t('fv'),bench:g('bench',1)}}
/* For the Monte Carlo tab, which only multiplies factors: funging as the base case's after/before ratio, fixed. */
function mcFactors(){const F=ceaFactors(),b=ceaS[1];if(b&&b.fu>0&&b.steps[4][1]>0){const r=+(b.steps[5][1]/b.steps[4][1]).toPrecision(6);F.push(['After funging (base case, fixed)',r,r,r])}return F}"""),
("""const F=ceaFactors(),r0=simulate(F,b.cost,b.bench,0),r3=simulate(F,b.cost,b.bench,0.3);""",
 """const F=ceaFactors(),X=ceaExt(),r0=simulate(F,b.cost,b.bench,0,20000,X),r3=simulate(F,b.cost,b.bench,0.3,20000,X);"""),
("""let MCF=ceaFactors();""", """let MCF=mcFactors();"""),
("""$('mcLoad').onclick=()=>{MCF=ceaFactors();""", """$('mcLoad').onclick=()=>{MCF=mcFactors();"""),
("""At correlation 0 the result matches the "Inputs independent" row of the range table on that tab, and at 0.3 the "Correlation 0.3" row. The funging row is the ratio of outcomes after and before funging in each column: an approximation, since freed money is credited at the benchmark rate rather than as a share of this programme.""",
 """When the example has no funging, the result at correlation 0 matches the "Inputs independent" row of the range table on that tab, and at 0.3 the "Correlation 0.3" row. Funging is added, not multiplied (the freed money is credited at the benchmark rate), so this tab, which only multiplies, takes it as a fixed row: the base case's ratio of outcomes after and before funging. The cost-effectiveness tab draws it properly, so the two differ when funging is uncertain."""),
# text on the cost-effectiveness tab
("""each input drawn so that its three values are its 5th, 50th and 95th percentiles (lognormal, or logit-normal for shares, with its own spread on each side of the median),""",
 """each input drawn so that its three values are its 5th, 50th and 95th percentiles (lognormal, or logit-normal for shares, with its own spread on each side of the median; the two funging inputs by straight lines between their three values, so they can be 0),"""),
# bednets
("""fu:[0.6,0.45,0.2],fv:[0.3,0.3,0.3],""", """fu:[0.6,0.45,0.2],fv:[0.4,0.4,0.4],"""),
("""<b>Funging:</b> other funders (Global Fund, PMI, governments) would cover part of the gap; with their freed money valued at 30% of this, the net factor is 0.58 / 0.68 / 0.86, matching GiveWell\\'s −42% / −32% / −14% (<a href="https://www.givewell.org/charities/amf">GiveWell AMF review</a>).""",
 """<b>Funging:</b> other funders (Global Fund, PMI, governments) would cover 20–60% of the gap. Their freed money is valued at 0.4× the benchmark (our assumption). In the base case that gives a net −33%, close to GiveWell\\'s −32%; GiveWell\\'s adjustments run from −14% to −42% (<a href="https://www.givewell.org/charities/amf">GiveWell AMF review</a>). In the pessimistic column funging adds outcomes, because there the nets are far worse than the benchmark, so money freed for the other funder\\'s next use does more good."""),
]
miss = [a[:90] for a, b in R if s.count(a) != 1]
if miss:
    print("NOT FOUND OR NOT UNIQUE", *miss, sep="\n"); sys.exit(1)
for a, b in R:
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8").write(s)
print("ok")
