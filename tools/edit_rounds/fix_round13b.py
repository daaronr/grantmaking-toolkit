"""Round 13b (15 Dec 2026): keep the simulation's random stream unchanged when the new
rows are neutral. Persistence enters the factor list only when some value differs
from 1, and leverage is drawn only when its range is above 0, so examples that don't
use them give the same simulated figures as before round 13.
"""
import sys

P = "/Users/yosemite/githubs/grantmaking-toolkit/index.html"
s = open(P, encoding="utf-8").read()
R = [
(r"""['Implementation (kept)',...shr(i=>g('im',i))],['Persistence',...t(i=>g('per',i))],['Not happening anyway',...shr(i=>1-g('cf',i))]]}""",
 r"""['Implementation (kept)',...shr(i=>g('im',i))],...([0,1,2].some(i=>g('per',i)!==1)?[['Persistence',...t(i=>g('per',i))]]:[]),['Not happening anyway',...shr(i=>1-g('cf',i))]]}"""),
(r"""lv=ext.lev?qlin(ext.lev,u()):0;""",
 r"""lv=ext.lev&&ext.lev[2]>0?qlin(ext.lev,u()):0;"""),
]
miss = [a[:90] for a, b in R if s.count(a) != 1]
if miss:
    print("NOT FOUND OR NOT UNIQUE", *miss, sep="\n"); sys.exit(1)
for a, b in R:
    s = s.replace(a, b)
open(P, "w", encoding="utf-8").write(s)
print("ok", len(R), "replacements")
