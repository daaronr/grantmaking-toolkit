"""Round 14b (15 Dec 2026): convert freed and leveraged money at the base benchmark in
every column. With benchmark ranges (round 14), a cheaper benchmark in the
pessimistic column made the other funder's money worth more and pulled the
pessimistic bound in (SMS $33,694 -> $27,845). What the other funder's money achieves
should not depend on which end of the comparison range is used, so the conversion
now uses the base benchmark; the column's own benchmark is used only for the
comparison. Bounds return to their pre-round-14 values.
"""
import sys

P = "/Users/yosemite/githubs/grantmaking-toolkit/index.html"
s = open(P, encoding="utf-8").read()
R = [
(r"""{const pre=s.steps[5][1],alt=s.bench>0?s.cost*s.fv/s.bench:0;""",
 r"""{const pre=s.steps[5][1],bb=num($('cea_bench_1').value),alt=bb>0?s.cost*s.fv/bb:0;"""),
(r"""Freed and leveraged money are converted at each column\'s own benchmark; the simulation uses the base value.']];""",
 r"""Freed and leveraged money are converted at the base benchmark in every column, since what the other funder\'s money achieves does not depend on which end of the range you compare with; the simulation also uses the base value.']];"""),
(r"""if(ceaS.some(s=>s.fu>0&&s.fv>0&&!(s.bench>0)))""",
 r"""if(ceaS.some(s=>s.fu>0&&s.fv>0)&&!(b.bench>0))"""),
]
miss = [a[:90] for a, b in R if s.count(a) != 1]
if miss:
    print("NOT FOUND OR NOT UNIQUE", *miss, sep="\n"); sys.exit(1)
for a, b in R:
    s = s.replace(a, b)
open(P, "w", encoding="utf-8").write(s)
print("ok", len(R), "replacements")
