# Freelance Retainer Tracker workbook (rotation A, ninth spreadsheet).
# Usage: python3 retainer_tracker.py out.xlsx [empty]      (PREVIEW=1 adds tight print areas for rendering tabs)
# Or import and call build(out, empty=False, data=None) with a data dict (used by the verify script for stress files).
# Tabs: Start Here, Dashboard, Retainers, Time Log, Months, Year, Statement, Settings.
# Only functions that exist in both Excel and Google Sheets are used. Amounts inside sentences use FIXED(), never TEXT().
import sys, os, datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.chart import BarChart, Reference
from openpyxl.chart.series import SeriesLabel
from openpyxl.utils import get_column_letter as L

NAVY, CREAM, CORAL, MUST, TEAL, SAGE = "2B3A67", "F4E9D8", "D9583B", "E8A33D", "1F6F78", "9DB5A0"
INPUT, CALC, WHITE, LINE, INK, GREY = "FBF5EA", "EEF0F4", "FFFFFF", "D9D3C7", "1E2745", "6B7088"
HEAD, BODY = "Georgia", "Arial"
NR = 10                      # retainers
RT0, RT1 = 6, 15             # retainer rows
T0, T1 = 6, 1005             # time log rows (1000)
M0, M1 = 6, 125              # months rows (10 retainers x 12 months)
HC0 = 37                     # dashboard: first health check row
SL0, NSL = 29, 30            # statement lines: first row, count
MONEY, MONEY0, DATE, MON, PCT, HRS = '#,##0.00', '#,##0', 'd mmm yyyy', 'mmm yyyy', '0%', '0.00'
D = dt.date
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
S_OVER, S_NEAR, S_OK, S_NONE, S_OFF = "Over", "Nearly used", "OK", "No hours yet", "Not running"
C_OK, C_HOURS, C_DATE, C_CLIENT, C_YEAR = "Counted", "Add the hours", "Add the date", "Client is not on the Retainers tab", "Date is outside the year tracked"
C_PICK = "Pick the client"

def fill(c): return PatternFill("solid", start_color=c, end_color=c)
def font(size=10, bold=False, color=INK, name=BODY, italic=False): return Font(name=name, size=size, bold=bold, color=color, italic=italic)
thin = Side(style="thin", color=LINE)
box = Border(left=thin, right=thin, top=thin, bottom=thin)
bottom = Border(bottom=thin)

class LCG:
    def __init__(s, seed): s.x = seed
    def n(s, k): s.x = (s.x * 1103515245 + 12345) % 2147483648; return (s.x >> 8) % k

# ------------------------------------------------------------------ sample data
def sample():
    S = dict(name="Your Name Studio", currency="USD", report=D(2026, 12, 14), first=D(2026, 1, 1), warn=0.8)
    retainers = [
        ("Harbor and Pine", "Brand design support", 1800, 20, 110, "Yes", 10, D(2026, 1, 1), None, "Up to 10 unused hours move to the next month"),
        ("Kite Analytics", "Monthly report design", 1200, 12, None, "No", None, D(2026, 3, 1), None, "Extra hours at the same rate as the retainer"),
        ("Northwind Studio", "Website care plan", 450, 5, 95, "Yes", None, D(2026, 1, 15), None, None),
        ("Olive and Thread", "Social media graphics", 900, 10, 100, "No", None, D(2026, 2, 1), D(2026, 8, 31), "Ended in August, project finished"),
        ("Fieldnote Press", "Newsletter design", 600, 6, None, "Yes", 3, D(2026, 6, 1), None, None),
        ("Lumen Coffee Roasters", "Packaging updates", 750, 8, 105, "No", None, D(2026, 10, 1), None, "Review the scope in January"),
    ]
    tasks = [
        ["Social media templates", "Brand guide update", "Presentation slides", "Icon set, second round", "Call and notes", "Packaging label tweaks", "Trade fair banner", "Photo retouching", "Email header set"],
        ["Monthly report layout", "Chart redesign", "Dashboard mockup", "Client call", "Data story for the board deck", "Report corrections"],
        ["Plugin and theme updates", "New landing page section", "Fix for the contact form", "Speed check and image cleanup", "Blog post upload"],
        ["Instagram carousel", "Story templates", "Product launch graphics", "Monthly content call", "Pinterest pin set"],
        ["Newsletter issue layout", "Header illustration from shapes", "Corrections round", "Template cleanup"],
        ["Label update for the new roast", "Bag mockups", "Print file check", "Call with the printer", "Shelf card design"],
    ]
    g = LCG(11); log = []; turn = [0] * len(retainers)
    for m in range(1, 12):
        ms, me = D(2026, m, 1), D(2026, m + 1, 1)
        for ci, r in enumerate(retainers):
            start, end = r[7], r[8]
            if start >= me or (end and end < ms): continue
            target = round(r[3] * (0.55 + g.n(72) / 100) * 4) / 4
            while target > 0:
                h = min(target, [0.5, 0.75, 1, 1.5, 2, 2.5, 3][g.n(7)]); target -= h
                day = 1 + g.n(27)
                if start > ms: day = max(day, start.day)
                turn[ci] += 1 + g.n(2); log.append((D(2026, m, day), r[0], tasks[ci][turn[ci] % len(tasks[ci])], h))
    log.sort(key=lambda e: e[0])
    dec = [(1, 0, "Holiday campaign graphics", 3), (1, 1, "Monthly report layout", 2.5), (2, 5, "Label update for the winter roast", 2), (2, 0, "Call and notes", 1),
           (3, 1, "Chart redesign", 3), (3, 2, "Plugin and theme updates", 1.5), (4, 0, "Gift card design", 2.5), (4, 5, "Bag mockups", 1.5),
           (7, 1, "Year in review slides", 3.5), (7, 0, "Social templates for December", 3), (8, 5, "Print file check", 1), (8, 0, "Photo retouching", 2),
           (9, 1, "Report corrections", 2), (9, 5, "Call with the printer", 0.5), (10, 0, "Presentation slides", 3), (10, 1, "Client call", 1),
           (11, 5, "Shelf card design", 1.5), (11, 0, "Brand guide update", 2), (14, 1, "Board deck charts", 1.5)]
    log += [(D(2026, 12, d), retainers[c][0], t, h) for d, c, t, h in dec]
    return dict(settings=S, retainers=retainers, log=log, stmt=("Harbor and Pine", D(2026, 11, 1)))

def blank():
    return dict(settings=dict(name="", currency="USD", report=None, first=None, warn=None), retainers=[], log=[], stmt=(None, None))

# ------------------------------------------------------------------ workbook
def build(out, empty=False, data=None):
    data = data or (blank() if empty else sample())
    S = data["settings"]
    wb = Workbook()
    wb.properties.title = "Freelance Retainer Tracker"; wb.properties.creator = "Inkwell and Co"
    st = wb.active; st.title = "Start Here"
    db = wb.create_sheet("Dashboard"); rt = wb.create_sheet("Retainers"); tl = wb.create_sheet("Time Log"); mo = wb.create_sheet("Months")
    yr = wb.create_sheet("Year"); sm = wb.create_sheet("Statement"); se = wb.create_sheet("Settings")
    for ws, col in ((st, NAVY), (db, CORAL), (rt, TEAL), (tl, MUST), (mo, SAGE), (yr, CORAL), (sm, TEAL), (se, "8A8FA3")):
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
    def side(ws, col, title, rows, h=32, vhead="Value"):
        heads(ws, [title, vhead], calc=(col, col + 1), col0=col, h=h)
        ws.cell(5, col).alignment = Alignment(horizontal="left", vertical="center", indent=1)
        for r, lab, f, fmt, b in rows:
            calc(ws, r, col, lab, "@", "left", bold=b); y = calc(ws, r, col + 1, f, fmt, bold=b)
            if b: y.fill = fill(CREAM)
    red = Font(name=BODY, size=10, bold=True, color="A3311A")
    amber = Font(name=BODY, size=10, bold=True, color="9A6A0B")
    green = Font(name=BODY, size=10, bold=False, color="2F5D46")
    def list_dv(ws, rng, items=None, msg=None, ref=None, warn=False):
        dv = DataValidation(type="list", formula1=ref or '"%s"' % ",".join(items), allow_blank=True, showErrorMessage=True, error=msg,
                            errorStyle="warning" if warn else "stop")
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
    srow(5, "Business name", "Shown on the dashboard and on the statement."); inp(se, 5, 3, S["name"], align="left")
    srow(6, "Currency label", "Text only, for example USD, EUR, GBP, SAR."); inp(se, 6, 3, S["currency"], align="left")
    srow(7, "Report date (optional)", "Leave empty to use today's date. The sample file has a fixed date so it stays readable."); inp(se, 7, 3, S["report"], DATE, "left")
    sect(se, 8, 2, "THE YEAR YOU TRACK", 4)
    srow(9, "First month of the year you track", "Any date in that month, for example 1 Jan 2027. Twelve months are tracked from there. Empty means January of this year."); inp(se, 9, 3, S["first"], DATE, "left")
    srow(10, "Flag a client at this share of their hours", "For example 80%. The dashboard says Nearly used from there on. Empty means 80%."); inp(se, 10, 3, S["warn"], PCT, "left")
    date_dv(se, "C7"); date_dv(se, "C9"); num_dv(se, "C10")
    sect(se, 11, 2, "WORKED OUT FOR YOU (PLEASE LEAVE)", 4)
    worked = [
        (12, "Date in use", "=IF(ISNUMBER($C$7),$C$7,TODAY())", DATE, "The report date typed above, or today."),
        (13, "First month tracked", "=IF(ISNUMBER($C$9),DATE(YEAR($C$9),MONTH($C$9),1),DATE(YEAR($C$12),1,1))", MON, None),
        (14, "The month after the last one", "=DATE(YEAR($C$13),MONTH($C$13)+12,1)", MON, "For a new year, save a copy of the file, clear the Time Log and move the first month on by a year."),
        (15, "The month you are in, as a number", "=IF(AND($C$12>=$C$13,$C$12<$C$14),(YEAR($C$12)-YEAR($C$13))*12+MONTH($C$12)-MONTH($C$13)+1,0)", "0", "1 to 12. 0 means the date in use is outside the year you track."),
        (16, "Months counted so far", "=IF($C$12<$C$13,0,IF($C$15=0,12,$C$15))", "0", "The Year tab adds up these months."),
        (17, "Flag level in use", "=IF(AND(ISNUMBER($C$10),$C$10>0),IF($C$10>1,$C$10/100,$C$10),0.8)", PCT, None),
    ]
    for r, lab, f, fmt, n_ in worked:
        label(se, r, 2, lab); calc(se, r, 3, f, fmt, "left")
        if n_: note(se, r, 4, n_)
    sect(se, 18, 2, "THE TWELVE MONTHS", 4)
    for i in range(12):
        label(se, 19 + i, 2, "Month %d" % (i + 1), bold=False, h=18); calc(se, 19 + i, 3, f"=DATE(YEAR($C$13),MONTH($C$13)+{i},1)", MON, "left")
    SX = lambda r: f"Settings!$C${r}"
    NAME, CUR, NOW, FIRST, AFTER, CM, SOFAR, WARN = [SX(r) for r in (5, 6, 12, 13, 14, 15, 16, 17)]
    MLIST = "Settings!$C$19:$C$30"
    RB = f"Retainers!$B${RT0}:$B${RT1}"

    # ---------------------------------------------------------------- Retainers
    banner(rt, "Retainers", "One row for each client who pays you a fixed fee every month for a set number of hours.", 19, 1)
    key(rt, "Cream cells are yours to fill in. Grey cells work themselves out. Give every retainer a different client name: the Time Log finds it by that name.")
    for c, w in zip("ABCDEFGHIJKLMNOPQRS", (5, 26, 26, 12, 10, 11, 13, 11, 13, 13, 40, 8, 13, 12, 11, 12, 3, 34, 15)): rt.column_dimensions[c].width = w
    heads(rt, ["No.", "Client", "Service", "Monthly fee", "Hours a month", "Extra hour rate", "Unused hours roll over?", "Most hours to carry", "Start date", "End date", "Note",
               "Listed", "Rate for an included hour", "Extra hour rate in use", "Hours that can carry", "Today"], calc=(1, 12, 13, 14, 15, 16), h=58)
    for i in range(NR):
        r = RT0 + i; row = get(data["retainers"], i, 10)
        calc(rt, r, 1, i + 1, "0", "center")
        inp(rt, r, 2, row[0]); inp(rt, r, 3, row[1]); inp(rt, r, 4, row[2], MONEY); inp(rt, r, 5, row[3], HRS); inp(rt, r, 6, row[4], MONEY)
        inp(rt, r, 7, row[5], align="center"); inp(rt, r, 8, row[6], HRS); inp(rt, r, 9, row[7], DATE, "center"); inp(rt, r, 10, row[8], DATE, "center"); inp(rt, r, 11, row[9])
        fee, hrs = f"MAX(N(D{r}),0)", f"MAX(N(E{r}),0)"
        x = calc(rt, r, 12, f'=IF(B{r}<>"",1,0)', '0;;', "center"); x.font = font(8, color=GREY)
        calc(rt, r, 13, f'=IF(AND(L{r}=1,N(E{r})>0),ROUND({fee}/N(E{r}),2),"")', MONEY)
        calc(rt, r, 14, f'=IF(L{r}=1,IF(ISNUMBER(F{r}),MAX(F{r},0),IF(N(E{r})>0,ROUND({fee}/N(E{r}),2),0)),"")', MONEY)
        calc(rt, r, 15, f'=IF(L{r}=1,IF(G{r}="Yes",IF(ISNUMBER(H{r}),MIN(MAX(H{r},0),{hrs}),{hrs}),0),"")', HRS)
        calc(rt, r, 16, f'=IF(L{r}=0,"",IF(AND(ISNUMBER(J{r}),J{r}<{NOW}),"Ended",IF(AND(ISNUMBER(I{r}),I{r}>{NOW}),"Not started","Active")))', "@", "center")
        rt.row_dimensions[r].height = 22
    list_dv(rt, f"G{RT0}:G{RT1}", ["Yes", "No"], "Pick Yes or No.")
    num_dv(rt, f"D{RT0}:F{RT1}"); num_dv(rt, f"H{RT0}:H{RT1}"); date_dv(rt, f"I{RT0}:J{RT1}")
    PP = f"$P${RT0}:$P${RT1}"
    rt.conditional_formatting.add(f"P{RT0}:P{RT1}", FormulaRule(formula=[f'$P{RT0}="Active"'], font=green))
    rt.conditional_formatting.add(f"P{RT0}:P{RT1}", FormulaRule(formula=[f'$P{RT0}="Ended"'], font=Font(name=BODY, size=10, color=GREY)))
    side(rt, 18, "Your retainers today", [
        (6, "Retainers listed", f"=SUM(L{RT0}:L{RT1})", "0", False),
        (7, "Active today", f'=COUNTIF({PP},"Active")', "0", False),
        (8, "Fees each month, active retainers", f'=ROUND(SUMIFS($D${RT0}:$D${RT1},{PP},"Active"),2)', MONEY, True),
        (9, "Hours promised each month", f'=ROUND(SUMIFS($E${RT0}:$E${RT1},{PP},"Active"),2)', HRS, False),
        (10, "Average rate for an included hour", '=IF(S9>0,ROUND(S8/S9,2),"")', MONEY, False)])
    for i, t in enumerate(("Extra hour rate: what you charge for an hour", "beyond the included ones. Empty means the same", "rate as an included hour.",
                           "Roll over: Yes moves unused hours to the next", "month only. After that they are gone. Most hours", "to carry puts a ceiling on it. Empty means all.",
                           "Start and end date: a month counts in full if the", "retainer runs on any day of it. Empty start means", "from the first month, empty end means open.")):
        note(rt, 12 + i, 18, t)
    rt.freeze_panes = f"C{RT0}"

    # ---------------------------------------------------------------- Time Log
    banner(tl, "Time Log", "Every block of work you do for a retainer client. One row each, in any order.", 13, 1)
    key(tl, "Type the date, pick the client, say what you did and type the hours (1.5 for an hour and a half). The Check column tells you if a row is counted.")
    for c, w in zip("ABCDEFGHIJKLM", (13, 26, 48, 9, 8, 8, 8, 7, 34, 10, 3, 30, 14)): tl.column_dimensions[c].width = w
    heads(tl, ["Date", "Client", "What you did", "Hours", "Client no.", "Month no.", "Key", "State", "Check", "Statement line"], calc=(5, 6, 7, 8, 9, 10), h=32)
    SKEY = "Statement!$F$7"
    for i in range(T1 - T0 + 1):
        r = T0 + i; row = get(data["log"], i, 4)
        inp(tl, r, 1, row[0], DATE, "center"); inp(tl, r, 2, row[1]); inp(tl, r, 3, row[2]); inp(tl, r, 4, row[3], HRS)
        for c, f in ((5, f'=IF(B{r}="",0,IFERROR(MATCH(B{r},{RB},0),0))'),
                     (6, f"=IF(AND(ISNUMBER(A{r}),ISNUMBER(D{r})),IF(AND(A{r}>={FIRST},A{r}<{AFTER}),(YEAR(A{r})-YEAR({FIRST}))*12+MONTH(A{r})-MONTH({FIRST})+1,0),0)"),
                     (7, f"=IF(AND(E{r}>0,F{r}>0),E{r}*100+F{r},0)"),
                     (8, f'=IF(AND(A{r}="",B{r}="",D{r}=""),0,IF(G{r}>0,1,2))'),
                     (10, f"=IF(AND(G{r}>0,G{r}={SKEY}),COUNTIF(G${T0}:G{r},G{r}),0)")):
            x = calc(tl, r, c, f, '0;;', "center"); x.font = font(8, color=GREY)
        calc(tl, r, 9, f'=IF(H{r}=0,"",IF(H{r}=1,"{C_OK}",IF(NOT(ISNUMBER(D{r})),"{C_HOURS}",IF(NOT(ISNUMBER(A{r})),"{C_DATE}",IF(B{r}="","{C_PICK}",IF(E{r}=0,"{C_CLIENT}","{C_YEAR}"))))))', "@", "left")
    date_dv(tl, f"A{T0}:A{T1}"); num_dv(tl, f"D{T0}:D{T1}")
    list_dv(tl, f"B{T0}:B{T1}", ref=RB, msg="This name is not on the Retainers tab. Hours for it will not be counted.", warn=True)
    tl.conditional_formatting.add(f"I{T0}:I{T1}", FormulaRule(formula=[f"$H{T0}=2"], font=red))
    tl.conditional_formatting.add(f"I{T0}:I{T1}", FormulaRule(formula=[f"$H{T0}=1"], font=Font(name=BODY, size=10, color=GREY)))
    TA, TD, TG, TH, TJ = [f"'Time Log'!${c}${T0}:${c}${T1}" for c in "ADGHJ"]
    side(tl, 12, "Your log", [
        (6, "Rows counted", f"=COUNTIF($H${T0}:$H${T1},1)", "0", False),
        (7, "Hours counted", f"=ROUND(SUMIFS($D${T0}:$D${T1},$H${T0}:$H${T1},1),2)", HRS, True),
        (8, "Rows that need a look", f"=COUNTIF($H${T0}:$H${T1},2)", "0", False),
        (9, "Rows still free", f"={T1 - T0 + 1}-M6-M8", "0", False),
        (10, "Latest date typed", f'=IF(COUNT($A${T0}:$A${T1})>0,MAX($A${T0}:$A${T1}),"")', DATE, False)])
    for i, t in enumerate(("The grey columns sort each row into a client and", "a month. Please leave them as they are.", "Work for clients without a retainer does not", "belong here.")):
        note(tl, 12 + i, 12, t)
    tl.freeze_panes = f"A{T0}"

    # ---------------------------------------------------------------- Months
    banner(mo, "Months", "Each retainer, month by month: hours included, carried in, used and left, and what to bill.", 18, 1)
    key(mo, "Nothing to type here. Use the filter arrows in the header row to show one client or one month. Hours logged in a month when the retainer is not running count as extra hours.")
    for c, w in zip("ABCDEFGHIJKLMNOPQR", (7, 7, 26, 11, 8, 11, 10, 10, 10, 10, 10, 10, 12, 12, 9, 14, 9, 11)): mo.column_dimensions[c].width = w
    heads(mo, ["Client no.", "Month no.", "Client", "Month", "Running", "Fee", "Hours included", "Carried in", "Hours available", "Hours used", "Hours left", "Extra hours",
               "Extra to bill", "To bill", "Share used", "Status", "Counted so far", "Carries to next month"], calc=tuple(range(1, 19)), h=48)
    for k in range(NR * 12):
        r = M0 + k; c = k // 12 + 1; m = k % 12 + 1; rr = RT0 + c - 1
        R_ = lambda col: f"Retainers!${col}${rr}"
        calc(mo, r, 1, c, "0", "center"); calc(mo, r, 2, m, "0", "center")
        calc(mo, r, 3, f'=IF({R_("L")}=1,{R_("B")},"")', "@", "left")
        calc(mo, r, 4, f"=Settings!$C${18 + m}", MON, "center")
        calc(mo, r, 5, f'=IF(AND({R_("L")}=1,OR(NOT(ISNUMBER({R_("I")})),{R_("I")}<DATE(YEAR(D{r}),MONTH(D{r})+1,1)),OR(NOT(ISNUMBER({R_("J")})),{R_("J")}>=D{r})),1,0)', "0", "center")
        calc(mo, r, 6, f'=IF(E{r}=1,MAX(N({R_("D")}),0),0)', MONEY)
        calc(mo, r, 7, f'=IF(E{r}=1,MAX(N({R_("E")}),0),0)', HRS)
        calc(mo, r, 8, 0 if m == 1 else f"=IF(E{r}=1,R{r - 1},0)", HRS)
        calc(mo, r, 9, f"=ROUND(G{r}+H{r},2)", HRS)
        calc(mo, r, 10, f"=ROUND(SUMIFS({TD},{TG},{c * 100 + m}),2)", HRS, bold=True)
        calc(mo, r, 11, f"=MAX(ROUND(I{r}-J{r},2),0)", HRS)
        calc(mo, r, 12, f"=MAX(ROUND(J{r}-I{r},2),0)", HRS)
        calc(mo, r, 13, f'=ROUND(L{r}*N({R_("N")}),2)', MONEY)
        calc(mo, r, 14, f"=ROUND(F{r}+M{r},2)", MONEY, bold=True)
        calc(mo, r, 15, f'=IF(I{r}>0,J{r}/I{r},"")', PCT, "center")
        calc(mo, r, 16, f'=IF({R_("L")}=0,"",IF(AND(E{r}=0,J{r}=0),"{S_OFF}",IF(L{r}>0,"{S_OVER}",IF(J{r}=0,"{S_NONE}",IF(J{r}>=ROUND({WARN}*I{r},2),"{S_NEAR}","{S_OK}")))))', "@", "center")
        calc(mo, r, 17, f"=IF(B{r}<={SOFAR},1,0)", "0", "center")
        calc(mo, r, 18, f'=IF(E{r}=1,MIN(N({R_("O")}),K{r}),0)', HRS)
        if m == 12:
            for cc in range(1, 19): mo.cell(r, cc).border = Border(left=thin, right=thin, top=thin, bottom=Side(style="medium", color=NAVY))
    MR = f"A{M0}:R{M1}"
    mo.conditional_formatting.add(MR, FormulaRule(formula=[f'$C{M0}=""'], font=Font(name=BODY, size=10, color=CALC), stopIfTrue=True))
    mo.conditional_formatting.add(MR, FormulaRule(formula=[f'$P{M0}="{S_OFF}"'], font=Font(name=BODY, size=10, color="A9ADBB"), stopIfTrue=True))
    PM = f"P{M0}:P{M1}"
    mo.conditional_formatting.add(PM, FormulaRule(formula=[f'$P{M0}="{S_OVER}"'], font=red))
    mo.conditional_formatting.add(PM, FormulaRule(formula=[f'$P{M0}="{S_NEAR}"'], font=amber))
    mo.conditional_formatting.add(PM, FormulaRule(formula=[f'$P{M0}="{S_OK}"'], font=green))
    mo.auto_filter.ref = f"A5:R{M1}"
    mo.freeze_panes = f"E{M0}"
    MC = lambda col: f"Months!${col}${M0}:${col}${M1}"

    # ---------------------------------------------------------------- Year
    banner(yr, "Year", "What each retainer has really earned you so far, and the twelve months side by side.", 11, 1)
    key(yr, "Nothing to type here. Real hourly rate: everything billed so far divided by the hours you worked. So far means up to and including the month you are in.")
    for c, w in zip("ABCDEFGHIJK", (26, 14, 14, 14, 14, 14, 14, 14, 14, 14, 9)): yr.column_dimensions[c].width = w
    heads(yr, ["Client", "Months running so far", "Fees so far", "Extra hours billed so far", "Total so far", "Hours included so far", "Hours used so far",
               "Share of included hours used", "Real hourly rate", "Fees for the full year", "Sort key"], calc=tuple(range(1, 12)), h=48)
    for i in range(NR + 1):
        r = 6 + i; tot = i == NR; rr = RT0 + i
        if tot:
            calc(yr, r, 1, "All retainers", "@", "left", bold=True)
            for c, fmt in ((2, "0"), (3, MONEY), (4, MONEY), (5, MONEY), (6, HRS), (7, HRS), (10, MONEY)):
                x = calc(yr, r, c, (f"=SUM({L(c)}6:{L(c)}15)" if c == 2 else f"=ROUND(SUM({L(c)}6:{L(c)}15),2)"), fmt, "center" if c == 2 else "right", bold=True); x.fill = fill(CREAM)
        else:
            calc(yr, r, 1, f'=IF(Retainers!$L${rr}=1,Retainers!$B${rr},"")', "@", "left")
            for c, col, fmt in ((2, "E", "0"), (3, "F", MONEY), (4, "M", MONEY), (6, "G", HRS), (7, "J", HRS)):
                f = f'SUMIFS({MC(col)},{MC("A")},{i + 1},{MC("Q")},1)'
                calc(yr, r, c, "=" + f if c == 2 else f"=ROUND({f},2)", fmt, "center" if c == 2 else "right")
            calc(yr, r, 5, f"=ROUND(C{r}+D{r},2)", MONEY, bold=True)
            calc(yr, r, 10, f'=ROUND(SUMIFS({MC("F")},{MC("A")},{i + 1}),2)', MONEY)
        calc(yr, r, 8, f'=IF(F{r}>0,G{r}/F{r},"")', PCT, "center", bold=tot)
        x = calc(yr, r, 9, f'=IF(G{r}>0,ROUND(E{r}/G{r},2),"")', MONEY, bold=True)
        if tot: x.fill = fill(CREAM); yr.cell(r, 8).fill = fill(CREAM)
        else:
            x = calc(yr, r, 11, f'=IF(ISNUMBER(I{r}),I{r}+ROW()*0.0000001,"")', '0;;', "center"); x.font = font(8, color=GREY)
        yr.row_dimensions[r].height = 22
    yr.conditional_formatting.add("A6:K15", FormulaRule(formula=['$A6=""'], font=Font(name=BODY, size=10, color=CALC)))
    sect(yr, 18, 1, "THE TWELVE MONTHS", 10)
    heads(yr, ["Month", "Month and year", "Retainers running", "Fees", "Extra to bill", "Total to bill", "Hours available", "Hours used", "Extra hours", "Share of hours used", "Now"],
          calc=tuple(range(1, 12)), row=19, h=32)
    mnames = ",".join('"%s"' % m for m in MONTHS)
    for i in range(13):
        r = 20 + i; tot = i == 12
        if tot:
            calc(yr, r, 1, "Year", "@", "left", bold=True); calc(yr, r, 2, None, "@"); calc(yr, r, 3, None, "@")
            calc(yr, r, 7, None, "@"); calc(yr, r, 10, None, "@")
            for c, fmt in ((4, MONEY), (5, MONEY), (6, MONEY), (8, HRS), (9, HRS)):
                x = calc(yr, r, c, f"=ROUND(SUM({L(c)}20:{L(c)}31),2)", fmt, bold=True); x.fill = fill(CREAM)
        else:
            calc(yr, r, 1, f"=CHOOSE(MONTH(B{r}),{mnames})", "@", "left"); calc(yr, r, 2, f"=Settings!$C${19 + i}", MON, "center")
            calc(yr, r, 3, f'=SUMIFS({MC("E")},{MC("B")},{i + 1})', "0", "center")
            for c, col, fmt in ((4, "F", MONEY), (5, "M", MONEY), (7, "I", HRS), (8, "J", HRS), (9, "L", HRS)):
                calc(yr, r, c, f'=ROUND(SUMIFS({MC(col)},{MC("B")},{i + 1}),2)', fmt)
            calc(yr, r, 6, f"=ROUND(D{r}+E{r},2)", MONEY, bold=True)
        if not tot:
            calc(yr, r, 10, f'=IF(G{r}>0,H{r}/G{r},"")', PCT, "center")
            x = calc(yr, r, 11, f"=IF({CM}={i + 1},1,0)", '0;;', "center"); x.font = font(8, color=GREY)
        yr.row_dimensions[r].height = 20
    yr.conditional_formatting.add("A20:J31", FormulaRule(formula=["$K20=1"], fill=fill(CREAM)))
    note(yr, 34, 1, "The cream row is the month you are in. Months after it show the fees you can expect and no hours yet.")
    note(yr, 35, 1, "Hours available has no year total: hours carried from one month to the next would be counted twice.")
    yr.freeze_panes = "B6"
    YM = lambda col: f"IF({CM}>0,INDEX(Year!${col}$20:${col}$31,{CM}),0)"

    # ---------------------------------------------------------------- Statement
    banner(sm, "Retainer Statement", "A one page summary of a client's month. Print it or save it as a PDF and send it with your invoice.", 6)
    for c, w in zip("ABCDEF", (3, 16, 62, 14, 20, 9)): sm.column_dimensions[c].width = w
    key(sm, "Pick the client and the month in the cream cells. Printing starts at the Retainer statement line.", col=2)
    label(sm, 5, 2, "Client"); inp(sm, 5, 3, data["stmt"][0], align="left")
    label(sm, 6, 2, "Month"); inp(sm, 6, 3, data["stmt"][1], MON, "left")
    list_dv(sm, "C5", ref=RB, msg="Pick a client from the Retainers tab."); list_dv(sm, "C6", ref=MLIST, msg="Pick one of the twelve months you track.")
    for r, lab, f in ((5, "Client no.", f'=IF(C5="",0,IFERROR(MATCH(C5,{RB},0),0))'),
                      (6, "Month no.", f"=IF(ISNUMBER(C6),IFERROR(MATCH(DATE(YEAR(C6),MONTH(C6),1),{MLIST},0),0),0)"),
                      (7, "Key", "=IF(AND(F5>0,F6>0),F5*100+F6,-1)"),
                      (8, "Row on Months tab", "=IF(F7>0,(F5-1)*12+F6,0)"),
                      (9, "Entries", f"=COUNTIF({TG},F7)")):
        a = sm.cell(r, 5, lab); a.font = font(8, color=GREY); a.alignment = Alignment(horizontal="right", vertical="center")
        x = sm.cell(r, 6, f); x.font = font(8, color=GREY); x.number_format = "0"; x.alignment = Alignment(horizontal="center", vertical="center")
    sm.cell(4, 5, "Helper cells, please leave").font = font(8, color=GREY, italic=True)
    def sline(r, lab, f, fmt="@", bold=False):
        a = sm.cell(r, 2, lab); a.font = font(10, color=GREY); a.alignment = Alignment(vertical="center")
        x = sm.cell(r, 3, f); x.font = font(11 if bold else 10, bold); x.number_format = fmt; x.alignment = Alignment(horizontal="left", vertical="center")
        sm.row_dimensions[r].height = 20
    sm.row_dimensions[7].height = 8
    sect(sm, 8, 2, "RETAINER STATEMENT", 4); sm.cell(8, 2).font = font(13, False, NAVY, HEAD); sm.row_dimensions[8].height = 30
    sline(9, "From", f'={NAME}&""')
    sline(10, "For", f'=IF(F5>0,INDEX({RB},F5)&"","Pick a client above")', bold=True)
    sline(11, "Service", f'=IF(F5>0,INDEX(Retainers!$C${RT0}:$C${RT1},F5)&"","")')
    sline(12, "Month", f'=IF(F6>0,INDEX({MLIST},F6),"Pick a month above")', MON, bold=True)
    sline(13, "Amounts in", f'={CUR}&""')
    def srow2(r, lab, f, fmt, bold=False, cream=False):
        sm.merge_cells(start_row=r, start_column=2, end_row=r, end_column=3)
        a = sm.cell(r, 2, lab); a.font = font(10, bold); a.alignment = Alignment(vertical="center", indent=1)
        x = sm.cell(r, 4, f); x.font = font(10, bold); x.number_format = fmt; x.alignment = Alignment(horizontal="right", vertical="center")
        for c in (2, 3, 4):
            sm.cell(r, c).border = bottom
            if cream: sm.cell(r, c).fill = fill(CREAM)
        sm.row_dimensions[r].height = 20
    MI = lambda col: f'=IF($F$8>0,INDEX({MC(col)},$F$8),"")'
    sect(sm, 14, 2, "HOURS", 4)
    for r, lab, col, b in ((15, "Hours included this month", "G", False), (16, "Hours carried in from last month", "H", False), (17, "Hours available", "I", True),
                           (18, "Hours used", "J", True), (19, "Hours left", "K", False), (20, "Hours that carry to next month", "R", False), (21, "Extra hours", "L", True)):
        srow2(r, lab, MI(col), HRS, b)
    sect(sm, 22, 2, "AMOUNTS", 4)
    srow2(23, "Monthly fee", MI("F"), MONEY)
    srow2(24, "Rate for an extra hour", f'=IF($F$5>0,INDEX(Retainers!$N${RT0}:$N${RT1},$F$5),"")', MONEY)
    srow2(25, "Extra hours to bill", MI("M"), MONEY)
    srow2(26, "Total for the month", MI("N"), MONEY, True, True)
    sect(sm, 27, 2, "WORK DONE THIS MONTH", 4)
    for c, lab in ((2, "Date"), (3, "What was done"), (4, "Hours")):
        x = sm.cell(28, c, lab); x.fill = fill(TEAL); x.font = font(10, True, WHITE); x.alignment = Alignment(horizontal="left" if c == 3 else "center", vertical="center", indent=1 if c == 3 else 0)
    sm.row_dimensions[28].height = 22
    TC = f"'Time Log'!$C${T0}:$C${T1}"
    for n in range(1, NSL + 1):
        r = SL0 + n - 1; mt = f"MATCH({n},{TJ},0)"
        a = sm.cell(r, 2, f'=IFERROR(INDEX({TA},{mt}),"")'); a.number_format = "d mmm"; a.alignment = Alignment(horizontal="center", vertical="center")
        b = sm.cell(r, 3, f'=IFERROR(INDEX({TC},{mt})&"","")'); b.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        d = sm.cell(r, 4, f'=IFERROR(INDEX({TD},{mt}),"")'); d.number_format = HRS; d.alignment = Alignment(horizontal="right", vertical="center")
        for x in (a, b, d): x.font = font(10); x.border = bottom
        sm.row_dimensions[r].height = 18
    RE = SL0 + NSL
    srow2(RE, "Hours listed above", f"=ROUND(SUM(D{SL0}:D{RE - 1}),2)", HRS, True, True)
    n_ = sm.cell(RE + 1, 2, f'=IF($F$7<0,"",IF($F$9>{NSL},"Showing the first {NSL} of "&$F$9&" entries. Hours used counts all of them.","Entries this month: "&$F$9))')
    n_.font = font(9, color=GREY, italic=True); n_.alignment = Alignment(vertical="center", indent=1)
    sm.page_setup.orientation = "portrait"; sm.page_setup.fitToWidth = 1; sm.page_setup.fitToHeight = 1; sm.sheet_properties.pageSetUpPr.fitToPage = True
    sm.print_area = f"A1:D{RE + 1}" if os.environ.get("PREVIEW") else f"B8:D{RE + 1}"

    # ---------------------------------------------------------------- Dashboard
    db.column_dimensions["A"].width = 3
    for c in range(2, 14): db.column_dimensions[L(c)].width = 13.5
    db.column_dimensions["N"].width = 3
    banner(db, "Your Retainers at a Glance", None, 14)
    def Q(x): return f"FIXED(ROUND({x},0)+0,0)"
    def Q2(x): return f"FIXED(ROUND({x},2)+0,2)"
    def H2(x): return f'ROUND({x},2)&""'
    mname = lambda d_: "CHOOSE(MONTH(%s),%s)&\" \"&YEAR(%s)" % (d_, mnames, d_)
    db["B3"] = f'=IF({NAME}="","",{NAME}&"   |   ")&"Amounts in "&{CUR}&IF({CM}>0,"   |   Month shown: "&{mname(NOW)},"")'
    def card(r, c, lab, formula, sub, fmt=MONEY0, accent=NAVY, size=20):
        for k in range(3): db.merge_cells(start_row=r + k, start_column=c, end_row=r + k, end_column=c + 2)
        for rr in range(r, r + 3):
            for cc in range(c, c + 3):
                x = db.cell(rr, cc); x.fill = fill(CREAM); x.border = Border(left=Side(style="thick", color=accent) if cc == c else None)
        a = db.cell(r, c, lab); a.font = font(9, True, GREY); a.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        v = db.cell(r + 1, c, formula); v.font = font(size, False, accent, HEAD); v.number_format = fmt; v.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        s = db.cell(r + 2, c, sub); s.font = font(9, color=GREY); s.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        db.row_dimensions[r].height = 20; db.row_dimensions[r + 1].height = 32; db.row_dimensions[r + 2].height = 20
    card(5, 2, "RETAINER FEES THIS MONTH", "=" + YM("D"), f'="Retainers running: "&{YM("C")}', accent=NAVY)
    card(5, 5, "HOURS USED THIS MONTH", "=" + YM("H"), f'="Of "&{H2(YM("G"))}&" available"', fmt='0.00 "h"', accent=TEAL)
    card(5, 8, "EXTRA HOURS TO BILL", "=" + YM("E"), f'="Extra hours this month: "&{H2(YM("I"))}', accent=CORAL)
    card(5, 11, "BILLED SO FAR THIS YEAR", "=Year!$E$16", f'=IF(ISNUMBER(Year!$I$16),"Real hourly rate: "&{Q2("Year!$I$16")},"No hours logged yet")', accent=MUST)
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
    section(9, 2, "This month, client by client", 12)
    thead(10, 2, ["Client", "Hours included", "Carried in", "Hours used", "Hours left", "Extra hours", "Extra to bill", "To bill", "Status"], [3, 1, 1, 1, 1, 1, 1, 1, 2])
    for i in range(NR):
        r = 11 + i; rr = RT0 + i
        tcell(r, 2, f'=IF(Retainers!$L${rr}=1,Retainers!$B${rr}&"","")', span=3, align="left", bold=True)
        for c, col, fmt in ((5, "G", HRS), (6, "H", HRS), (7, "J", HRS), (8, "K", HRS), (9, "L", HRS), (10, "M", MONEY0), (11, "N", MONEY0), (12, "P", "@")):
            tcell(r, c, f'=IF(AND({CM}>0,Retainers!$L${rr}=1),INDEX({MC(col)},{i * 12}+{CM}),"")', fmt, span=2 if c == 12 else 1, align="center" if c == 12 else "right", bold=c in (7, 11))
    db.conditional_formatting.add("L11:L20", FormulaRule(formula=[f'$L11="{S_OVER}"'], font=red))
    db.conditional_formatting.add("L11:L20", FormulaRule(formula=[f'$L11="{S_NEAR}"'], font=amber))
    db.conditional_formatting.add("L11:L20", FormulaRule(formula=[f'$L11="{S_OK}"'], font=green))
    db.conditional_formatting.add("B11:M20", FormulaRule(formula=[f'$L11="{S_OFF}"'], font=Font(name=BODY, size=10, color="A9ADBB")))
    db.row_dimensions[21].height = 10
    section(22, 2, "Hours each month: available and used", 7); section(22, 10, "The year so far", 4)
    ch = BarChart(); ch.type = "col"; ch.grouping = "clustered"; ch.overlap = -10; ch.gapWidth = 60
    for j, (col, nm, color) in enumerate(((7, "Hours available", SAGE), (8, "Hours used", NAVY))):
        ch.add_data(Reference(yr, min_col=col, min_row=20, max_row=31), titles_from_data=False)
        s_ = ch.series[j]; s_.tx = SeriesLabel(v=nm); s_.graphicalProperties.solidFill = color; s_.graphicalProperties.line.solidFill = color
    ch.set_categories(Reference(yr, min_col=1, min_row=20, max_row=31))
    ch.legend.position = "b"; ch.height = 8.6; ch.width = 18.2
    ch.y_axis.majorGridlines = None; ch.x_axis.delete = False; ch.y_axis.delete = False; ch.y_axis.numFmt = '0'; ch.y_axis.scaling.min = 0
    db.add_chart(ch, "B23")
    low = f"MATCH(SMALL(Year!$K$6:$K$15,1),Year!$K$6:$K$15,0)"
    year_rows = [("Fees so far", "=Year!$C$16", MONEY0, False), ("Extra hours billed so far", "=Year!$D$16", MONEY0, False), ("Total so far", "=Year!$E$16", MONEY0, True),
                 ("Hours used so far", "=Year!$G$16", HRS, False), ("Share of included hours used", "=Year!$H$16", PCT, False), ("Real hourly rate", "=Year!$I$16", MONEY, True),
                 ("Lowest real hourly rate", f'=IF(COUNT(Year!$K$6:$K$15)>0,INDEX(Year!$I$6:$I$15,{low}),"")', MONEY, False),
                 ("It belongs to", f'=IF(COUNT(Year!$K$6:$K$15)>0,INDEX(Year!$A$6:$A$15,{low})&"","")', "@", False),
                 ("Fees for the full year", "=Year!$J$16", MONEY0, False)]
    for i, (lab, f, fmt, b) in enumerate(year_rows):
        r = 23 + i
        tcell(r, 10, lab, span=2, align="left", bold=b); tcell(r, 12, f, fmt, span=2, bold=b)
    for r in range(32, HC0 - 2): db.row_dimensions[r].height = 20
    db.row_dimensions[HC0 - 2].height = 10
    section(HC0 - 1, 2, "Health check", 12)
    cnt = lambda s: f'COUNTIFS({MC("B")},{CM},{MC("P")},"{s}")'
    lines = [
        f'=IF({CM}=0,"This month: the date in use is outside the year you track. Check the first month on the Settings tab.",'
        f'"This month: fees of "&{Q(YM("D"))}&" from retainers, plus "&{Q(YM("E"))}&" to bill for extra hours. Retainers running: "&{YM("C")}&".")',
        f'=IF({CM}=0,"Over their hours: not checked.",IF({cnt(S_OVER)}=0,"Over their hours: no client is over this month.",'
        f'"Over their hours: "&{cnt(S_OVER)}&" this month, with "&{H2(YM("I"))}&" extra hours so far. Tell the client before the invoice does."))',
        f'=IF({CM}=0,"Nearly used: not checked.",IF({cnt(S_NEAR)}=0,"Nearly used: nobody is close to the limit yet.",'
        f'"Nearly used: "&{cnt(S_NEAR)}&" this month, at "&ROUND({WARN}*100,0)&"% of the hours or more. A good moment for a heads up."))',
        f'=IF({CM}=0,"No hours yet: not checked.",IF({YM("C")}=0,"No hours yet: no retainer is running this month.",IF({cnt(S_NONE)}=0,"No hours yet: every running retainer has hours logged this month.",'
        f'"No hours yet: "&{cnt(S_NONE)}&" running this month with nothing logged. Unused hours are fine, forgotten ones are not.")))',
        f'=IF(ISNUMBER(Year!$I$16),"Real hourly rate: "&{Q2("Year!$I$16")}&" across all retainers so far. Lowest: "&INDEX(Year!$A$6:$A$15,{low})&" at "&{Q2(f"INDEX(Year!$I$6:$I$15,{low})")}&".",'
        f'"Real hourly rate: log some hours to see what an hour of retainer work really earns you.")',
        f'=IF(\'Time Log\'!$M$8>0,"Time log: "&\'Time Log\'!$M$8&" rows need a look. See the Check column on the Time Log tab.","Time log: every row you typed is counted. Rows counted: "&\'Time Log\'!$M$6&".")',
    ]
    for i, f in enumerate(lines):
        r = HC0 + i
        db.merge_cells(start_row=r, start_column=2, end_row=r, end_column=13)
        x = db.cell(r, 2, f); x.font = font(10); x.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        for c in range(2, 14): db.cell(r, c).border = bottom
        db.row_dimensions[r].height = 22
    db.conditional_formatting.add(f"B{HC0 + 1}", FormulaRule(formula=[f'AND(LEFT($B${HC0 + 1},17)="Over their hours:",ISNUMBER(SEARCH("extra hours",$B${HC0 + 1})))'], font=red))
    n = db.cell(HC0 + 7, 2, "Nothing to type on this page. Every figure comes from the Retainers and Time Log tabs."); n.font = font(9, color=GREY, italic=True)
    db.page_setup.orientation = "portrait"; db.page_setup.fitToWidth = 1; db.page_setup.fitToHeight = 1; db.sheet_properties.pageSetUpPr.fitToPage = True
    db.print_area = f"A1:N{HC0 + 7}"

    # ---------------------------------------------------------------- Start Here
    st.column_dimensions["A"].width = 3; st.column_dimensions["B"].width = 5; st.column_dimensions["C"].width = 108; st.column_dimensions["D"].width = 3
    banner(st, "Freelance Retainer Tracker", "See at any moment how many hours each retainer client has used, what is left, and what to bill. Works in Google Sheets and Excel.", 4)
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
    step(">", "A retainer is steady money, until the hours quietly run over and you work the last week of the month for free. This file keeps count for you. Log your hours as you go and it shows, for every client and every month, what was included, what is used, what is left, what rolls over and what the extra hours come to. At the end of the month it writes a one page statement you can send with your invoice.")
    gap()
    h("Set up in fifteen minutes")
    step(1, "Settings tab: type your business name and currency label. Type any date in the first month of the year you want to track.")
    step(2, "Retainers tab: one row for each retainer. Type the client, the monthly fee and the hours it includes.")
    step(3, "Still on the Retainers tab: type what you charge for an extra hour, or leave it empty to use the same rate as an included hour. Pick Yes under Unused hours roll over? if your agreement lets hours move to the next month.")
    step(4, "Type the start date, and the end date if the retainer has one.")
    step(5, "Time Log tab: add a row each time you work for a retainer client. Date, client, what you did, hours.")
    step(6, "Open the Dashboard.")
    gap()
    h("The habit")
    step(">", "During the month: log your hours the day you work them. A glance at the Dashboard tells you who is close to the limit, so you can warn the client before the hours are gone and not after.")
    step(">", "At the end of the month: open the Statement tab, pick the client and the month, and print it or save it as a PDF. It lists the work done, the hours used and the amount to bill.")
    step(">", "When a retainer changes: if the fee or the hours change during the year, type an end date on the old row and add a new row under a slightly different name, for example Harbor and Pine (from July).")
    gap()
    h("How the hours are counted")
    step(">", "Hours available in a month are the included hours plus any hours carried in from the month before.")
    step(">", "Roll over: unused hours move to the next month only, and carried hours are used first. If they are still unused a month later they are gone. Most hours to carry sets a ceiling.")
    step(">", "Extra hours are the hours you worked beyond the hours available. They are billed at your extra hour rate.")
    step(">", "A month counts in full if the retainer runs on any day of it. The file does not split a fee for a part month.")
    step(">", "Status says Nearly used once a client reaches 80% of the hours available. You can change that share on the Settings tab.")
    gap()
    h("What each tab gives you")
    step(">", "Dashboard: fees, hours used and extra hours for the month you are in, every client side by side with a status, a chart of the year and a health check in plain sentences.")
    step(">", "Retainers: up to 10 retainers with fee, hours, extra hour rate, roll over rule, start and end.")
    step(">", "Time Log: 1,000 rows. A Check column tells you if a row is counted, and why not if it is not.")
    step(">", "Months: every retainer in every month of the year, with filters.")
    step(">", "Year: fees, extra hours billed and the real hourly rate of each retainer so far, and the twelve months side by side.")
    step(">", "Statement: a one page summary of one client's month, ready to print.")
    gap()
    h("Clearing the sample data")
    step(1, "The first file arrives filled in for a sample designer so you can see how everything reads. A second, blank file is included if you would rather start clean.")
    step(2, "To clear the sample yourself: select the CREAM cells on the Retainers and Time Log tabs and press Delete. Then put your own details on the Settings tab and empty the Report date.")
    step(3, "Leave the GREY cells alone. They hold the formulas. If you delete one by accident, copy the same cell from the row above and paste it back.")
    gap()
    h("Opening the file")
    step(">", "Google Sheets: upload the file to Google Drive, open it, then choose File, Save as Google Sheets.")
    step(">", "Excel: open the file directly (Excel 2010 or later, Windows or Mac). If you see Protected View, click Enable Editing.")
    step(">", "Dates: type them the way your computer writes dates.")
    gap()
    h("Good to know")
    step(">", "The file tracks one year of twelve months. For the next year, save a copy, clear the Time Log and move the first month on the Settings tab.")
    step(">", "It follows the rules you type, not your contract. Check that the roll over rule and the extra hour rate match what you agreed with each client. The statement is a summary, not an invoice.")
    step(">", "The names and amounts in the sample are invented. For personal and single business use. Please do not share or resell the file. Made by Inkwell and Co.")
    st.sheet_view.zoomScale = 110

    for ws in (rt, tl, mo, yr, se, st):
        ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    if os.environ.get("PREVIEW"):
        rt.print_area = "A1:S21"; tl.print_area = "A1:M34"; mo.print_area = "A1:R41"; yr.print_area = "A1:K35"; se.print_area = "A1:D30"; st.print_area = f"A1:D{R[0]}"
        for ws in (rt, tl, mo, yr, se, st): ws.page_setup.fitToHeight = 1
        st.page_setup.orientation = "portrait"
    wb.active = 0
    wb.save(out)
    return out

if __name__ == "__main__":
    print("saved", build(sys.argv[1], empty=len(sys.argv) > 2 and sys.argv[2] == "empty"))
