import sys
P = "/Users/yosemite/githubs/grantmaking-toolkit/index.html"
s = open(P, encoding="utf-8").read()
GH = "https://github.com/daaronr/grantmaking-toolkit/blob/main/provenance/"
R = [
# how-to fold
("""      <li>Every example uses stylised numbers chosen to illustrate the method, not real programme data. Replace them with your own.</li>""",
 """      <li>Examples are hypothetical programmes. Some are built from published sources (the "Why these numbers" note under each says which, with links); others are still stylised. Replace the numbers with your own.</li>"""),
("""      <li>Built by David Reinstein (<a href="https://www.unjournal.org">The Unjournal</a>) with Claude Code, December 2026. The calculators, templates and wording are AI-assisted. We are checking them by hand and will document and annotate those checks as we go. Corrections and suggestions, stylistic and substantive, are welcome via Hypothes.is.</li>""",
 """      <li>Built by David Reinstein (<a href="https://www.unjournal.org">The Unjournal</a>) with Claude Code, December 2026. The calculators, templates and wording are AI-assisted. We are checking them by hand and will document and annotate those checks as we go. Corrections and suggestions, stylistic and substantive, are welcome via Hypothes.is or the "Send us your estimate" form on the first tab.</li>
      <li>The <a href="#about">How this was made</a> tab says what David asked for at each step, what the AI did, and where every source and script is.</li>"""),
# form under CEA
("""      <div class="row"><button id="ceaCopy">Copy as Markdown table</button><span class="toast" id="ceaToast"></span></div>
    </div>
  </div>
</section>""",
 """      <div class="row"><button id="ceaCopy">Copy as Markdown table</button><span class="toast" id="ceaToast"></span></div>
    </div>
  </div>
  <details class="fold" id="estFold" style="margin-top:18px"><summary>Send us your estimate, or feedback on this tool</summary>
    <form name="estimates" method="POST" data-netlify="true" netlify-honeypot="bot-field" id="estForm" class="panel" style="margin-top:10px">
      <input type="hidden" name="form-name" value="estimates">
      <p hidden><label>Leave this empty <input name="bot-field"></label></p>
      <input type="hidden" name="example" id="estExample">
      <p class="note" style="margin-top:0">This sends the table above (all three columns and your notes) with whatever you write below to David Reinstein and The Unjournal team. We use it to improve the examples and the method. We will not publish names or email addresses. One send per click.</p>
      <table><tbody>
        <tr><td style="width:34%">What is this estimate for?</td><td><input name="programme" placeholder="e.g. a real programme, a grant you are weighing, or a test"></td></tr>
        <tr><td>Feedback on the tool, the examples or the numbers</td><td><textarea name="feedback" rows="4" style="width:100%"></textarea></td></tr>
        <tr><td>Your name (optional)</td><td><input name="name"></td></tr>
        <tr><td>Email (optional, if you would like a reply)</td><td><input name="email" type="email"></td></tr>
        <tr><td colspan="2"><label><input type="checkbox" name="may_quote" value="yes"> You may quote this estimate and feedback publicly, without my name</label></td></tr>
      </tbody></table>
      <details class="fold"><summary>What will be sent</summary><textarea name="estimate_csv" id="estCsv" rows="8" readonly style="width:100%;font-family:ui-monospace,monospace;font-size:12px"></textarea></details>
      <div class="row"><button type="submit" id="estSend">Send</button><span class="toast" id="estToast"></span></div>
    </form>
  </details>
</section>"""),
# refactor CSV builder + form JS
("""$('ceaCsv').onclick=()=>{const lines=[['key','input','pessimistic','base','optimistic','notes']];CEA_ROWS.forEach(([k,l,t])=>{const n=$('cea_note_'+k).value;if(t==='text')lines.push([k,l,'',$('cea_'+k).value,'',n]);else lines.push([k,l,...[0,1,2].map(i=>num($(`cea_${k}_${i}`).value)),n])});const blob=new Blob([lines.map(r=>r.map(csvCell).join(',')).join('\\n')],{type:'text/csv'});""",
 """function ceaCsvText(){const lines=[['key','input','pessimistic','base','optimistic','notes']];CEA_ROWS.forEach(([k,l,t])=>{const n=$('cea_note_'+k).value;if(t==='text')lines.push([k,l,'',$('cea_'+k).value,'',n]);else lines.push([k,l,...[0,1,2].map(i=>num($(`cea_${k}_${i}`).value)),n])});return lines.map(r=>r.map(csvCell).join(',')).join('\\n')}
const estFill=()=>{$('estCsv').value=ceaCsvText()+'\\n\\nResult (base): '+$('ceaOut').textContent+' per '+$('cea_unit').value+'. '+$('ceaVs').textContent;$('estExample').value=$('ceaPreset').value};
$('estFold').addEventListener('toggle',estFill);
$('estForm').addEventListener('submit',async e=>{e.preventDefault();estFill();const b=$('estSend'),t=$('estToast');b.disabled=true;t.textContent='Sending…';try{const r=await fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(new FormData($('estForm'))).toString()});if(!r.ok)throw new Error('HTTP '+r.status);t.textContent='Sent. Thank you.';$('estForm').querySelector('[name=feedback]').value='';setTimeout(()=>{b.disabled=false},20000)}catch(err){b.disabled=false;t.textContent='Not sent ('+err.message+'). Please copy the table with "Copy as Markdown table" and comment via Hypothes.is instead.'}});
$('ceaCsv').onclick=()=>{const blob=new Blob([ceaCsvText()],{type:'text/csv'});"""),
# VOI panel on EV tab
("""      <p class="note">Lifetime = 1 ÷ (1 − retention), assuming a constant dropout rate. <span data-tip="Giving What We Can's impact evaluation (read Dec 2026): about 30% of 10% pledgers still record donations after five years.">Pledge retention is often lower than people assume.</span></p>
    </div>
  </div>
</section>""",
 """      <p class="note">Lifetime = 1 ÷ (1 − retention), assuming a constant dropout rate. <span data-tip="Giving What We Can's impact evaluation (read Dec 2026): about 30% of 10% pledgers still record donations after five years.">Pledge retention is often lower than people assume.</span></p>
    </div>
  </div>
  <div class="panel" style="margin-top:18px">
    <h3 style="margin-top:0">Is an evaluation worth paying for before you decide? (value of information)</h3>
    <p class="lead" style="margin-top:0">Experimental. You are deciding whether to make a grant. Your uncertainty is about how many times better than your benchmark it is. An evaluation gives a noisy reading of that before you commit. This estimates how much that reading is worth to you.</p>
    <div class="cols">
      <div>
        <table><tbody>
          <tr><td><span data-tip="The money at stake in the decision.">Grant size ($)</span></td><td><input id="viG" type="number" value="500000"></td></tr>
          <tr><td><span data-tip="Your best guess of how many times better than the benchmark this grant is (1 = as good as the benchmark). Use the cost-effectiveness tab's 'times better' figure.">Median multiple of benchmark</span></td><td><input id="viM" type="number" step="0.1" value="1.2"></td></tr>
          <tr><td><span data-tip="5th and 95th percentiles of the multiple. Wide ranges are common: cost-effectiveness estimates for one grant often span a factor of 10 or more.">90% range: low</span></td><td><input id="viLo" type="number" step="0.1" value="0.3"></td></tr>
          <tr><td>90% range: high</td><td><input id="viHi" type="number" step="0.1" value="5"></td></tr>
          <tr><td><span data-tip="How far the evaluation's reading typically misses the truth, as a standard deviation on the log scale. 0.3 ≈ usually within a factor of about 1.35; 0.7 ≈ a factor of 2; 1.5 ≈ barely informative.">Evaluation error (log-scale SD)</span></td><td><input id="viSe" type="number" step="0.1" value="0.7"></td></tr>
          <tr><td><span data-tip="Paid from the same budget, so each dollar could otherwise go to the benchmark.">Evaluation cost ($)</span></td><td><input id="viC" type="number" value="30000"></td></tr>
        </tbody></table>
      </div>
      <div><p><b id="viOut"></b></p><p class="sub" id="viOut2"></p></div>
    </div>
    <details class="fold"><summary>How it works, and its limits</summary>
      <ul>
        <li>The multiple is lognormal with the median and range you give. Value is measured in benchmark-equivalent dollars: funding a grant of size G with multiple M gains G × (M − 1) over giving G to the benchmark.</li>
        <li>Without the evaluation you fund if the expected multiple is above 1. With it, you see the truth plus noise, update (normal–normal on the log scale, as in the shrinkage helper) and fund only if the updated expected multiple is above 1. The value of the evaluation is the expected gain from that better decision; the value of perfect information is the same with no noise. 40,000 simulated draws.</li>
        <li>This is the expected value of sample information from health economics (see Claxton 1999 in the Discount evidence tab's sources), simplified to a yes/no decision.</li>
        <li><b>It leaves out</b>: the cost of delay; partial funding or staged grants (often a cheaper way to learn); evaluations that are biased rather than just noisy; and value to other funders who read a public evaluation. That last one can be large, and is the case for public evaluation that The Unjournal makes.</li>
      </ul>
    </details>
  </div>
</section>"""),
("""function evCalc(){""",
 """function viCalc(){const G=+$('viG').value,m=+$('viM').value,lo=+$('viLo').value,hi=+$('viHi').value,se=+$('viSe').value,C=+$('viC').value;if(!(G>0&&m>0&&lo>0&&hi>lo&&se>0)){$('viOut').textContent='Enter positive values, with high above low.';$('viOut2').textContent='';return}const mu=Math.log(m),sg=(Math.log(hi)-Math.log(lo))/(2*1.645),w=1/sg**2,v=1/se**2,pv=1/(w+v),fundNow=Math.exp(mu+sg*sg/2)>1;let no=0,pi=0,si=0;const N=40000;for(let i=0;i<N;i++){const x=mu+sg*randn(),g=Math.exp(x)-1;no+=fundNow?g:0;pi+=Math.max(0,g);const y=x+se*randn(),pm=(mu*w+y*v)*pv;si+=Math.exp(pm+pv/2)>1?g:0}const evpi=G*(pi-no)/N,evsi=G*(si-no)/N;$('viOut').textContent=`Value of this evaluation: about ${money(evsi)} (cost ${money(C)}). ${evsi>C?'Worth doing on these numbers.':'Not worth it on these numbers alone.'}`;$('viOut2').textContent=`Without it you would ${fundNow?'fund':'not fund'} (expected multiple ${fmt(Math.exp(mu+sg*sg/2))}). A perfect evaluation would be worth about ${money(evpi)}, the most any evaluation could be worth. Benchmark-equivalent dollars; Monte Carlo, so figures move slightly between runs.`}
['viG','viM','viLo','viHi','viSe','viC'].forEach(id=>$(id).addEventListener('input',viCalc));
function evCalc(){"""),
# About tab
("""const TABS=[['cea','Cost-effectiveness'],""", """const TABS=[['cea','Cost-effectiveness'],"""),
("""['mine','Reinstein & The Unjournal']];""", """['mine','Reinstein & The Unjournal'],['about','How this was made']];"""),
("""<footer class="wrap">David Reinstein · <a href="https://www.unjournal.org">The Unjournal</a> · <a href="https://www.davidreinstein.org">davidreinstein.org</a> · Built with Claude Code, December 2026. Example numbers are stylised.""",
 """<footer class="wrap">David Reinstein · <a href="https://www.unjournal.org">The Unjournal</a> · <a href="https://www.davidreinstein.org">davidreinstein.org</a> · Built with Claude Code, December 2026 (<a href="#about">how this was made</a>). Some example numbers are sourced, others stylised."""),
]
miss = [a[:80] for a, b in R if a not in s]
if miss:
    print("NOT FOUND", *miss, sep="\n"); sys.exit(1)
for a, b in R:
    s = s.replace(a, b, 1)
about = open("/private/tmp/claude-503/s/945067561520/scratchpad/about_section.html", encoding="utf-8").read()
anchor = "<section id=\"mine\" hidden>"
i = s.index(anchor)
j = s.index("</section>", i) + len("</section>")
s = s[:j] + "\n\n" + about + s[j:]
# call viCalc at init
s = s.replace("tagTips();show();\n}", "viCalc();tagTips();show();\n}", 1)
assert "viCalc();tagTips();show();" in s
open(P, "w", encoding="utf-8").write(s)
print("ok")
