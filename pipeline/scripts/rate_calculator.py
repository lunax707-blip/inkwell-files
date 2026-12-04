# Freelance Rate Calculator and Quote Builder workbook (rotation A, fourth spreadsheet).
# Usage: python3 rate_calculator.py out.xlsx [empty]      (PREVIEW=1 adds tight print areas for rendering tabs)
# Or import and call build(out, empty=False, data=None) with a data dict (used by the verify script for stress files).
# Tabs: Start Here, Dashboard, Rate Calculator, Costs, Scenarios, Quote Builder, Raise Planner, Settings.
# Only functions that exist in both Excel and Google Sheets are used.
import sys, os, datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.chart import BarChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.utils import get_column_letter as L

NAVY, CREAM, CORAL, MUST, TEAL, SAGE = "2B3A67", "F4E9D8", "D9583B", "E8A33D", "1F6F78", "9DB5A0"
INPUT, CALC, WHITE, LINE, INK, GREY = "FBF5EA", "EEF0F4", "FFFFFF", "D9D3C7", "1E2745", "6B7088"
HEAD, BODY = "Georgia", "Arial"
K0, K1 = 6, 45           # cost rows (40)
KT = K1 + 1              # cost total row
G0 = 6                   # costs: first of 8 category summary rows (6 to 13, none on 14, total on 15)
S_CAT0 = 17              # settings: first of 8 category rows
Q0, Q1 = 13, 27          # quote lines (15)
R0, R1 = 6, 25           # raise planner rows (20)
MONEY, MONEY0, DATE, HRS, PCT = '#,##0.00', '#,##0', 'd mmm yyyy', '#,##0.0', '0%'
D = dt.date
CATS = ["Software and subscriptions", "Equipment", "Workspace and internet", "Insurance", "Accounting and legal",
        "Marketing", "Learning", "Other"]
FREQS = ["Weekly", "Monthly", "Quarterly", "Yearly"]

def fill(c): return PatternFill("solid", start_color=c, end_color=c)
def font(size=10, bold=False, color=INK, name=BODY, italic=False): return Font(name=name, size=size, bold=bold, color=color, italic=italic)
thin = Side(style="thin", color=LINE)
box = Border(left=thin, right=thin, top=thin, bottom=thin)
bottom = Border(bottom=thin)

# ------------------------------------------------------------------ sample data
def sample():
    costs = [
        ("Design software plan", "Software and subscriptions", 60, "Monthly", ""),
        ("Font and stock licences", "Software and subscriptions", 25, "Monthly", ""),
        ("Cloud storage and backup", "Software and subscriptions", 12, "Monthly", ""),
        ("Project and invoicing tools", "Software and subscriptions", 29, "Monthly", ""),
        ("Website hosting and domain", "Marketing", 180, "Yearly", ""),
        ("Portfolio site template", "Marketing", 79, "Yearly", "One payment a year"),
        ("New laptop, spread over 4 years", "Equipment", 550, "Yearly", "2,200 divided by 4"),
        ("Monitor, tablet and repairs", "Equipment", 300, "Yearly", ""),
        ("Coworking desk, two days a week", "Workspace and internet", 140, "Monthly", ""),
        ("Internet and phone, work share", "Workspace and internet", 45, "Monthly", ""),
        ("Professional liability insurance", "Insurance", 420, "Yearly", ""),
        ("Health insurance", "Insurance", 310, "Monthly", ""),
        ("Accountant", "Accounting and legal", 250, "Quarterly", ""),
        ("Bank and payment fees", "Accounting and legal", 35, "Monthly", "About 1.5% of what clients pay"),
        ("Courses and books", "Learning", 400, "Yearly", ""),
        ("Coffee meetings and travel to clients", "Other", 15, "Weekly", ""),
    ]
    scen = dict(names=["Four day week", "Pay myself more", "Less admin, more billing"],
                vals=[{12: 4}, {6: 5200}, {14: 0.7}])          # row number on the Scenarios tab: value
    lines = [("Kickoff call and written brief", 3, None, None), ("Research and moodboard", 6, None, None),
             ("Logo concepts, three directions", 14, None, None), ("Refining the chosen direction", 8, None, None),
             ("Color palette and type system", 6, None, None), ("Brand guidelines, 12 page PDF", 9, None, None),
             ("Social media template set", 5, None, 520), ("Final files and handover call", 2, None, None)]
    quote = dict(client="Harbor and Pine Studio", project="Brand identity refresh", date=D(2026, 12, 7), valid=14, lines=lines,
                 buffer=0.15, rush=None, discount=None, expenses=120, vat=None, deposit=0.4, sens=[0, 0.1, 0.25, 0.5, 1])
    rp = [("Lumen Labs", 65, 24, 78, D(2027, 1, 1), "No"), ("Fieldnote Magazine", 55, 10, 75, D(2027, 1, 1), "Yes"),
          ("Tidewater Architects", 80, 18, None, D(2027, 2, 1), "No"), ("Kite Analytics", 70, 12, 85, D(2027, 1, 1), "No"),
          ("Saffron Kitchen", 50, 6, 80, D(2027, 3, 1), "Yes"), ("Atlas Coffee Roasters", 95, 8, None, None, "No")]
    return dict(settings=dict(name="Your Name Studio", currency="USD", step=5, cats=list(CATS)),
                calc=dict(takehome=3800, savings=400, tax=0.25, weeksoff=5, holidays=10, sick=6, days=5, hours=7, share=0.6, margin=0.1, current=65, chosen=None),
                costs=costs, scen=scen, quote=quote, rp=rp)

def blank():
    return dict(settings=dict(name="", currency="USD", step=5, cats=list(CATS)),
                calc=dict(takehome=None, savings=None, tax=None, weeksoff=None, holidays=None, sick=None, days=None, hours=None, share=None, margin=None, current=None, chosen=None),
                costs=[], scen=dict(names=[None, None, None], vals=[{}, {}, {}]),
                quote=dict(client=None, project=None, date=None, valid=None, lines=[], buffer=None, rush=None, discount=None, expenses=None, vat=None, deposit=None,
                           sens=[0, 0.1, 0.25, 0.5, 1]), rp=[])

# ------------------------------------------------------------------ workbook
def build(out, empty=False, data=None):
    data = data or (blank() if empty else sample())
    S, C = data["settings"], data["calc"]
    wb = Workbook()
    wb.properties.title = "Freelance Rate Calculator and Quote Builder"; wb.properties.creator = "Inkwell and Co"
    st = wb.active; st.title = "Start Here"
    db = wb.create_sheet("Dashboard"); rc = wb.create_sheet("Rate Calculator"); co = wb.create_sheet("Costs")
    sc = wb.create_sheet("Scenarios"); qb = wb.create_sheet("Quote Builder"); rp = wb.create_sheet("Raise Planner"); se = wb.create_sheet("Settings")
    for ws, col in ((st, NAVY), (db, CORAL), (rc, TEAL), (co, MUST), (sc, SAGE), (qb, CORAL), (rp, TEAL), (se, "8A8FA3")):
        ws.sheet_view.showGridLines = False; ws.sheet_properties.tabColor = col

    def banner(ws, title, sub, last_col, col=2):
        for r in (1, 2, 3):
            for c in range(1, last_col + 1): ws.cell(r, c).fill = fill(NAVY)
        ws.row_dimensions[1].height = 10; ws.row_dimensions[2].height = 34; ws.row_dimensions[3].height = 20
        t = ws.cell(2, col, title); t.font = font(22, False, CREAM, HEAD); t.alignment = Alignment(vertical="center", indent=1 if col == 1 else 0)
        s = ws.cell(3, col, sub); s.font = font(10, False, MUST); s.alignment = Alignment(vertical="top", indent=1 if col == 1 else 0)
    def key(ws, text, col=1, row=4):
        k = ws.cell(row, col, text); k.font = font(9, color=GREY, italic=True); k.alignment = Alignment(vertical="center")
    def heads(ws, labels, calc=(), row=5, h=32, col0=1):
        for i, lab in enumerate(labels, start=col0):
            c = ws.cell(row, i, lab); c.fill = fill(NAVY if i in calc else TEAL); c.font = font(10, True, WHITE)
            c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True); c.border = box
        ws.row_dimensions[row].height = h
    def inp(ws, r, c, v=None, fmt=None, align=None):
        x = ws.cell(r, c, v); x.fill = fill(INPUT); x.border = box; x.font = font(10)
        if fmt: x.number_format = fmt
        if align: x.alignment = Alignment(horizontal=align, vertical="center")
        return x
    def calc(ws, r, c, v, fmt=MONEY, align="right", bold=False):
        x = ws.cell(r, c, v); x.fill = fill(CALC); x.border = box; x.font = font(10, bold); x.number_format = fmt
        x.alignment = Alignment(horizontal=align, vertical="center")
        return x
    def label(ws, r, c, text, bold=True, h=22):
        a = ws.cell(r, c, text); a.font = font(10, bold); a.alignment = Alignment(vertical="center"); ws.row_dimensions[r].height = h
        return a
    def note(ws, r, c, text):
        n = ws.cell(r, c, text); n.font = font(9, color=GREY, italic=True); n.alignment = Alignment(vertical="center", indent=1)
    def sect(ws, r, c, text, c2=None):
        x = ws.cell(r, c, text); x.font = font(9, True, TEAL); x.alignment = Alignment(vertical="bottom"); ws.row_dimensions[r].height = 24
        for cc in range(c, (c2 or c) + 1): ws.cell(r, cc).border = Border(bottom=Side(style="medium", color=TEAL))
    red = Font(name=BODY, size=10, bold=True, color="A3311A")
    green = Font(name=BODY, size=10, bold=True, color="2F5D46")
    def pct_dv(ws, cells, hi=1):
        dv = DataValidation(type="decimal", operator="between", formula1="0", formula2=str(hi), allow_blank=True, showErrorMessage=True,
                            error="Type a percentage, for example 25%.")
        ws.add_data_validation(dv)
        for a in cells: dv.add(a)
    def num_dv(ws, cells):
        dv = DataValidation(type="decimal", operator="greaterThanOrEqual", formula1="0", allow_blank=True, showErrorMessage=True, error="Type a number, zero or more.")
        ws.add_data_validation(dv)
        for a in cells: dv.add(a)

    # ---------------------------------------------------------------- Settings
    for c, w in zip("ABCD", (3, 38, 30, 84)): se.column_dimensions[c].width = w
    banner(se, "Settings", "Fill this in once. Every other tab reads from here.", 4)
    sect(se, 4, 2, "YOUR DETAILS", 4)
    def srow(r, lab, n_):
        label(se, r, 2, lab); note(se, r, 4, n_)
    for r, lab, val, n_ in ((5, "Business name", S["name"], "Shown on the dashboard."),
                            (6, "Currency label", S["currency"], "Text only, for example USD, EUR, GBP, SAR."),
                            (7, "Round rates up to the nearest", S["step"], "5 turns a minimum of 91.49 into 95. Pick 1, 5, 10 or 25.")):
        srow(r, lab, n_); inp(se, r, 3, val, align="left")
    dvs = DataValidation(type="list", formula1='"1,5,10,25"', allow_blank=True, showErrorMessage=True, error="Pick 1, 5, 10 or 25."); se.add_data_validation(dvs); dvs.add("C7")
    sect(se, 9, 2, "WORKED OUT FOR YOU (PLEASE LEAVE)", 4)
    RCI = lambda r: f"'Rate Calculator'!$C${r}"
    for r, lab, f, fmt, n_ in ((10, "Tax share in use", f"=MIN(MAX(N({RCI(8)}),0),0.9)", PCT, "Your tax percentage, kept between 0% and 90%."),
                               (11, "Billable share in use", f"=MIN(MAX(N({RCI(15)}),0),1)", PCT, "Your billable share, kept between 0% and 100%."),
                               (12, "Safety margin in use", f"=MAX(N({RCI(17)}),0)", PCT, "Your safety margin, never below 0%."),
                               (13, "Rounding step in use", "=IF(N($C$7)<=0,1,$C$7)", "0", "1 if the cell above is empty.")):
        srow(r, lab, n_); calc(se, r, 3, f, fmt, "left")
    sect(se, 15, 2, "COST CATEGORIES", 4)
    note(se, 16, 2, "The list you pick from on the Costs tab. Rename any of the eight to suit your work. Give each one its own name.")
    for i in range(8):
        r = S_CAT0 + i
        label(se, r, 2, "Category %d" % (i + 1), h=20); inp(se, r, 3, S["cats"][i] if i < len(S["cats"]) else None, align="left")
    NAME, CUR = "Settings!$C$5", "Settings!$C$6"
    TAXU, SHAREU, MARGU, STEP = ["Settings!$C$%d" % r for r in (10, 11, 12, 13)]
    CATRNG = f"Settings!$C${S_CAT0}:$C${S_CAT0 + 7}"

    # ---------------------------------------------------------------- Costs
    banner(co, "Business Costs", "Everything your business pays for in a year. Your rate has to cover all of it.", 11, 1)
    key(co, "Cream cells are yours to fill in. Grey cells work themselves out. An empty How often counts as once a year.")
    for c, w in zip("ABCDEFGHIJK", (36, 28, 13, 13, 14, 14, 34, 3, 30, 14, 10)): co.column_dimensions[c].width = w
    heads(co, ["Cost", "Category", "Amount", "How often", "A year", "A month", "Note"], calc=(5, 6))
    for i in range(K1 - K0 + 1):
        r = K0 + i; row = data["costs"][i] if i < len(data["costs"]) else (None,) * 5
        inp(co, r, 1, row[0]); inp(co, r, 2, row[1]); inp(co, r, 3, row[2], MONEY); inp(co, r, 4, row[3], align="center"); inp(co, r, 7, row[4])
        calc(co, r, 5, f'=IF(ISNUMBER(C{r}),C{r}*IF(D{r}="Weekly",52,IF(D{r}="Monthly",12,IF(D{r}="Quarterly",4,1))),0)', MONEY)
        calc(co, r, 6, f"=E{r}/12", MONEY)
    t = co.cell(KT, 1, "All business costs"); t.font = font(10, True, WHITE); t.fill = fill(NAVY); t.border = box; t.alignment = Alignment(indent=1, vertical="center")
    for c in (2, 3, 4): co.cell(KT, c).fill = fill(NAVY); co.cell(KT, c).border = box
    for c in (5, 6):
        x = co.cell(KT, c, f"=SUM({L(c)}{K0}:{L(c)}{K1})"); x.fill = fill(CREAM); x.border = box; x.font = font(10, True); x.number_format = MONEY; x.alignment = Alignment(horizontal="right", vertical="center")
    co.row_dimensions[KT].height = 22
    dvc = DataValidation(type="list", formula1=f"={CATRNG}", allow_blank=True, showErrorMessage=False); co.add_data_validation(dvc); dvc.add(f"B{K0}:B{K1}")
    dvf = DataValidation(type="list", formula1='"%s"' % ",".join(FREQS), allow_blank=True, showErrorMessage=True, error="Pick Weekly, Monthly, Quarterly or Yearly.")
    co.add_data_validation(dvf); dvf.add(f"D{K0}:D{K1}")
    heads(co, ["By category", "A year", "Share"], calc=(9, 10, 11), col0=9)
    CE, CB = f"$E${K0}:$E${K1}", f"$B${K0}:$B${K1}"
    for i in range(8):
        r = G0 + i
        calc(co, r, 9, f'=Settings!$C${S_CAT0 + i}&""', "@", "left", bold=True)
        calc(co, r, 10, f'=IF(I{r}="",0,SUMIFS({CE},{CB},I{r}))', MONEY)
        calc(co, r, 11, f"=IF($J${G0 + 9}<=0,0,J{r}/$J${G0 + 9})", PCT, "center")
    r = G0 + 8
    calc(co, r, 9, "No category, or one not on the list", "@", "left", bold=True)
    calc(co, r, 10, f"=$E${KT}-SUM(J{G0}:J{G0 + 7})", MONEY); calc(co, r, 11, f"=IF($J${G0 + 9}<=0,0,J{r}/$J${G0 + 9})", PCT, "center")
    r = G0 + 9
    t = co.cell(r, 9, "All business costs"); t.font = font(10, True, WHITE); t.fill = fill(NAVY); t.border = box; t.alignment = Alignment(indent=1, vertical="center")
    for c, f, fmt in ((10, f"=$E${KT}", MONEY), (11, f"=IF(J{r}<=0,0,1)", PCT)):
        x = co.cell(r, c, f); x.fill = fill(CREAM); x.border = box; x.font = font(10, True); x.number_format = fmt; x.alignment = Alignment(horizontal="right" if c == 10 else "center", vertical="center")
    note(co, r + 2, 9, "Big purchases: divide the price by the years you will use it")
    note(co, r + 3, 9, "and enter that as a yearly cost.")
    co.freeze_panes = f"A{K0}"
    COSTS = f"Costs!$E${KT}"

    # ---------------------------------------------------------------- Rate Calculator
    banner(rc, "Rate Calculator", "From the pay you want to the least you can charge. Works in Google Sheets and Excel.", 8)
    for c, w in zip("ABCDEFGH", (3, 46, 15, 58, 3, 50, 17, 3)): rc.column_dimensions[c].width = w
    key(rc, "Cream cells are yours to fill in. Grey cells work themselves out.", col=2)
    sect(rc, 5, 2, "1. WHAT YOU WANT TO TAKE HOME", 4); sect(rc, 9, 2, "2. YOUR TIME", 4); sect(rc, 16, 2, "3. SAFETY MARGIN AND YOUR RATE", 4)
    ins = [(6, "Take home pay you want each month", C["takehome"], MONEY0, "After tax and business costs. What lands in your own account."),
           (7, "Savings and pension each month", C["savings"], MONEY0, "Retirement, emergency fund, anything you put away on top."),
           (8, "Tax to set aside, share of profit", C["tax"], PCT, "Your overall income tax share. Ask your accountant if unsure."),
           (10, "Weeks off a year", C["weeksoff"], "0.0", "Holidays and breaks. Nobody pays a freelancer for these."),
           (11, "Public holidays, days a year", C["holidays"], "0.0", "Days you will not work, outside the weeks above."),
           (12, "Sick and personal days a year", C["sick"], "0.0", "Be honest. Five to ten is common."),
           (13, "Working days a week", C["days"], "0.0", "The days you plan to work in a normal week."),
           (14, "Working hours a day", C["hours"], "0.0", "All work: client work, admin, emails, pitching."),
           (15, "Share of that time you can bill", C["share"], PCT, "Most solo freelancers bill 50% to 70% of their working time."),
           (17, "Safety margin on top", C["margin"], PCT, "For quiet months, late payers and price talks. 10% to 20% is common."),
           (18, "Rate you charge now, an hour (optional)", C["current"], MONEY, "To see how today's rate compares with what you need."),
           (19, "Rate you will charge, an hour (optional)", C["chosen"], MONEY, "Leave empty to use your rounded minimum everywhere.")]
    for r, lab, val, fmt, n_ in ins:
        label(rc, r, 2, lab); inp(rc, r, 3, val, fmt, "center"); note(rc, r, 4, n_)
    pct_dv(rc, ["C8"], 0.9); pct_dv(rc, ["C15"], 1); pct_dv(rc, ["C17"], 5); num_dv(rc, ["C6", "C7", "C10", "C11", "C12", "C13", "C14", "C18", "C19"])
    sect(rc, 5, 6, "YOUR NUMBERS FOR THE YEAR", 7); sect(rc, 12, 6, "YOUR TIME", 7); sect(rc, 17, 6, "YOUR RATE", 7); sect(rc, 25, 6, "AT THE RATE YOU CHARGE NOW", 7)
    BILL = "$G$15"
    def takehome(rev): return f"IF({rev}/(1+{MARGU})-$G$8>0,({rev}/(1+{MARGU})-$G$8)*(1-{TAXU}),{rev}/(1+{MARGU})-$G$8)/12-N($C$7)"
    outs = [(6, "Take home and savings", "=(N($C$6)+N($C$7))*12", MONEY0, False),
            (7, "Tax to set aside", f"=$G$6*{TAXU}/(1-{TAXU})", MONEY0, False),
            (8, "Business costs, from the Costs tab", f"={COSTS}", MONEY0, False),
            (9, "Safety margin", f"=($G$6+$G$7+$G$8)*{MARGU}", MONEY0, False),
            (10, "Revenue you need in a year", "=$G$6+$G$7+$G$8+$G$9", MONEY0, True),
            (11, "Revenue you need in a month", "=$G$10/12", MONEY0, False),
            (13, "Working days a year", "=MAX(0,(52-N($C$10))*N($C$13)-N($C$11)-N($C$12))", HRS, False),
            (14, "Working hours a year", "=$G$13*N($C$14)", HRS, False),
            (15, "Billable hours a year", f"=$G$14*{SHAREU}", HRS, True),
            (16, "Billable hours in a working week", f"=N($C$13)*N($C$14)*{SHAREU}", HRS, False),
            (18, "Minimum hourly rate, exact", f"=IF({BILL}<=0,0,$G$10/{BILL})", MONEY, False),
            (19, "Minimum hourly rate, rounded up", f"=ROUNDUP(ROUND($G$18/{STEP},6),0)*{STEP}", MONEY, True),
            (20, "Rate in use on every tab", "=IF(N($C$19)>0,$C$19,$G$19)", MONEY, True),
            (21, "Day rate at the rate in use", "=$G$20*N($C$14)", MONEY, False),
            (22, "Week rate at the rate in use", "=$G$21*N($C$13)", MONEY, False),
            (23, "Revenue in a year at the rate in use", f"=$G$20*{BILL}", MONEY0, False),
            (24, "Take home a month at the rate in use", "=" + takehome("$G$23"), MONEY0, False),
            (26, "Revenue in a year", f'=IF(N($C$18)<=0,"",$C$18*{BILL})', MONEY0, False),
            (27, "Take home a month", '=IF(N($C$18)<=0,"",' + takehome("$G$26") + ")", MONEY0, False),
            (28, "Against your exact minimum, an hour", '=IF(N($C$18)<=0,"",$C$18-$G$18)', MONEY, False)]
    for r, lab, f, fmt, b in outs:
        label(rc, r, 6, lab, bold=b); calc(rc, r, 7, f, fmt, bold=b)
    for a in ("G19", "G20"): rc[a].fill = fill(CREAM)
    rc.conditional_formatting.add("G28", CellIsRule(operator="lessThan", formula=["0"], font=red))
    rc.conditional_formatting.add("G28", CellIsRule(operator="greaterThanOrEqual", formula=["0"], font=green))
    Q, Q2, QH = '"#,##0"', '"#,##0.00"', '"#,##0.0"'
    sect(rc, 21, 2, "IN PLAIN WORDS", 4)
    rc.merge_cells("B22:D24")
    v = rc["B22"]; v.value = (f'=IF({BILL}<=0,"Fill in the cream cells above. Your minimum rate appears as soon as your time is in.",'
                              f'"To take home "&TEXT(N($C$6),{Q})&" a month and put away "&TEXT(N($C$7),{Q})&", you need to invoice "&TEXT($G$10,{Q})&" a year. '
                              f'With "&TEXT({BILL},{Q})&" billable hours, that means at least "&TEXT($G$19,{Q})&" an hour or "&TEXT($G$19*N($C$14),{Q})&" a day.")')
    v.font = font(11, False, NAVY, HEAD); v.alignment = Alignment(wrap_text=True, vertical="top")
    for r in (22, 23, 24): rc.row_dimensions[r].height = 20
    note(rc, 26, 2, "Next: list your costs on the Costs tab, then try other plans on the Scenarios tab.")
    RCO = lambda r: f"'Rate Calculator'!$G${r}"
    MINR, RNDR, RATE = RCO(18), RCO(19), RCO(20)

    # ---------------------------------------------------------------- Scenarios
    banner(sc, "Scenarios", "What happens to your rate if you change the plan? Leave a cell empty to keep your plan's value.", 12)
    for c, w in zip("ABCDEFGHIJKL", (3, 44, 17, 21, 21, 21, 3, 3, 13, 13, 13, 13)): sc.column_dimensions[c].width = w
    key(sc, "Column C is your plan from the Rate Calculator tab. Type only what changes in the three cream columns.", col=2)
    x = sc.cell(5, 2, "Scenario"); x.fill = fill(TEAL); x.font = font(10, True, WHITE); x.border = box; x.alignment = Alignment(vertical="center", indent=1)
    x = sc.cell(5, 3, "Your plan"); x.fill = fill(NAVY); x.font = font(10, True, WHITE); x.border = box; x.alignment = Alignment(horizontal="center", vertical="center")
    for i in range(3):
        y = inp(sc, 5, 4 + i, data["scen"]["names"][i], align="center"); y.font = font(10, True)
        y.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    sc.row_dimensions[5].height = 32
    srows = [(6, "Take home pay each month", MONEY0, RCI(6)), (7, "Savings and pension each month", MONEY0, RCI(7)), (8, "Tax to set aside", PCT, RCI(8)),
             (9, "Weeks off a year", "0.0", RCI(10)), (10, "Public holidays, days a year", "0.0", RCI(11)), (11, "Sick and personal days a year", "0.0", RCI(12)),
             (12, "Working days a week", "0.0", RCI(13)), (13, "Working hours a day", "0.0", RCI(14)), (14, "Share of time you can bill", PCT, RCI(15)),
             (15, "Safety margin", PCT, RCI(17)), (16, "Business costs a year", MONEY0, COSTS)]
    x = sc.cell(5, 9, "Values in use (please leave)"); x.font = font(9, True, TEAL)
    for r, lab, fmt, src in srows:
        label(sc, r, 2, lab); calc(sc, r, 3, f"={src}", fmt)
        for i in range(3): inp(sc, r, 4 + i, data["scen"]["vals"][i].get(r), fmt, "right")
        for k in range(4):
            raw = f"N($C{r})" if k == 0 else f'N(IF({L(3 + k)}{r}="",$C{r},{L(3 + k)}{r}))'
            f = {8: f"MIN(MAX({raw},0),0.9)", 14: f"MIN(MAX({raw},0),1)", 15: f"MAX({raw},0)"}.get(r, raw)
            calc(sc, r, 9 + k, "=" + f, fmt)
    pct_dv(sc, ["D8:F8"], 0.9); pct_dv(sc, ["D14:F14"], 1); pct_dv(sc, ["D15:F15"], 5)
    sect(sc, 18, 2, "WHAT EACH PLAN NEEDS", 6)
    res = [(19, "Revenue you need in a year", MONEY0, False), (20, "Working days a year", HRS, False), (21, "Billable hours a year", HRS, False),
           (22, "Billable hours in a working week", HRS, False), (23, "Minimum hourly rate, exact", MONEY, False), (24, "Minimum hourly rate, rounded up", MONEY, True),
           (25, "Day rate at that minimum", MONEY, False), (26, "Against your plan, an hour", MONEY, False),
           (27, "Take home a month if you keep your rate in use", MONEY0, False)]
    for r, lab, fmt, b in res:
        label(sc, r, 2, lab, bold=b)
        for k in range(4):
            u = L(9 + k); c = L(3 + k)
            rev = f"({RATE}*{c}21)"; p = f"({rev}/(1+{u}15)-{u}16)"
            f = {19: f"=(({u}6+{u}7)*12/(1-{u}8)+{u}16)*(1+{u}15)", 20: f"=MAX(0,(52-{u}9)*{u}12-{u}10-{u}11)", 21: f"={c}20*{u}13*{u}14",
                 22: f"={u}12*{u}13*{u}14", 23: f"=IF({c}21<=0,0,{c}19/{c}21)", 24: f"=ROUNDUP(ROUND({c}23/{STEP},6),0)*{STEP}", 25: f"={c}24*{u}13",
                 26: f"={c}24-$C$24", 27: f"=IF({p}>0,{p}*(1-{u}8),{p})/12-{u}7"}[r]
            y = calc(sc, r, 3 + k, f, fmt, bold=b)
            if r == 24: y.fill = fill(CREAM)
    sc.conditional_formatting.add("D26:F26", CellIsRule(operator="greaterThan", formula=["0"], font=red))
    sc.conditional_formatting.add("D26:F26", CellIsRule(operator="lessThan", formula=["0"], font=green))
    note(sc, 29, 2, "Red in the Against your plan row means that plan needs a higher rate. Green means a lower rate would do.")
    note(sc, 30, 2, "The last row shows what you would take home under each plan if your rate stayed where it is on the Rate Calculator tab.")

    # ---------------------------------------------------------------- Quote Builder
    banner(qb, "Quote Builder", "Price one project line by line, then check what it pays you per hour.", 8, 1)
    for c, w in zip("ABCDEFGH", (5, 46, 13, 14, 16, 17, 15, 3)): qb.column_dimensions[c].width = w
    key(qb, "Cream cells are yours to fill in. Grey cells work themselves out.", col=2)
    Qd = data["quote"]
    for r, lab, val, fmt in ((5, "Client", Qd["client"], None), (6, "Project", Qd["project"], None), (7, "Quote date", Qd["date"], DATE), (8, "Valid for, days", Qd["valid"], "0")):
        label(qb, r, 2, lab)
        if r in (5, 6):
            qb.merge_cells(start_row=r, start_column=3, end_row=r, end_column=5)
            for c in (3, 4, 5): inp(qb, r, c)
            qb.cell(r, 3, val).alignment = Alignment(horizontal="left", vertical="center")
        else: inp(qb, r, 3, val, fmt, "left")
    label(qb, 9, 2, "Valid until"); calc(qb, 9, 3, '=IF(AND(ISNUMBER($C$7),ISNUMBER($C$8)),$C$7+$C$8,"")', DATE, "left")
    note(qb, 7, 4, "Type dates the way your computer writes them.")
    key(qb, "Leave Rate empty to use your rate in use. A Fixed price replaces hours times rate for that line; still type the hours so the check below stays honest.", col=2, row=11)
    heads(qb, ["No.", "What you will do", "Hours", "Rate", "Fixed price", "Line total", "Hours counted"], calc=(1, 6, 7), row=12)
    for i in range(Q1 - Q0 + 1):
        r = Q0 + i; ln = Qd["lines"][i] if i < len(Qd["lines"]) else (None,) * 4
        calc(qb, r, 1, i + 1, "0", "center"); inp(qb, r, 2, ln[0]); inp(qb, r, 3, ln[1], HRS); inp(qb, r, 4, ln[2], MONEY); inp(qb, r, 5, ln[3], MONEY)
        calc(qb, r, 6, f"=IF(ISNUMBER(E{r}),E{r},IF(ISNUMBER(C{r}),C{r}*IF(ISNUMBER(D{r}),D{r},{RATE}),0))", MONEY)
        calc(qb, r, 7, f"=IF(ISNUMBER(C{r}),C{r},0)", HRS)
    sect(qb, 29, 2, "THE PRICE", 6)
    def trow(r, lab, f, pct=None, pval=None, bold=False, fmt=MONEY, isinput=False):
        label(qb, r, 2, lab, bold=bold)
        if pct: inp(qb, r, 3, pval, PCT, "right")
        if isinput: inp(qb, r, 6, f, fmt, "right")
        else:
            y = calc(qb, r, 6, f, fmt, bold=bold)
            if bold: y.fill = fill(CREAM)
    trow(30, "Work, all lines", f"=SUM(F{Q0}:F{Q1})")
    trow(31, "Buffer for changes and surprises", "=$F$30*N($C$31)", True, Qd["buffer"])
    trow(32, "Rush fee", "=($F$30+$F$31)*N($C$32)", True, Qd["rush"])
    trow(33, "Discount", "=-($F$30+$F$31+$F$32)*N($C$33)", True, Qd["discount"])
    trow(34, "Expenses passed on to the client", Qd["expenses"], isinput=True)
    trow(35, "Price before tax", "=$F$30+$F$31+$F$32+$F$33+N($F$34)", bold=True)
    trow(36, "Sales tax or VAT", "=$F$35*N($C$36)", True, Qd["vat"])
    trow(37, "Total to quote", "=$F$35+$F$36", bold=True)
    trow(38, "Deposit before you start", "=$F$37*N($C$38)", True, Qd["deposit"])
    trow(39, "Balance on delivery", "=$F$37-$F$38")
    pct_dv(qb, ["C31", "C32", "C33", "C36", "C38"], 1)
    for r_, t_ in ((31, "For rounds you cannot see yet"), (32, "For tight deadlines"), (33, "Off everything above"), (34, "Fonts, stock, print, travel"), (36, "If you charge it"), (38, "Share of the total")):
        note(qb, r_, 4, t_)
    sect(qb, 41, 2, "WHAT THIS QUOTE PAYS YOU", 6)
    trow(42, "Hours you estimated", f"=SUM(G{Q0}:G{Q1})", fmt=HRS)
    trow(43, "Your fee for the work, without tax and expenses", "=$F$35-N($F$34)")
    trow(44, "Pay per hour if your estimate holds", '=IF($F$42<=0,"",$F$43/$F$42)', bold=True)
    trow(45, "Lowest price before tax you should accept", f"={MINR}*$F$42+N($F$34)")
    trow(46, "Hours you can spend before you drop under your minimum", f'=IF({MINR}<=0,"",$F$43/{MINR})', fmt=HRS)
    qb.merge_cells("B47:F47")
    v = qb["B47"]; v.value = (f'=IF($F$42<=0,"Add hours to the lines above to check this quote against your minimum rate.",IF({MINR}<=0,"Fill in the Rate Calculator tab to check this quote against your minimum rate.",'
                              f'"This quote pays "&TEXT($F$44,{Q2})&" an hour if the estimate holds. That is "&IF($F$44>={MINR},"at or above","below")&" your minimum of "&TEXT({MINR},{Q2})&"."&IF($F$44>={MINR},""," Raise the price or cut the scope.")))')
    v.font = font(10, True, NAVY); v.alignment = Alignment(vertical="center", wrap_text=True); qb.row_dimensions[47].height = 30
    qb.conditional_formatting.add("F44", FormulaRule(formula=[f'AND(ISNUMBER($F$44),$F$44<{MINR})'], font=red))
    sect(qb, 49, 2, "IF THE WORK TAKES LONGER THAN YOU THINK", 6)
    heads(qb, ["", "", "Extra time", "Hours", "Pay per hour", "Against your minimum"], calc=(4, 5, 6), row=50, h=30)
    qb.cell(50, 1).fill = fill(WHITE); qb.cell(50, 1).border = Border()
    qb.cell(50, 2).value = "Case"; qb.cell(50, 2).alignment = Alignment(horizontal="left", vertical="center", indent=1)
    for i in range(5):
        r = 51 + i
        calc(qb, r, 2, f'=IF(N(C{r})=0,"Exactly as estimated","Takes "&TEXT(N(C{r}),"0%")&" longer")', "@", "left")
        inp(qb, r, 3, Qd["sens"][i], PCT, "right")
        calc(qb, r, 4, f"=$F$42*(1+N(C{r}))", HRS); calc(qb, r, 5, f'=IF(D{r}<=0,"",$F$43/D{r})', MONEY)
        calc(qb, r, 6, f'=IF(OR(E{r}="",{MINR}<=0),"",E{r}-{MINR})', MONEY)
    qb.conditional_formatting.add("F51:F55", CellIsRule(operator="lessThan", formula=["0"], font=red))
    note(qb, 57, 2, "Copy this tab for each new quote: right click the tab name and choose Duplicate (Sheets) or Move or Copy (Excel).")

    # ---------------------------------------------------------------- Raise Planner
    banner(rp, "Raise Planner", "Bring your hourly clients up to your rate, and see what it does to your income.", 12, 1)
    for c, w in zip("ABCDEFGHIJKL", (30, 12, 12, 12, 14, 12, 14, 14, 10, 14, 24, 10)): rp.column_dimensions[c].width = w
    key(rp, "Cream cells are yours to fill in. Leave New rate empty to move a client to your rate in use. Pick Yes under Might leave for clients you could lose.")
    heads(rp, ["Client", "Rate now, an hour", "Hours a month", "New rate (optional)", "Raise from (optional)", "Might leave?", "A month now", "A month after",
               "Raise", "Extra a year", "Where they stand", "Hours counted"], calc=(7, 8, 9, 10, 11, 12), h=44)
    for i in range(R1 - R0 + 1):
        r = R0 + i; row = data["rp"][i] if i < len(data["rp"]) else (None,) * 6
        inp(rp, r, 1, row[0]); inp(rp, r, 2, row[1], MONEY); inp(rp, r, 3, row[2], HRS); inp(rp, r, 4, row[3], MONEY); inp(rp, r, 5, row[4], DATE, "center"); inp(rp, r, 6, row[5], align="center")
        new = f"IF(ISNUMBER(D{r}),D{r},{RATE})"
        calc(rp, r, 7, f'=IF(A{r}="",0,N(B{r})*N(C{r}))', MONEY)
        calc(rp, r, 8, f'=IF(A{r}="",0,{new}*N(C{r}))', MONEY)
        calc(rp, r, 9, f'=IF(OR(A{r}="",N(B{r})<=0),"",{new}/B{r}-1)', PCT, "center")
        calc(rp, r, 10, f"=(H{r}-G{r})*12", MONEY0)
        calc(rp, r, 11, f'=IF(A{r}="","",IF(N(B{r})<=0,"Add the rate now",IF(B{r}<{MINR},"Below your minimum",IF(B{r}<{RATE},"Below your rate","At or above your rate"))))', "@", "left")
        calc(rp, r, 12, f'=IF(A{r}="",0,N(C{r}))', HRS)
    dvy = DataValidation(type="list", formula1='"Yes,No"', allow_blank=True, showErrorMessage=True, error="Pick Yes or No."); rp.add_data_validation(dvy); dvy.add(f"F{R0}:F{R1}")
    rp.conditional_formatting.add(f"K{R0}:K{R1}", CellIsRule(operator="equal", formula=['"Below your minimum"'], font=red))
    rp.conditional_formatting.add(f"K{R0}:K{R1}", CellIsRule(operator="equal", formula=['"At or above your rate"'], font=green))
    rp.freeze_panes = f"B{R0}"
    sect(rp, 27, 1, "WHAT THE RAISE DOES", 7)
    RG, RH, RF, RL, RK = [f"${c}${R0}:${c}${R1}" for c in "GHFLK"]
    sums = [(28, "Income a month now", f"=SUM({RG})", MONEY, False), (29, "Income a month after the raise", f"=SUM({RH})", MONEY, True),
            (30, "Extra in a year", "=($G$29-$G$28)*12", MONEY0, True),
            (31, "Average rate now, an hour", f'=IF(SUM({RL})<=0,"",$G$28/SUM({RL}))', MONEY, False),
            (32, "Average rate after the raise, an hour", f'=IF(SUM({RL})<=0,"",$G$29/SUM({RL}))', MONEY, False),
            (33, "Income a month after the raise if every Might leave client goes", f'=SUM({RH})-SUMIFS({RH},{RF},"Yes")', MONEY, False),
            (34, "That against your income now, a month", "=$G$33-$G$28", MONEY, False),
            (35, "Hours a month you can lose before the raise leaves you worse off", f'=IF(OR(SUM({RL})<=0,$G$29<=$G$28),"",($G$29-$G$28)/($G$29/SUM({RL})))', HRS, False),
            (36, "Clients paying below your minimum rate", f'=COUNTIF({RK},"Below your minimum")', "0", False)]
    for r, lab, f, fmt, b in sums:
        rp.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
        label(rp, r, 1, lab, bold=b); y = calc(rp, r, 7, f, fmt, bold=b)
        if b: y.fill = fill(CREAM)
    rp.conditional_formatting.add("G34", CellIsRule(operator="lessThan", formula=["0"], font=red))
    note(rp, 38, 1, "Tell clients in writing, four to eight weeks ahead. A raise that loses your lowest paying client often still leaves you better off: check row 34.")
    RPO = lambda r: f"'Raise Planner'!$G${r}"

    # ---------------------------------------------------------------- Dashboard
    db.column_dimensions["A"].width = 3
    for c in range(2, 14): db.column_dimensions[L(c)].width = 13.5
    db.column_dimensions["N"].width = 3
    banner(db, "Your Rate at a Glance", None, 14)
    db["B3"] = f'=IF({NAME}="","",{NAME}&"   |   ")&"Amounts in "&{CUR}&"   |   Rate in use "&TEXT({RATE},{Q})&" an hour"'
    def card(r, c, lab, formula, sub, fmt=MONEY0, accent=NAVY, size=20):
        for k in range(3): db.merge_cells(start_row=r + k, start_column=c, end_row=r + k, end_column=c + 2)
        for rr in range(r, r + 3):
            for cc in range(c, c + 3):
                x = db.cell(rr, cc); x.fill = fill(CREAM); x.border = Border(left=Side(style="thick", color=accent) if cc == c else None)
        a = db.cell(r, c, lab); a.font = font(9, True, GREY); a.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        v = db.cell(r + 1, c, formula); v.font = font(size, False, accent, HEAD); v.number_format = fmt; v.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        s = db.cell(r + 2, c, sub); s.font = font(9, color=GREY); s.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        db.row_dimensions[r].height = 20; db.row_dimensions[r + 1].height = 32; db.row_dimensions[r + 2].height = 20
    card(5, 2, "MINIMUM HOURLY RATE", f"={RNDR}", f'="Exact: "&TEXT({MINR},{Q2})&" before rounding"', accent=CORAL)
    card(5, 5, "DAY RATE", f"={RCO(21)}", f'=TEXT(N({RCI(14)}),{QH})&" hours at "&TEXT({RATE},{Q})&" an hour"', accent=NAVY)
    card(5, 8, "REVENUE YOU NEED", f"={RCO(10)}", f'=TEXT({RCO(11)},{Q})&" a month, every month"', accent=TEAL)
    card(5, 11, "BILLABLE HOURS A WEEK", f"={RCO(16)}", f'=TEXT({RCO(15)},{Q})&" a year over "&TEXT({RCO(13)},{Q})&" working days"', fmt=HRS, accent=MUST)
    db.row_dimensions[8].height = 10
    def section(r, c, text, span):
        x = db.cell(r, c, text); x.font = font(13, False, NAVY, HEAD)
        for cc in range(c, c + span): db.cell(r, cc).border = Border(bottom=Side(style="medium", color=NAVY))
        db.row_dimensions[r].height = 24
    def thead(r, c, labels, spans=None):
        cc = c
        for i, lab in enumerate(labels):
            sp = spans[i] if spans else 1
            if sp > 1: db.merge_cells(start_row=r, start_column=cc, end_row=r, end_column=cc + sp - 1)
            x = db.cell(r, cc, lab); x.font = font(9, True, WHITE); x.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            for k2 in range(cc, cc + sp): db.cell(r, k2).fill = fill(TEAL)
            cc += sp
        db.row_dimensions[r].height = 26
    def tcell(r, c, v, fmt=None, span=1, align="right", bold=False, color=INK, bg=None):
        if span > 1: db.merge_cells(start_row=r, start_column=c, end_row=r, end_column=c + span - 1)
        x = db.cell(r, c, v); x.font = font(10, bold, color); x.alignment = Alignment(horizontal=align, vertical="center", indent=1 if align == "left" else 0)
        if fmt: x.number_format = fmt
        for k2 in range(c, c + span):
            db.cell(r, k2).border = bottom
            if bg: db.cell(r, k2).fill = fill(bg)
        db.row_dimensions[r].height = 20
        return x
    section(9, 2, "Where the money you invoice goes", 6); section(9, 9, "In a year", 5)
    thead(10, 2, ["Part", "A year", "A month", "Share"], [3, 1, 1, 1])
    parts = [("Take home pay", f"N({RCI(6)})*12"), ("Savings and pension", f"N({RCI(7)})*12"), ("Tax set aside", RCO(7)), ("Business costs", RCO(8)), ("Safety margin", RCO(9))]
    for i, (lab, f) in enumerate(parts):
        r = 11 + i
        tcell(r, 2, lab, span=3, align="left", bold=True); tcell(r, 5, f"={f}", MONEY0); tcell(r, 6, f"=E{r}/12", MONEY0)
        tcell(r, 7, f"=IF({RCO(10)}<=0,0,E{r}/{RCO(10)})", PCT)
    tcell(16, 2, "Revenue you need", span=3, align="left", bold=True, bg=CREAM); tcell(16, 5, "=SUM(E11:E15)", MONEY0, bold=True, bg=CREAM)
    tcell(16, 6, "=E16/12", MONEY0, bold=True, bg=CREAM); tcell(16, 7, "=SUM(G11:G15)", PCT, bold=True, bg=CREAM)
    ch = BarChart(); ch.type = "bar"; ch.gapWidth = 60
    ch.add_data(Reference(db, min_col=5, min_row=11, max_row=15), titles_from_data=False)
    ch.set_categories(Reference(db, min_col=2, min_row=11, max_row=15))
    ch.series[0].graphicalProperties.solidFill = TEAL; ch.series[0].graphicalProperties.line.solidFill = TEAL
    ch.legend = None; ch.height = 4.6; ch.width = 13.2
    ch.y_axis.majorGridlines = None; ch.x_axis.delete = False; ch.y_axis.delete = True
    ch.x_axis.scaling.orientation = "maxMin"
    ch.dataLabels = DataLabelList(); ch.dataLabels.showVal = True; ch.dataLabels.showSerName = False; ch.dataLabels.showCatName = False
    ch.dataLabels.showLegendKey = False; ch.dataLabels.numFmt = '#,##0'
    db.add_chart(ch, "I10")
    db.row_dimensions[17].height = 10
    section(18, 2, "Your rate card", 6); section(18, 9, "Scenarios", 5)
    thead(19, 2, ["What you sell", "Price"], [4, 2])
    WW = f"MAX(0,52-N({RCI(10)}))"
    card_rows = [("One hour", RATE), ("Half day", f"{RCO(21)}/2"), ("Full day", RCO(21)), ("Full week", RCO(22)),
                 ("Retainer, one day a week, a month", f"{RCO(21)}*1*{WW}/12"), ("Retainer, two days a week, a month", f"{RCO(21)}*2*{WW}/12"),
                 ("Retainer, three days a week, a month", f"{RCO(21)}*3*{WW}/12")]
    for i, (lab, f) in enumerate(card_rows):
        r = 20 + i
        tcell(r, 2, lab, span=4, align="left", bold=True); tcell(r, 6, f"={f}", MONEY0, span=2, bold=True)
    thead(19, 9, ["Plan", "Hourly minimum", "Day rate", "Billable hours a week"], [2, 1, 1, 1]); db.row_dimensions[19].height = 30
    for k in range(4):
        r = 20 + k; c = L(3 + k); nm = f"Scenarios!${c}$5"
        tcell(r, 9, f'={nm}&""', span=2, align="left", bold=True)
        for j, (row, fmt) in enumerate(((24, MONEY0), (25, MONEY0), (22, HRS))):
            tcell(r, 11 + j, f"=Scenarios!${c}${row}" if k == 0 else f'=IF({nm}="","",Scenarios!${c}${row})', fmt)
    db.merge_cells("I25:M26")
    x = db["I25"]; x.value = "Retainers spread your working weeks over twelve equal months. Change the plans on the Scenarios tab."
    x.font = font(9, color=GREY, italic=True); x.alignment = Alignment(wrap_text=True, vertical="top")
    db.row_dimensions[27].height = 10
    section(28, 2, "Health check", 12)
    G = RCO; cur = RCI(18)
    CI, CJ = f"Costs!$I${G0}:$I${G0 + 8}", f"Costs!$J${G0}:$J${G0 + 8}"
    RA = f"'Raise Planner'!$A${R0}:$A${R1}"
    lines = [
        f'=IF({G(15)}<=0,"Rate: fill in the cream cells on the Rate Calculator tab to see your minimum rate.","Rate: to take home "&TEXT(N({RCI(6)}),{Q})&" a month you need at least "&TEXT({G(18)},{Q2})&" an hour. Rounded up that is "&TEXT({G(19)},{Q})&" an hour or "&TEXT({G(19)}*N({RCI(14)}),{Q})&" a day.")',
        f'=IF({G(15)}<=0,"Now: waiting for your time on the Rate Calculator tab.",IF(N({cur})<=0,"Now: type the rate you charge now on the Rate Calculator tab to see how it compares.",IF({cur}>={G(18)},"Now: your current rate of "&TEXT({cur},{Q})&" an hour covers this plan.","Now: your current rate of "&TEXT({cur},{Q})&" an hour is "&TEXT({G(18)}-{cur},{Q2})&" below your minimum. With the same hours it leaves about "&TEXT({G(27)},{Q})&" a month to take home.")))',
        f'="Time: "&TEXT({G(13)},{Q})&" working days and "&TEXT({G(15)},{Q})&" billable hours a year, about "&TEXT({G(16)},{QH})&" billable hours in a working week."&IF({SHAREU}>0.8," Billing more than 80% of your working time is rare when you work alone. Check that share.","")',
        f'=IF(OR({G(8)}<=0,{G(10)}<=0),"Costs: no business costs yet. Add them on the Costs tab, or your rate will come out too low.","Costs: "&TEXT({G(8)},{Q})&" a year, "&TEXT({G(8)}/{G(10)},"0%")&" of the revenue you need. Biggest group: "&INDEX({CI},MATCH(MAX({CJ}),{CJ},0))&".")',
        f'=IF(COUNTA({RA})=0,"Clients: add the clients you bill by the hour on the Raise Planner tab to plan your next raise.","Clients: paying below your minimum rate: "&{RPO(36)}&". Moving everyone to the new rates changes your income by "&TEXT({RPO(30)},{Q})&" a year.")',
    ]
    for i, f in enumerate(lines):
        r = 29 + i
        db.merge_cells(start_row=r, start_column=2, end_row=r, end_column=13)
        x = db.cell(r, 2, f); x.font = font(10); x.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        for c in range(2, 14): db.cell(r, c).border = bottom
        db.row_dimensions[r].height = 22
    n = db.cell(35, 2, "Nothing to type on this page. It updates when you edit the Rate Calculator, Costs, Scenarios and Raise Planner tabs."); n.font = font(9, color=GREY, italic=True)
    db.page_setup.orientation = "portrait"; db.page_setup.fitToWidth = 1; db.page_setup.fitToHeight = 1; db.sheet_properties.pageSetUpPr.fitToPage = True
    db.print_area = "A1:N35"

    # ---------------------------------------------------------------- Start Here
    st.column_dimensions["A"].width = 3; st.column_dimensions["B"].width = 5; st.column_dimensions["C"].width = 108; st.column_dimensions["D"].width = 3
    banner(st, "Freelance Rate Calculator and Quote Builder", "Work out the least you can charge, then price every project against it. Works in Google Sheets and Excel.", 4)
    R = [5]
    def h(text):
        r = R[0]; x = st.cell(r, 2, text); x.font = font(13, False, NAVY, HEAD); st.row_dimensions[r].height = 26
        for c in (2, 3): st.cell(r, c).border = Border(bottom=Side(style="medium", color=NAVY))
        R[0] += 1
    def step(n, text):
        r = R[0]; a = st.cell(r, 2, n); a.font = font(11, True, CORAL if isinstance(n, int) else TEAL); a.alignment = Alignment(horizontal="center", vertical="center")
        b = st.cell(r, 3, text); b.font = font(10); b.alignment = Alignment(wrap_text=True, vertical="center")
        st.row_dimensions[r].height = 14 * (-(-len(text) // 104)) + 10; R[0] += 1
    def gap():
        st.row_dimensions[R[0]].height = 8; R[0] += 1
    h("The idea in one minute")
    step(">", "An employee's salary hides a lot: paid holidays, sick days, a pension, a desk, software, and someone else finding the work. A freelance rate has to pay for all of that out of the hours you can actually bill. This file starts from the pay you want to take home and works backwards to the least you can charge per hour and per day. Then it checks every quote and every client against that number.")
    gap()
    h("Set up in fifteen minutes")
    step(1, "Settings tab: type your business name and currency label, and choose how rates are rounded up (to the nearest 1, 5, 10 or 25).")
    step(2, "Costs tab: list what your business pays for. Type the amount and pick how often you pay it. The file turns every line into a yearly cost.")
    step(3, "Rate Calculator tab: type the pay you want to take home each month, your tax share, your time off, your working week and the share of your time you can bill.")
    step(4, "Read your minimum hourly rate, day rate and the revenue you need in a year. If you want to charge more than the minimum, type it under Rate you will charge.")
    step(5, "Scenarios tab: try up to three other plans side by side. A four day week, more pay, more time off. Type only what changes.")
    step(6, "Quote Builder tab: price a project line by line. The check under the price shows what the quote pays you per hour, and what happens if the work takes longer.")
    step(7, "Raise Planner tab: list the clients you bill by the hour and see who pays below your minimum, and what moving them to your rate adds in a year.")
    gap()
    h("How the numbers are worked out")
    step(">", "Revenue you need = take home pay and savings, plus the tax on them, plus your business costs, plus your safety margin on top of all three.")
    step(">", "Tax to set aside is worked out so that the stated share of your profit covers it. With a 25% share, taking home 3,000 needs 4,000 of profit.")
    step(">", "Working days = (52 weeks minus your weeks off) times your working days a week, minus public holidays and sick days.")
    step(">", "Billable hours = working days times hours a day times the share you can bill. Your minimum rate is the revenue you need divided by those hours.")
    step(">", "Day rate = your rate times your working hours a day, because a day booked by a client is billable from start to finish.")
    step(">", "Take home at a rate runs the same sum backwards: revenue, less the safety margin, less costs, less tax, less savings.")
    gap()
    h("Using it through the year")
    step(">", "Before every quote: build it on the Quote Builder tab and read the line under the price. Never send a quote that pays below your minimum.")
    step(">", "When a cost changes: update the Costs tab. Your rate moves with it.")
    step(">", "Once or twice a year: open the Raise Planner, decide the new rates and tell your clients in writing.")
    step(">", "When life changes: a move, a child, fewer working days. Add it as a scenario first and see the rate it needs.")
    gap()
    h("Clearing the sample data")
    step(1, "The first file arrives filled in for a sample designer so you can see how everything reads. A second, blank file is included if you would rather start clean.")
    step(2, "To clear the sample yourself: select the CREAM cells on the Rate Calculator, Costs, Scenarios, Quote Builder and Raise Planner tabs and press Delete.")
    step(3, "Leave the GREY cells alone. They hold the formulas. If you delete one by accident, copy the same cell from the row above and paste it back.")
    gap()
    h("Opening the file")
    step(">", "Google Sheets: upload the file to Google Drive, open it, then choose File, Save as Google Sheets.")
    step(">", "Excel: open the file directly (Excel 2010 or later, Windows or Mac). If you see Protected View, click Enable Editing.")
    step(">", "Percentages: type them with the percent sign, for example 25%. The cells refuse numbers that are clearly a slip, such as 2500%.")
    gap()
    h("Good to know")
    step(">", "The file holds 40 cost lines, 15 quote lines, 20 clients on the Raise Planner and three scenarios next to your plan.")
    step(">", "This is a planning tool, not tax or financial advice. Tax rules differ by country. Check your tax share with an accountant.")
    step(">", "For personal and single business use. Please do not share or resell the file. Made by Inkwell and Co.")
    st.sheet_view.zoomScale = 110

    for ws in (rc, co, sc, qb, rp, se, st):
        ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    qb.page_setup.orientation = "portrait"
    if os.environ.get("PREVIEW"):
        rc.print_area = "A1:H29"; co.print_area = "A1:K24"; sc.print_area = "A1:G31"; qb.print_area = "A1:H58"; rp.print_area = "A1:K39"
        se.print_area = f"A1:D{S_CAT0 + 8}"; st.print_area = f"A1:D{R[0]}"
        for ws in (rc, co, sc, qb, rp, se, st): ws.page_setup.fitToHeight = 1
        st.page_setup.orientation = "portrait"
    wb.active = 0
    wb.save(out)
    return out

if __name__ == "__main__":
    print("saved", build(sys.argv[1], empty=len(sys.argv) > 2 and sys.argv[2] == "empty"))
