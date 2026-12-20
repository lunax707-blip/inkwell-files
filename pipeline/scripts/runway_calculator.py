# Freelance Savings Runway Calculator workbook (rotation A, eighth spreadsheet).
# Usage: python3 runway_calculator.py out.xlsx [empty]      (PREVIEW=1 adds tight print areas for rendering tabs)
# Or import and call build(out, empty=False, data=None) with a data dict (used by the verify script for stress files).
# Tabs: Start Here, Dashboard, Accounts, Costs, Runway, Goal, Log, Settings.
# Only functions that exist in both Excel and Google Sheets are used. Amounts inside sentences use FIXED(), never TEXT().
import sys, os, datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.chart import LineChart, Reference
from openpyxl.chart.series import SeriesLabel
from openpyxl.utils import get_column_letter as L

NAVY, CREAM, CORAL, MUST, TEAL, SAGE = "2B3A67", "F4E9D8", "D9583B", "E8A33D", "1F6F78", "9DB5A0"
INPUT, CALC, WHITE, LINE, INK, GREY = "FBF5EA", "EEF0F4", "FFFFFF", "D9D3C7", "1E2745", "6B7088"
HEAD, BODY = "Georgia", "Arial"
A0, A1 = 6, 17           # accounts rows (12)
C0, C1 = 6, 45           # cost rows (40)
R0, R1 = 6, 29           # runway months (24)
G0 = 22                  # goal: milestone rows 22 to 28
K0, K1 = 6, 41           # log rows (36)
NM = R1 - R0 + 1
MONEY, MONEY0, DATE, MON, PCT, PCT1, ONE = '#,##0.00', '#,##0', 'd mmm yyyy', 'mmm yyyy', '0%', '0.0%', '0.0'
MONEYZ = '#,##0.00;-#,##0.00;'      # zero shows as an empty cell
D = dt.date
NORMAL_M, LEAN_M = "Normal month", "Lean month"
KINDS = ["Savings", "Current account", "Cash", "Tax pot", "Investments", "Other"]
TYPES = ["Personal", "Business"]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MILES = [1, 2, 3, 6, 9, 12]
TRACKS = ["Your plan", "Your plan, lean spending", "No income", "No income, lean spending"]

def fill(c): return PatternFill("solid", start_color=c, end_color=c)
def font(size=10, bold=False, color=INK, name=BODY, italic=False): return Font(name=name, size=size, bold=bold, color=color, italic=italic)
thin = Side(style="thin", color=LINE)
box = Border(left=thin, right=thin, top=thin, bottom=thin)
bottom = Border(bottom=thin)

# ------------------------------------------------------------------ sample data
def sample():
    S = dict(name="Your Name Studio", currency="USD", report=D(2026, 12, 14), months=6, basis=NORMAL_M, save=400, by=D(2027, 6, 30), warn=3)
    accounts = [("Main savings account", KINDS[0], 14200, "Yes", "The buffer"), ("Business current account", KINDS[1], 3850, "Yes", None),
                ("Personal current account", KINDS[1], 1240, "Yes", None), ("Tax pot", KINDS[3], 5600, "No", "Owed to the tax office, so not mine to spend"),
                ("Cash at home", KINDS[2], 300, None, None), ("Index fund", KINDS[4], 6900, "No", "Long term, I would rather not sell")]
    P, B = TYPES
    costs = [("Rent", P, 1350, None, None, None), ("Electricity, water and heating", P, 160, None, None, None), ("Groceries", P, 520, None, 420, "Cook more, fewer extras"),
             ("Phone and internet", P, 85, None, None, None), ("Transport", P, 140, None, 90, None), ("Health insurance", P, 310, None, None, None),
             ("Eating out and coffee", P, 220, None, 60, None), ("Streaming and apps", P, 38, None, 12, "Keep one"), ("Gym", P, 45, None, 0, "Pause it"),
             ("Clothes and extras", P, 150, None, 40, None), ("Travel and holidays", P, 1800, 12, 0, "A year's travel in one line"),
             ("Gifts", P, 600, 12, 300, None), ("Home insurance", P, 280, 12, None, "Paid once a year"),
             ("Design software", B, 62, None, None, None), ("Cloud storage", B, 12, None, None, None), ("Accounting software", B, 28, None, None, None),
             ("Coworking desk", B, 240, None, 0, "Work from home for a while"), ("Website hosting and domain", B, 216, 12, None, None),
             ("Professional insurance", B, 420, 12, None, None), ("Accountant", B, 900, 12, None, None), ("Courses and books", B, 60, None, 0, None),
             ("Equipment fund", B, 100, None, 0, None), ("Bank fees", B, 14, None, None, None)]
    plan = [(2400, None, "Final invoice, Harbor and Pine"), (1800, None, "Kite Analytics retainer, signed to March"),
            (1800, 450, "Retainer. Car service"), (1800, None, "Retainer, last month"), (None, 1600, "Laptop replacement")]
    bal = [11200, 11950, 12400, 13900, 13100, 14800, 15600, 16900, 16200, 17700, 18900, 19590]
    notes = {4: "Slow month, dipped into savings", 8: "Paid for the new camera"}
    log = [(D(2026, m + 1, 14 if m == 11 else 1), b, notes.get(m)) for m, b in enumerate(bal)]
    return dict(settings=S, accounts=accounts, costs=costs, plan=plan, log=log)

def blank():
    S = dict(name="", currency="USD", report=None, months=None, basis=None, save=None, by=None, warn=None)
    return dict(settings=S, accounts=[], costs=[], plan=[], log=[])

# ------------------------------------------------------------------ workbook
def build(out, empty=False, data=None):
    data = data or (blank() if empty else sample())
    S = data["settings"]
    wb = Workbook()
    wb.properties.title = "Freelance Savings Runway Calculator"; wb.properties.creator = "Inkwell and Co"
    st = wb.active; st.title = "Start Here"
    db = wb.create_sheet("Dashboard"); ac = wb.create_sheet("Accounts"); co = wb.create_sheet("Costs"); rw = wb.create_sheet("Runway")
    go = wb.create_sheet("Goal"); lg = wb.create_sheet("Log"); se = wb.create_sheet("Settings")
    for ws, col in ((st, NAVY), (db, CORAL), (ac, TEAL), (co, MUST), (rw, CORAL), (go, SAGE), (lg, TEAL), (se, "8A8FA3")):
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
        x.alignment = Alignment(horizontal=align, vertical="center")
        return x
    def calc(ws, r, c, v, fmt=MONEY, align="right", bold=False):
        x = ws.cell(r, c, v); x.fill = fill(CALC); x.border = box; x.font = font(10, bold); x.number_format = fmt
        x.alignment = Alignment(horizontal=align, vertical="center", indent=1 if align == "left" else 0)
        return x
    def label(ws, r, c, text, bold=True, h=22):
        a = ws.cell(r, c, text); a.font = font(10, bold); a.alignment = Alignment(vertical="center"); ws.row_dimensions[r].height = h
        return a
    def note(ws, r, c, text):
        n = ws.cell(r, c, text); n.font = font(9, color=GREY, italic=True); n.alignment = Alignment(vertical="center", indent=1)
    def sect(ws, r, c, text, c2=None):
        x = ws.cell(r, c, text); x.font = font(9, True, TEAL); x.alignment = Alignment(vertical="bottom"); ws.row_dimensions[r].height = 24
        for cc in range(c, (c2 or c) + 1): ws.cell(r, cc).border = Border(bottom=Side(style="medium", color=TEAL))
    def side(ws, col, title, rows, h=32, vhead="Amount"):       # a small summary table: label column and value column
        heads(ws, [title, vhead], calc=(col, col + 1), col0=col, h=h)
        ws.cell(5, col).alignment = Alignment(horizontal="left", vertical="center", indent=1)
        for r, lab, f, fmt, b in rows:
            calc(ws, r, col, lab, "@", "left", bold=b); y = calc(ws, r, col + 1, f, fmt, bold=b)
            if b: y.fill = fill(CREAM)
    red = Font(name=BODY, size=10, bold=True, color="A3311A")
    amber = Font(name=BODY, size=10, bold=True, color="9A6A0B")
    green = Font(name=BODY, size=10, bold=False, color="2F5D46")
    def list_dv(ws, rng, items, msg=None):
        dv = DataValidation(type="list", formula1='"%s"' % ",".join(items), allow_blank=True, showErrorMessage=True, error=msg)
        ws.add_data_validation(dv); dv.add(rng)
    def date_dv(ws, rng):
        dv = DataValidation(type="date", operator="greaterThan", formula1="36525", allow_blank=True, showErrorMessage=True,
                            error="Type a date the way your computer writes dates, for example 14/3/2027 or 3/14/2027.")
        ws.add_data_validation(dv); dv.add(rng)
    def num_dv(ws, rng, lo="0", msg="Type a number."):
        dv = DataValidation(type="decimal", operator="greaterThanOrEqual", formula1=lo, allow_blank=True, showErrorMessage=True, error=msg)
        ws.add_data_validation(dv); dv.add(rng)
    def get(seq, i, n): return seq[i] if i < len(seq) else (None,) * n

    # ---------------------------------------------------------------- Settings
    for c, w in zip("ABCD", (3, 40, 30, 120)): se.column_dimensions[c].width = w
    banner(se, "Settings", "Fill this in once. Every other tab reads from here.", 4)
    def srow(r, lab, n_):
        label(se, r, 2, lab); note(se, r, 4, n_)
    sect(se, 4, 2, "YOUR DETAILS", 4)
    srow(5, "Business name", "Shown on the dashboard."); inp(se, 5, 3, S["name"], align="left")
    srow(6, "Currency label", "Text only, for example USD, EUR, GBP, SAR."); inp(se, 6, 3, S["currency"], align="left")
    srow(7, "Report date (optional)", "Leave empty to use today's date. The sample file has a fixed date so it stays readable."); inp(se, 7, 3, S["report"], DATE, "left")
    sect(se, 8, 2, "YOUR SAFETY GOAL", 4)
    srow(9, "Months of costs you want saved", "Your safety goal, for example 3 or 6. Many freelancers aim higher than employees do, because income can stop without notice."); inp(se, 9, 3, S["months"], ONE, "left")
    srow(10, "The goal is based on", "Normal month: the life you live now. Lean month: the cut back version from the Costs tab. Empty means Normal month.")
    inp(se, 10, 3, S["basis"], align="left"); list_dv(se, "C10", [NORMAL_M, LEAN_M], "Pick Normal month or Lean month.")
    srow(11, "What you can save each month", "Optional. The Goal tab shows how many months it takes to get there at this pace."); inp(se, 11, 3, S["save"], MONEY0, "left")
    srow(12, "Date you want to reach the goal by", "Optional. The Goal tab shows what you would need to save each month to make it."); inp(se, 12, 3, S["by"], DATE, "left")
    srow(13, "Warn me below this many months", "The dashboard flags it when your runway with no income drops under this. Empty means 3."); inp(se, 13, 3, S["warn"], ONE, "left")
    date_dv(se, "C7"); date_dv(se, "C12"); num_dv(se, "C9"); num_dv(se, "C11"); num_dv(se, "C13")
    sect(se, 14, 2, "WORKED OUT FOR YOU (PLEASE LEAVE)", 4)
    worked = [
        (15, "Date in use", "=IF(ISNUMBER($C$7),$C$7,TODAY())", DATE, "The report date typed above, or today."),
        (16, "First month of the runway", "=DATE(YEAR($C$15),MONTH($C$15),1)", MON, "The month you are in. It is counted in full."),
        (17, "Goal in months, in use", "=MAX(N($C$9),0)", ONE, None),
        (18, "Goal basis, in use", f'=IF($C$10="{LEAN_M}",2,1)', "0", "1 is Normal month, 2 is Lean month."),
        (19, "Saving each month, in use", "=MAX(N($C$11),0)", MONEY0, None),
        (20, "Warning level in months, in use", "=IF(ISNUMBER($C$13),MAX($C$13,0),3)", ONE, None),
        (21, "Savings you can count on", f"=Accounts!$J$6", MONEY, "From the Accounts tab."),
        (22, "A normal month costs", "=Costs!$M$8", MONEY, "From the Costs tab."),
        (23, "A lean month costs", "=Costs!$M$11", MONEY, "From the Costs tab."),
        (24, "One month, as used for the goal", "=IF($C$18=2,$C$23,$C$22)", MONEY, None),
        (25, "Runway with no income, normal spending", "=IF($C$22>0,MAX($C$21,0)/$C$22,0)", ONE, "In months: the savings you can count on divided by a normal month."),
        (26, "Runway with no income, lean spending", "=IF($C$23>0,MAX($C$21,0)/$C$23,0)", ONE, "In months: the same savings divided by a lean month."),
    ]
    for r, lab, f, fmt, n_ in worked:
        label(se, r, 2, lab); calc(se, r, 3, f, fmt, "left", bold=r in (25, 26))
        if n_: note(se, r, 4, n_)
    SX = lambda r: f"Settings!$C${r}"
    NAME, CUR, NOW, FIRST, GM, SAVE, WARN, START, NORMAL, LEAN, BASE, RN, RL = [SX(r) for r in (5, 6, 15, 16, 17, 19, 20, 21, 22, 23, 24, 25, 26)]

    # ---------------------------------------------------------------- Accounts
    banner(ac, "Accounts", "Every place you keep money, and whether you would really spend it to get through a slow stretch.", 10, 1)
    key(ac, "Cream cells are yours to fill in. Grey cells work themselves out. An account is counted once it has a balance, unless you pick No under Count it?")
    for c, w in zip("ABCDEFGHIJ", (30, 18, 15, 11, 44, 9, 15, 3, 34, 15)): ac.column_dimensions[c].width = w
    heads(ac, ["Account or place", "Kind", "Balance today", "Count it?", "Note", "Counts", "Counted amount"], calc=(6, 7), h=32)
    for i in range(A1 - A0 + 1):
        r = A0 + i; row = get(data["accounts"], i, 5)
        inp(ac, r, 1, row[0]); inp(ac, r, 2, row[1], align="center"); inp(ac, r, 3, row[2], MONEY); inp(ac, r, 4, row[3], align="center"); inp(ac, r, 5, row[4])
        calc(ac, r, 6, f'=IF(ISNUMBER(C{r}),IF(D{r}="No",0,1),0)', '0;;', "center")
        calc(ac, r, 7, f"=IF(F{r}=1,C{r},0)", MONEYZ)
        ac.row_dimensions[r].height = 20
    list_dv(ac, f"B{A0}:B{A1}", KINDS); list_dv(ac, f"D{A0}:D{A1}", ["Yes", "No"], "Pick Yes or No.")
    num_dv(ac, f"C{A0}:C{A1}", "-1000000000")
    side(ac, 9, "Your savings today", [
        (6, "Savings you can count on", f"=ROUND(SUM(G{A0}:G{A1}),2)", MONEY, True),
        (7, "Not counted", f"=ROUND(SUM(C{A0}:C{A1})-J6,2)", MONEY, False),
        (8, "All balances", f"=ROUND(SUM(C{A0}:C{A1}),2)", MONEY, False),
        (9, "Accounts counted", f"=SUM(F{A0}:F{A1})", "0", False)])
    for i, t in enumerate(("Pick No for money that is not really yours to", "spend: a tax pot, a deposit you hold for a client,", "savings promised to something else.",
                           "An overdraft or a card balance you must clear", "can go in as a minus amount.")):
        note(ac, 11 + i, 9, t)
    ac.freeze_panes = f"A{A0}"

    # ---------------------------------------------------------------- Costs
    banner(co, "Costs", "What one month of your life and business costs: the normal version, and the lean version you could fall back on.", 13, 1)
    key(co, "A cost is counted once it has an amount. Paid every: 1 for monthly, 3 for quarterly, 12 for yearly. Empty means monthly. Lean amount: what it would be if you cut back. Empty means no change, 0 means you would stop it.")
    for c, w in zip("ABCDEFGHIJKLM", (32, 12, 13, 11, 13, 36, 7, 13, 13, 13, 3, 36, 15)): co.column_dimensions[c].width = w
    heads(co, ["Cost", "Type", "Amount", "Paid every (months)", "Lean amount", "Note", "Type no.", "Normal, a month", "Lean, a month", "Cut in a lean month"], calc=(7, 8, 9, 10), h=44)
    for i in range(C1 - C0 + 1):
        r = C0 + i; row = get(data["costs"], i, 6)
        inp(co, r, 1, row[0]); inp(co, r, 2, row[1], align="center"); inp(co, r, 3, row[2], MONEY); inp(co, r, 4, row[3], "0", "center"); inp(co, r, 5, row[4], MONEY); inp(co, r, 6, row[5])
        k = f"IF(AND(ISNUMBER(D{r}),D{r}>=1),D{r},1)"
        calc(co, r, 7, f'=IF(ISNUMBER(C{r}),IF(B{r}="{TYPES[1]}",2,1),0)', '0;;', "center")
        calc(co, r, 8, f'=IF(G{r}>0,ROUND(C{r}/{k},2),"")', MONEY)
        calc(co, r, 9, f'=IF(G{r}>0,ROUND(IF(ISNUMBER(E{r}),E{r},C{r})/{k},2),"")', MONEY)
        calc(co, r, 10, f'=IF(G{r}>0,ROUND(H{r}-I{r},2),"")', MONEYZ)
    list_dv(co, f"B{C0}:B{C1}", TYPES, "Pick Personal or Business."); num_dv(co, f"C{C0}:C{C1}"); num_dv(co, f"D{C0}:D{C1}", "1", "Type how many months pass between payments: 1, 3, 12."); num_dv(co, f"E{C0}:E{C1}")
    CG, CH, CI = [f"${c}${C0}:${c}${C1}" for c in "GHI"]
    side(co, 12, "One month", [
        (6, "Normal month: personal", f"=ROUND(SUMIFS({CH},{CG},1),2)", MONEY, False),
        (7, "Normal month: business", f"=ROUND(SUMIFS({CH},{CG},2),2)", MONEY, False),
        (8, "A normal month costs", "=ROUND(M6+M7,2)", MONEY, True),
        (9, "Lean month: personal", f"=ROUND(SUMIFS({CI},{CG},1),2)", MONEY, False),
        (10, "Lean month: business", f"=ROUND(SUMIFS({CI},{CG},2),2)", MONEY, False),
        (11, "A lean month costs", "=ROUND(M9+M10,2)", MONEY, True),
        (12, "Going lean saves each month", "=ROUND(M8-M11,2)", MONEY, True),
        (13, "That is this share of a normal month", "=IF(M8>0,M12/M8,0)", PCT1, False),
        (14, "Costs listed", f'=COUNTIF({CG},">"&0)', "0", False)])
    for i, t in enumerate(("List what really leaves your accounts, not what", "you wish it were. Bank statements for the last", "three months are the quickest source.",
                           "Do not list tax here if you keep a separate tax", "pot and left it out on the Accounts tab.")):
        note(co, 16 + i, 12, t)
    co.freeze_panes = f"B{C0}"

    # ---------------------------------------------------------------- Runway
    banner(rw, "Runway", "The next 24 months, month by month: what happens to your savings in four versions of the future.", 18)
    key(rw, "Type only income you can count on (signed work, retainers, invoices already sent) and one off costs you know are coming. The month you are in is counted in full. The four narrow columns mark the months each version covers.", col=2)
    for c, w in zip("ABCDEFGHIJKLMNOPQR", (3, 7, 11, 14, 13, 40, 14, 14, 14, 14, 24, 10, 10, 10, 10, 3, 38, 22)): rw.column_dimensions[c].width = w
    heads(rw, ["Month no.", "Month", "Income you can count on", "One off costs", "Note", "Your plan", "Your plan, lean spending", "No income", "No income, lean spending",
               "Your plan is", "Plan", "Plan, lean", "No income", "No income, lean"], calc=(2, 3, 7, 8, 9, 10, 11, 12, 13, 14, 15), col0=2, h=48)
    for i in range(NM):
        r = R0 + i; row = get(data["plan"], i, 3)
        calc(rw, r, 2, i + 1, "0", "center"); calc(rw, r, 3, f"=DATE(YEAR({FIRST}),MONTH({FIRST})+{i},1)", MON, "center")
        inp(rw, r, 4, row[0], MONEY0); inp(rw, r, 5, row[1], MONEY0); inp(rw, r, 6, row[2])
        for c, inc, cost in ((7, f"+N(D{r})", NORMAL), (8, f"+N(D{r})", LEAN), (9, "", NORMAL), (10, "", LEAN)):
            prev = START if i == 0 else f"{L(c)}{r - 1}"
            calc(rw, r, c, f"=ROUND({prev}{inc}-{cost}-N(E{r}),2)", MONEY0, bold=c == 7)
            f = f"IF({L(c)}{r}>=0,1,0)" if i == 0 else f"IF(AND({L(c + 5)}{r - 1}=1,{L(c)}{r}>=0),1,0)"
            x = calc(rw, r, c + 5, "=" + f, '0;;', "center"); x.font = font(8, color=GREY)
        calc(rw, r, 11, f'=IF(AND({START}=0,{NORMAL}=0),"",IF(G{r}<0,"Out of money",IF(G{r}<{WARN}*{NORMAL},"Below your warning level","OK")))', "@", "left")
        rw.row_dimensions[r].height = 20
    num_dv(rw, f"D{R0}:E{R1}")
    rw.conditional_formatting.add(f"G{R0}:J{R1}", FormulaRule(formula=[f"G{R0}<0"], font=red))
    KK = f"K{R0}:K{R1}"
    rw.conditional_formatting.add(KK, FormulaRule(formula=[f'$K{R0}="Out of money"'], font=red))
    rw.conditional_formatting.add(KK, FormulaRule(formula=[f'LEFT($K{R0},5)="Below"'], font=amber))
    rw.conditional_formatting.add(KK, FormulaRule(formula=[f'$K{R0}="OK"'], font=green))
    side(rw, 17, "The 24 months in short", [
        (6, "Savings you can count on today", f"={START}", MONEY0, False),
        (7, "A normal month costs", f"={NORMAL}", MONEY0, False),
        (8, "A lean month costs", f"={LEAN}", MONEY0, False),
        (9, "Income you count on, 24 months", f"=ROUND(SUM(D{R0}:D{R1}),2)", MONEY0, False),
        (10, "One off costs, 24 months", f"=ROUND(SUM(E{R0}:E{R1}),2)", MONEY0, False),
        (11, "Months covered: your plan", f"=SUM(L{R0}:L{R1})", "0", True),
        (12, "Months covered: plan, lean spending", f"=SUM(M{R0}:M{R1})", "0", False),
        (13, "Months covered: no income", f"=SUM(N{R0}:N{R1})", "0", False),
        (14, "Months covered: no income, lean", f"=SUM(O{R0}:O{R1})", "0", False),
        (15, "Lowest point of your plan", f"=MIN(G{R0}:G{R1})", MONEY0, False),
        (16, "Your plan runs out in", f'=IF(AND({START}=0,{NORMAL}=0),"",IF(R11>={NM},"Not in these 24 months",INDEX(C{R0}:C{R1},R11+1)))', MON, True)], vhead="Value")
    for r in range(6, 17): rw.cell(r, 18).alignment = Alignment(horizontal="right", vertical="center")
    for i, t in enumerate(("Each column shows your savings at the end of the month.", "A minus number is the gap you would have to fill.", "Your plan: the income you typed, normal spending.",
                           "No income: nothing comes in at all, the worst case.", "Lean spending: the cut back month from the Costs tab.",
                           "Months covered: full months before the balance drops", "below zero. One off costs count too, so it can be lower", "than the runway on the dashboard. This is a projection", "from your own figures, not a promise and not advice.")):
        note(rw, 18 + i, 17, t)
    rw.freeze_panes = f"D{R0}"
    RW = lambda r: f"Runway!$R${r}"

    # ---------------------------------------------------------------- Goal
    banner(go, "Goal", "Your safety goal in money, how far along you are, and two ways to get there.", 7)
    key(go, "Nothing to type here. The goal, your saving pace and your date come from the Settings tab.", col=2)
    for c, w in zip("ABCDEFG", (3, 44, 18, 14, 16, 18, 3)): go.column_dimensions[c].width = w
    def grow(r, lab, f, fmt, bold=False, cream=False):
        calc(go, r, 2, lab, "@", "left", bold=bold); y = calc(go, r, 3, f, fmt, bold=bold); go.row_dimensions[r].height = 22
        if cream: y.fill = fill(CREAM)
    sect(go, 5, 2, "WHERE YOU STAND", 3)
    grow(6, "Months of costs you want saved", f"={GM}", ONE)
    grow(7, "One month, as used for the goal", f"={BASE}", MONEY)
    grow(8, "Your safety goal", "=ROUND(C6*C7,2)", MONEY, True, True)
    grow(9, "Savings you can count on today", f"={START}", MONEY)
    grow(10, "Still to save", "=MAX(ROUND(C8-C9,2),0)", MONEY, True, True)
    grow(11, "Share of the goal reached", "=IF(C8>0,MIN(MAX(C9,0)/C8,1),0)", PCT1, True)
    sect(go, 12, 2, "IF YOU SAVE THE SAME AMOUNT EVERY MONTH", 3)
    grow(13, "You save each month", f"={SAVE}", MONEY)
    grow(14, "Months until the goal", '=IF(C10<=0,0,IF(C13>0,ROUNDUP(ROUND(C10/C13,6),0),""))', "0", True, True)
    grow(15, "Goal reached in", f'=IF(ISNUMBER(C14),DATE(YEAR({NOW}),MONTH({NOW})+C14,1),"")', MON)
    sect(go, 16, 2, "IF YOU WANT IT BY A DATE", 3)
    grow(17, "Your date", '=IF(ISNUMBER(Settings!$C$12),Settings!$C$12,"")', DATE)
    grow(18, "Months left until then", f'=IF(ISNUMBER(C17),MAX((YEAR(C17)-YEAR({NOW}))*12+MONTH(C17)-MONTH({NOW}),0),"")', "0")
    grow(19, "To save each month", '=IF(ISNUMBER(C18),IF(C10<=0,0,IF(C18>0,ROUND(C10/C18,2),C10)),"")', MONEY, True, True)
    sect(go, 20, 2, "MILESTONES ON THE WAY", 6)
    heads(go, ["Milestone", "Amount", "Reached?", "Still to go", "Months at your saving pace"], calc=(2, 3, 4, 5, 6), row=21, h=32, col0=2)
    go.cell(21, 2).alignment = Alignment(horizontal="left", vertical="center", indent=1)
    for i in range(7):
        r = G0 + i
        if i < 6:
            calc(go, r, 2, "1 month of costs" if MILES[i] == 1 else "%d months of costs" % MILES[i], "@", "left"); calc(go, r, 3, f"=ROUND({MILES[i]}*$C$7,2)", MONEY0)
        else:
            calc(go, r, 2, "Your safety goal", "@", "left", bold=True); calc(go, r, 3, "=$C$8", MONEY0, bold=True)
        calc(go, r, 4, f'=IF(C{r}<=0,"",IF($C$9>=C{r},"Reached","Not yet"))', "@", "center")
        calc(go, r, 5, f"=MAX(ROUND(C{r}-$C$9,2),0)", MONEY0)
        calc(go, r, 6, f'=IF(E{r}<=0,0,IF($C$13>0,ROUNDUP(ROUND(E{r}/$C$13,6),0),""))', "0", "center")
        go.row_dimensions[r].height = 20
    go.conditional_formatting.add(f"D{G0}:D{G0 + 6}", FormulaRule(formula=[f'$D{G0}="Reached"'], font=Font(name=BODY, size=10, bold=True, color="2F5D46")))
    for i, t in enumerate(("Months until the goal assumes your costs stay the same and nothing is taken out on the way.",
                           "If the goal is based on a lean month, the milestones are counted in lean months too.")):
        note(go, 30 + i, 2, t)
    GO = lambda r: f"Goal!$C${r}"

    # ---------------------------------------------------------------- Log
    banner(lg, "Log", "A check in once a month, so you can see your savings move over the year.", 9, 1)
    key(lg, "Once a month, type the date and the Savings you can count on figure from the Accounts tab. Fill the rows from the top down.")
    for c, w in zip("ABCDEFGHI", (13, 17, 40, 15, 13, 8, 3, 34, 15)): lg.column_dimensions[c].width = w
    heads(lg, ["Date", "Savings you can count on", "Note", "Change since the row above", "Months of runway", "Row key"], calc=(4, 5, 6), h=44)
    for i in range(K1 - K0 + 1):
        r = K0 + i; row = get(data["log"], i, 3)
        inp(lg, r, 1, row[0], DATE, "center"); inp(lg, r, 2, row[1], MONEY); inp(lg, r, 3, row[2])
        calc(lg, r, 4, f'=IF(AND(ISNUMBER(B{r}),ISNUMBER(B{r - 1})),ROUND(B{r}-B{r - 1},2),"")', '#,##0.00;-#,##0.00;0.00')
        calc(lg, r, 5, f'=IF(AND(ISNUMBER(B{r}),{NORMAL}>0),B{r}/{NORMAL},"")', ONE, "center")
        x = calc(lg, r, 6, f"=IF(ISNUMBER(B{r}),ROW(),0)", '0;;', "center"); x.font = font(8, color=GREY)
    date_dv(lg, f"A{K0}:A{K1}"); num_dv(lg, f"B{K0}:B{K1}", "-1000000000")
    lg.conditional_formatting.add(f"D{K0}:D{K1}", FormulaRule(formula=[f"AND(ISNUMBER($D{K0}),$D{K0}<0)"], font=red))
    LB, LF, LA = f"$B${K0}:$B${K1}", f"$F${K0}:$F${K1}", f"$A${K0}:$A${K1}"
    nrows = K1 - K0 + 1; last = f"MAX({LF})-{K0 - 1}"
    side(lg, 8, "Your check ins", [
        (6, "Check ins logged", f"=COUNT({LB})", "0", False),
        (7, "First logged", f'=IF(I6>0,INDEX({LB},SMALL({LF},{nrows}-I6+1)-{K0 - 1}),"")', MONEY, False),
        (8, "Latest logged", f'=IF(I6>0,INDEX({LB},{last}),"")', MONEY, True),
        (9, "Change since the first", '=IF(I6>0,ROUND(I8-I7,2),"")', MONEY, True),
        (10, "Highest logged", f'=IF(I6>0,MAX({LB}),"")', MONEY, False),
        (11, "Date of the latest check in", f'=IF(I6>0,IF(ISNUMBER(INDEX({LA},{last})),INDEX({LA},{last}),""),"")', DATE, False),
        (12, "On the Accounts tab now", f"={START}", MONEY, False)], vhead="Value")
    for i, t in enumerate(("Months of runway uses today's normal month from", "the Costs tab, so older rows shift a little when", "your costs change.")):
        note(lg, 14 + i, 8, t)
    lg.freeze_panes = f"A{K0}"

    # ---------------------------------------------------------------- Dashboard
    db.column_dimensions["A"].width = 3
    for c in range(2, 14): db.column_dimensions[L(c)].width = 13.5
    db.column_dimensions["N"].width = 3
    banner(db, "Your Runway at a Glance", None, 14)
    def Q(x): return f"FIXED(ROUND({x},0)+0,0)"
    def P1_(x): return f'ROUND(({x})*100,1)&"%"'
    def M1(x): return f'ROUND({x},1)&""'
    db["B3"] = f'=IF({NAME}="","",{NAME}&"   |   ")&"Amounts in "&{CUR}'
    def card(r, c, lab, formula, sub, fmt=MONEY0, accent=NAVY, size=20):
        for k in range(3): db.merge_cells(start_row=r + k, start_column=c, end_row=r + k, end_column=c + 2)
        for rr in range(r, r + 3):
            for cc in range(c, c + 3):
                x = db.cell(rr, cc); x.fill = fill(CREAM); x.border = Border(left=Side(style="thick", color=accent) if cc == c else None)
        a = db.cell(r, c, lab); a.font = font(9, True, GREY); a.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        v = db.cell(r + 1, c, formula); v.font = font(size, False, accent, HEAD); v.number_format = fmt; v.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        s = db.cell(r + 2, c, sub); s.font = font(9, color=GREY); s.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        db.row_dimensions[r].height = 20; db.row_dimensions[r + 1].height = 32; db.row_dimensions[r + 2].height = 20
    card(5, 2, "RUNWAY WITH NO INCOME", f"={RN}", f'="On lean spending: "&{M1(RL)}&" months"', fmt='0.0 "months"', accent=CORAL)
    card(5, 5, "SAVINGS YOU CAN COUNT ON", f"={START}", '="Accounts counted: "&Accounts!$J$9', accent=NAVY)
    card(5, 8, "A NORMAL MONTH COSTS", f"={NORMAL}", f'="A lean month: "&{Q(LEAN)}', accent=TEAL)
    card(5, 11, "SAFETY GOAL REACHED", f"={GO(11)}", f'=IF({GO(8)}>0,"Goal: "&{Q(GO(8))},"Set your goal on the Settings tab")', fmt=PCT, accent=MUST)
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
    def tcell(r, c, v, fmt=None, span=1, align="right", bold=False, color=INK):
        if span > 1: db.merge_cells(start_row=r, start_column=c, end_row=r, end_column=c + span - 1)
        x = db.cell(r, c, v); x.font = font(10, bold, color); x.alignment = Alignment(horizontal=align, vertical="center", indent=1 if align == "left" else 0)
        if fmt: x.number_format = fmt
        for k2 in range(c, c + span): db.cell(r, k2).border = bottom
        db.row_dimensions[r].height = 20
        return x
    section(9, 2, "Your savings over the next 24 months, down to zero", 6); section(9, 9, "Four ways it could go", 5)
    ch = LineChart()
    for j, (col, nm) in enumerate(((NAVY, TRACKS[0]), (TEAL, "Plan, lean"), (CORAL, TRACKS[2]), (MUST, "No income, lean"))):
        ch.add_data(Reference(rw, min_col=7 + j, min_row=R0, max_row=R1), titles_from_data=False)
        s_ = ch.series[j]; s_.tx = SeriesLabel(v=nm); s_.smooth = False; s_.marker.symbol = "none"
        s_.graphicalProperties.line.solidFill = col; s_.graphicalProperties.line.width = 28000 if j == 0 else 19000
    ch.set_categories(Reference(rw, min_col=2, min_row=R0, max_row=R1))
    ch.legend.position = "b"; ch.height = 10.2; ch.width = 15.6
    ch.y_axis.majorGridlines = None; ch.x_axis.delete = False; ch.y_axis.delete = False; ch.y_axis.numFmt = '#,##0'
    ch.x_axis.tickLblPos = "low"; ch.y_axis.scaling.min = 0
    db.add_chart(ch, "B10")
    thead(10, 9, ["", "Months covered", "After 6 months", "After 12 months"], [2, 1, 1, 1])
    for k in range(4):
        r = 11 + k
        tcell(r, 9, TRACKS[k], span=2, align="left", bold=k == 0)
        tcell(r, 11, f'=IF(AND({START}=0,{NORMAL}=0),"",IF({RW(11 + k)}>={NM},"24 or more",{RW(11 + k)}))', "0", align="center", bold=k == 0)
        tcell(r, 12, f"=Runway!${L(7 + k)}${R0 + 5}", MONEY0); tcell(r, 13, f"=Runway!${L(7 + k)}${R0 + 11}", MONEY0)
    db.conditional_formatting.add("L11:M14", FormulaRule(formula=["L11<0"], font=red))
    db.row_dimensions[15].height = 10
    section(16, 9, "Your safety goal", 5)
    goal_rows = [("Goal, in months of costs", GO(6), ONE, False), ("Goal, in money", GO(8), MONEY0, True), ("Still to save", GO(10), MONEY0, True),
                 ("You save each month", GO(13), MONEY0, False), ("Months until the goal at that pace", GO(14), "0", False),
                 ("Each month to make your date", GO(19), MONEY0, False), ("Your plan runs out in", RW(16), MON, True)]
    for i, (lab, src, fmt, b) in enumerate(goal_rows):
        r = 17 + i
        tcell(r, 9, lab, span=3, align="left", bold=b); tcell(r, 12, f"={src}", fmt, span=2, bold=b)
    db.row_dimensions[24].height = 10; db.row_dimensions[25].height = 10
    section(26, 2, "Health check", 12)
    mname = "CHOOSE(MONTH(%s),%s)&\" \"&YEAR(%s)" % (RW(16), ",".join('"%s"' % m for m in MONTHS), RW(16))
    nodata = f"OR({NORMAL}<=0,{START}<=0)"
    lines = [
        f'=IF({NORMAL}<=0,"Runway: add your monthly costs on the Costs tab to see how long your savings last.",IF({START}<=0,"Runway: add your balances on the Accounts tab to see how long your savings last.",'
        f'"Runway: with no income at all, your savings cover "&{M1(RN)}&" months of normal spending, or "&{M1(RL)}&" months of lean spending."))',
        f'=IF({nodata},"Warning level: not checked yet.",IF({RN}<{WARN},"Warning level: you are below the "&{M1(WARN)}&" months you set. Time to line up work or switch to lean spending.",'
        f'"Warning level: you are above the "&{M1(WARN)}&" months you set."))',
        f'=IF({nodata},"Plan: not worked out yet.",IF({RW(11)}>={NM},"Plan: with the income you count on, your money lasts the full 24 months. Lowest point: "&{Q(RW(15))}&".",'
        f'"Plan: with the income you count on, your money runs out in "&{mname}&". Months covered: "&{RW(11)}&"."))',
        f'=IF({NORMAL}<=0,"Going lean: not worked out yet.",IF(Costs!$M$12<=0.005,"Going lean: no lean amounts typed yet. Add them on the Costs tab to see what cutting back would buy you.",'
        f'"Going lean: a lean month costs "&{Q("Costs!$M$12")}&" less than a normal one. With no income that adds "&{M1(RL + "-" + RN)}&" months."))',
        f'=IF({GO(8)}<=0,"Goal: not set yet. Type the months of costs you want saved on the Settings tab.",IF({GO(10)}<=0,"Goal: reached. You hold "&{M1(GO(6))}&" months of costs or more.",'
        f'"Goal: "&{M1(GO(6))}&" months of costs is "&{Q(GO(8))}&". You have "&{P1_(GO(11))}&" of it, with "&{Q(GO(10))}&" still to save."))',
        f'=IF({GO(8)}<=0,"Saving: set a goal first.",IF({GO(10)}<=0,"Saving: nothing more is needed for the goal.",IF({GO(13)}<=0,"Saving: type what you can save each month on the Settings tab to see when you get there.",'
        f'"Saving: at "&{Q(GO(13))}&" a month you reach the goal in "&{GO(14)}&" months.")))',
        f'=IF(Log!$I$6=0,"Check ins: none yet. Once a month, type your savings on the Log tab.","Check ins: "&Log!$I$6&" logged. Since the first one your savings changed by "&{Q("Log!$I$9")}&".")',
    ]
    for i, f in enumerate(lines):
        r = 27 + i
        db.merge_cells(start_row=r, start_column=2, end_row=r, end_column=13)
        x = db.cell(r, 2, f); x.font = font(10); x.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        for c in range(2, 14): db.cell(r, c).border = bottom
        db.row_dimensions[r].height = 22
    db.conditional_formatting.add("B28", FormulaRule(formula=['LEFT($B$28,28)="Warning level: you are below"'], font=red))
    n = db.cell(35, 2, "Nothing to type on this page. Every figure is a projection from the numbers you typed, not a promise and not financial advice."); n.font = font(9, color=GREY, italic=True)
    db.page_setup.orientation = "portrait"; db.page_setup.fitToWidth = 1; db.page_setup.fitToHeight = 1; db.sheet_properties.pageSetUpPr.fitToPage = True
    db.print_area = "A1:N35"

    # ---------------------------------------------------------------- Start Here
    st.column_dimensions["A"].width = 3; st.column_dimensions["B"].width = 5; st.column_dimensions["C"].width = 108; st.column_dimensions["D"].width = 3
    banner(st, "Freelance Savings Runway Calculator", "Know how many months your savings would carry you if the work stopped, and what to do about it. Works in Google Sheets and Excel.", 4)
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
    step(">", "Runway is the number of months you could keep paying for your life and your business if no new money came in. An employee gets notice. A freelancer finds out when a client goes quiet. This file turns a vague worry into one number, shows what the next 24 months look like with the work you already have, and tells you how far you are from the safety goal you choose.")
    gap()
    h("Set up in twenty minutes")
    step(1, "Settings tab: type your business name and currency label. Type how many months of costs you want saved, for example 6.")
    step(2, "Accounts tab: list every place you keep money and today's balance. Pick No under Count it? for money you would not spend in a slow stretch, such as your tax pot.")
    step(3, "Costs tab: list what a month costs you, personal and business. For a cost paid once a year, type the yearly amount and 12 under Paid every.")
    step(4, "Still on the Costs tab: in the Lean amount column, type what each cost would be if you had to cut back. Leave it empty where nothing would change. Type 0 where you would stop paying.")
    step(5, "Runway tab: type the income you can count on in the months it will arrive, and any one off costs you know are coming.")
    step(6, "Open the Dashboard.")
    gap()
    h("The habit: once a month")
    step(">", "Update the balances on the Accounts tab. Then copy the Savings you can count on figure into the next row of the Log tab, with the date.")
    step(">", "Runway tab: the first row is always the month you are in, so last month's row drops away by itself. Move your typed income, one off costs and notes up one row so they stay with their month, and add anything new.")
    step(">", "Read the health check on the Dashboard. It says in plain sentences where you stand.")
    gap()
    h("How to read the four versions")
    step(">", "Your plan: the income you typed on the Runway tab, with normal spending. This is the most likely path if nothing new is signed.")
    step(">", "Your plan, lean spending: the same income, with the lean month from the Costs tab.")
    step(">", "No income: nothing comes in at all. This is the classic runway number and the one to know by heart.")
    step(">", "No income, lean spending: the worst case with your belt tightened. This is how long you could really hold out.")
    gap()
    h("What each tab gives you")
    step(">", "Dashboard: runway in months, savings you can count on, the cost of a normal and a lean month, progress to your goal, a chart of the next 24 months and a health check.")
    step(">", "Accounts: your balances, and which of them count.")
    step(">", "Costs: up to 40 costs, monthly, quarterly or yearly, each with a lean version, split into personal and business.")
    step(">", "Runway: 24 months, with your savings at the end of each month in four versions, and the month the money would run out.")
    step(">", "Goal: your safety goal in money, what is still missing, how long it takes at your saving pace, what it takes to make your date, and milestones on the way.")
    step(">", "Log: 36 monthly check ins with the change from the row above and the runway on that day.")
    gap()
    h("Clearing the sample data")
    step(1, "The first file arrives filled in for a sample designer so you can see how everything reads. A second, blank file is included if you would rather start clean.")
    step(2, "To clear the sample yourself: select the CREAM cells on the Accounts, Costs, Runway and Log tabs and press Delete. Then put your own details on the Settings tab and empty the Report date.")
    step(3, "Leave the GREY cells alone. They hold the formulas. If you delete one by accident, copy the same cell from the row above and paste it back.")
    gap()
    h("Opening the file")
    step(">", "Google Sheets: upload the file to Google Drive, open it, then choose File, Save as Google Sheets.")
    step(">", "Excel: open the file directly (Excel 2010 or later, Windows or Mac). If you see Protected View, click Enable Editing.")
    step(">", "Dates: type them the way your computer writes dates.")
    gap()
    h("Good to know")
    step(">", "This is a planning tool, not financial advice. Every figure is a projection worked out from the numbers you type. It assumes your costs stay as listed and does not know about interest, price rises or tax bills you have not typed in.")
    step(">", "The file holds 12 accounts, 40 costs, 24 months of runway and 36 check ins.")
    step(">", "The names and amounts in the sample are invented. For personal and single business use. Please do not share or resell the file. Made by Inkwell and Co.")
    st.sheet_view.zoomScale = 110

    for ws in (ac, co, rw, go, lg, se, st):
        ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    if os.environ.get("PREVIEW"):
        ac.print_area = "A1:J18"; co.print_area = "A1:M30"; rw.print_area = "A1:R30"; go.print_area = "A1:G32"; lg.print_area = "A1:I24"; se.print_area = "A1:D27"; st.print_area = f"A1:D{R[0]}"
        for ws in (ac, co, rw, go, lg, se, st): ws.page_setup.fitToHeight = 1
        st.page_setup.orientation = "portrait"; go.page_setup.orientation = "portrait"
    wb.active = 0
    wb.save(out)
    return out

if __name__ == "__main__":
    print("saved", build(sys.argv[1], empty=len(sys.argv) > 2 and sys.argv[2] == "empty"))
