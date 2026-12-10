P = "/private/tmp/claude-503/s/945067561520/scratchpad/make_xlsx.py"
s = open(P).read()
old_rows = s[s.index('    ("Cost attributed to you ($)", 300000'):s.index('    ("DALYs per outcome (0 to skip)"')]
new_rows = '''    ("Cost attributed to you ($)", 290000, 290000, 290000, "SMS reminders: $2.90 per child reached (GiveWell)"),
    ("Units reached", 100000, 100000, 100000, "Children reached"),
    ("Study effect per unit (outcomes)", 0.0004, 0.0014, 0.0027, "+10pp vaccinated (Eze et al. 2021, RR 1.16 at 65% baseline) x 0.004/0.014/0.027 deaths per extra vaccinated child (GiveWell)"),
    ("Internal validity / replication (kept)", 0.35, 0.55, 0.8, "GiveWell applies -45%"),
    ("External validity / transfer (kept)", 0.6, 0.8, 1, "GiveWell applies -20%"),
    ("Implementation, adherence (kept)", 0.9, 1, 1, ""),
    ("Would happen anyway (removed)", 0.1, 0, 0, "Already counted in the trial's control group"),
    ("Another funder would cover (removed)", 0.2, 0, 0, "Funging: share of your grant another funder would otherwise have paid"),
    ("Value of their freed money (vs this programme)", 0.3, 0.5, 0.7, "What the other funder does with the money you free, relative to this programme"),
'''
s = s.replace(old_rows, new_rows)
s = s.replace('("Counterfactual outcomes", "={c}4*{c}5*{c}6*{c}7*{c}8*(1-{c}9)*(1-{c}10)")',
              '("Counterfactual outcomes", "={c}4*{c}5*{c}6*{c}7*{c}8*(1-{c}9)*((1-{c}10)+{c}10*{c}11)")')
s = s.replace('("Cost per outcome ($)", "={c}3/{c}15")', '("Cost per outcome ($)", "={c}3/{c}16")')
s = s.replace('("DALYs", "={c}15*{c}11")', '("DALYs", "={c}16*{c}12")')
s = s.replace('"=IF({c}17>0,{c}3/{c}17,\\"n/a\\")"', '"=IF({c}18>0,{c}3/{c}18,\\"n/a\\")"')
s = s.replace('"=IF({c}12>0,{c}12/{c}16,\\"n/a\\")"', '"=IF({c}13>0,{c}13/{c}17,\\"n/a\\")"')
s = s.replace('("Break-even total cost ($)", "={c}12*{c}15")', '("Break-even total cost ($)", "={c}13*{c}16")')
s = s.replace('header(ws, 13, ["Result"', 'header(ws, 14, ["Result"')
s = s.replace('enumerate(res, 14)', 'enumerate(res, 15)')
s = s.replace('for r in (14, 15, 17):', 'for r in (15, 16, 18):')
for chk in ["{c}10*{c}11", "{c}3/{c}16", "{c}13/{c}17", "enumerate(res, 15)", "Value of their freed money"]:
    assert chk in s, chk
open(P, "w").write(s)
print("ok")
