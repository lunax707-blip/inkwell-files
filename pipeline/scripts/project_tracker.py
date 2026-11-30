# Freelance Project Profit Tracker workbook (rotation A, third spreadsheet).
# Usage: python3 project_tracker.py out.xlsx [empty]      (PREVIEW=1 adds tight print areas for rendering tabs)
# Or import and call build(out, empty=False, data=None) with a data dict (used by the verify script for stress files).
# Tabs: Start Here, Dashboard, Projects, Time Log, Clients, Time Review, Settings.
# Only functions that exist in both Excel and Google Sheets are used.
import sys, os, datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter as L

NAVY, CREAM, CORAL, MUST, TEAL, SAGE = "2B3A67", "F4E9D8", "D9583B", "E8A33D", "1F6F78", "9DB5A0"
INPUT, CALC, WHITE, LINE, INK, GREY = "FBF5EA", "EEF0F4", "FFFFFF", "D9D3C7", "1E2745", "6B7088"
HEAD, BODY = "Georgia", "Arial"
P0, P1 = 6, 65           # project rows (60)
T0, T1 = 6, 1005         # time log rows (1000)
C0, C1 = 6, 45           # client rows (40)
W0 = 6                   # time review: first of 12 week rows (6 to 17, summary on 18)
K0 = 22                  # time review: first of 12 task rows (22 to 33, other on 34, all on 35)
S_TASK0 = 20             # settings: first of 12 task type rows
MONEY, DATE, HRS = '#,##0.00', 'd mmm yyyy', '0.00'
D = dt.date
TASKS = ["Design", "Writing", "Research", "Meetings and calls", "Revisions", "Client emails", "Project management",
         "Admin and invoicing", "Marketing and pitching", "Learning", "Travel", "Other"]

def fill(c): return PatternFill("solid", start_color=c, end_color=c)
def font(size=10, bold=False, color=INK, name=BODY, italic=False): return Font(name=name, size=size, bold=bold, color=color, italic=italic)
thin = Side(style="thin", color=LINE)
box = Border(left=thin, right=thin, top=thin, bottom=thin)
bottom = Border(bottom=thin)

# ------------------------------------------------------------------ sample data
def sample():
    clients = [("Lumen Labs", "Monthly retainer since 2025. Pays on time."), ("Harbor and Pine Studio", "Came through a referral."),
               ("Tidewater Architects", "Biggest project this year."), ("Kite Analytics", "Many rounds of changes. Quote higher next time."),
               ("Marigold Events", "Seasonal work, quick decisions."), ("Saffron Kitchen", "Small jobs."),
               ("Atlas Coffee Roasters", ""), ("Fieldnote Magazine", "Hourly, capped per issue.")]
    # name, client, type, status, start, due, fixed fee, hourly rate, estimated hours, costs
    projects = [
        ("Lumen Labs monthly retainer", "Lumen Labs", "Hourly", "Active", D(2026, 9, 1), None, None, 65, None, None),
        ("Harbor and Pine brand refresh", "Harbor and Pine Studio", "Fixed fee", "Done", D(2026, 9, 7), D(2026, 10, 9), 4200, None, 50, 180),
        ("Tidewater website rebuild", "Tidewater Architects", "Fixed fee", "Active", D(2026, 9, 21), D(2026, 12, 11), 6800, None, 90, 650),
        ("Kite Analytics sales deck", "Kite Analytics", "Fixed fee", "Done", D(2026, 9, 7), D(2026, 10, 2), 1500, None, 18, None),
        ("Marigold festival signage", "Marigold Events", "Fixed fee", "Done", D(2026, 9, 28), D(2026, 10, 16), 1450, None, 20, 60),
        ("Saffron Kitchen menu redesign", "Saffron Kitchen", "Fixed fee", "Done", D(2026, 9, 14), D(2026, 9, 25), 640, None, 8, None),
        ("Atlas Coffee bag labels", "Atlas Coffee Roasters", "Fixed fee", "Active", D(2026, 11, 2), D(2026, 12, 4), 950, None, 14, 35),
        ("Fieldnote editorial illustrations", "Fieldnote Magazine", "Hourly", "Active", D(2026, 10, 5), None, None, 55, 20, None),
        ("Kite Analytics year end report", "Kite Analytics", "Fixed fee", "Active", D(2026, 11, 2), D(2026, 11, 20), 1650, None, 24, None),
        ("Marigold winter gala invitations", "Marigold Events", "Fixed fee", "Active", D(2026, 11, 16), D(2026, 12, 15), 1100, None, 14, 90),
        ("Saffron Kitchen social templates", "Saffron Kitchen", "Fixed fee", "Done", D(2026, 10, 19), D(2026, 10, 30), 700, None, 9, None),
        ("Tidewater print brochure", "Tidewater Architects", "Fixed fee", "On hold", D(2026, 10, 26), None, 1800, None, 26, None),
        ("Atlas Coffee website refresh", "Atlas Coffee Roasters", "Fixed fee", "Lead", None, None, 2400, None, 32, None),
        ("Lumen Labs onboarding illustrations", "Lumen Labs", "Fixed fee", "Lead", None, None, 1900, None, 25, None),
    ]
    alloc = {  # project index: hours for each of the 12 weeks starting Monday 7 Sep 2026
        0: [6, 6, 5, 6, 7, 6, 6, 5, 6, 6, 7, 6], 1: [12, 14, 10, 6, 4, 0, 0, 0, 0, 0, 0, 0], 2: [0, 0, 6, 8, 9, 10, 8, 9, 8, 7, 7, 6],
        3: [9, 10, 8, 4, 0, 0, 0, 0, 0, 0, 0, 0], 4: [0, 0, 0, 5, 8, 4, 0, 0, 0, 0, 0, 0], 5: [0, 8, 6.5, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        6: [0, 0, 0, 0, 0, 0, 0, 0, 5, 5, 4, 2], 7: [0, 0, 0, 0, 3, 3.5, 0, 0, 4, 2.5, 0, 0], 8: [0, 0, 0, 0, 0, 0, 0, 0, 3, 5, 4, 3],
        9: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 3], 10: [0, 0, 0, 0, 0, 0, 5, 3, 0, 0, 0, 0], 11: [0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0],
    }
    tasks = {0: ["Design", "Meetings and calls", "Design", "Client emails"], 1: ["Research", "Design", "Design", "Revisions", "Meetings and calls"],
             2: ["Design", "Project management", "Design", "Meetings and calls", "Revisions"], 3: ["Design", "Revisions", "Revisions", "Client emails"],
             4: ["Design", "Design", "Revisions"], 5: ["Design", "Revisions", "Client emails"], 6: ["Design", "Revisions", "Design"],
             7: ["Design", "Research"], 8: ["Design", "Writing", "Revisions"], 9: ["Research", "Design"], 10: ["Design", "Design", "Client emails"], 11: ["Research", "Design"]}
    notes = {"Revisions": "Round of changes", "Meetings and calls": "Call with client", "Research": "References and moodboard", "Client emails": "Feedback thread",
             "Project management": "Plan and handover notes", "Writing": "Captions and summary text"}
    chunks = [3, 2.5, 2, 3.5, 1.5]
    log = []
    mon0 = D(2026, 9, 7)
    for w in range(12):
        mon = mon0 + dt.timedelta(days=7 * w)
        rows = []
        for p in sorted(alloc):
            h = alloc[p][w]; day = (p + w) % 5; k = (p * 3 + w) % 5; n = 0
            while h > 0:
                c = min(h, chunks[k % 5]); t = tasks[p][(w + n) % len(tasks[p])]
                bill = "Yes"
                if p == 0 and t == "Meetings and calls": bill = "No"
                if p == 3 and t == "Client emails": bill = "No"
                rows.append((mon + dt.timedelta(days=day), projects[p][0], t, c, bill, notes.get(t, "")))
                h -= c; day = (day + 1) % 5; k += 1; n += 1
        rows.append((mon + dt.timedelta(days=4), None, "Admin and invoicing", 2.5 if w % 3 else 3, "No", "Invoices, bookkeeping, inbox"))
        rows.append((mon + dt.timedelta(days=(w + 1) % 5), None, "Marketing and pitching", 1.5 + (w % 2) * 0.5, "No", "Portfolio update and proposals"))
        if w % 4 == 1: rows.append((mon + dt.timedelta(days=2), None, "Learning", 2, "No", "Course module"))
        log += sorted(rows, key=lambda r: r[0])
    return dict(settings=dict(name="Your Name Studio", currency="USD", target=60, weekly=25, weekstart="Monday", report=D(2026, 11, 27), tasks=list(TASKS)),
                clients=clients, projects=projects, log=log)

def blank():
    return dict(settings=dict(name="", currency="USD", target=None, weekly=None, weekstart="Monday", report=None, tasks=list(TASKS)), clients=[], projects=[], log=[])

# ------------------------------------------------------------------ workbook
def build(out, empty=False, data=None):
    data = data or (blank() if empty else sample())
    S = data["settings"]
    wb = Workbook()
    wb.properties.title = "Freelance Project Profit Tracker"; wb.properties.creator = "Inkwell and Co"
    st = wb.active; st.title = "Start Here"
    db = wb.create_sheet("Dashboard"); pr = wb.create_sheet("Projects"); tl = wb.create_sheet("Time Log")
    cl = wb.create_sheet("Clients"); tr = wb.create_sheet("Time Review"); se = wb.create_sheet("Settings")
    for ws, col in ((st, NAVY), (db, CORAL), (pr, TEAL), (tl, MUST), (cl, SAGE), (tr, MUST), (se, "8A8FA3")):
        ws.sheet_view.showGridLines = False; ws.sheet_properties.tabColor = col

    def banner(ws, title, sub, last_col, col=2):
        for r in (1, 2, 3):
            for c in range(1, last_col + 1): ws.cell(r, c).fill = fill(NAVY)
        ws.row_dimensions[1].height = 10; ws.row_dimensions[2].height = 34; ws.row_dimensions[3].height = 20
        t = ws.cell(2, col, title); t.font = font(22, False, CREAM, HEAD); t.alignment = Alignment(vertical="center", indent=1 if col == 1 else 0)
        s = ws.cell(3, col, sub); s.font = font(10, False, MUST); s.alignment = Alignment(vertical="top", indent=1 if col == 1 else 0)
    def key(ws, text, col=1):
        k = ws.cell(4, col, text); k.font = font(9, color=GREY, italic=True); k.alignment = Alignment(vertical="center")
    def heads(ws, labels, calc=(), row=5, h=32):
        for i, lab in enumerate(labels, start=1):
            c = ws.cell(row, i, lab); c.fill = fill(NAVY if i in calc else TEAL); c.font = font(10, True, WHITE)
            c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True); c.border = box
        ws.row_dimensions[row].height = h
    def inp(ws, r, c, v=None, fmt=None, align=None):
        x = ws.cell(r, c, v); x.fill = fill(INPUT); x.border = box; x.font = font(10)
        if fmt: x.number_format = fmt
        if align: x.alignment = Alignment(horizontal=align)
        return x
    def calc(ws, r, c, v, fmt=MONEY, align="right", bold=False):
        x = ws.cell(r, c, v); x.fill = fill(CALC); x.border = box; x.font = font(10, bold); x.number_format = fmt; x.alignment = Alignment(horizontal=align)
        return x
    red = Font(name=BODY, size=10, bold=True, color="A3311A")
    green = Font(name=BODY, size=10, bold=True, color="2F5D46")

    # ---------------------------------------------------------------- Settings
    for c, w in zip("ABCD", (3, 38, 26, 84)): se.column_dimensions[c].width = w
    banner(se, "Settings", "Fill this in once. Every other tab reads from here.", 4)
    rows = [
        (5, "Business name", S["name"], None, "Shown on the dashboard."),
        (6, "Currency label", S["currency"], None, "Text only, for example USD, EUR, GBP, SAR."),
        (7, "Target hourly rate", S["target"], MONEY, "What you want an hour of your time to earn after project costs. Projects are measured against it."),
        (8, "Billable hours target per week", S["weekly"], HRS, "How many hours of client work you aim to log in a week."),
        (9, "Week starts on", S["weekstart"], None, "Monday or Sunday."),
        (10, "Report date (optional)", S["report"], DATE, "Leave empty to follow today's date. The sample file has a fixed date here so the sample weeks show."),
    ]
    se.cell(4, 2, "YOUR NUMBERS").font = font(9, True, TEAL)
    def srow(r, lab, note):
        a = se.cell(r, 2, lab); a.font = font(10, True); a.alignment = Alignment(vertical="center")
        n = se.cell(r, 4, note); n.font = font(9, color=GREY, italic=True); n.alignment = Alignment(vertical="center", indent=1)
        se.row_dimensions[r].height = 22
    for r, lab, val, fmt, note in rows:
        srow(r, lab, note); b = inp(se, r, 3, val, fmt); b.alignment = Alignment(horizontal="left", vertical="center")
    dvw = DataValidation(type="list", formula1='"Monday,Sunday"', allow_blank=True, showErrorMessage=True, error="Pick Monday or Sunday.")
    se.add_data_validation(dvw); dvw.add("C9")
    se.cell(12, 2, "WORKED OUT FOR YOU (PLEASE LEAVE)").font = font(9, True, TEAL)
    helpers = [
        (13, "Report date in use", '=IF($C$10="",TODAY(),$C$10)', DATE, "Deadlines and the weekly tables are measured from this date."),
        (14, "Week shift", '=IF($C$9="Sunday",1,0)', "0", "0 for a Monday start, 1 for a Sunday start."),
        (15, "This week starts", "=$C$13-MOD(WEEKDAY($C$13,2)-1+$C$14,7)", DATE, "First day of the week that holds the report date."),
    ]
    for r, lab, f, fmt, note in helpers:
        srow(r, lab, note); b = calc(se, r, 3, f, fmt, "left"); b.alignment = Alignment(horizontal="left", vertical="center")
    se.cell(18, 2, "TASK TYPES").font = font(9, True, TEAL)
    n = se.cell(19, 2, "The list you pick from on the Time Log tab. Rename any of the twelve to suit your work."); n.font = font(9, color=GREY, italic=True)
    for i in range(12):
        r = S_TASK0 + i
        a = se.cell(r, 2, "Task type %d" % (i + 1)); a.font = font(10, True); a.alignment = Alignment(vertical="center")
        t = S["tasks"][i] if i < len(S["tasks"]) else None
        b = inp(se, r, 3, t); b.alignment = Alignment(horizontal="left", vertical="center"); se.row_dimensions[r].height = 20
    NAME, CUR, TARGET, WEEKLY = ["Settings!$C$%d" % r for r in (5, 6, 7, 8)]
    REPORT, SHIFT, THISWEEK = "Settings!$C$13", "Settings!$C$14", "Settings!$C$15"
    TASKRNG = f"Settings!$C${S_TASK0}:$C${S_TASK0 + 11}"

    PR = lambda c: f"Projects!${c}${P0}:${c}${P1}"
    TL = lambda c: f"'Time Log'!${c}${T0}:${c}${T1}"
    CL = lambda c: f"Clients!${c}${C0}:${c}${C1}"
    TD, TP, TC, TH, TB, TG = [TL(c) for c in "ABCDEG"]

    # ---------------------------------------------------------------- Clients
    banner(cl, "Clients", None, 10, 1)
    cl["A3"] = '="Type each client once. The rest shows which clients really pay for your time. Amounts in "&%s&"."' % CUR
    for i, w in enumerate((30, 11, 11, 13, 13, 16, 16, 15, 12, 50, 3), start=1): cl.column_dimensions[L(i)].width = w
    cl.column_dimensions["K"].hidden = True
    key(cl, "Cream cells are yours. Grey cells are calculated from the Projects and Time Log tabs. Use each client name once.")
    heads(cl, ["Client", "Projects", "Open projects", "Hours logged", "Billable hours", "Earned so far", "Earned after costs", "Real hourly rate", "Share of earned", "Notes"],
          calc=(2, 3, 4, 5, 6, 7, 8, 9), h=36)
    for r in range(C0, C1 + 1):
        inp(cl, r, 1); inp(cl, r, 10)
        calc(cl, r, 2, f'=IF($A{r}="","",COUNTIFS({PR("B")},$A{r},{PR("A")},"<>"))', "0", "center")
        calc(cl, r, 3, f'=IF($A{r}="","",B{r}-COUNTIFS({PR("B")},$A{r},{PR("A")},"<>",{PR("D")},"Done")-COUNTIFS({PR("B")},$A{r},{PR("A")},"<>",{PR("D")},"Lead"))', "0", "center")
        calc(cl, r, 4, f'=IF($A{r}="","",SUMIFS({PR("K")},{PR("B")},$A{r}))', HRS)
        calc(cl, r, 5, f'=IF($A{r}="","",SUMIFS({PR("L")},{PR("B")},$A{r}))', HRS)
        calc(cl, r, 6, f'=IF($A{r}="","",SUMIFS({PR("S")},{PR("B")},$A{r}))')
        calc(cl, r, 7, f'=IF($A{r}="","",SUMIFS({PR("T")},{PR("B")},$A{r}))')
        calc(cl, r, 8, f'=IF($A{r}="","",IF(SUMIFS({PR("U")},{PR("B")},$A{r})=0,"",G{r}/SUMIFS({PR("U")},{PR("B")},$A{r})))', bold=True)
        calc(cl, r, 9, f'=IF($A{r}="","",IF(SUM($F${C0}:$F${C1})=0,"",F{r}/SUM($F${C0}:$F${C1})))', "0%", "center")
        cl.cell(r, 11, f'=IF($A{r}="","",IF(H{r}="","",H{r}+ROW()/10000000))')
    for i, (n_, note) in enumerate(data["clients"]):
        cl.cell(C0 + i, 1, n_)
        if note: cl.cell(C0 + i, 10, note)
    CT = C1 + 1
    t = cl.cell(CT, 1, "All clients"); t.font = font(10, True, WHITE); t.fill = fill(NAVY); t.border = box; t.alignment = Alignment(horizontal="left", indent=1)
    for c in range(2, 11):
        x = cl.cell(CT, c); x.fill = fill(CREAM); x.border = box; x.font = font(10, True); x.alignment = Alignment(horizontal="right")
        x.number_format = {2: "0", 3: "0", 4: HRS, 5: HRS}.get(c, MONEY)
        if c in (2, 3, 4, 5, 6, 7): x.value = f"=SUM({L(c)}{C0}:{L(c)}{C1})"
    cl.row_dimensions[CT].height = 22
    cl.conditional_formatting.add(f"H{C0}:H{C1}", FormulaRule(formula=[f'AND(ISNUMBER(H{C0}),{TARGET}+0>0,H{C0}<{TARGET})'], font=red))
    cl.conditional_formatting.add(f"H{C0}:H{C1}", FormulaRule(formula=[f'AND(ISNUMBER(H{C0}),{TARGET}+0>0,H{C0}>={TARGET})'], font=green))
    cl.freeze_panes = "B6"

    # ---------------------------------------------------------------- Projects
    banner(pr, "Projects", None, 18, 1)
    pr["A3"] = '="One row per project. Log your hours on the Time Log tab and this page shows what each project really pays. Amounts in "&%s&"."' % CUR
    widths = (36, 24, 12, 11, 13, 13, 13, 12, 12, 12, 11, 11, 14, 14, 13, 11, 14, 18, 3, 3, 3, 3, 3)
    for i, w in enumerate(widths, start=1): pr.column_dimensions[L(i)].width = w
    for c in "STUVW": pr.column_dimensions[c].hidden = True
    key(pr, "Cream cells are yours. Fixed fee projects use the Fixed fee column, hourly projects use the Hourly rate column. Grey cells are calculated. Use each project name once.")
    heads(pr, ["Project", "Client", "Type", "Status", "Start date", "Due date", "Fixed fee", "Hourly rate", "Estimated hours", "Project costs",
               "Hours logged", "Billable hours", "Project value", "Left after costs", "Real hourly rate", "Estimate used", "Hours left at target rate", "Health"],
          calc=tuple(range(11, 19)), h=36)
    for r in range(P0, P1 + 1):
        inp(pr, r, 1); inp(pr, r, 2); inp(pr, r, 3, align="center"); inp(pr, r, 4, align="center")
        inp(pr, r, 5, fmt=DATE, align="center"); inp(pr, r, 6, fmt=DATE, align="center")
        inp(pr, r, 7, fmt=MONEY); inp(pr, r, 8, fmt=MONEY); inp(pr, r, 9, fmt=HRS); inp(pr, r, 10, fmt=MONEY)
        basis = f'IF(AND(C{r}<>"Hourly",D{r}<>"Done"),MAX(K{r},I{r}+0),K{r})'
        calc(pr, r, 11, f'=IF($A{r}="","",SUMIFS({TH},{TP},$A{r}))', HRS)
        calc(pr, r, 12, f'=IF($A{r}="","",K{r}-SUMIFS({TH},{TP},$A{r},{TB},"No"))', HRS)
        calc(pr, r, 13, f'=IF($A{r}="","",IF(C{r}="Hourly",L{r}*H{r},G{r}+0))')
        calc(pr, r, 14, f'=IF($A{r}="","",M{r}-J{r})')
        calc(pr, r, 15, f'=IF($A{r}="","",IF({basis}=0,"",N{r}/{basis}))', bold=True)
        calc(pr, r, 16, f'=IF($A{r}="","",IF(I{r}+0<=0,"",K{r}/I{r}))', "0%", "center")
        calc(pr, r, 17, f'=IF($A{r}="","",IF(OR(C{r}="Hourly",D{r}="Done",{TARGET}+0<=0),"",N{r}/{TARGET}-K{r}))', HRS)
        calc(pr, r, 18, f'=IF($A{r}="","",IF(D{r}="Done","Finished",IF(D{r}="Lead","Lead",IF(D{r}="On hold","On hold",IF(AND(F{r}<>"",F{r}<{REPORT}),"Overdue",'
                        f'IF(AND(C{r}<>"Hourly",I{r}+0>0,K{r}>I{r}),"Over estimate",IF(AND(O{r}<>"",{TARGET}+0>0,O{r}<{TARGET}),"Under target rate","On track")))))))', "@", "center")
        pr.cell(r, 19, f'=IF($A{r}="","",IF(OR(C{r}="Hourly",D{r}="Done"),M{r},0))')
        pr.cell(r, 20, f'=IF($A{r}="","",IF(OR(C{r}="Hourly",D{r}="Done"),N{r},0))')
        pr.cell(r, 21, f'=IF($A{r}="","",IF(OR(C{r}="Hourly",D{r}="Done"),K{r},0))')
        pr.cell(r, 22, f'=IF($A{r}="","",IF(OR(O{r}="",K{r}=0),"",O{r}+ROW()/10000000))')
        pr.cell(r, 23, f'=IF($A{r}="","",IF(AND(C{r}<>"Hourly",D{r}<>"Done",D{r}<>"Lead"),M{r},0))')
    for i, row in enumerate(data["projects"]):
        for j, v in enumerate(row):
            if v is not None: pr.cell(P0 + i, j + 1, v)
    dvc = DataValidation(type="list", formula1=f"={CL('A')}", allow_blank=True, showErrorMessage=False)
    dvt = DataValidation(type="list", formula1='"Fixed fee,Hourly"', allow_blank=True, showErrorMessage=True, error="Pick Fixed fee or Hourly.")
    dvs = DataValidation(type="list", formula1='"Lead,Active,On hold,Done"', allow_blank=True, showErrorMessage=True, error="Pick Lead, Active, On hold or Done.")
    for dv, col in ((dvc, "B"), (dvt, "C"), (dvs, "D")):
        pr.add_data_validation(dv); dv.add(f"{col}{P0}:{col}{P1}")
    rngR = f"R{P0}:R{P1}"
    def status_rule(word, bg, fg):
        pr.conditional_formatting.add(rngR, CellIsRule(operator="equal", formula=[f'"{word}"'], fill=fill(bg), font=Font(name=BODY, size=10, bold=True, color=fg)))
    status_rule("On track", "DCE7DE", "2F5D46"); status_rule("Finished", "E3E6EE", "2B3A67"); status_rule("Under target rate", "FAE7C6", "8A5A0B")
    status_rule("Over estimate", "F6D5CC", "A3311A"); status_rule("Overdue", "F6D5CC", "A3311A")
    pr.conditional_formatting.add(f"O{P0}:O{P1}", FormulaRule(formula=[f'AND(ISNUMBER(O{P0}),{TARGET}+0>0,O{P0}<{TARGET})'], font=red))
    pr.conditional_formatting.add(f"O{P0}:O{P1}", FormulaRule(formula=[f'AND(ISNUMBER(O{P0}),{TARGET}+0>0,O{P0}>={TARGET})'], font=green))
    pr.conditional_formatting.add(f"Q{P0}:Q{P1}", CellIsRule(operator="lessThan", formula=["0"], font=red))
    pr.conditional_formatting.add(f"P{P0}:P{P1}", CellIsRule(operator="greaterThan", formula=["1"], font=red))
    PT_ = P1 + 1
    t = pr.cell(PT_, 1, "All projects"); t.font = font(10, True, WHITE); t.fill = fill(NAVY); t.border = box; t.alignment = Alignment(horizontal="left", indent=1)
    for c in range(2, 19):
        x = pr.cell(PT_, c); x.fill = fill(CREAM); x.border = box; x.font = font(10, True); x.alignment = Alignment(horizontal="right")
        x.number_format = HRS if c in (9, 11, 12) else MONEY
        if c in (10, 11, 12, 13, 14): x.value = f"=SUM({L(c)}{P0}:{L(c)}{P1})"
        if c in (7, 9): x.value = f'=SUMIFS({L(c)}{P0}:{L(c)}{P1},A{P0}:A{P1},"<>")'
    pr.row_dimensions[PT_].height = 22
    notes = [
        ("How to read a row", ""),
        ("Project value", "Fixed fee projects: the fee. Hourly projects: billable hours times your hourly rate."),
        ("Left after costs", "Project value minus what you paid out for the project, such as stock images, fonts, printing or a subcontractor."),
        ("Real hourly rate", "Left after costs divided by every hour you logged, billable or not. For an open fixed fee project it assumes you will use the whole estimate."),
        ("Estimate used", "Hours logged as a share of the hours you estimated. Over 100% means the project has outgrown its quote."),
        ("Hours left at target rate", "How many more hours you can spend on a fixed fee project before it pays less than your target hourly rate. Below zero means it already does."),
        ("Health", "Overdue, Over estimate or Under target rate for open projects that need attention. On track for the rest."),
    ]
    r = PT_ + 2
    for i, (a, b) in enumerate(notes):
        x = pr.cell(r, 1, a); x.font = font(13, False, NAVY, HEAD) if i == 0 else font(10, True)
        if i == 0:
            for c in range(1, 19): pr.cell(r, c).border = Border(bottom=Side(style="medium", color=NAVY))
            pr.row_dimensions[r].height = 24
        else:
            y = pr.cell(r, 2, b); y.font = font(10); pr.row_dimensions[r].height = 18
        r += 1
    pr.freeze_panes = "B6"

    # ---------------------------------------------------------------- Time Log
    banner(tl, "Time Log", "One row each time you work on something. Admin, pitching and learning count too: leave Project empty for those.", 8, 1)
    for i, w in enumerate((14, 36, 24, 10, 11, 38, 26, 15), start=1): tl.column_dimensions[L(i)].width = w
    key(tl, "Type in the cream cells. Billable: pick No for time you cannot charge to a client. Empty counts as Yes. Hours as decimals: 1.5 is an hour and a half.")
    heads(tl, ["Date", "Project", "Task type", "Hours", "Billable", "Notes", "Client", "Week starting"], calc=(7, 8))
    for r in range(T0, T1 + 1):
        inp(tl, r, 1, fmt=DATE, align="center"); inp(tl, r, 2); inp(tl, r, 3); inp(tl, r, 4, fmt=HRS); inp(tl, r, 5, align="center"); inp(tl, r, 6)
        calc(tl, r, 7, f'=IF(B{r}="","",IFERROR(INDEX({PR("B")},MATCH(B{r},{PR("A")},0))&"","Not on Projects tab"))', "@", "left")
        calc(tl, r, 8, f'=IF(ISNUMBER(A{r}),A{r}-MOD(WEEKDAY(A{r},2)-1+{SHIFT},7),"")', DATE, "center")
    for i, row in enumerate(data["log"]):
        for j, v in enumerate(row):
            if v is not None and v != "": tl.cell(T0 + i, j + 1, v)
    dvp = DataValidation(type="list", formula1=f"={PR('A')}", allow_blank=True, showErrorMessage=False)
    dvk = DataValidation(type="list", formula1=f"={TASKRNG}", allow_blank=True, showErrorMessage=False)
    dvb = DataValidation(type="list", formula1='"Yes,No"', allow_blank=True, showErrorMessage=True, error="Pick Yes or No.")
    for dv, col in ((dvp, "B"), (dvk, "C"), (dvb, "E")):
        tl.add_data_validation(dv); dv.add(f"{col}{T0}:{col}{T1}")
    tl.conditional_formatting.add(f"G{T0}:G{T1}", CellIsRule(operator="equal", formula=['"Not on Projects tab"'], font=red, fill=fill("F6D5CC")))
    tl.freeze_panes = "A6"; tl.auto_filter.ref = f"A5:H{T1}"

    # ---------------------------------------------------------------- Time Review
    banner(tr, "Time Review", None, 6, 1)
    tr["A3"] = '="Where your hours went: the last twelve weeks, then every task type. Weeks start on "&IF(%s=1,"Sunday","Monday")&"."' % SHIFT
    for i, w in enumerate((26, 15, 15, 15, 15, 17), start=1): tr.column_dimensions[L(i)].width = w
    key(tr, "Nothing to type on this page. It reads the Time Log tab.")
    heads(tr, ["Week starting", "Hours", "Billable", "Not billable", "Billable share", "Against weekly target"], calc=(1, 2, 3, 4, 5, 6), h=34)
    for i in range(12):
        r = W0 + i
        a = calc(tr, r, 1, f"={THISWEEK}-{7 * (11 - i)}", DATE, "center", bold=True)
        calc(tr, r, 2, f'=SUMIFS({TH},{TD},">="&$A{r},{TD},"<"&$A{r}+7)', HRS)
        calc(tr, r, 3, f'=B{r}-SUMIFS({TH},{TD},">="&$A{r},{TD},"<"&$A{r}+7,{TB},"No")', HRS)
        calc(tr, r, 4, f"=B{r}-C{r}", HRS)
        calc(tr, r, 5, f'=IF(B{r}=0,"",C{r}/B{r})', "0%", "center")
        calc(tr, r, 6, f'=IF({WEEKLY}+0<=0,"",C{r}-{WEEKLY})', HRS)
        tr.row_dimensions[r].height = 20
    WS = W0 + 12
    t = tr.cell(WS, 1, "Twelve weeks"); t.font = font(10, True, WHITE); t.fill = fill(NAVY); t.border = box; t.alignment = Alignment(horizontal="left", indent=1)
    for c in range(2, 7):
        x = tr.cell(WS, c); x.fill = fill(CREAM); x.border = box; x.font = font(10, True); x.number_format = HRS; x.alignment = Alignment(horizontal="right")
        if c in (2, 3, 4): x.value = f"=SUM({L(c)}{W0}:{L(c)}{WS - 1})"
    tr.cell(WS, 5, f'=IF(B{WS}=0,"",C{WS}/B{WS})').number_format = "0%"; tr.cell(WS, 5).alignment = Alignment(horizontal="center")
    tr.cell(WS, 6, f'=IF({WEEKLY}+0<=0,"",SUM(F{W0}:F{WS - 1}))')
    tr.row_dimensions[WS].height = 22
    tr.conditional_formatting.add(f"F{W0}:F{WS}", CellIsRule(operator="lessThan", formula=["0"], font=red))
    x = tr.cell(K0 - 2, 1, "Hours by task type, all dates"); x.font = font(13, False, NAVY, HEAD); tr.row_dimensions[K0 - 2].height = 24
    for c in range(1, 7): tr.cell(K0 - 2, c).border = Border(bottom=Side(style="medium", color=NAVY))
    heads(tr, ["Task type", "Hours", "Billable", "Not billable", "Share of all hours", "Last four weeks"], calc=(1, 2, 3, 4, 5, 6), row=K0 - 1, h=34)
    for i in range(12):
        r = K0 + i
        a = calc(tr, r, 1, f'={TASKRNG.split(":")[0].replace(str(S_TASK0), str(S_TASK0 + i))}&""', "@", "left", bold=True)
        calc(tr, r, 2, f'=IF($A{r}="","",SUMIFS({TH},{TC},$A{r}))', HRS)
        calc(tr, r, 3, f'=IF($A{r}="","",B{r}-SUMIFS({TH},{TC},$A{r},{TB},"No"))', HRS)
        calc(tr, r, 4, f'=IF($A{r}="","",B{r}-C{r})', HRS)
        calc(tr, r, 5, f'=IF($A{r}="","",IF(SUM({TH})=0,"",B{r}/SUM({TH})))', "0%", "center")
        calc(tr, r, 6, f'=IF($A{r}="","",SUMIFS({TH},{TC},$A{r},{TD},">="&{THISWEEK}-21,{TD},"<"&{THISWEEK}+7))', HRS)
        tr.row_dimensions[r].height = 20
    KO, KA = K0 + 12, K0 + 13
    week4 = f'SUMIFS({TH},{TD},">="&{THISWEEK}-21,{TD},"<"&{THISWEEK}+7)'
    calc(tr, KO, 1, "Other or no task type", "@", "left", bold=True)
    calc(tr, KO, 2, f"=SUM({TH})-SUM(B{K0}:B{KO - 1})", HRS)
    calc(tr, KO, 3, f'=SUM({TH})-SUMIFS({TH},{TB},"No")-SUM(C{K0}:C{KO - 1})', HRS)
    calc(tr, KO, 4, f"=B{KO}-C{KO}", HRS)
    calc(tr, KO, 5, f'=IF(SUM({TH})=0,"",B{KO}/SUM({TH}))', "0%", "center")
    calc(tr, KO, 6, f"={week4}-SUM(F{K0}:F{KO - 1})", HRS)
    t = tr.cell(KA, 1, "All hours"); t.font = font(10, True, WHITE); t.fill = fill(NAVY); t.border = box; t.alignment = Alignment(horizontal="left", indent=1)
    for c in range(2, 7):
        x = tr.cell(KA, c); x.fill = fill(CREAM); x.border = box; x.font = font(10, True); x.number_format = HRS; x.alignment = Alignment(horizontal="right")
        if c in (2, 3, 4, 6): x.value = f"=SUM({L(c)}{K0}:{L(c)}{KO})"
    tr.cell(KA, 5, f'=IF(B{KA}=0,"",C{KA}/B{KA})').number_format = "0%"; tr.cell(KA, 5).alignment = Alignment(horizontal="center")
    tr.row_dimensions[KA].height = 22
    n = tr.cell(KA + 1, 1, "The share on the All hours row is your billable share."); n.font = font(9, color=GREY, italic=True)
    TRW = lambda c, i: f"'Time Review'!${c}${W0 + i}"

    # ---------------------------------------------------------------- Dashboard
    db.column_dimensions["A"].width = 3
    for c in range(2, 14): db.column_dimensions[L(c)].width = 13.5
    db.column_dimensions["N"].width = 3
    banner(db, "Project Profit Dashboard", None, 14)
    db["B3"] = f'=IF({NAME}="","",{NAME}&"   |   ")&"Amounts in "&{CUR}&"   |   Target "&TEXT({TARGET}+0,"#,##0")&" an hour"'

    def card(r, c, label, formula, sub, fmt=MONEY, accent=NAVY, size=20):
        for k in range(3): db.merge_cells(start_row=r + k, start_column=c, end_row=r + k, end_column=c + 2)
        for rr in range(r, r + 3):
            for cc in range(c, c + 3):
                x = db.cell(rr, cc); x.fill = fill(CREAM); x.border = Border(left=Side(style="thick", color=accent) if cc == c else None)
        a = db.cell(r, c, label); a.font = font(9, True, GREY); a.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        v = db.cell(r + 1, c, formula); v.font = font(size, False, accent, HEAD); v.number_format = fmt; v.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        s = db.cell(r + 2, c, sub); s.font = font(9, color=GREY); s.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        db.row_dimensions[r].height = 20; db.row_dimensions[r + 1].height = 32; db.row_dimensions[r + 2].height = 20

    Q, QH = '"#,##0"', '"0.0"'
    HALL = f"SUM({TH})"
    HBILL = f'(SUM({TH})-SUMIFS({TH},{TB},"No"))'
    DEN = f"(SUM({TH})-SUM({PR('K')})+SUM({PR('U')}))"
    RATE = f"IF({DEN}<=0,0,SUM({PR('T')})/{DEN})"
    OPEN = f'(COUNTIFS({PR("A")},"<>")-COUNTIFS({PR("A")},"<>",{PR("D")},"Done")-COUNTIFS({PR("A")},"<>",{PR("D")},"Lead"))'
    card(5, 2, "HOURS LOGGED", f"={HALL}", f'="Time entries: "&COUNT({TH})', fmt="#,##0.0", accent=NAVY)
    card(5, 5, "BILLABLE SHARE", f"=IF({HALL}=0,0,{HBILL}/{HALL})", f'=TEXT({HBILL},{QH})&" billable, "&TEXT({HALL}-{HBILL},{QH})&" not"', fmt="0%", accent=TEAL)
    card(5, 8, "EARNED SO FAR", f"=SUM({PR('S')})", '="Finished fixed fee work plus hourly work"', accent=MUST)
    card(5, 11, "REAL HOURLY RATE", f"={RATE}",
         f'=IF({TARGET}+0<=0,"Set a target rate on the Settings tab",IF(K6>={TARGET},"At or above","Below")&" your target of "&TEXT({TARGET},{Q}))', accent=CORAL)
    db.row_dimensions[8].height = 8
    card(9, 2, "OPEN PROJECTS", f"={OPEN}", f'="Fixed fees still in progress: "&TEXT(SUM({PR("W")}),{Q})', fmt="0", accent=NAVY)
    card(9, 5, "HOURS THIS WEEK", f"={TRW('B', 11)}", f'=TEXT({TRW("C", 11)},{QH})&" billable"&IF({WEEKLY}+0<=0,""," of your "&TEXT({WEEKLY},{QH})&" target")', fmt="0.0", accent=TEAL)
    WB_, WC_ = f"'Time Review'!$B${W0}:$B${W0 + 11}", f"'Time Review'!$C${W0}:$C${W0 + 11}"
    card(9, 8, "AVERAGE WEEK", f'=IF(COUNTIF({WB_},">0")=0,0,SUM({WB_})/COUNTIF({WB_},">0"))',
         f'=IF(COUNTIF({WB_},">0")=0,"No time logged in the last twelve weeks","Billable "&TEXT(SUM({WC_})/COUNTIF({WB_},">0"),{QH})&" a week, weeks with time logged")', fmt="0.0", accent=MUST)
    best = f"MATCH(MAX({CL('K')}),{CL('K')},0)"
    card(9, 11, "BEST PAYING CLIENT", f'=IF(COUNT({CL("K")})=0,"None yet",INDEX({CL("A")},{best})&"")',
         f'=IF(COUNT({CL("K")})=0,"Needs finished or hourly work",TEXT(INDEX({CL("H")},{best}),{Q})&" an hour after costs")', fmt="@", accent=CORAL, size=13)
    db.row_dimensions[12].height = 10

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
        return x

    section(13, 2, "Last twelve weeks", 6); section(13, 9, "Billable and other hours by week", 5)
    thead(14, 2, ["Week starting", "Hours", "Billable", "Not billable", "Billable share", "Against target"])
    for i in range(12):
        r = 15 + i
        tcell(r, 2, f"={TRW('A', i)}", "d mmm", align="left", bold=True)
        tcell(r, 3, f"={TRW('B', i)}", HRS); tcell(r, 4, f"={TRW('C', i)}", HRS); tcell(r, 5, f"={TRW('D', i)}", HRS)
        tcell(r, 6, f"={TRW('E', i)}", "0%"); tcell(r, 7, f"={TRW('F', i)}", HRS, bold=True)
    tcell(27, 2, "Twelve weeks", align="left", bold=True, bg=CREAM)
    for c, col in zip((3, 4, 5, 6, 7), "BCDEF"):
        tcell(27, c, f"='Time Review'!{col}{WS}", "0%" if c == 6 else HRS, bold=True, bg=CREAM)
    db.conditional_formatting.add("G15:G27", CellIsRule(operator="lessThan", formula=["0"], font=red))
    ch = BarChart(); ch.type = "col"; ch.grouping = "stacked"; ch.overlap = 100; ch.gapWidth = 55
    ch.add_data(Reference(db, min_col=4, min_row=14, max_row=26), titles_from_data=True)
    ch.add_data(Reference(db, min_col=5, min_row=14, max_row=26), titles_from_data=True)
    ch.set_categories(Reference(db, min_col=2, min_row=15, max_row=26))
    ch.series[0].graphicalProperties.solidFill = TEAL; ch.series[0].graphicalProperties.line.solidFill = TEAL
    ch.series[1].graphicalProperties.solidFill = MUST; ch.series[1].graphicalProperties.line.solidFill = MUST
    ch.legend.position = "b"; ch.height = 7.9; ch.width = 13.2
    ch.y_axis.number_format = '0'; ch.y_axis.majorGridlines.spPr = None; ch.x_axis.number_format = 'd mmm'
    ch.x_axis.delete = False; ch.y_axis.delete = False
    db.add_chart(ch, "I14")

    db.row_dimensions[28].height = 10
    section(29, 2, "Best paid projects", 6); section(29, 9, "Lowest paid projects", 5)
    thead(30, 2, ["Project", "Hours", "Real rate", "Against target"], [3, 1, 1, 1])
    thead(30, 9, ["Project", "Hours", "Real rate"], [3, 1, 1])
    PV = PR("V")
    for n_ in range(1, 6):
        r = 30 + n_
        mt = f"MATCH(LARGE({PV},{n_}),{PV},0)"
        tcell(r, 2, f'=IFERROR(INDEX({PR("A")},{mt})&"","")', span=3, align="left", bold=True)
        tcell(r, 5, f'=IFERROR(INDEX({PR("K")},{mt}),"")', HRS)
        tcell(r, 6, f'=IFERROR(INDEX({PR("O")},{mt}),"")', MONEY, bold=True)
        tcell(r, 7, f'=IF(OR(F{r}="",{TARGET}+0<=0),"",F{r}-{TARGET})', MONEY)
        ms = f"MATCH(SMALL({PV},{n_}),{PV},0)"
        tcell(r, 9, f'=IFERROR(INDEX({PR("A")},{ms})&"","")', span=3, align="left", bold=True)
        tcell(r, 12, f'=IFERROR(INDEX({PR("K")},{ms}),"")', HRS)
        tcell(r, 13, f'=IFERROR(INDEX({PR("O")},{ms}),"")', MONEY, bold=True)
    db.conditional_formatting.add("G31:G35", CellIsRule(operator="lessThan", formula=["0"], font=red))
    db.conditional_formatting.add("M31:M35", FormulaRule(formula=[f'AND(ISNUMBER(M31),{TARGET}+0>0,M31<{TARGET})'], font=red))

    db.row_dimensions[36].height = 10
    section(37, 2, "Health check", 12)
    PRR = PR("R")
    nover, nlate, nunder = f'COUNTIF({PRR},"Over estimate")', f'COUNTIF({PRR},"Overdue")', f'COUNTIF({PRR},"Under target rate")'
    nbad = f'COUNTIF({TG},"Not on Projects tab")'
    lines = [
        f'=IF({TARGET}+0<=0,"Rate: type your target hourly rate on the Settings tab to measure your projects against it.",IF({DEN}<=0,"Rate: log time on a finished or hourly project to see your real hourly rate.","Rate: every hour you worked earned "&TEXT(K6,{Q})&" after costs, against a target of "&TEXT({TARGET},{Q})&". "&IF(K6>={TARGET},"You are on target.","To close the gap, raise your quotes or cut the hours you cannot bill.")))',
        f'=IF({HALL}=0,"Time: nothing logged yet. Add your first row on the Time Log tab.","Time: "&TEXT(E6,"0%")&" of your hours were billable. Hours you could not charge to a client: "&TEXT({HALL}-{HBILL},{QH})&".")',
        f'=IF({nover}=0,"Estimates: no open fixed fee project has gone past its hour estimate.","Estimates: open fixed fee projects past their hour estimate: "&{nover}&". See the Health column on the Projects tab.")',
        f'=IF({nlate}=0,"Deadlines: no open project is past its due date.","Deadlines: open projects past their due date: "&{nlate}&".")&IF({nunder}=0,""," Open projects on course to pay less than your target rate: "&{nunder}&".")',
        f'=IF({nbad}=0,"Log: every time entry with a project matches the Projects tab.","Log: time entries whose project is not on the Projects tab: "&{nbad}&". They count as general time until fixed.")',
    ]
    for i, f in enumerate(lines):
        r = 38 + i
        db.merge_cells(start_row=r, start_column=2, end_row=r, end_column=13)
        x = db.cell(r, 2, f); x.font = font(10); x.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        for c in range(2, 14): db.cell(r, c).border = bottom
        db.row_dimensions[r].height = 22
    n = db.cell(44, 2, "Nothing to type on this page. It updates when you edit the Projects, Time Log, Clients and Settings tabs."); n.font = font(9, color=GREY, italic=True)
    db.page_setup.orientation = "portrait"; db.page_setup.fitToWidth = 1; db.page_setup.fitToHeight = 1; db.sheet_properties.pageSetUpPr.fitToPage = True
    db.print_area = "A1:N44"

    # ---------------------------------------------------------------- Start Here
    st.column_dimensions["A"].width = 3; st.column_dimensions["B"].width = 5; st.column_dimensions["C"].width = 108; st.column_dimensions["D"].width = 3
    banner(st, "Freelance Project Profit Tracker", "See what every project and client really pays you per hour. Works in Google Sheets and Excel.", 4)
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
    step(">", "A fixed fee looks good on the quote. What it really pays depends on the hours it swallows: the extra rounds of changes, the calls, the emails. Log your time against each project and this file divides what the project earned, after costs, by every hour you gave it. That number is your real hourly rate.")
    gap()
    h("Set up in ten minutes")
    step(1, "Settings tab: type your currency, your target hourly rate, the billable hours you aim for each week and the day your week starts. Rename the task types if you like.")
    step(2, "Clients tab: type each client name once.")
    step(3, "Projects tab: add a row per project. Pick the client, the type (Fixed fee or Hourly) and the status. Type the fee or the hourly rate, the hours you estimated and any project costs.")
    step(4, "Time Log tab: add a row each time you work. Date, project, task type, hours. Pick No under Billable for time you cannot charge. Leave Project empty for admin, pitching and learning.")
    step(5, "Projects and Clients tabs: read the grey columns. Real hourly rate turns green at or above your target and red below it. Hours left at target rate tells you how much time a fixed fee project can still take.")
    step(6, "Dashboard and Time Review tabs: nothing to type. They show your real hourly rate, billable share, weekly hours, best and lowest paid projects and a plain language health check.")
    gap()
    h("A simple weekly routine")
    step(">", "Every day: log your time before you close the laptop. Two minutes, while you still remember.")
    step(">", "When a project ends: set its status to Done. Only then does a fixed fee count as earned.")
    step(">", "Every Friday: open the Dashboard. Look at Hours this week, the Health check and the Lowest paid projects table.")
    step(">", "Before you quote: check what similar projects really paid on the Projects tab, and quote from that, not from memory.")
    gap()
    h("How the numbers are worked out")
    step(">", "Project value is the fixed fee, or billable hours times the hourly rate. Left after costs takes off what you paid out for the project.")
    step(">", "Real hourly rate divides that by every hour logged on the project, billable or not. An open fixed fee project is measured against its estimate until you pass it.")
    step(">", "Earned so far counts finished fixed fee projects and all hourly work. Open fixed fee projects wait under Fixed fees still in progress.")
    step(">", "The Real hourly rate card on the Dashboard divides Earned so far, after costs, by all your hours, admin and pitching included. Hours on open fixed fee projects are left out until those projects are Done.")
    gap()
    h("Clearing the sample data")
    step(1, "The first file arrives with twelve sample weeks so you can see how everything reads. A second, blank file is included if you would rather start clean.")
    step(2, "To clear the sample yourself: select the CREAM cells from row 6 down on the Time Log, Projects and Clients tabs and press Delete. Then clear the Report date on the Settings tab so the file follows today's date.")
    step(3, "Leave the GREY cells alone. They hold the formulas. If you delete one by accident, copy the same cell from the row above and paste it back.")
    gap()
    h("Opening the file")
    step(">", "Google Sheets: upload the file to Google Drive, open it, then choose File, Save as Google Sheets.")
    step(">", "Excel: open the file directly (Excel 2010 or later, Windows or Mac). If you see Protected View, click Enable Editing.")
    step(">", "Dates: type them the way your computer normally writes dates. If a row is missing from the weekly table, its date was read as text, so retype it.")
    gap()
    h("Good to know")
    step(">", "The file holds 60 projects, 40 clients and 1,000 time entries. Start a fresh copy each year, or when the Time Log fills up.")
    step(">", "Give every project and every client its own name, and avoid the characters * and ? in names. Totals are matched by name.")
    step(">", "If you rename a project, rename it in the Time Log too (Find and replace does it in one go).")
    step(">", "For personal and single business use. Please do not share or resell the file. Made by Inkwell and Co.")
    st.sheet_view.zoomScale = 110

    for ws in (pr, tl, cl, tr, se, st):
        ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    tl.print_title_rows = "5:5"
    if os.environ.get("PREVIEW"):
        pr.print_area = "A1:R24"; tl.print_area = "A1:H34"; cl.print_area = "A1:J16"; tr.print_area = f"A1:F{KA + 1}"; se.print_area = f"A1:D{S_TASK0 + 12}"; st.print_area = f"A1:D{R[0]}"
        for ws in (pr, tl, cl, tr, se, st): ws.page_setup.fitToHeight = 1
    wb.active = 0
    wb.save(out)
    return out

if __name__ == "__main__":
    print("saved", build(sys.argv[1], empty=len(sys.argv) > 2 and sys.argv[2] == "empty"))
