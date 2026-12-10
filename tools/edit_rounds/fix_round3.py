import sys
P = "/Users/yosemite/githubs/grantmaking-toolkit/index.html"
s = open(P, encoding="utf-8").read()
R = [
# MC explanation
("""          <li>Factors share a common shock set by the correlation input (default 0.3). At 0 they are independent, which understates the spread if, as is common, a weak study also means weak transfer and implementation. The cost-effectiveness tab's pessimistic and optimistic columns are the other extreme: everything moves together.</li>
          <li>The example is the vaccination-reminder case from the cost-effectiveness tab, with ranges instead of point values.</li>""",
 """          <li><b>Not specific to vaccination.</b> Any estimate that is a product of factors divided by a cost works: people reached × effect × adjustments, or hens × years brought forward × follow-through. The default rows happen to be the vaccination-reminder example. "Load from cost-effectiveness example" copies whichever example is selected there, using its pessimistic and optimistic values as the 90% range. Those columns are extreme bounds, so this overstates the spread somewhat.</li>
          <li><b>Correlation is a first pass, and ad hoc.</b> The input adds one shared shock with the same strength for every factor (a one-factor Gaussian copula on the log scale). Real dependence differs by pair and by outcome. A thin evidence base may lower internal and external validity together; a strong implementer may raise reach and implementation together; and some pairs move in opposite directions (wider reach with lower adherence), which a single positive correlation cannot represent.</li>
          <li><b>What to do when it matters.</b> Combine factors that share a cause into one row with its own range; or write the model in Squiggle or Guesstimate, where each dependence is explicit; or run at 0 and at about 0.6 and report both. At 0 the spread is understated if factors share causes; the cost-effectiveness tab's pessimistic and optimistic columns are the other extreme, with everything moving together.</li>
          <li><b>Shares near 1.</b> Every factor is lognormal, so a share whose range is close to 1 can exceed 1 in some draws. Keep share ranges inside 0–1 or read the tail as approximate.</li>"""),
("""      <div class="row"><button class="ghost" id="mcAdd">Add factor</button><button id="mcRun">Run</button></div>""",
 """      <div class="row"><button class="ghost" id="mcAdd">Add factor</button><button class="ghost" id="mcLoad">Load from cost-effectiveness example</button><button id="mcRun">Run</button></div>"""),
("""$('mcRun').onclick=mcRun;""",
 """$('mcRun').onclick=mcRun;
$('mcLoad').onclick=()=>{const g=(k,i)=>num($(`cea_${k}_${i}`).value);const rng=f=>{const a=f(0),b=f(2);return[Math.min(a,b),Math.max(a,b)]};MCF=[['Units reached',...rng(i=>g('reach',i))],['Study effect per unit',...rng(i=>g('effect',i))],['Internal validity (kept)',...rng(i=>g('iv',i))],['External validity (kept)',...rng(i=>g('ev',i))],['Implementation (kept)',...rng(i=>g('im',i))],['Not happening anyway',...rng(i=>1-g('cf',i))],['After funging',...rng(i=>(1-g('fu',i))+g('fu',i)*g('fv',i))]];$('mcCost').value=g('cost',1);$('mcBench').value=g('bench',1);mcRender();mcRun()};"""),
# comma-formatted CEA inputs
("""const v=P[k]||(k==='fv'?FV_DEFAULT:[0,0,0]);return `<tr><td>${lab}</td>${[0,1,2].map(i=>`<td><input id="cea_${k}_${i}" type="number" step="any" value="${v[i]}" """,
 """const v=P[k]||(k==='fv'?FV_DEFAULT:[0,0,0]);return `<tr><td>${lab}</td>${[0,1,2].map(i=>`<td><input id="cea_${k}_${i}" type="text" inputmode="decimal" style="text-align:right;font-variant-numeric:tabular-nums" value="${fmtIn(v[i])}" """),
("""const FV_DEFAULT=[0.3,0.5,0.7];""",
 """const FV_DEFAULT=[0.3,0.5,0.7];
const num=v=>parseFloat(String(v).replace(/,/g,''))||0;
const fmtIn=v=>{const x=num(v);return Math.abs(x)>=1000?x.toLocaleString('en-US',{maximumFractionDigits:6}):String(v)};"""),
("""function ceaScen(i){const g=k=>parseFloat($(`cea_${k}_${i}`).value)||0;""",
 """function ceaScen(i){const g=k=>num($(`cea_${k}_${i}`).value);"""),
("""$('ceaTable').addEventListener('input',ceaCalc);""",
 """$('ceaTable').addEventListener('input',ceaCalc);
$('ceaTable').addEventListener('focusout',e=>{const t=e.target;if(t.inputMode==='decimal'&&t.value!=='')t.value=fmtIn(t.value)});"""),
("""else lines.push([k,l,...[0,1,2].map(i=>$(`cea_${k}_${i}`).value),n])""",
 """else lines.push([k,l,...[0,1,2].map(i=>num($(`cea_${k}_${i}`).value)),n])"""),
# internal validity: helper + link
(""" ['iv','Internal validity / replication (kept)','n','Share of the published effect you expect to be real. Large replication projects found replicated effects roughly half the original on average (Discount evidence tab). Keep less for small, uncontrolled or single studies; more for large preregistered or replicated ones.'],""",
 """ ['iv','Internal validity / replication (kept)','n','Share of the published effect you expect to be real. Benchmarks: replications in psychology and social science kept about half the original effect, in lab economics about two-thirds (Discount evidence tab). Keep less for small, uncontrolled or single studies; more for large preregistered or replicated ones. The shrinkage helper on that tab turns a study\\'s estimate, its standard error and a prior into a kept share.'],"""),
("""  <div class="scroll"><table id="evidTable"><thead><tr><th>Adjustment</th><th>Typical figure</th><th>Source</th></tr></thead><tbody></tbody></table></div>""",
 """  <div class="scroll"><table id="evidTable"><thead><tr><th>Adjustment</th><th>Typical figure</th><th>Source</th></tr></thead><tbody></tbody></table></div>
  <div class="grid" style="margin-top:18px">
    <div class="panel">
      <h3 style="margin-top:0">Shrinkage helper: how much of a study's effect to keep</h3>
      <table><tbody>
        <tr><td><span data-tip="The study's headline effect, in any units (SD, percentage points, deaths per 1,000).">Study estimate</span></td><td><input id="shB" type="number" step="any" value="0.25"></td></tr>
        <tr><td><span data-tip="From the paper, or estimate it as (upper − lower) ÷ 3.92 from a 95% confidence interval.">Its standard error</span></td><td><input id="shSe" type="number" step="any" value="0.1"></td></tr>
        <tr><td><span data-tip="What you would expect before seeing this study: e.g. the average effect in a meta-analysis of similar interventions. Use 0 for a sceptical prior.">Prior mean</span></td><td><input id="shM" type="number" step="any" value="0.1"></td></tr>
        <tr><td><span data-tip="How much true effects of interventions like this vary: e.g. the between-study standard deviation (tau) from a meta-analysis.">Prior standard deviation</span></td><td><input id="shT" type="number" step="any" value="0.1"></td></tr>
      </tbody></table>
      <p><b id="shOut"></b></p>
      <p class="note">Normal–normal Bayesian updating: the posterior mean weights the study and the prior by their precisions (1 ÷ variance). A noisy study moves less from the prior. This is the logic of Karnofsky (2011) in the table above; it does not correct for publication bias, which shrinks published effects further.</p>
      <div class="row"><button id="shUse">Use as internal validity (base case)</button><span class="toast" id="shToast"></span></div>
    </div>
  </div>"""),
("""tagTips();show();
}""",
 """function shCalc(){const b=+$('shB').value,se=+$('shSe').value,m=+$('shM').value,t=+$('shT').value;if(!(se>0&&t>0&&b)){$('shOut').textContent='Enter a non-zero estimate and positive standard deviations.';return null}const w=1/se**2,v=1/t**2,post=(b*w+m*v)/(w+v),keep=post/b;$('shOut').textContent=`Posterior mean ${fmt(post)}: keep about ${Math.round(keep*100)}% of the published effect.`;return keep}
['shB','shSe','shM','shT'].forEach(id=>$(id).addEventListener('input',shCalc));shCalc();
$('shUse').onclick=()=>{const k=shCalc();if(k===null)return;$('cea_iv_1').value=+k.toFixed(2);ceaCalc();$('shToast').textContent='Set base-case internal validity to '+k.toFixed(2)};
tagTips();show();
}"""),
]
miss = [a[:90] for a, b in R if a not in s]
if miss:
    print("NOT FOUND", *miss, sep="\n---\n"); sys.exit(1)
for a, b in R:
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8").write(s)
print("ok", len(R))
