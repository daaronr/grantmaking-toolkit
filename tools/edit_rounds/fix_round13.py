"""Round 13 (15 Dec 2026): Fable review section 5, item 6 (finding 16).

Two new inputs on the cost-effectiveness tab, both neutral by default so no example's
result changes:
- Persistence / duration (x as measured), default 1: a multiplicative factor for how
  long the benefit lasts compared with what the study measured (fade-out).
- Leverage (x your grant), default 0: other funders' money pulled in by your grant.
  It is funging in reverse: the extra money buys outcomes at this programme's rate,
  minus what it would otherwise have done, valued like freed money (x benchmark).
  Counterfactual outcomes = pre x (1 - covered + leverage)
                            + (covered - leverage) x cost x value of other money / benchmark.
A "What this does not model" list under "How the calculation works", with a
suggestion for each item. The simulation, Monte Carlo loader, copied table and
spreadsheet follow.
"""
import sys

P = "/Users/yosemite/githubs/grantmaking-toolkit/index.html"
s = open(P, encoding="utf-8").read()

R = [
# new rows
(r"""['im','Implementation, adherence (kept)','n','Coverage, adherence and delivery quality in this programme compared with the study.'],""",
 r"""['im','Implementation, adherence (kept)','n','Coverage, adherence and delivery quality in this programme compared with the study.'],
 ['per','Persistence / duration (× as measured)','n','How long the benefit lasts compared with what the study effect covers: 1 = as measured; 0.5 = half of it fades before it counts; 2 = it lasts twice as long as the period the study effect covers. Use it when the outcome is a lasting benefit but the study measured a short-run effect; fade-out is common for education effects (Bailey et al. 2020, Discount evidence tab). Leave it at 1 when the outcome already counts the whole benefit (a death averted, lifetime giving, years a reform is brought forward). Treat the benchmark the same way: if the benchmark is also a short-run measure, adjust both or neither.'],"""),
(r"""It is converted into this outcome at the benchmark\'s cost per outcome. Default 0.3 / 0.5 / 0.7: a reasonably good funder whose next-best use is weaker than the benchmark. Only matters when the row above is above 0.'],""",
 r"""It is converted into this outcome at the benchmark\'s cost per outcome. Default 0.3 / 0.5 / 0.7: a reasonably good funder whose next-best use is weaker than the benchmark. The same value is used for money your grant pulls in (the leverage row): what that money would otherwise have done. Only matters when funging or leverage is above 0.'],
 ['lev','Leverage: others\' money pulled in (× your grant)','n','Money other funders add to this programme because of your grant ("crowding in"), per dollar of yours: 0.5 = they add 50 cents. The extra money is assumed to buy outcomes at this programme\'s rate, minus what it would otherwise have done (valued with the row above). It is funging in reverse; GiveWell models the two together. Count it only with evidence that the money would not have come anyway: published leverage figures are often self-reported (Benchmarks tab, aid policy). Default 0.'],"""),
# defaults for new rows
(r"""const v=P[k]||(k==='fv'?FV_DEFAULT:[0,0,0]);""",
 r"""const v=P[k]||ROW_DEFAULT[k]||[0,0,0];"""),
(r"""const FV_DEFAULT=[0.3,0.5,0.7];""",
 r"""const FV_DEFAULT=[0.3,0.5,0.7];
/* Values used when an example (or an imported CSV) does not set a row. */
const ROW_DEFAULT={fv:FV_DEFAULT,per:[1,1,1],lev:[0,0,0]};"""),
# chain
(r"""['After implementation',a*s.iv*s.ev*s.im,'Removes losses from coverage, adherence and delivery quality.'],['Minus would-happen-anyway',a*s.iv*s.ev*s.im*(1-s.cf),'Removes benefits beneficiaries would have got anyway.'],['After funging',a*s.iv*s.ev*s.im*(1-s.cf)*(1-s.fu)+(s.bench>0?s.fu*s.cost*s.fv/s.bench:0),'Removes the share another funder would have paid for, then adds what their freed money does elsewhere, converted into this outcome at the benchmark rate (share covered × cost × value of their freed money ÷ benchmark cost per outcome). The added part is in outcome-equivalents: good done by the other funder, not by this programme. This is your counterfactual impact.']];s.freed=s.bench>0?s.fu*s.cost*s.fv/s.bench:0;s.out=s.steps[5][1];""",
 r"""['After implementation',a*s.iv*s.ev*s.im,'Removes losses from coverage, adherence and delivery quality.'],['After persistence',a*s.iv*s.ev*s.im*s.per,'Scales for how long the benefit lasts compared with what the study measured.'],['Minus would-happen-anyway',a*s.iv*s.ev*s.im*s.per*(1-s.cf),'Removes benefits beneficiaries would have got anyway.']];{const pre=s.steps[5][1],alt=s.bench>0?s.cost*s.fv/s.bench:0;s.freed=s.fu*alt;s.levAdd=s.lev*(pre-alt);s.steps.push(['After funging and leverage',pre*(1-s.fu+s.lev)+(s.fu-s.lev)*alt,'Removes the share another funder would have paid for, then adds what their freed money does elsewhere, converted into this outcome at the benchmark rate (share covered × cost × value of their freed money ÷ benchmark cost per outcome). Then adds the outcomes bought by money your grant pulls in (leverage), minus what that money would otherwise have done, valued the same way. Credited freed money is in outcome-equivalents: good done by the other funder, not by this programme. This is your counterfactual impact.'])}s.out=s.steps[6][1];"""),
# warnings
(r"""if(ceaS.some(s=>s.fv<0))w.push('Value of their freed money is below 0.');""",
 r"""if(ceaS.some(s=>s.fv<0))w.push('Value of their freed money is below 0.');if(ceaS.some(s=>s.per<0))w.push('Persistence is below 0.');if(ceaS.some(s=>s.lev<0))w.push('Leverage is below 0; use the funging row for money that would have come anyway.');"""),
(r"""converted at the benchmark rate.`;""",
 r"""converted at the benchmark rate.`;
 if(b.lev>0&&b.out>0)$('ceaVs').innerHTML+=`<br>Leverage ${b.levAdd>=0?'adds':'subtracts'} ${fmt(Math.abs(b.levAdd))} outcomes (${Math.round(Math.abs(b.levAdd)/b.out*100)}% of the base case): money pulled in, net of what it would otherwise have done.`;"""),
# waterfall last row
(r"""<div class="wfrow${i===5?' last':''}">""",
 r"""<div class="wfrow${i===b.steps.length-1?' last':''}">"""),
# simulation
(r"""/* ext (optional, cost-effectiveness tab only): {fu,fv,bench}. Outcomes = product × (1 − covered) + covered × cost × value ÷ benchmark. fu and fv are drawn independently of each other and of the shared shock. */""",
 r"""/* ext (optional, cost-effectiveness tab only): {fu,fv,lev,bench}. Outcomes = product × (1 − covered + leverage) + (covered − leverage) × cost × value ÷ benchmark. fu, fv and lev are drawn independently of each other and of the shared shock. */"""),
(r"""if(ext){const fu=qlin(ext.fu,u()),fv=qlin(ext.fv,u());p=p*(1-fu)+(ext.bench>0?fu*cost*fv/ext.bench:0)}""",
 r"""if(ext){const fu=qlin(ext.fu,u()),fv=qlin(ext.fv,u()),lv=ext.lev?qlin(ext.lev,u()):0;p=p*(1-fu+lv)+(ext.bench>0?(fu-lv)*cost*fv/ext.bench:0)}"""),
(r"""['Implementation (kept)',...shr(i=>g('im',i))],['Not happening anyway',...shr(i=>1-g('cf',i))]]}""",
 r"""['Implementation (kept)',...shr(i=>g('im',i))],['Persistence',...t(i=>g('per',i))],['Not happening anyway',...shr(i=>1-g('cf',i))]]}"""),
(r"""return{fu:t('fu'),fv:t('fv'),bench:g('bench',1)}}""",
 r"""return{fu:t('fu'),fv:t('fv'),lev:t('lev'),bench:g('bench',1)}}"""),
(r"""/* For the Monte Carlo tab, which only multiplies factors: funging as the base case's after/before ratio, fixed. */
function mcFactors(){const F=ceaFactors(),b=ceaS[1];if(b&&b.fu>0&&b.steps[4][1]>0){const r=+(b.steps[5][1]/b.steps[4][1]).toPrecision(6);F.push(['After funging (base case, fixed)',r,r,r])}return F}""",
 r"""/* For the Monte Carlo tab, which only multiplies factors: funging and leverage as the base case's after/before ratio, fixed. */
function mcFactors(){const F=ceaFactors(),b=ceaS[1];if(b&&(b.fu>0||b.lev>0)&&b.steps[5][1]>0){const r=+(b.steps[6][1]/b.steps[5][1]).toPrecision(6);F.push(['After funging and leverage (base case, fixed)',r,r,r])}return F}"""),
# copied table
(r"""['Implementation (kept)','im',fmt],['Would happen anyway (removed)','cf',fmt],['Another funder covers (removed)','fu',fmt],['Value of their freed money (× benchmark)','fv',fmt]];""",
 r"""['Implementation (kept)','im',fmt],['Persistence (× as measured)','per',fmt],['Would happen anyway (removed)','cf',fmt],['Another funder covers (removed)','fu',fmt],['Value of their freed money (× benchmark)','fv',fmt],['Leverage (× your grant)','lev',fmt]];"""),
# calculation text
(r"""<p>Counterfactual outcomes = units reached × study effect × internal validity × external validity × implementation × (1 − would happen anyway) × (1 − another funder covers) + another funder covers × cost × value of their freed money ÷ benchmark cost per outcome.</p>""",
 r"""<p>Counterfactual outcomes = units reached × study effect × internal validity × external validity × implementation × persistence × (1 − would happen anyway) × (1 − another funder covers + leverage) + (another funder covers − leverage) × cost × value of their freed money ÷ benchmark cost per outcome.</p>"""),
(r"""With no benchmark, freed money gets no credit.</p>""",
 r"""With no benchmark, freed money gets no credit.</p>
        <p>Leverage works the other way. If your grant pulls in other funders' money, that money buys more of the programme, but it would otherwise have done something else, valued with the same "value of their freed money" input. Leverage and funging both default to no effect; set them only with evidence about what other funders would do.</p>"""),
(r"""the two funging inputs by straight lines between their three values, so they can be 0)""",
 r"""the funging and leverage inputs by straight lines between their three values, so they can be 0)"""),
(r"""        <p>Keep the adjustments separate rather than one overall discount, so a reader can see and dispute each one. Avoid applying the same discount twice (for example, a replication discount and a separate "publication bias" discount for the same concern).</p>
      </details>""",
 r"""        <p>Keep the adjustments separate rather than one overall discount, so a reader can see and dispute each one. Avoid applying the same discount twice (for example, a replication discount and a separate "publication bias" discount for the same concern).</p>
        <p><b>What this does not model.</b> Each of these can matter as much as the inputs above. Where an existing row can stand in, it says which; otherwise say in the notes how large you think it is.</p>
        <ul>
          <li><b>Costs borne by others:</b> government staff time, beneficiaries' time, co-funders' money. Add them to the cost if you want a social cost per outcome rather than your own.</li>
          <li><b>Diminishing returns:</b> the next dollar at this grantee may do less than the average dollar so far. Lower external validity or implementation for a large grant, and see "average versus marginal" on the Meta charities tab.</li>
          <li><b>Chance the organisation fails or stalls:</b> fold it into implementation (a 20% chance of delivering nothing is × 0.8), or use the long-shot tool.</li>
          <li><b>Other benefits:</b> outcomes other than the main one, such as income gains or effects on older people in the bednets example. Leaving them out understates the programme; adding them needs a common unit (the DALY row) or a second calculation.</li>
          <li><b>Harms and side effects:</b> not subtracted anywhere. If they are material, net them out of the study effect and say so in the notes.</li>
          <li><b>Shared credit:</b> when several organisations cause one result, each should count only its share; see the advocacy example for one way to do this.</li>
          <li><b>Timing:</b> benefits are not discounted for when they arrive, except where an input already is (the DALY convention, discounted lifetime giving).</li>
          <li><b>Uncertainty about values:</b> moral weights, welfare ranges and the life-years convention are inputs here, not ranges; vary them by hand to see how much they matter.</li>
        </ul>
      </details>"""),
# example notes
(r"""<b>Rich vs poor countries:</b> coaching effects""",
 r"""<b>Persistence 1:</b> learning gains often fade (<a href="https://doi.org/10.1177/1529100620915848">Bailey et al. 2020</a>), but the benchmark is also measured at the end of a programme, so persistence stays 1 on both sides. Lower it here only if you lower the benchmark\'s count too. <b>Rich vs poor countries:</b> coaching effects"""),
(r"""<b>Leverage:</b> published advocacy leverage figures (about 7 to 240 aid dollars per advocacy dollar) are mostly self-reported (Giving What We Can, political change page).""",
 r"""<b>Leverage:</b> published advocacy leverage figures (about 7 to 240 aid dollars per advocacy dollar) are mostly self-reported (Giving What We Can, political change page). The aid at stake is already in "units reached", so the leverage row stays 0 here; using both would count it twice."""),
# How this was made
(r"""A person has not yet checked these; the list is in the repo.</li>""",
 r"""A person has not yet checked these; the list is in the repo. Then "Yes, item 6": two new inputs, persistence (how long a benefit lasts compared with what the study measured) and leverage (other funders' money a grant pulls in, net of what that money would otherwise do), both neutral by default, and a list of what the calculation does not model.</li>"""),
]
miss = [a[:90] for a, b in R if s.count(a) != 1]
if miss:
    print("NOT FOUND OR NOT UNIQUE", *miss, sep="\n"); sys.exit(1)
for a, b in R:
    s = s.replace(a, b)
open(P, "w", encoding="utf-8").write(s)
print("ok", len(R), "replacements")
