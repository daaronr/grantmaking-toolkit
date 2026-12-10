import sys
P = "/Users/yosemite/githubs/grantmaking-toolkit/index.html"
s = open(P, encoding="utf-8").read()
R = [
# meta tab: credit freed money
("""<span data-tip="If another funder would have filled the gap, your grant's effect is smaller than the organisation's average multiplier suggests. Unlike the cost-effectiveness tab, this calculator gives no credit for what the other funder does with the money you free up, so the result is on the low side when that funder's alternative grants are good.">Share of your grant another funder would cover</span></td><td><input id="mtFung" type="number" step="0.05" value="0.3"></td></tr>""",
 """<span data-tip="If another funder would have filled the gap, your grant's effect is smaller than the organisation's average multiplier suggests.">Share of your grant another funder would cover</span></td><td><input id="mtFung" type="number" step="0.05" value="0.3"></td></tr>
      <tr><td><span data-tip="The money you free up is spent by the other funder on their next-best grant. Value it in the same unit as the result: dollars to top charities per dollar. 1 = their next grant is as good as giving to a top charity; 0 = worthless. As on the cost-effectiveness tab, this credits what freed money does.">Value of their freed money (× per dollar)</span></td><td><input id="mtFv" type="number" step="0.1" value="1"></td></tr>"""),
("""fu=+$('mtFung').value;const raw=m/c,adj=m*cf*(tp+(1-tp)*rs)/c,fin=adj*(1-fu);""",
 """fu=+$('mtFung').value,fv=+$('mtFv').value;const raw=m/c,adj=m*cf*(tp+(1-tp)*rs)/c,fin=adj*(1-fu)+fu*fv;"""),
("""['mtCost','mtMoved','mtCf','mtTop','mtRest','mtFung'].forEach""", """['mtCost','mtMoved','mtCf','mtTop','mtRest','mtFung','mtFv'].forEach"""),
("""funging ${$('mtFung').value}.`,'mtToast');""", """funging ${$('mtFung').value} (freed money valued at ${$('mtFv').value}× per dollar).`,'mtToast');"""),
# teacher coaching: remove double count with internal validity
(" 'Teacher coaching (hypothetical, low-income country)':{unit:'pupil-SD of learning',cost:[180000,180000,180000],reach:[20000,20000,20000],effect:[0.25,0.25,0.25],iv:[0.2,0.4,0.6],ev:[0.6,0.8,1],im:[0.7,0.75,0.85],cf:[0.2,0.1,0],",
 " 'Teacher coaching (hypothetical, low-income country)':{unit:'pupil-SD of learning',cost:[180000,180000,180000],reach:[20000,20000,20000],effect:[0.25,0.25,0.25],iv:[0.2,0.4,0.6],ev:[0.6,0.8,1],im:[0.7,0.75,0.85],cf:[0,0,0],"),
("<b>Implementation 0.7–0.85:</b> a quarter of coached teachers dropped out.",
 "<b>Would happen anyway: 0.</b> Normal learning over the year is already removed by the internal-validity discount, so it is not counted again here. <b>Implementation 0.7–0.85:</b> a quarter of coached teachers dropped out."),
]
miss = [a[:80] for a, b in R if a not in s]
if miss:
    print("NOT FOUND", *miss, sep="\n"); sys.exit(1)
for a, b in R:
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8").write(s)
print("ok")
