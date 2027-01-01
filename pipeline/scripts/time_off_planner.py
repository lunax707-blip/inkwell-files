# Freelance Time Off Planner workbook (rotation A, eleventh spreadsheet).
# Usage: python3 time_off_planner.py out.xlsx [empty]      (PREVIEW=1 adds tight print areas for rendering tabs)
# Or import and call build(out, empty=False, data=None) with a data dict (used by the verify script for stress files).
# Tabs: Start Here, Dashboard, Time Off, Year, Fund, Settings, Days (helper, one row for each day of the year).
# Only functions that exist in both Excel and Google Sheets are used. Amounts inside sentences use FIXED(), never TEXT().
# Conditional format rules only point at cells on their own sheet.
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
T0, T1 = 6, 65               # time off rows (60)
D0, D1 = 6, 371              # one row for each day (366)
H0, H1 = 37, 60              # Settings: never work days (24)
K0, NK = 29, 6               # Settings: kinds of time off
W0 = 15                      # Settings: Monday row
HC0 = 37                     # Dashboard: first health check row
NNEXT = 6                    # Dashboard: next breaks shown
MONEY, MONEY0, MZ, DATE, MON = '#,##0.00', '#,##0', '#,##0.00;-#,##0.00;', 'd mmm yyyy', 'mmm yyyy'
DZ = '0.0;-0.0;'
D = dt.date
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
WEEK = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
DEF_KINDS = ["Holiday", "Rest", "Family", "Sick", "Appointments", "Learning"]
K_OK, K_PART, K_FIRST, K_ORDER, K_OUT = "Counted", "Counted. Part of it is outside the year you plan", "Add the first day", "The last day is before the first day", "Outside the year you plan"
K_OVER, K_NONE = "Overlaps another row. Each day is counted once in the totals", "No working days in these dates"
N_OK, N_DATE, N_OUT, N_TWICE, N_OFF = "Counted", "Add the date", "Outside the year you plan", "Listed twice. Counted once", "Not counted. You do not work that day anyway"

def fill(c): return PatternFill("solid", start_color=c, end_color=c)
def font(size=10, bold=False, color=INK, name=BODY, italic=False): return Font(name=name, size=size, bold=bold, color=color, italic=italic)
thin = Side(style="thin", color=LINE)
box = Border(left=thin, right=thin, top=thin, bottom=thin)
bottom = Border(bottom=thin)

# ------------------------------------------------------------------ sample data
def sample():
    S = dict(name="Your Name Studio", currency="USD", report=D(2027, 4, 14), first=D(2027, 1, 1), week=["Yes"] * 5 + [None, None],
             hours=5, goal=72000, start=1500, want=40, kinds=list(DEF_KINDS))
    holidays = [("New Year's Day", D(2027, 1, 1)), ("Spring bank holiday", D(2027, 5, 3)), ("Summer bank holiday", D(2027, 8, 30)), ("National day", D(2027, 9, 23)),
                ("Town festival", D(2027, 11, 6)), ("Studio closed for the year end", D(2027, 12, 29)), ("Studio closed for the year end", D(2027, 12, 30)),
                ("Studio closed for the year end", D(2027, 12, 31))]
    off = [("Long weekend away", "Rest", D(2027, 2, 12), D(2027, 2, 15), None, "Friday and Monday off"),
           ("Sick day", "Sick", D(2027, 3, 3), None, None, "Logged afterwards"),
           ("Spring break", "Holiday", D(2027, 3, 29), D(2027, 4, 2), None, "Told clients on 1 March"),
           ("Dentist, morning off", "Appointments", D(2027, 4, 21), None, "Yes", None),
           ("Design conference", "Learning", D(2027, 5, 13), D(2027, 5, 14), None, "Two days with no client work"),
           ("Summer holiday", "Holiday", D(2027, 7, 19), D(2027, 8, 6), None, "Three weeks. Out of office from 16 July"),
           ("Family visit", "Family", D(2027, 9, 17), D(2027, 9, 21), None, None),
           ("School break, mornings only", "Family", D(2027, 10, 25), D(2027, 10, 29), "Yes", "Half days all week"),
           ("Rest day after the autumn launch", "Rest", D(2027, 11, 12), None, None, None),
           ("Year end break", "Holiday", D(2027, 12, 20), D(2027, 12, 31), None, "The last three days are studio closure days")]
    fund = [(1200, None), (1100, 550), (1250, 300), (600, 1100)] + [(None, None)] * 8
    return dict(settings=S, holidays=holidays, off=off, fund=fund)

def blank():
    return dict(settings=dict(name="", currency="USD", report=None, first=None, week=["Yes"] * 5 + [None, None], hours=None, goal=None, start=None, want=None,
                              kinds=list(DEF_KINDS)), holidays=[], off=[], fund=[(None, None)] * 12)

# ------------------------------------------------------------------ workbook
def build(out, empty=False, data=None):
    data = data or (blank() if empty else sample())
    S = data["settings"]
    wb = Workbook()
    wb.properties.title = "Freelance Time Off Planner"; wb.properties.creator = "Inkwell and Co"
    st = wb.active; st.title = "Start Here"
    db = wb.create_sheet("Dashboard"); to = wb.create_sheet("Time Off"); yr = wb.create_sheet("Year"); fu = wb.create_sheet("Fund")
    se = wb.create_sheet("Settings"); dy = wb.create_sheet("Days")
    for ws, col in ((st, NAVY), (db, CORAL), (to, MUST), (yr, TEAL), (fu, SAGE), (se, "8A8FA3"), (dy, "C9CCD6")):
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
    def helper(ws, r, c, v, fmt='General'):
        x = calc(ws, r, c, v, fmt, "center"); x.font = font(8, color=GREY); return x
    def label(ws, r, c, text, bold=True, h=22):
        a = ws.cell(r, c, text); a.font = font(10, bold); a.alignment = Alignment(vertical="center"); ws.row_dimensions[r].height = h
        return a
    def note(ws, r, c, text):
        n = ws.cell(r, c, text); n.font = font(9, color=GREY, italic=True); n.alignment = Alignment(vertical="center", indent=1)
    def sect(ws, r, c, text, c2=None):
        x = ws.cell(r, c, text); x.font = font(9, True, TEAL); x.alignment = Alignment(vertical="bottom"); ws.row_dimensions[r].height = 24
        for cc in range(c, (c2 or c) + 1): ws.cell(r, cc).border = Border(bottom=Side(style="medium", color=TEAL))
    red = Font(name=BODY, size=10, bold=True, color="A3311A")
    amber = Font(name=BODY, size=10, bold=True, color="9A6A0B")
    def list_dv(ws, rng, ref, msg, warn=True):
        dv = DataValidation(type="list", formula1=ref, allow_blank=True, showErrorMessage=True, error=msg, errorStyle="warning" if warn else "stop")
        ws.add_data_validation(dv); dv.add(rng)
    def date_dv(ws, rng):
        dv = DataValidation(type="date", operator="greaterThan", formula1="36525", allow_blank=True, showErrorMessage=True,
                            error="Type a date the way your computer writes dates, for example 14/3/2027 or 3/14/2027.")
        ws.add_data_validation(dv); dv.add(rng)
    def num_dv(ws, rng, lo="0", msg="Type a number."):
        dv = DataValidation(type="decimal", operator="greaterThanOrEqual", formula1=lo, allow_blank=True, showErrorMessage=True, error=msg)
        ws.add_data_validation(dv); dv.add(rng)
    def get(seq, i, n): return seq[i] if i < len(seq) else (None,) * n
    mnames = ",".join('"%s"' % m for m in MONTHS)
    mname = lambda d_: "CHOOSE(MONTH(%s),%s)&\" \"&YEAR(%s)" % (d_, mnames, d_)
    def Q(x): return f"FIXED(ROUND({x},0)+0,0)"

    # cell names used across tabs
    NAME, CUR, YS, YE, NOW = "Settings!$C$5", "Settings!$C$6", "Settings!$C$10", "Settings!$C$11", "Settings!$C$12"
    WKR = f"Settings!$C${W0}:$C${W0 + 6}"; WKN, HOURS, GOALIN, STARTIN, WANTIN = "Settings!$C$22", "Settings!$C$23", "Settings!$C$25", "Settings!$C$26", "Settings!$C$27"
    KINDS = f"Settings!$C${K0}:$C${K0 + NK - 1}"; HOLS = f"Settings!$C${H0}:$C${H1}"
    def DY(c): return f"Days!${c}${D0}:${c}${D1}"
    def TX(c): return f"'Time Off'!${c}${T0}:${c}${T1}"
    FM = lambda r: f"Fund!$M${r}"
    WK, PH, TOFF, LEFT, GOAL, DAYV, DAYP, LIFT, SHARE, HOURV, CM, BAL, PLANBAL, LOW, NEED, START = [FM(r) for r in range(6, 22)]

    # ---------------------------------------------------------------- Settings
    for c, w in zip("ABCDE", (3, 42, 30, 104, 8)): se.column_dimensions[c].width = w
    banner(se, "Settings", "Fill this in once. Every other tab reads from here.", 5)
    def srow(r, lab, n_):
        label(se, r, 2, lab); note(se, r, 4, n_)
    sect(se, 4, 2, "YOUR DETAILS", 4)
    srow(5, "Business name", "Shown on the dashboard."); inp(se, 5, 3, S["name"], align="left")
    srow(6, "Currency label", "Text only, for example USD, EUR, GBP, SAR."); inp(se, 6, 3, S["currency"], align="left")
    srow(7, "Report date (optional)", "Leave empty to use today's date. The sample file has a fixed date so it stays readable."); inp(se, 7, 3, S["report"], DATE, "left")
    sect(se, 8, 2, "THE YEAR YOU PLAN", 4)
    srow(9, "Any date in the first month", "The plan runs for twelve months from the first day of that month. Empty means January of this year."); inp(se, 9, 3, S["first"], DATE, "left")
    srow(10, "The year starts on", "Worked out for you."); calc(se, 10, 3, "=IF(ISNUMBER(C9),DATE(YEAR(C9),MONTH(C9),1),DATE(YEAR(C12),1,1))", DATE, "left")
    srow(11, "The year ends on", "Worked out for you."); calc(se, 11, 3, "=DATE(YEAR(C10),MONTH(C10)+12,1)-1", DATE, "left")
    srow(12, "Today, for this file", "The report date if you typed one, or else today."); calc(se, 12, 3, "=IF(ISNUMBER(C7),C7,TODAY())", DATE, "left")
    srow(13, "Days in the year", "365 or 366."); calc(se, 13, 3, "=C11-C10+1", "0", "left")
    sect(se, 14, 2, "YOUR WORKING WEEK", 4)
    for i, wd in enumerate(WEEK):
        srow(W0 + i, wd, "Choose Yes for each day you normally work. Leave the others empty." if i == 0 else ""); inp(se, W0 + i, 3, get(S["week"], i, 1) if i < len(S["week"]) else None, align="left")
    list_dv(se, f"C{W0}:C{W0 + 6}", '"Yes"', "Choose Yes or leave the cell empty.", warn=False)
    srow(22, "Working days in your week", "Worked out for you."); calc(se, 22, 3, f'=COUNTIF(C{W0}:C{W0 + 6},"Yes")', "0", "left")
    srow(23, "Billable hours on a working day (optional)", "Hours you can charge for, not hours at the desk. Used for the income you need for each billable hour."); inp(se, 23, 3, S["hours"], "0.0", "left")
    sect(se, 24, 2, "MONEY", 4)
    srow(25, "Income goal for the year", "What you want to earn over these twelve months, before tax."); inp(se, 25, 3, S["goal"], MONEY, "left")
    srow(26, "Time off fund at the start of the year", "Money already put aside to pay yourself on days off. Empty means nothing yet."); inp(se, 26, 3, S["start"], MONEY, "left")
    srow(27, "Days off you want this year (optional)", "Working days, not counting the never work days below. The dashboard compares your plan with it."); inp(se, 27, 3, S["want"], "0.0", "left")
    num_dv(se, "C23", msg="Type a number of hours, for example 5."); num_dv(se, "C25:C27", msg="Type a number without a currency sign.")
    date_dv(se, "C7"); date_dv(se, "C9")
    sect(se, 28, 2, "KINDS OF TIME OFF", 4)
    for i in range(NK):
        srow(K0 + i, f"Kind {i + 1}", "Rename these to fit your life. They fill the Kind list on the Time Off tab." if i == 0 else "")
        inp(se, K0 + i, 3, S["kinds"][i] if i < len(S["kinds"]) else None, align="left")
    sect(se, 35, 2, "DAYS YOU NEVER WORK: PUBLIC HOLIDAYS AND FIXED CLOSURES", 4)
    heads(se, ["Name", "Date", "Check"], calc=(4,), row=36, h=24, col0=2)
    for i in range(H1 - H0 + 1):
        r = H0 + i; nme, dte = get(data["holidays"], i, 2)
        inp(se, r, 2, nme, align="left"); inp(se, r, 3, dte, DATE, "left")
        calc(se, r, 4, f'=IF(AND(B{r}="",C{r}=""),"",IF(NOT(ISNUMBER(C{r})),"{N_DATE}",IF(OR(C{r}<$C$10,C{r}>$C$11),"{N_OUT}",IF(COUNTIF($C${H0}:C{r},C{r})>1,"{N_TWICE}",'
                       f'IF(INDEX($C${W0}:$C${W0 + 6},WEEKDAY(C{r},2))<>"Yes","{N_OFF}","{N_OK}")))))', "@", "left")
        helper(se, r, 5, f'=IF(D{r}="",0,IF(OR(D{r}="{N_OK}",LEFT(D{r},11)="Not counted"),1,2))')
        se.row_dimensions[r].height = 20
    date_dv(se, f"C{H0}:C{H1}")
    se.conditional_formatting.add(f"D{H0}:D{H1}", FormulaRule(formula=[f"$E{H0}=2"], font=red))
    note(se, H1 + 1, 2, "A day on this list is never counted as time off and never as a working day. List each date once. Column E is a helper, leave it as it is.")
    se.freeze_panes = "A4"

    # ---------------------------------------------------------------- Days (helper)
    for c, w in zip("ABCDEFGHIJKL", (13, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9)): dy.column_dimensions[c].width = w
    banner(dy, "Days", "A helper tab: one row for each day of your year. Nothing to type here, please leave it as it is.", 12, col=1)
    heads(dy, ["Date", "Month no.", "Work week day", "Never work day", "Can work", "Full rows", "Half rows", "Off", "Taken", "To come", "Code", "Worked"], calc=range(1, 13), h=30)
    for i in range(D1 - D0 + 1):
        r = D0 + i
        calc(dy, r, 1, f'=IF({YS}+{i}<={YE},{YS}+{i},"")', DATE, "center")
        calc(dy, r, 2, f'=IF(A{r}="",0,(YEAR(A{r})-YEAR({YS}))*12+MONTH(A{r})-MONTH({YS})+1)', "0", "center")
        calc(dy, r, 3, f'=IF(A{r}="",0,IF(INDEX({WKR},WEEKDAY(A{r},2))="Yes",1,0))', "0", "center")
        calc(dy, r, 4, f'=IF(C{r}=1,IF(COUNTIF({HOLS},A{r})>0,1,0),0)', "0", "center")
        calc(dy, r, 5, f'=C{r}-D{r}', "0", "center")
        calc(dy, r, 6, f'=IF(E{r}=1,COUNTIFS({TX("C")},"<="&A{r},{TX("L")},">="&A{r},{TX("M")},2),0)', "0", "center")
        calc(dy, r, 7, f'=IF(E{r}=1,COUNTIFS({TX("C")},"<="&A{r},{TX("L")},">="&A{r},{TX("M")},1),0)', "0", "center")
        calc(dy, r, 8, f'=IF(F{r}>0,1,IF(G{r}>0,0.5,0))', "General", "center")
        calc(dy, r, 9, f'=IF(A{r}="",0,IF(A{r}<{NOW},H{r},0))', "General", "center")
        calc(dy, r, 10, f'=H{r}-I{r}', "General", "center")
        calc(dy, r, 11, f'=IF(A{r}="","",IF(C{r}=0,"w",IF(D{r}=1,"H",IF(H{r}>0,IF(A{r}<{NOW},"T","P"),""))))', "@", "center")
        calc(dy, r, 12, f'=E{r}-H{r}', "General", "center")
    dy.freeze_panes = "A6"

    # ---------------------------------------------------------------- Time Off
    for c, w in zip("ABCDEFGHIJKLMNOPQ", (32, 15, 13, 13, 8, 38, 10, 10, 12, 10, 50, 11, 7, 7, 12, 7, 7)): to.column_dimensions[c].width = w
    banner(to, "Time Off", "One row for each break, long or short. Type the first and the last day. The file counts only the days you would have worked.", 17, col=1)
    key(to, "Type in the CREAM cells. GREY cells are worked out for you. Leave the last day empty for a single day. Columns L to Q are helpers.")
    heads(to, ["What", "Kind", "First day", "Last day", "Half days?", "Notes", "Working days off", "Calendar days", "Pay to cover", "Days until", "Check",
               "Last day used", "State", "Rows on these dates", "Sort key", "Kind no.", "Row check"], calc=range(7, 18), h=34)
    for i in range(T1 - T0 + 1):
        r = T0 + i; a, b, c_, d_, e, f_ = get(data["off"], i, 6)
        inp(to, r, 1, a, align="left"); inp(to, r, 2, b, align="left"); inp(to, r, 3, c_, DATE, "center"); inp(to, r, 4, d_, DATE, "center"); inp(to, r, 5, e, align="center"); inp(to, r, 6, f_, align="left")
        calc(to, r, 7, f'=IF(M{r}=0,0,SUMIFS({DY("E")},{DY("A")},">="&C{r},{DY("A")},"<="&L{r})*M{r}/2)', DZ, "center", bold=True)
        calc(to, r, 8, f'=IF(M{r}=0,0,L{r}-C{r}+1)', '0;-0;', "center")
        calc(to, r, 9, f'=ROUND(G{r}*{DAYP},2)', MZ)
        calc(to, r, 10, f'=IF(M{r}=0,"",IF(L{r}<{NOW},"Taken",IF(C{r}<={NOW},"Now",C{r}-{NOW})))', "0", "center")
        calc(to, r, 11, f'=IF(AND(A{r}="",B{r}="",C{r}="",D{r}="",E{r}=""),"",IF(NOT(ISNUMBER(C{r})),"{K_FIRST}",IF(L{r}<C{r},"{K_ORDER}",IF(M{r}=0,"{K_OUT}",'
                        f'IF(N{r}>1,"{K_OVER}",IF(G{r}=0,"{K_NONE}",IF(OR(C{r}<{YS},L{r}>{YE}),"{K_PART}","{K_OK}")))))))', "@", "left")
        helper(to, r, 12, f'=IF(ISNUMBER(C{r}),IF(ISNUMBER(D{r}),D{r},C{r}),"")', DATE)
        helper(to, r, 13, f'=IF(NOT(ISNUMBER(C{r})),0,IF(L{r}<C{r},0,IF(OR(L{r}<{YS},C{r}>{YE}),0,IF(E{r}="Yes",1,2))))')
        helper(to, r, 14, f'=IF(M{r}=0,0,COUNTIFS($C${T0}:$C${T1},"<="&L{r},$L${T0}:$L${T1},">="&C{r},$M${T0}:$M${T1},">0"))')
        helper(to, r, 15, f'=IF(AND(M{r}>0,N(L{r})>={NOW}),C{r}+ROW()/100000,"")', "0.00000")
        helper(to, r, 16, f'=IF(B{r}="",0,IFERROR(MATCH(B{r},{KINDS},0),0))')
        helper(to, r, 17, f'=IF(K{r}="",0,IF(LEFT(K{r},7)="Counted",1,2))')
        to.row_dimensions[r].height = 20
    date_dv(to, f"C{T0}:D{T1}")
    list_dv(to, f"B{T0}:B{T1}", f"=Settings!$C${K0}:$C${K0 + NK - 1}", "That kind is not on the Settings tab. You can keep it, it is counted under Other or no kind.")
    list_dv(to, f"E{T0}:E{T1}", '"Yes"', "Choose Yes or leave the cell empty.", warn=False)
    to.conditional_formatting.add(f"K{T0}:K{T1}", FormulaRule(formula=[f"$Q{T0}=2"], font=red))
    to.conditional_formatting.add(f"J{T0}:J{T1}", FormulaRule(formula=[f'$J{T0}="Taken"'], font=Font(name=BODY, size=10, color=GREY)))
    to.conditional_formatting.add(f"J{T0}:J{T1}", FormulaRule(formula=[f'$J{T0}="Now"'], font=Font(name=BODY, size=10, bold=True, color=TEAL)))
    to.freeze_panes = "B6"

    # ---------------------------------------------------------------- Year
    yr.column_dimensions["A"].width = 12
    for c in range(2, 33): yr.column_dimensions[L(c)].width = 3.4
    for c, w in zip(range(33, 38), (10, 10, 10, 10, 8)): yr.column_dimensions[L(c)].width = w
    banner(yr, "Your Year", "Every day of your twelve months on one page. Nothing to type here.", 37, col=1)
    key(yr, "T time off taken   |   P time off planned   |   H a day you never work   |   shaded: not in your working week")
    heads(yr, ["Month"] + [str(d_) for d_ in range(1, 32)] + ["Work week days", "Never work days", "Days off", "Days left to work", "Label"], calc=range(1, 38), h=34)
    for c in range(2, 33): yr.cell(5, c).font = font(8, True, WHITE)
    for k in range(12):
        r = 6 + k
        calc(yr, r, 1, f"=DATE(YEAR({YS}),MONTH({YS})+{k},1)", MON, "left", bold=True)
        for d_ in range(1, 32):
            x = calc(yr, r, 1 + d_, f'=IF(MONTH($A{r}+{d_ - 1})=MONTH($A{r}),INDEX({DY("K")},$A{r}+{d_ - 1}-{YS}+1)&"","/")', "@", "center", bold=True)
            x.fill = fill(WHITE); x.font = font(8, True)
        calc(yr, r, 33, f'=SUMIFS({DY("C")},{DY("B")},{k + 1})', "General", "center")
        calc(yr, r, 34, f'=SUMIFS({DY("D")},{DY("B")},{k + 1})', "General", "center")
        calc(yr, r, 35, f'=SUMIFS({DY("H")},{DY("B")},{k + 1})', "General", "center", bold=True)
        calc(yr, r, 36, f'=AG{r}-AH{r}-AI{r}', "General", "center")
        helper(yr, r, 37, f'=CHOOSE(MONTH(A{r}),{mnames})', "@")
        yr.row_dimensions[r].height = 22
    calc(yr, 18, 1, "The year", "@", "left", bold=True)
    for c in range(33, 37): calc(yr, 18, c, f"=SUM({L(c)}6:{L(c)}17)", "General", "center", bold=True).fill = fill(CREAM)
    yr.row_dimensions[18].height = 24
    G = "B6:AF17"
    def grid_rule(code, bg, fg, bold=True):
        yr.conditional_formatting.add(G, FormulaRule(formula=[f'B6="{code}"'], fill=fill(bg), font=Font(name=BODY, size=8, bold=bold, color=fg)))
    grid_rule("T", TEAL, WHITE); grid_rule("P", CORAL, WHITE); grid_rule("H", MUST, INK); grid_rule("w", "E4E6EC", "E4E6EC"); grid_rule("/", "BFC3CF", "BFC3CF")
    legend = [("T", TEAL, WHITE, "Time off taken: before today"), ("P", CORAL, WHITE, "Time off planned: today or later"), ("H", MUST, INK, "A day you never work, from the list on the Settings tab"),
              ("", "E4E6EC", INK, "Not in your working week"), ("", WHITE, INK, "A working day"), ("", "BFC3CF", INK, "Not a date, for example 30 February")]
    for i, (code, bg, fg, text) in enumerate(legend):
        r = 20 + i
        x = yr.cell(r, 2, code or None); x.fill = fill(bg); x.border = box; x.font = font(8, True, fg); x.alignment = Alignment(horizontal="center", vertical="center")
        t = yr.cell(r, 4, text); t.font = font(9, color=GREY); t.alignment = Alignment(vertical="center"); yr.row_dimensions[r].height = 18
    note(yr, 27, 1, "A half day shows the same letter as a full day and counts as 0.5. A break that covers a weekend or a never work day counts only the days you would have worked.")
    yr.freeze_panes = "B6"

    # ---------------------------------------------------------------- Fund
    for c, w in zip("ABCDEFGHIJKLM", (12, 10, 10, 14, 14, 14, 14, 14, 14, 14, 3, 48, 14)): fu.column_dimensions[c].width = w
    banner(fu, "Time Off Fund", "Pay yourself on the days you do not work. The plan shows what to set aside each month and when the fund pays it back.", 13, col=1)
    key(fu, "Type what you really moved in and took out in the CREAM cells. The plan columns follow your Time Off tab and your income goal.")
    heads(fu, ["Month", "Days worked", "Days off, all kinds", "Plan: set aside", "Plan: pay yourself", "Plan: fund at month end", "Moved into the fund", "Taken out of the fund",
               "Your fund at month end", "Ahead of plan, or behind"], calc=(1, 2, 3, 4, 5, 6, 9, 10), h=46)
    for k in range(12):
        r = 6 + k; gi, go = get(data["fund"], k, 2)
        calc(fu, r, 1, f"=Year!$A${r}", MON, "left", bold=True)
        calc(fu, r, 2, f"=Year!$AJ${r}", "General", "center"); calc(fu, r, 3, f"=Year!$AH${r}+Year!$AI${r}", "General", "center")
        calc(fu, r, 4, f"=ROUND(B{r}*$M$11*$M$14,2)", MZ); calc(fu, r, 5, f"=ROUND(C{r}*$M$12,2)", MZ)
        calc(fu, r, 6, f"=ROUND($M$21+SUM(D$6:D{r})-SUM(E$6:E{r}),2)", MONEY, bold=True)
        inp(fu, r, 7, gi, MONEY); inp(fu, r, 8, go, MONEY)
        calc(fu, r, 9, f'=IF({k + 1}<=$M$16,ROUND($M$21+SUM(G$6:G{r})-SUM(H$6:H{r}),2),"")', MONEY, bold=True)
        calc(fu, r, 10, f'=IF({k + 1}<=$M$16,ROUND(I{r}-F{r},2),"")', MONEY)
        fu.row_dimensions[r].height = 22
    calc(fu, 18, 1, "The year", "@", "left", bold=True)
    for c in (2, 3): calc(fu, 18, c, f"=SUM({L(c)}6:{L(c)}17)", "General", "center", bold=True).fill = fill(CREAM)
    for c in (4, 5, 7, 8): calc(fu, 18, c, f"=SUM({L(c)}6:{L(c)}17)", MONEY, bold=True).fill = fill(CREAM)
    for c in (6, 9, 10): calc(fu, 18, c, None).fill = fill(CREAM)
    fu.row_dimensions[18].height = 24
    num_dv(fu, "G6:H17", msg="Type a number without a currency sign.")
    fu.conditional_formatting.add("F6:F17", FormulaRule(formula=["$F6<0"], font=red))
    fu.conditional_formatting.add("J6:J17", FormulaRule(formula=["AND(ISNUMBER($J6),$J6<0)"], font=red))
    heads(fu, ["Your year in numbers", "Value"], calc=(12, 13), col0=12, h=46)
    fu.cell(5, 12).alignment = Alignment(horizontal="left", vertical="center", indent=1)
    side_rows = [
        (6, "Work week days in the year", "=Year!$AG$18", "General", False),
        (7, "Days you never work", "=Year!$AH$18", "General", False),
        (8, "Days off planned", "=Year!$AI$18", "General", True),
        (9, "Days left to work", "=Year!$AJ$18", "General", True),
        (10, "Income goal for the year", f"=MAX(N({GOALIN}),0)", MONEY0, False),
        (11, "Each working day must bring in", "=IF(AND(M9>0,M10>0),ROUND(M10/M9,2),0)", MONEY, True),
        (12, "One day of pay: the goal over all work week days", "=IF(AND(M6>0,M9>0,M10>0),ROUND(M10/M6,2),0)", MONEY, False),
        (13, "Lift your rates by", "=IF(AND(M9>0,M6>0),M6/M9-1,0)", "0.0%", True),
        (14, "Set aside from every payment", "=IF(AND(M6>0,M9>0),(M7+M8)/M6,0)", "0.0%", True),
        (15, "Income needed for each billable hour", f"=IF(AND(N({HOURS})>0,M11>0),ROUND(M11/N({HOURS}),2),0)", MZ, False),
        (16, "Month you are in: 1 to 12, or 0 before the year starts", f"=IF({NOW}<{YS},0,IF({NOW}>{YE},12,(YEAR({NOW})-YEAR({YS}))*12+MONTH({NOW})-MONTH({YS})+1))", "0", False),
        (17, "Your fund now", "=IF(M16=0,M21,INDEX(I6:I17,M16))", MONEY, True),
        (18, "The plan for this month end", "=IF(M16=0,M21,INDEX(F6:F17,M16))", MONEY, False),
        (19, "Lowest month end in the plan", "=MIN(F6:F17)", MONEY, False),
        (20, "Pay needed for the days off still to come", f'=ROUND((SUM({DY("J")})+COUNTIFS({DY("D")},1,{DY("A")},">="&{NOW}))*M12,2)', MONEY, False),
        (21, "Fund at the start of the year", f"=N({STARTIN})", MONEY, False)]
    for r, lab, f, fmt, b in side_rows:
        calc(fu, r, 12, lab, "@", "left", bold=b); y = calc(fu, r, 13, f, fmt, bold=b)
        if b: y.fill = fill(CREAM)
        fu.row_dimensions[r].height = 22
    fu.conditional_formatting.add("M19", FormulaRule(formula=["$M$19<0"], font=red))
    note(fu, 20, 1, "How the plan works: on each day you work you keep one day of pay and the rest goes into the fund.")
    note(fu, 21, 1, "On each day off the fund pays you one day of pay. Over the year the two sides match, give or take a few cents of rounding.")
    note(fu, 22, 1, "If the plan column turns red, the fund would run dry that month: start with more, or move a break.")
    fu.freeze_panes = "B6"

    # ---------------------------------------------------------------- Dashboard
    db.column_dimensions["A"].width = 3
    for c in range(2, 14): db.column_dimensions[L(c)].width = 13.5
    db.column_dimensions["N"].width = 3
    banner(db, "Your Time Off at a Glance", None, 14)
    db["B3"] = f'=IF({NAME}="","",{NAME}&"   |   ")&IF({CUR}="","","Amounts in "&{CUR}&"   |   ")&"Year planned: "&{mname(YS)}&" to "&{mname(YE)}'
    def card(r, c, lab, formula, sub, fmt=MONEY0, accent=NAVY, size=20):
        for k in range(3): db.merge_cells(start_row=r + k, start_column=c, end_row=r + k, end_column=c + 2)
        for rr in range(r, r + 3):
            for cc in range(c, c + 3):
                x = db.cell(rr, cc); x.fill = fill(CREAM); x.border = Border(left=Side(style="thick", color=accent) if cc == c else None)
        a = db.cell(r, c, lab); a.font = font(9, True, GREY); a.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        v = db.cell(r + 1, c, formula); v.font = font(size, False, accent, HEAD); v.number_format = fmt; v.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        s = db.cell(r + 2, c, sub); s.font = font(9, color=GREY); s.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        db.row_dimensions[r].height = 20; db.row_dimensions[r + 1].height = 32; db.row_dimensions[r + 2].height = 20
    TAKEN, COME = f'SUM({DY("I")})', f'SUM({DY("J")})'
    WANT = f"N({WANTIN})"
    card(5, 2, "WORKING DAYS OFF THIS YEAR", f"={TOFF}", f'=IF({WANT}>0,"Days off you want: "&{WANT},"Never work days on top: "&{PH})', fmt="General", accent=NAVY)
    card(5, 5, "TAKEN SO FAR", f"={TAKEN}", f'="Still to come: "&{COME}', fmt="General", accent=TEAL)
    card(5, 8, "EACH WORKING DAY MUST BRING IN", f"={DAYV}", f'=IF({DAYV}>0,"With no time off: "&{Q(DAYP)},"Set an income goal on the Settings tab")', accent=CORAL)
    card(5, 11, "YOUR TIME OFF FUND", f"={BAL}", f'=IF(OR({DAYV}<=0,{CM}=0),"Plan for the year end: "&{Q("Fund!$F$17")},IF({BAL}>={PLANBAL},"Ahead of the plan by "&{Q(f"{BAL}-{PLANBAL}")},"Behind the plan by "&{Q(f"{PLANBAL}-{BAL}")}))', accent=MUST)
    db.row_dimensions[4].height = 8; db.row_dimensions[8].height = 10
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
    section(9, 2, "Days away from work, month by month", 7); section(9, 10, "Your year in numbers", 4)
    ch = BarChart(); ch.type = "col"; ch.grouping = "stacked"; ch.overlap = 100; ch.gapWidth = 55
    for j, (col, nm, color) in enumerate(((35, "Days off", CORAL), (34, "Never work days", MUST))):
        ch.add_data(Reference(yr, min_col=col, min_row=6, max_row=17), titles_from_data=False)
        s_ = ch.series[j]; s_.tx = SeriesLabel(v=nm); s_.graphicalProperties.solidFill = color; s_.graphicalProperties.line.solidFill = color
    ch.set_categories(Reference(yr, min_col=37, min_row=6, max_row=17))
    ch.legend.position = "b"; ch.height = 9.9; ch.width = 19.3
    ch.y_axis.majorGridlines = None; ch.x_axis.delete = False; ch.y_axis.delete = False; ch.y_axis.numFmt = '0'; ch.y_axis.scaling.min = 0
    db.add_chart(ch, "B10")
    year_rows = [("Work week days in the year", f"={WK}", "General", False), ("Days you never work", f"={PH}", "General", False),
                 ("Working days off planned", f"={TOFF}", "General", True), ("Days left to work", f"={LEFT}", "General", True),
                 ("All time away, in working weeks", f'=IF({WKN}>0,ROUND(({PH}+{TOFF})/{WKN},1),"")', "0.0", False),
                 ("Days off taken so far", f"={TAKEN}", "General", False), ("Days off still to come", f"={COME}", "General", False),
                 ("Income goal for the year", f"={GOAL}", MONEY0, False), ("Each working day must bring in", f"={DAYV}", MONEY0, True),
                 ("One day of pay", f"={DAYP}", MONEY0, False), ("Lift your rates by", f"={LIFT}", "0.0%", True),
                 ("Income for each billable hour", f'=IF({HOURV}>0,{HOURV},"")', MONEY, False), ("Set aside from every payment", f"={SHARE}", "0.0%", True),
                 ("Pay for the days off still to come", f"={NEED}", MONEY0, False)]
    for i, (lab, f, fmt, b) in enumerate(year_rows):
        r = 10 + i
        tcell(r, 10, lab, span=3, align="left", bold=b); tcell(r, 13, f, fmt, bold=b)
    for r in range(24, 26): db.row_dimensions[r].height = 12
    section(26, 2, "Next time off", 7); section(26, 10, "Working days off by kind", 4)
    thead(27, 2, ["What", "Kind", "First day", "Last day", "Working days", "Days until"], [2, 1, 1, 1, 1, 1])
    TK = TX("O")
    for k in range(1, NNEXT + 1):
        r = 27 + k; pos = f"MATCH(SMALL({TK},{k}),{TK},0)"
        tcell(r, 2, f'=IF(COUNT({TK})>={k},INDEX({TX("A")},{pos})&"","")', span=2, align="left", bold=True)
        tcell(r, 4, f'=IF(COUNT({TK})>={k},INDEX({TX("B")},{pos})&"","")', align="center")
        tcell(r, 5, f'=IF(COUNT({TK})>={k},INDEX({TX("C")},{pos}),"")', "d mmm", align="center")
        tcell(r, 6, f'=IF(COUNT({TK})>={k},INDEX({TX("L")},{pos}),"")', "d mmm", align="center")
        tcell(r, 7, f'=IF(COUNT({TK})>={k},INDEX({TX("G")},{pos}),"")', "0.0", align="center")
        tcell(r, 8, f'=IF(COUNT({TK})>={k},INDEX({TX("J")},{pos}),"")', "0", align="center")
    thead(27, 10, ["Kind", "Days", "Share"], [2, 1, 1])
    ALLG = f'SUM({TX("G")})'
    for i in range(NK + 1):
        r = 28 + i
        if i < NK:
            tcell(r, 10, f'=Settings!$C${K0 + i}&""', span=2, align="left", bold=True)
            tcell(r, 12, f'=IF(J{r}="","",SUMIFS({TX("G")},{TX("P")},{i + 1}))', "General", align="center")
            tcell(r, 13, f'=IF(OR(J{r}="",{ALLG}=0),"",L{r}/{ALLG})', "0%", align="center")
        else:
            tcell(r, 10, "Other or no kind", span=2, align="left", color=GREY)
            tcell(r, 12, f'=SUMIFS({TX("G")},{TX("P")},0)', "General", align="center", color=GREY)
            tcell(r, 13, f'=IF({ALLG}=0,"",L{r}/{ALLG})', "0%", align="center", color=GREY)
    db.row_dimensions[35].height = 12
    section(HC0 - 1, 2, "Health check", 12)
    P1 = lambda x: f"ROUND({x}*100,1)"
    LOWM = f"INDEX(Fund!$A$6:$A$17,MATCH({LOW},Fund!$F$6:$F$17,0))"
    TLOOK, TOK = f'COUNTIF({TX("Q")},2)', f'COUNTIF({TX("Q")},1)'
    NLOOK = f"COUNTIF(Settings!$E${H0}:$E${H1},2)"
    lines = [
        f'=IF({WK}=0,"Time off: your working week is empty. Choose Yes for the days you work on the Settings tab.",IF(AND({TOFF}=0,{PH}=0),"Time off: nothing planned yet. Add your first break on the Time Off tab.",'
        f'"Time off: "&{TOFF}&" working days off in this year. Taken: "&{TAKEN}&". Still to come: "&{COME}&". Never work days on top: "&{PH}&"."))',
        f'=IF({WANT}<=0,"Your target: none set. Type the days off you want on the Settings tab to see how your plan compares.",IF({TOFF}>={WANT},'
        f'"Your target: you have planned "&{TOFF}&" of the "&{WANT}&" days off you want. Target met.","Your target: you have planned "&{TOFF}&" of the "&{WANT}&" days off you want. Days still to plan: "&({WANT}-{TOFF})&"."))',
        f'=IF({GOAL}<=0,"Rates: set an income goal on the Settings tab to see what each working day must bring in.",IF({LEFT}<=0,"Rates: no working days are left in this plan. Check your working week on the Settings tab.",'
        f'"Rates: to reach "&{Q(GOAL)}&" in "&{LEFT}&" working days, each one must bring in "&{Q(DAYV)}&". That is "&{P1(LIFT)}&"% more than with no time off."))',
        f'=IF(OR({GOAL}<=0,{LEFT}<=0),"Set aside: no plan yet. It needs an income goal and at least one working day.",'
        f'"Set aside: "&{P1(SHARE)}&"% of every payment. Over the year that moves "&{Q("Fund!$D$18")}&" into the fund and pays for "&({PH}+{TOFF})&" days away from work.")',
        f'=IF(OR({DAYV}<=0,{CM}=0),"Fund: it holds "&{Q(BAL)}&". The comparison with the plan starts in the first month of your year, once there is a plan.",IF({BAL}>={PLANBAL},'
        f'"Fund: it holds "&{Q(BAL)}&". That is "&{Q(f"{BAL}-{PLANBAL}")}&" ahead of the plan for this month end.","Fund: it holds "&{Q(BAL)}&". That is "&{Q(f"{PLANBAL}-{BAL}")}&" behind the plan for this month end. See the Fund tab."))',
        f'=IF({DAYV}<=0,"Lowest point: no plan yet.",IF({LOW}<0,"Lowest point: if you follow the plan, the fund falls "&{Q("-" + LOW)}&" below zero in "&{mname(LOWM)}&". Start the year with more, or move a break later.",'
        f'"Lowest point: the plan never runs dry. Its lowest month end is "&{Q(LOW)}&" in "&{mname(LOWM)}&"."))',
        f'=IF({TLOOK}>0,"Time Off tab: rows that need a look: "&{TLOOK}&". See the Check column.","Time Off tab: every row you typed is counted. Rows counted: "&{TOK}&".")',
        f'=IF({NLOOK}>0,"Never work days: rows that need a look: "&{NLOOK}&". See the list on the Settings tab.","Never work days: "&{PH}&" fall on your working days and are counted.")',
    ]
    for i, f in enumerate(lines):
        r = HC0 + i
        db.merge_cells(start_row=r, start_column=2, end_row=r, end_column=13)
        x = db.cell(r, 2, f); x.font = font(10); x.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        for c in range(2, 14): db.cell(r, c).border = bottom
        db.row_dimensions[r].height = 22
    db.conditional_formatting.add(f"B{HC0 + 4}", FormulaRule(formula=[f'ISNUMBER(SEARCH("behind the plan",$B${HC0 + 4}))'], font=amber))
    db.conditional_formatting.add(f"B{HC0 + 5}", FormulaRule(formula=[f'ISNUMBER(SEARCH("below zero",$B${HC0 + 5}))'], font=red))
    db.conditional_formatting.add(f"B{HC0 + 6}:B{HC0 + 7}", FormulaRule(formula=[f'ISNUMBER(SEARCH("need a look",$B{HC0 + 6}))'], font=red))
    n = db.cell(HC0 + 9, 2, "Nothing to type on this page. Every figure comes from the Time Off, Fund and Settings tabs. The money figures are planning sums, not advice.")
    n.font = font(9, color=GREY, italic=True)
    db.page_setup.orientation = "portrait"; db.page_setup.fitToWidth = 1; db.page_setup.fitToHeight = 1; db.sheet_properties.pageSetUpPr.fitToPage = True
    db.print_area = f"A1:N{HC0 + 9}"

    # ---------------------------------------------------------------- Start Here
    st.column_dimensions["A"].width = 3; st.column_dimensions["B"].width = 5; st.column_dimensions["C"].width = 108; st.column_dimensions["D"].width = 3
    banner(st, "Freelance Time Off Planner", "Plan your days off, see what they cost, and pay yourself through them. Works in Google Sheets and Excel.", 4)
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
    step(">", "Nobody pays a freelancer for a day off. So time off gets put off, or taken with one eye on the bank balance. This file treats time off the way an employer does: as a planned cost. "
              "You list the breaks you want, and it counts the working days they use, shows what each remaining working day must bring in, and gives you a month by month plan for a small fund that pays you while you rest.")
    gap()
    h("Set up in ten minutes")
    step(1, "Settings tab: type your business name and currency label, and any date in the first month of the year you want to plan.")
    step(2, "Still on Settings: choose Yes for the days of the week you normally work. Type your income goal for the year and what is already in your time off fund, if anything.")
    step(3, "Still on Settings: list the days you never work, such as public holidays and fixed closures. Rename the kinds of time off if you like.")
    step(4, "Time Off tab: add a row for each break. What it is, the kind, the first day and the last day. For a single day leave the last day empty. Choose Yes under Half days for mornings or afternoons off.")
    step(5, "Open the Dashboard and the Year tab.")
    gap()
    h("The habit")
    step(">", "At the start of the year: put in the breaks you already know. Add the rest as they come up. A sick day is typed after it happened, the same way.")
    step(">", "Once a month: on the Fund tab, type what you moved into your fund and what you took out. Then read the Health check on the Dashboard.")
    step(">", "When you quote: look at what each working day must bring in. That figure already pays for your time off.")
    gap()
    h("How the numbers are counted")
    step(">", "A working day off is a day you would normally have worked. Weekends and never work days inside a break are not counted. A half day counts as 0.5.")
    step(">", "If two rows cover the same day, the day is counted once in every total. The Check column tells you about the overlap.")
    step(">", "Taken means before today. Still to come means today or later. Today is the report date on the Settings tab, or the real date if that cell is empty.")
    step(">", "Days left to work: the work week days in your year, minus the never work days, minus your working days off.")
    step(">", "Each working day must bring in: your income goal divided by the days left to work. One day of pay: your goal divided by all work week days, as if every one of them were paid.")
    step(">", "The fund plan: on each day you work, the difference between those two figures goes into the fund. On each day away, the fund pays you one day of pay. Over the year the two sides match.")
    step(">", "Set aside from every payment: the share of your work week days that you are away. Moving that share of each payment into the fund follows the plan without any daily sums.")
    gap()
    h("What each tab gives you")
    step(">", "Dashboard: days off planned, taken and still to come, what a working day must bring in, your fund against the plan, a chart of the year, your next breaks, days off by kind and a health check.")
    step(">", "Time Off: 60 rows. For each break: working days off, calendar days, the pay that covers it, days until it starts and a Check column.")
    step(">", "Year: every day of your twelve months on one page, with your time off, never work days and weekends marked, and the count for each month.")
    step(">", "Fund: the plan for each month, what you really moved in and took out, and whether you are ahead or behind.")
    step(">", "Settings: your year, your working week, your goal, up to 24 never work days. Days: a helper tab, leave it as it is.")
    gap()
    h("Clearing the sample data")
    step(1, "The first file arrives filled in for a sample designer so you can see how everything reads. A second, blank file is included if you would rather start clean.")
    step(2, "To clear the sample yourself: select the CREAM cells on the Time Off and Fund tabs and in the never work list on the Settings tab, and press Delete. Then put in your own details and empty the Report date.")
    step(3, "Leave the GREY cells alone. They hold the formulas. If you delete one by accident, copy the same cell from the row above and paste it back.")
    gap()
    h("Opening the file")
    step(">", "Google Sheets: upload the file to Google Drive, open it, then choose File, Save as Google Sheets.")
    step(">", "Excel: open the file directly (Excel 2010 or later, Windows or Mac). If you see Protected View, click Enable Editing.")
    step(">", "Dates: type them the way your computer writes dates.")
    gap()
    h("Good to know")
    step(">", "The file plans one year of twelve months, starting in any month you like. For the next year, save a copy, clear the Time Off tab and move the first month on the Settings tab.")
    step(">", "The money figures are planning sums built on your own goal. They are not a forecast, and nothing in the file is tax, legal or financial advice.")
    step(">", "The names, dates and amounts in the sample are invented. For personal and single business use. Please do not share or resell the file. Made by Inkwell and Co.")
    st.sheet_view.zoomScale = 110

    for ws in (to, yr, fu, se, st, dy):
        ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    if os.environ.get("PREVIEW"):
        to.print_area = "A1:K30"; yr.print_area = "A1:AJ27"; fu.print_area = "A1:M22"; se.print_area = f"A1:D{H1 + 1}"; st.print_area = f"A1:D{R[0]}"; dy.print_area = "A1:L40"
        for ws in (to, yr, fu, se, st, dy): ws.page_setup.fitToHeight = 1
        st.page_setup.orientation = "portrait"; se.page_setup.orientation = "portrait"
    wb.active = 0
    wb.save(out)
    return out

if __name__ == "__main__":
    print("saved", build(sys.argv[1], empty=len(sys.argv) > 2 and sys.argv[2] == "empty"))
