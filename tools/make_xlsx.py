"""Build the public grantmaking-toolkit spreadsheet templates with live formulas."""
import sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

OUT = sys.argv[1]
BLUE = Font(color="1F4E9E")
BOLD = Font(bold=True)
RED = Font(bold=True, color="C0261B")
HEAD = PatternFill("solid", fgColor="D5DBE0")
OUTF = PatternFill("solid", fgColor="FCE8E6")
wb = Workbook()


def widths(ws, ws_widths):
    for i, w in enumerate(ws_widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w


def header(ws, row, vals):
    for j, v in enumerate(vals, 1):
        c = ws.cell(row=row, column=j, value=v)
        c.font = BOLD
        c.fill = HEAD


ws = wb.active
ws.title = "README"
for i, l in enumerate([
    "Grantmaking toolkit: spreadsheet templates. David Reinstein (The Unjournal), built with Claude Code, Dec 2026.",
    "Companion page with explanations and sources: https://grantmaking-toolkit.netlify.app/",
    "Blue cells are inputs; black cells are formulas; pink cells are the results to quote.",
    "Example values are stylised, not real programme data. Replace them.",
    "CEA columns: each input's 5th percentile (pessimistic), median (base) and 95th percentile (optimistic), judged on its own. Setting all inputs at once makes the pessimistic and optimistic results extreme bounds. The web page also shows the cost per expected outcome (simulated); this sheet does not.",
    "Sheets: CEA (three scenarios with explicit adjustments), Multiplier (meta charities), Sizing (dependence and tranches),",
    "WFM (weighted factor model with a sensitivity check), Allocation (portfolio plan), PV_EV (discounting, lifetimes, long shots).",
    "To edit: File > Make a copy. Comments and corrections welcome.",
], 1):
    ws.cell(row=i, column=1, value=l)
ws.column_dimensions["A"].width = 120

ws = wb.create_sheet("CEA")
header(ws, 1, ["Input", "Pessimistic (5th pct)", "Base (median)", "Optimistic (95th pct)", "Note"])
rows = [
    ("Outcome name", "death averted", "death averted", "death averted", "Text"),
    ("Cost attributed to you ($)", 290000, 290000, 290000, "SMS reminders: $2.90 per child reached (GiveWell)"),
    ("Units reached", 100000, 100000, 100000, "Children reached"),
    ("Study effect per unit (outcomes)", 0.0004, 0.0014, 0.0027, "+10pp vaccinated (Eze et al. 2021, RR 1.16 at 65% baseline) x 0.004/0.014/0.027 deaths per extra vaccinated child (GiveWell)"),
    ("Internal validity / replication (kept)", 0.35, 0.55, 0.8, "GiveWell applies -45%"),
    ("External validity / transfer (kept)", 0.6, 0.8, 1, "GiveWell applies -20%"),
    ("Implementation, adherence (kept)", 0.9, 1, 1, ""),
    ("Persistence / duration (x as measured)", 1, 1, 1, "How long the benefit lasts vs what the study measured (1 = as measured). Deaths averted: 1"),
    ("Would happen anyway (removed)", 0.1, 0, 0, "Already counted in the trial's control group"),
    ("Another funder would cover (removed)", 0.2, 0, 0, "Funging: share of your grant another funder would otherwise have paid"),
    ("Value of their freed money (x benchmark)", 0.3, 0.5, 0.7, "What the other funder does with the money you free, per dollar, relative to the benchmark (1 = as good as the benchmark); converted into this outcome at the benchmark rate; also values what leveraged money would otherwise do"),
    ("Leverage: others' money pulled in (x your grant)", 0, 0, 0, "Crowding in: other funders' money added because of your grant, per $1 of yours. Net of what it would otherwise do"),
    ("DALYs per outcome (0 to skip)", 28.5, 28.5, 28.5, "e.g. 65 life-years at 3% = 28.5"),
    ("Benchmark cost per outcome ($)", 3500, 5500, 5500, "A range: strictest plausible alternative / best guess at the margin / most lenient. GiveWell top charities averaged $3,500-5,500 per life (2022-24); a marginal dollar today probably does less. Freed and leveraged money are converted at the base value"),
]
for i, r in enumerate(rows, 2):
    ws.cell(row=i, column=1, value=r[0])
    for j in range(3):
        ws.cell(row=i, column=2 + j, value=r[1 + j]).font = BLUE
    ws.cell(row=i, column=5, value=r[4])
res = [
    ("Raw outcomes", "={c}4*{c}5"),
    ("Counterfactual outcomes", "={c}4*{c}5*{c}6*{c}7*{c}8*{c}9*(1-{c}10)*(1-{c}11+{c}13)+IF($C$15>0,({c}11-{c}13)*{c}3*{c}12/$C$15,0)"),
    ("Cost per outcome ($)", "={c}3/{c}18"),
    ("DALYs", "={c}18*{c}14"),
    ("Cost per DALY ($)", "=IF({c}20>0,{c}3/{c}20,\"n/a\")"),
    ("Times better than benchmark (>1 is better)", "=IF({c}15>0,{c}15/{c}19,\"n/a\")"),
    ("Break-even total cost ($)", "={c}15*{c}18"),
]
header(ws, 16, ["Result", "Pessimistic bound", "Base", "Optimistic bound", ""])
for i, (lab, f) in enumerate(res, 17):
    key = lab.startswith(("Cost per outcome", "Times"))
    ws.cell(row=i, column=1, value=lab).font = BOLD if key else Font()
    for j, col in enumerate("BCD"):
        c = ws.cell(row=i, column=2 + j, value=f.format(c=col))
        if key:
            c.fill = OUTF
            c.font = RED
        c.number_format = "#,##0.00" if "Times" in lab else "#,##0"
for r in (17, 18, 20):
    for col in "BCD":
        ws[f"{col}{r}"].number_format = "#,##0.0"
widths(ws, [42, 14, 14, 14, 60])

ws = wb.create_sheet("Multiplier")
header(ws, 1, ["Input", "Value", "Note"])
for i, r in enumerate([
    ("Organisation's annual cost ($)", 200000, ""),
    ("Money reported as moved ($)", 2000000, ""),
    ("Share that is counterfactual", 0.5, "Would not have been given anyway"),
    ("Share going to top-tier charities", 0.75, ""),
    ("Value of the rest, relative to top tier", 0.5, ""),
    ("Share of your grant another funder would cover", 0.3, "Funging"),
], 2):
    ws.cell(row=i, column=1, value=r[0])
    ws.cell(row=i, column=2, value=r[1]).font = BLUE
    ws.cell(row=i, column=3, value=r[2])
header(ws, 9, ["Result", "Value", ""])
for i, (lab, f) in enumerate([
    ("Reported multiplier", "=B3/B2"),
    ("After counterfactual and recipient quality", "=B3*B4*(B5+(1-B5)*B6)/B2"),
    ("Defensible multiplier (after funging)", "=B11*(1-B7)"),
], 10):
    ws.cell(row=i, column=1, value=lab)
    ws.cell(row=i, column=2, value=f).number_format = "0.00\"x\""
ws["B12"].fill = OUTF
ws["B12"].font = RED
ws["A14"] = "Reference: Coefficient Giving treats ~1.5-2.5x as marginal; its giving portfolio ~5-6x (2025); GWWC reported 7x for 2025."
widths(ws, [48, 16, 40])

ws = wb.create_sheet("Sizing")
header(ws, 1, ["Input", "Value"])
for i, r in enumerate([("Grantee's annual budget ($)", 400000), ("Their ask ($)", 250000), ("Your offer ($)", 120000),
                       ("Share paid now", 0.67), ("Milestone for the rest", "1:1 match from new funders within 9 months")], 2):
    ws.cell(row=i, column=1, value=r[0])
    ws.cell(row=i, column=2, value=r[1]).font = BLUE
header(ws, 8, ["Result", "Value"])
for i, (lab, f, fmtx) in enumerate([
    ("Your share of their budget", "=B4/B2", "0%"),
    ("Share at the full ask", "=B3/B2", "0%"),
    ("Months of their spending", "=B4/(B2/12)", "0.0"),
    ("Paid now ($)", "=B4*B5", "#,##0"),
    ("On milestone ($)", "=B4*(1-B5)", "#,##0"),
    ("Band", "=IF(B9<0.2,\"under 20%\",IF(B9<=0.5,\"20-50%\",\"over 50%\"))", "@"),
    ("Exit if you stop", "=IF(B9<0.2,\"Clean cut acceptable\",IF(B9<=0.5,\"Exit grant: ~50% for one year\",\"Staged reduction or switch half to a match\"))", "@"),
], 9):
    ws.cell(row=i, column=1, value=lab)
    ws.cell(row=i, column=2, value=f).number_format = fmtx
ws["B9"].fill = OUTF
ws["B9"].font = RED
ws["A17"] = "Bands from Joey Savoie, 'How To Cut Your Funding To a Long Time Grantee' (Measured Life, Jul 2026)."
widths(ws, [32, 46])

ws = wb.create_sheet("WFM")
crit = [("Scale", 25), ("Tractability and evidence", 25), ("Neglectedness", 20), ("Pipeline of opportunities", 20), ("Fit and learning value", 10)]
opts = [("Cage-free follow-through, Latin America", [3, 4, 3, 4, 3]), ("Farmed fish welfare, Southeast Asia", [5, 2, 5, 2, 3]),
        ("Shrimp stunning, Asia and Latin America", [5, 3, 4, 2, 3]), ("Broiler campaigns, Europe", [4, 3, 2, 4, 3])]
ws["A1"] = "Criterion"
ws["A2"] = "Weight"
ws["A3"] = "Alt weight (sensitivity)"
for c in ("A1", "A2", "A3"):
    ws[c].font = BOLD
for j, (n, w) in enumerate(crit, 2):
    ws.cell(row=1, column=j, value=n).font = BOLD
    ws.cell(row=2, column=j, value=w).font = BLUE
for j, w in enumerate([15, 40, 15, 20, 10], 2):
    ws.cell(row=3, column=j, value=w).font = BLUE
last = get_column_letter(1 + len(crit))
tc = len(crit) + 2
ws.cell(row=1, column=tc, value="Total (base)").font = BOLD
ws.cell(row=1, column=tc + 1, value="Total (alt weights)").font = BOLD
for i, (n, sc) in enumerate(opts, 5):
    ws.cell(row=i, column=1, value=n)
    for j, s in enumerate(sc, 2):
        ws.cell(row=i, column=j, value=s).font = BLUE
    ws.cell(row=i, column=tc, value=f"=SUMPRODUCT(B{i}:{last}{i},$B$2:${last}$2)/SUM($B$2:${last}$2)").number_format = "0.00"
    ws.cell(row=i, column=tc + 1, value=f"=SUMPRODUCT(B{i}:{last}{i},$B$3:${last}$3)/SUM($B$3:${last}$3)").number_format = "0.00"
n_last = 4 + len(opts)
tcol, acol = get_column_letter(tc), get_column_letter(tc + 1)
ws.cell(row=n_last + 2, column=1, value="Winner (base)").font = BOLD
ws.cell(row=n_last + 2, column=2, value=f"=INDEX(A5:A{n_last},MATCH(MAX({tcol}5:{tcol}{n_last}),{tcol}5:{tcol}{n_last},0))").fill = OUTF
ws.cell(row=n_last + 3, column=1, value="Winner (alt weights)").font = BOLD
ws.cell(row=n_last + 3, column=2, value=f"=INDEX(A5:A{n_last},MATCH(MAX({acol}5:{acol}{n_last}),{acol}5:{acol}{n_last},0))").fill = OUTF
ws.cell(row=n_last + 5, column=1, value="Scores 1-5. Add rows or columns and extend the SUMPRODUCT ranges. Example options and scores are stylised.")
widths(ws, [42, 14, 16, 16, 16, 16, 14, 16])

ws = wb.create_sheet("Allocation")
header(ws, 1, ["Line", "Number", "Each ($)", "Total ($)", "Share", "Why"])
for i, (l, n, e, why) in enumerate([("Seed grants", 5, 50000, "New or small organisations; learn fast"),
                                     ("Anchor grants", 2, 200000, "Proven organisation expansion; verification"),
                                     ("RFP or prize", 1, 100000, "Active grantmaking: create the pipeline"),
                                     ("Commissioned evidence", 1, 100000, "Answer the crux blocking other grants"),
                                     ("Reserve for follow-ons", 1, 150000, "Back whatever hits its milestone")], 2):
    ws.cell(row=i, column=1, value=l)
    ws.cell(row=i, column=2, value=n).font = BLUE
    ws.cell(row=i, column=3, value=e).font = BLUE
    ws.cell(row=i, column=4, value=f"=B{i}*C{i}").number_format = "#,##0"
    ws.cell(row=i, column=5, value=f"=D{i}/$B$9").number_format = "0%"
    ws.cell(row=i, column=6, value=why)
ws["A8"] = "Total allocated"
ws["D8"] = "=SUM(D2:D6)"
ws["D8"].number_format = "#,##0"
ws["A9"] = "Pot ($)"
ws["B9"] = 1000000
ws["B9"].font = BLUE
ws["A10"] = "Unallocated"
ws["D10"] = "=B9-D8"
ws["D10"].number_format = "#,##0"
ws["D10"].fill = OUTF
widths(ws, [28, 10, 12, 14, 10, 48])

ws = wb.create_sheet("PV_EV")
header(ws, 1, ["Present value", "Value"])
for i, (l, v) in enumerate([("Benefit per year", 1), ("Years", 65), ("Discount rate", 0.03)], 2):
    ws.cell(row=i, column=1, value=l)
    ws.cell(row=i, column=2, value=v).font = BLUE
ws["A5"] = "Present value"
ws["B5"] = "=IF(B4=0,B2*B3,B2*(1-(1+B4)^-B3)/B4)"
ws["B5"].number_format = "0.0"
ws["B5"].fill = OUTF
header(ws, 7, ["Retention to lifetime", "Value"])
ws["A8"], ws["B8"] = "Annual retention", 0.75
ws["A9"], ws["B9"] = "Value per year ($)", 480
ws["B8"].font = BLUE
ws["B9"].font = BLUE
ws["A10"], ws["B10"] = "Expected lifetime (years)", "=1/(1-B8)"
ws["B10"].number_format = "0.0"
ws["A11"], ws["B11"] = "Lifetime value, undiscounted ($)", "=B10*B9"
ws["B11"].number_format = "#,##0"
ws["B11"].fill = OUTF
header(ws, 13, ["Long shot", "Value"])
for i, (l, v) in enumerate([("Probability it works", 0.08), ("Value if it works ($)", 180000000), ("Your share of the credit", 0.25), ("Cost ($)", 400000)], 14):
    ws.cell(row=i, column=1, value=l)
    ws.cell(row=i, column=2, value=v).font = BLUE
ws["A18"], ws["B18"] = "Expected value ($)", "=B14*B15*B16"
ws["B18"].number_format = "#,##0"
ws["A19"], ws["B19"] = "Per dollar", "=B18/B17"
ws["B19"].number_format = "0.0"
ws["B19"].fill = OUTF
header(ws, 21, ["Annuity factors", "3%", "4%", "5%"])
for i, n in enumerate([5, 10, 20, 30, 40, 65], 22):
    ws.cell(row=i, column=1, value=f"{n} years")
    for j, r in enumerate([0.03, 0.04, 0.05], 2):
        ws.cell(row=i, column=j, value=f"=(1-(1+{r})^-{n})/{r}").number_format = "0.0"
widths(ws, [34, 16, 10, 10])
wb.save(OUT)
print("saved", OUT)
