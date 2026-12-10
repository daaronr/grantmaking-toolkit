import sys
P = "/Users/yosemite/githubs/grantmaking-toolkit/index.html"
s = open(P, encoding="utf-8").read()
COLTIP = {
 "Pessimistic": "Every input set to its pessimistic value at once. Because all inputs move together, this column is an extreme bound (it treats the factors as perfectly correlated), not a 5th percentile. For a distribution, use the Monte Carlo tab.",
 "Base": "Your best single guess for each input. This drives the big red figure and the chart.",
 "Optimistic": "Every input set to its optimistic value at once: an extreme bound, like the pessimistic column.",
}
th = "".join(f'<th class="num"><span data-tip="{COLTIP[c]}">{c}</span></th>' for c in ["Pessimistic", "Base", "Optimistic"])
R = [
("""        <table id="ceaTable"><thead><tr><th>Input</th><th class="num">Pessimistic</th><th class="num">Base</th><th class="num">Optimistic</th></tr></thead><tbody></tbody></table>
      </div>""",
 f"""        <table id="ceaTable"><thead><tr><th>Input</th>{th}<th><span data-tip="Optional. Your source, how confident you are, or a 90% range. Notes are included when you copy or download the table, so a reviewer can see your reasoning.">Notes / confidence</span></th></tr></thead><tbody></tbody></table>
      </div>
      <div class="row"><button class="ghost" id="ceaCsv">Download CSV</button><label class="ghost" style="font-weight:600;padding:9px 14px;border:1px solid var(--ink);border-radius:6px;cursor:pointer">Import CSV<input id="ceaImport" type="file" accept=".csv,text/csv" hidden></label><span class="toast" id="ceaIoToast"></span></div>
      <p class="note">The CSV opens in Google Sheets or Excel. Edit the three value columns or the notes there and import it back; the layout must stay the same (one row per input, columns key, input, pessimistic, base, optimistic, notes).</p>"""),
("""        <p>Counterfactual outcomes = units reached × study effect × internal validity × external validity × implementation × (1 − would happen anyway) × (1 − another funder covers).</p>""",
 """        <p>Counterfactual outcomes = units reached × study effect × internal validity × external validity × implementation × (1 − would happen anyway) × [(1 − another funder covers) + another funder covers × value of their freed money].</p>
        <p>The last term matters: if another funder would have paid, your grant frees their money for something else, which has some value. Set that value relative to this programme (1 = just as good, 0 = worthless).</p>"""),
("""        <p>Keep the adjustments separate rather than one overall discount,""",
 """        <p><b>The three columns and correlation.</b> Each column moves every input together, so pessimistic and optimistic are extreme bounds, as if all factors were perfectly correlated. Treating factors as independent goes too far the other way: in practice a weak study often comes with weak transfer and weak implementation. The Monte Carlo tab lets you set a correlation between factors and see how much it widens the range.</p>
        <p>Keep the adjustments separate rather than one overall discount,"""),
(""" ['fu','Another funder covers (removed)','n','Share of your grant another funder would have covered if you had not. Your counterfactual impact is only the rest ("funging").'],""",
 """ ['fu','Another funder covers (removed)','n','Share of your grant another funder would have covered if you had not ("funging"). Your grant then frees their money for something else; the next row values that.'],
 ['fv','Value of their freed money (vs this programme)','n','What the other funder\\'s displaced money achieves elsewhere, per dollar, relative to this programme: 1 = just as good, 0 = worthless. Default 0.3 / 0.5 / 0.7, assuming a reasonably good funder whose next-best use is somewhat weaker. Only matters when the row above is above 0.'],"""),
# ceaBuild: read-only unit for presets, notes column
("""function ceaBuild(p){const P=PRESETS[p];$('ceaWhyText').textContent=P.why;$('ceaTable').tBodies[0].innerHTML=CEA_ROWS.map(([k,l,t,tp])=>{const lab=T(l,tp);if(t==='text')return `<tr><td>${lab}</td><td colspan="3"><input id="cea_${k}" value="${esc(P[k])}" aria-label="${esc(l)}"></td></tr>`;return `<tr><td>${lab}</td>${[0,1,2].map(i=>`<td><input id="cea_${k}_${i}" type="number" step="any" value="${P[k][i]}" aria-label="${esc(l)} ${['pessimistic','base','optimistic'][i]}"></td>`).join('')}</tr>`}).join('');tagTips();ceaCalc()}""",
 """const FV_DEFAULT=[0.3,0.5,0.7];
const noteCell=k=>`<td><input id="cea_note_${k}" placeholder="source, confidence, 90% range" aria-label="Notes for ${k}"></td>`;
function ceaBuild(p){const P=PRESETS[p];const blank=p==='Blank';$('ceaWhyText').textContent=P.why;$('ceaTable').tBodies[0].innerHTML=CEA_ROWS.map(([k,l,t,tp])=>{const lab=T(l,tp);if(t==='text')return `<tr><td>${lab}</td><td colspan="3"><input id="cea_${k}" value="${esc(P[k])}" aria-label="${esc(l)}" ${blank?'':'readonly data-tip="Fixed for this example: renaming the outcome without changing the numbers would mislabel the result. Choose Blank to set your own."'}></td>${noteCell(k)}</tr>`;const v=P[k]||(k==='fv'?FV_DEFAULT:[0,0,0]);return `<tr><td>${lab}</td>${[0,1,2].map(i=>`<td><input id="cea_${k}_${i}" type="number" step="any" value="${v[i]}" aria-label="${esc(l)} ${['pessimistic','base','optimistic'][i]}"></td>`).join('')}${noteCell(k)}</tr>`}).join('');tagTips();ceaCalc()}"""),
# ceaScen: funging with freed-money value
("""['Minus funging',a*s.iv*s.ev*s.im*(1-s.cf)*(1-s.fu),'Removes the share another funder would have paid for. This is your counterfactual impact.']]""",
 """['After funging',a*s.iv*s.ev*s.im*(1-s.cf)*((1-s.fu)+s.fu*s.fv),'Removes the share another funder would have paid for, then adds back the value of what their freed money does elsewhere. This is your counterfactual impact.']]"""),
# copy markdown: add fv and notes
("""['Another funder covers (removed)','fu',fmt]];let t=`| | ${L.join(' | ')} |\\n|---|---|---|---|\\n`;rows.forEach(([l,k,f])=>{t+=`| ${l} | ${ceaS.map(s=>f(s[k])).join(' | ')} |\\n`});""",
 """['Another funder covers (removed)','fu',fmt],['Value of their freed money','fv',fmt]];const nt=k=>($('cea_note_'+k)?.value||'').replace(/\\|/g,'/');let t=`| | ${L.join(' | ')} | Notes |\\n|---|---|---|---|---|\\n`;rows.forEach(([l,k,f])=>{t+=`| ${l} | ${ceaS.map(s=>f(s[k])).join(' | ')} | ${nt(k)} |\\n`});"""),
("""t+=`| **Counterfactual ${u}s** | ${ceaS.map(s=>fmt(s.out)).join(' | ')} |\\n| **Cost per ${u}** | ${ceaS.map(s=>money(s.cpo)).join(' | ')} |\\n`;if(ceaS[1].dpo>0)t+=`| Cost per DALY | ${ceaS.map(s=>money(s.cpd)).join(' | ')} |\\n`;if(ceaS[1].bench>0)t+=`| Benchmark cost per ${u} | ${ceaS.map(s=>money(s.bench)).join(' | ')} |\\n`;copy(t,'ceaToast')};""",
 """t+=`| **Counterfactual ${u}s** | ${ceaS.map(s=>fmt(s.out)).join(' | ')} | |\\n| **Cost per ${u}** | ${ceaS.map(s=>money(s.cpo)).join(' | ')} | |\\n`;if(ceaS[1].dpo>0)t+=`| Cost per DALY | ${ceaS.map(s=>money(s.cpd)).join(' | ')} | ${nt('dpo')} |\\n`;if(ceaS[1].bench>0)t+=`| Benchmark cost per ${u} | ${ceaS.map(s=>money(s.bench)).join(' | ')} | ${nt('bench')} |\\n`;t+=`\\nPessimistic and optimistic columns move all inputs together (extreme bounds, not percentiles).`;copy(t,'ceaToast')};
const csvCell=v=>/[",\\n]/.test(String(v))?'"'+String(v).replace(/"/g,'""')+'"':String(v);
$('ceaCsv').onclick=()=>{const lines=[['key','input','pessimistic','base','optimistic','notes']];CEA_ROWS.forEach(([k,l,t])=>{const n=$('cea_note_'+k).value;if(t==='text')lines.push([k,l,'',$('cea_'+k).value,'',n]);else lines.push([k,l,...[0,1,2].map(i=>$(`cea_${k}_${i}`).value),n])});const blob=new Blob([lines.map(r=>r.map(csvCell).join(',')).join('\\n')],{type:'text/csv'});const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='cost_effectiveness_'+$('cea_unit').value.replace(/\\W+/g,'_')+'.csv';a.click();$('ceaIoToast').textContent='Downloaded';setTimeout(()=>{$('ceaIoToast').textContent=''},2500)};
function parseCsv(txt){const rows=[];let row=[],cur='',q=false;for(let i=0;i<txt.length;i++){const c=txt[i];if(q){if(c==='"'){if(txt[i+1]==='"'){cur+='"';i++}else q=false}else cur+=c}else if(c==='"')q=true;else if(c===','){row.push(cur);cur=''}else if(c==='\\n'||c==='\\r'){if(c==='\\r'&&txt[i+1]==='\\n')i++;row.push(cur);rows.push(row);row=[];cur=''}else cur+=c}if(cur||row.length){row.push(cur);rows.push(row)}return rows}
$('ceaImport').onchange=async e=>{const f=e.target.files[0];if(!f)return;const rows=parseCsv(await f.text());const keys=new Set(CEA_ROWS.map(r=>r[0]));const data=rows.filter(r=>keys.has(r[0]));if(!data.length){$('ceaIoToast').textContent='No matching rows: check the key column';return}$('ceaPreset').value='Blank';ceaBuild('Blank');data.forEach(([k,,p,b,o,n])=>{if(k==='unit')$('cea_unit').value=b||'outcome';else[p,b,o].forEach((v,i)=>{if(v!==undefined&&v!=='')$(`cea_${k}_${i}`).value=v});$('cea_note_'+k).value=n||''});$('ceaWhyText').textContent='Imported from '+f.name+'.';ceaCalc();$('ceaIoToast').textContent='Imported '+data.length+' rows';e.target.value=''};"""),
# MC correlation
("""<label class="sub" for="mcBench">""",
 """<label class="sub" for="mcRho"><span data-tip="0 treats factors as independent. Higher values make them move together (a common shock): a weak study tends to come with weak transfer and weak implementation. Positive correlation widens the range.">Correlation between factors (0–0.9)</span></label><input id="mcRho" type="number" step="0.1" min="0" max="0.9" value="0.3" style="width:6em"><label class="sub" for="mcBench">"""),
("""for(let n=0;n<N;n++){let p=1;for(const[m,s]of ps)p*=Math.exp(m+s*randn());out[n]=cost/p}""",
 """const rho=Math.min(0.9,Math.max(0,parseFloat($('mcRho').value)||0)),a1=Math.sqrt(rho),a2=Math.sqrt(1-rho);for(let n=0;n<N;n++){let p=1;const c=randn();for(const[m,s]of ps)p*=Math.exp(m+s*(a1*c+a2*randn()));out[n]=cost/p}"""),
("""<li>Factors are drawn independently. If two factors move together (for example, coverage and adherence), combine them into one row or the spread will be too narrow and the results too optimistic in some draws.</li>""",
 """<li>Factors share a common shock set by the correlation input (default 0.3). At 0 they are independent, which understates the spread if, as is common, a weak study also means weak transfer and implementation. The cost-effectiveness tab's pessimistic and optimistic columns are the other extreme: everything moves together.</li>"""),
("""let t=`Monte Carlo (20,000 draws; each factor lognormal from its 90% range; factors independent):""",
 """let t=`Monte Carlo (20,000 draws; each factor lognormal from its 90% range; correlation between factors ${$('mcRho').value}):"""),
("#ceaTable th:first-child{width:36%}", "#ceaTable th:first-child{width:30%}\n#ceaTable th:last-child{width:20%}\n#ceaTable{min-width:640px}"),
]
miss = [a[:90] for a, b in R if a not in s]
if miss:
    print("NOT FOUND", *miss, sep="\n---\n"); sys.exit(1)
for a, b in R:
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8").write(s)
print("ok", len(R))
