import sys
P = "/Users/yosemite/githubs/grantmaking-toolkit/index.html"
s = open(P, encoding="utf-8").read()
R = [
("cost-effectiveness with every adjustment explicit,",
 """cost-effectiveness with every <span data-tip="The aim is to make every adjustment and discount factor explicit, and to justify or reference each one: replication, transfer to a new setting, implementation, what would happen anyway, and funging. Each has a note and a source on the Discount evidence tab.">adjustment explicit</span>,"""),
("The calculators, templates and wording are AI-assisted and checked by hand; corrections welcome via Hypothes.is.</li>",
 "The calculators, templates and wording are AI-assisted. We are checking them by hand and will document and annotate those checks as we go. Corrections and suggestions, stylistic and substantive, are welcome via Hypothes.is.</li>"),
("Example numbers are stylised. Comments and corrections welcome through Hypothes.is.</footer>",
 "Example numbers are stylised. Corrections and suggestions, stylistic and substantive, are welcome through Hypothes.is.</footer>"),
("['Research on charitable giving',[['\"Give if you Win\" (Journal of Public Economics, 2019)','https://doi.org/10.1016/j.jpubeco.2018.10.009'],",
 "['Research on charitable giving',[['Does One Charitable Contribution Come at the Expense of Another? (B.E. Journal of Economic Analysis & Policy, 2011)','https://doi.org/10.2202/1935-1682.2487','Substitution between charities: households that give more to one cause tend to give more to others overall, but within households many shocks to one cause displace giving to others, especially for larger donors. Relevant whenever a grant funds fundraising: some of the money raised may come out of other charities.'],['Substitution and crowding-out experiments (preregistration, AEA RCT Registry)','https://doi.org/10.1257/rct.2180','Lab and field trials asking whether one appeal or contribution comes at the expense of another; an updated paper with new lab and field experiments is in preparation.'],['\"Give if you Win\" (Journal of Public Economics, 2019)','https://doi.org/10.1016/j.jpubeco.2018.10.009'],"),
("  ['Double counting: several organisations may each claim the same donor or donation. Ask how attribution is split.','judgement',''],",
 "  ['Double counting: several organisations may each claim the same donor or donation. Ask how attribution is split.','judgement',''],\n  ['Substitution between charities: money a campaign raises may partly come out of donors\\' other giving, so \"money moved\" overstates new giving. Evidence: Reinstein 2011 finds displacement within households, especially for larger donors; Meer 2017 finds a charity\\'s fundraising draws some gifts away from others.','read','https://doi.org/10.2202/1935-1682.2487'],"),
("${ls.map(([t,u])=>`<li><a href=\"${esc(u)}\">${esc(t)}</a></li>`).join('')}</ul></details>`).join('');\n\ntagTips();show();",
 "${ls.map(([t,u,tp])=>`<li><a href=\"${esc(u)}\">${esc(t)}</a>${tp?` <span class=\"tag\" data-tip=\"${esc(tp)}\">why</span>`:''}</li>`).join('')}</ul></details>`).join('');\n\ntagTips();show();"),
]
miss = [a[:80] for a, b in R if a not in s]
if miss:
    print("NOT FOUND", *miss, sep="\n"); sys.exit(1)
for a, b in R:
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8").write(s)
print("ok")
