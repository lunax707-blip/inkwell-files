# Freelance Income Tracker workbook (rotation A, tenth spreadsheet).
# Usage: python3 income_tracker.py out.xlsx [empty]      (PREVIEW=1 adds tight print areas for rendering tabs)
# Or import and call build(out, empty=False, data=None) with a data dict (used by the verify script for stress files).
# Tabs: Start Here, Dashboard, Income, Months, Clients, Streams, Settings.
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
T0, T1 = 6, 805              # income log rows (800)
C0, C1 = 6, 45               # client rows (40)
NC = C1 - C0 + 1
NS = 8                       # income streams
S0 = 36                      # Settings: first stream row
SM0 = 23                     # Settings: first month row
HC0 = 39                     # dashboard: first health check row
NTOP = 8                     # dashboard: clients shown
MONEY, MONEY0, MZ, DATE, MON, PCT = '#,##0.00', '#,##0', '#,##0.00;-#,##0.00;', 'd mmm yyyy', 'mmm yyyy', '0%'
D = dt.date
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
C_OK, C_NOCLIENT, C_UNLISTED = "Counted", "Counted. No client named", "Counted. Client is not on the Clients tab"
C_AMOUNT, C_DATE, C_YEAR = "Add the amount", "Add the date", "Date is outside the year tracked"
DEF_STREAMS = ["Client projects", "Retainers", "Product sales", "Teaching", "Licensing", "Other"]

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
    S = dict(name="Your Name Studio", currency="USD", report=D(2026, 12, 14), first=D(2026, 1, 1), goal=78000, flag=0.25,
             streams=["Client projects", "Retainers", "Template sales", "Workshops", "Licensing", "Other"])
    clients = [("Harbor and Pine", "Brand design retainer since 2024"), ("Kite Analytics", "Monthly report design"), ("Northwind Studio", "Agency, sends overflow work"),
               ("Olive and Thread", "Packaging and labels"), ("Fieldnote Press", "Book covers"), ("Lumen Coffee Roasters", "Seasonal campaigns"),
               ("Saltmarsh Hotel", "Menus and signage"), ("Tallow and Rye Bakery", "Came through Olive and Thread"), ("Meridian Yoga", "Class schedule and posters"),
               ("Paper Lantern Books", "Illustrated maps"), ("Template shop payouts", "Monthly payout from my online shop"), ("Workshop ticket sales", "Ticket platform payouts")]
    jobs = {2: ["Campaign layouts", "Pitch deck design", "Landing page design", "Social media kit", "Annual report pages"],
            3: ["Label set for the spring range", "Gift box design", "Packaging refresh", "Shelf display cards"],
            4: ["Book cover, final payment", "Book cover, deposit", "Series cover system", "Catalogue layout"],
            5: ["Holiday campaign", "Bag design for the new roast", "Cafe menu boards", "Loyalty card design"],
            6: ["Restaurant menu redesign", "Room directory", "Wayfinding signs", "Wedding brochure"],
            7: ["Logo and shop sign", "Paper bag and sticker set", "Price list design"],
            8: ["Class schedule poster", "Studio brochure", "Retreat flyer set"],
            9: ["Illustrated town map", "Bookmark set", "Shop window lettering"]}
    amounts = [400, 450, 550, 700, 800, 950, 1100, 1250, 1400, 1600, 1900, 2200]
    per_month = [3, 2, 4, 3, 3, 2, 1, 1, 3, 4, 4, 2]
    g = LCG(29); log = []; turn = {k: 0 for k in jobs}
    for m in range(1, 13):
        last = 13 if m == 12 else 27
        log.append((D(2026, m, 3 + g.n(3)), clients[0][0], "Retainers", "Monthly retainer", 1800, None))
        if m >= 3: log.append((D(2026, m, 5 + g.n(4)), clients[1][0], "Retainers", "Monthly report retainer", 1200, None))
        gross = 190 + g.n(34) * 10 + (140 if m in (1, 9, 11) else 0)
        log.append((D(2026, m, 8 + g.n(3)), clients[10][0], "Template sales", "Payout for last month's sales", gross, round(gross * 0.1, 2)))
        for k in range(per_month[m - 1]):
            ci = 2 + g.n(8); turn[ci] += 1
            log.append((D(2026, m, 1 + g.n(last)), clients[ci][0], "Client projects", jobs[ci][turn[ci] % len(jobs[ci])], amounts[g.n(len(amounts))], None))
    log += [(D(2026, 3, 21), clients[11][0], "Workshops", "Brand basics workshop, 14 seats", 1260, 63.4),
            (D(2026, 6, 13), clients[11][0], "Workshops", "Packaging workshop, 11 seats", 990, 49.8),
            (D(2026, 10, 17), clients[11][0], "Workshops", "Brand basics workshop, 16 seats", 1440, 72.5),
            (D(2026, 10, 22), clients[11][0], "Workshops", "Refund for one cancelled seat", -90, None),
            (D(2026, 4, 28), clients[9][0], "Licensing", "Map licence for a calendar", 700, None),
            (D(2026, 11, 19), clients[4][0], "Licensing", "Cover art licence, second edition", 450, None),
            (D(2026, 5, 12), "Juniper Legal", "Other", "One hour logo review", 150, None),
            (D(2026, 8, 20), clients[2][0], "Other", "Late payment interest", 45, None)]
    log.sort(key=lambda e: e[0])
    last_year = [3900, 4600, 5200, 4800, 5600, 4300, 3500, 2900, 5400, 6100, 6500, 4700]
    month_goals = [None] * 12; month_goals[6] = 4500; month_goals[7] = 4000
    return dict(settings=S, clients=clients, log=log, last_year=last_year, month_goals=month_goals)

def blank():
    return dict(settings=dict(name="", currency="USD", report=None, first=None, goal=None, flag=None, streams=list(DEF_STREAMS)),
                clients=[], log=[], last_year=[None] * 12, month_goals=[None] * 12)

# ------------------------------------------------------------------ workbook
def build(out, empty=False, data=None):
    data = data or (blank() if empty else sample())
    S = data["settings"]
    wb = Workbook()
    wb.properties.title = "Freelance Income Tracker"; wb.properties.creator = "Inkwell and Co"
    st = wb.active; st.title = "Start Here"
    db = wb.create_sheet("Dashboard"); inc = wb.create_sheet("Income"); mo = wb.create_sheet("Months"); cl = wb.create_sheet("Clients")
    sr = wb.create_sheet("Streams"); se = wb.create_sheet("Settings")
    for ws, col in ((st, NAVY), (db, CORAL), (inc, MUST), (mo, TEAL), (cl, SAGE), (sr, CORAL), (se, "8A8FA3")):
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
    def helper(ws, r, c, v, fmt='0;;'):
        x = calc(ws, r, c, v, fmt, "center"); x.font = font(8, color=GREY); return x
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
    soft = Font(name=BODY, size=10, color=GREY)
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

    # ---------------------------------------------------------------- Settings
    for c, w in zip("ABCD", (3, 42, 30, 120)): se.column_dimensions[c].width = w
    banner(se, "Settings", "Fill this in once. Every other tab reads from here.", 4)
    def srow(r, lab, n_):
        label(se, r, 2, lab); note(se, r, 4, n_)
    sect(se, 4, 2, "YOUR DETAILS", 4)
    srow(5, "Business name", "Shown on the dashboard."); inp(se, 5, 3, S["name"], align="left")
    srow(6, "Currency label", "Text only, for example USD, EUR, GBP, SAR."); inp(se, 6, 3, S["currency"], align="left")
    srow(7, "Report date (optional)", "Leave empty to use today's date. The sample file has a fixed date so it stays readable."); inp(se, 7, 3, S["report"], DATE, "left")
    sect(se, 8, 2, "THE YEAR YOU TRACK", 4)
    srow(9, "First month of the year you track", "Any date in that month, for example 1 Jan 2027. Twelve months are tracked from there. Empty means January of this year."); inp(se, 9, 3, S["first"], DATE, "left")
    srow(10, "Income goal for the year", "After fees. It is spread evenly over the months unless you type your own month goals on the Months tab."); inp(se, 10, 3, S["goal"], MONEY0, "left")
    srow(11, "Flag a client at this share of your income", "For example 40%. The dashboard warns you when one client brings that much or more. Empty means 40%."); inp(se, 11, 3, S["flag"], PCT, "left")
    date_dv(se, "C7"); date_dv(se, "C9"); num_dv(se, "C10"); num_dv(se, "C11")
    sect(se, 12, 2, "WORKED OUT FOR YOU (PLEASE LEAVE)", 4)
    worked = [
        (13, "Date in use", "=IF(ISNUMBER($C$7),$C$7,TODAY())", DATE, "The report date typed above, or today."),
        (14, "First month tracked", "=IF(ISNUMBER($C$9),DATE(YEAR($C$9),MONTH($C$9),1),DATE(YEAR($C$13),1,1))", MON, None),
        (15, "The month after the last one", "=DATE(YEAR($C$14),MONTH($C$14)+12,1)", MON, "For a new year, save a copy of the file, clear the Income tab and move the first month on by a year."),
        (16, "The month you are in, as a number", "=IF(AND($C$13>=$C$14,$C$13<$C$15),(YEAR($C$13)-YEAR($C$14))*12+MONTH($C$13)-MONTH($C$14)+1,0)", "0", "1 to 12. 0 means the date in use is outside the year you track."),
        (17, "Months counted so far", "=IF($C$13<$C$14,0,IF($C$16=0,12,$C$16))", "0", "So far always means up to and including the month you are in."),
        (18, "Flag level in use", "=IF(AND(ISNUMBER($C$11),$C$11>0),IF($C$11>1,$C$11/100,$C$11),0.4)", PCT, None),
        (19, "Yearly goal in use", "=IF(ISNUMBER($C$10),MAX($C$10,0),0)", MONEY0, None),
        (20, "Days of the year gone", "=IF($C$13<$C$14,0,MIN($C$13-$C$14+1,$C$15-$C$14))", "0", "Used for the pace on the dashboard."),
        (21, "Days in the year", "=$C$15-$C$14", "0", None),
    ]
    for r, lab, f, fmt, n_ in worked:
        label(se, r, 2, lab); calc(se, r, 3, f, fmt, "left")
        if n_: note(se, r, 4, n_)
    sect(se, 22, 2, "THE TWELVE MONTHS", 4)
    for i in range(12):
        label(se, SM0 + i, 2, "Month %d" % (i + 1), bold=False, h=18); calc(se, SM0 + i, 3, f"=DATE(YEAR($C$14),MONTH($C$14)+{i},1)", MON, "left")
    sect(se, 35, 2, "YOUR INCOME STREAMS", 4)
    for i in range(NS):
        label(se, S0 + i, 2, "Stream %d" % (i + 1), bold=False, h=20); inp(se, S0 + i, 3, S["streams"][i] if i < len(S["streams"]) else None, align="left")
    note(se, S0, 4, "The kinds of income you have, up to eight. Rename them to fit your work. They fill the list in the Stream column of the Income tab.")
    note(se, S0 + 1, 4, "If you rename a stream later, rows on the Income tab that still carry the old name move to No stream picked until you pick the new name.")
    SX = lambda r: f"Settings!$C${r}"
    NAME, CUR, NOW, FIRST, AFTER, CM, SOFAR, FLAG, GOAL, GONE, DAYS = [SX(r) for r in (5, 6, 13, 14, 15, 16, 17, 18, 19, 20, 21)]
    SLIST = f"Settings!$C${S0}:$C${S0 + NS - 1}"
    CB = f"Clients!$B${C0}:$B${C1}"

    # ---------------------------------------------------------------- Income
    banner(inc, "Income", "Every payment you receive. One row each, in any order.", 16, 1)
    key(inc, "Type the date the money arrived, pick the client and the stream, and type the amount. Fees are what a platform or payment service kept. A refund you gave goes in as a minus amount.")
    for c, w in zip("ABCDEFGHIJKLMNOP", (13, 26, 18, 40, 13, 11, 13, 7, 7, 7, 6, 38, 8, 3, 30, 14)): inc.column_dimensions[c].width = w
    heads(inc, ["Date received", "Client", "Stream", "What for", "Amount paid", "Fees taken off", "Income", "Month no.", "Client no.", "Stream no.", "State", "Check", "Date key"],
          calc=(7, 8, 9, 10, 11, 12, 13), h=32)
    for i in range(T1 - T0 + 1):
        r = T0 + i; row = get(data["log"], i, 6)
        inp(inc, r, 1, row[0], DATE, "center"); inp(inc, r, 2, row[1]); inp(inc, r, 3, row[2]); inp(inc, r, 4, row[3]); inp(inc, r, 5, row[4], MONEY); inp(inc, r, 6, row[5], MONEY)
        calc(inc, r, 7, f'=IF(K{r}=1,ROUND(E{r}-IF(ISNUMBER(F{r}),F{r},0),2),"")', MONEY, bold=True)
        helper(inc, r, 8, f"=IF(AND(ISNUMBER(A{r}),ISNUMBER(E{r})),IF(AND(A{r}>={FIRST},A{r}<{AFTER}),(YEAR(A{r})-YEAR({FIRST}))*12+MONTH(A{r})-MONTH({FIRST})+1,0),0)")
        helper(inc, r, 9, f'=IF(B{r}="",0,IFERROR(MATCH(B{r},{CB},0),0))')
        helper(inc, r, 10, f'=IF(C{r}="",0,IFERROR(MATCH(C{r},{SLIST},0),0))')
        helper(inc, r, 11, f'=IF(AND(A{r}="",B{r}="",E{r}=""),0,IF(H{r}>0,1,2))')
        calc(inc, r, 12, f'=IF(K{r}=0,"",IF(K{r}=1,IF(B{r}="","{C_NOCLIENT}",IF(I{r}=0,"{C_UNLISTED}","{C_OK}")),IF(NOT(ISNUMBER(E{r})),"{C_AMOUNT}",IF(NOT(ISNUMBER(A{r})),"{C_DATE}","{C_YEAR}"))))', "@", "left")
        helper(inc, r, 13, f"=IF(K{r}=1,A{r},0)")
    date_dv(inc, f"A{T0}:A{T1}"); num_dv(inc, f"F{T0}:F{T1}")
    dv = DataValidation(type="decimal", operator="between", formula1="-999999999", formula2="999999999", allow_blank=True, showErrorMessage=True, error="Type a number.")
    inc.add_data_validation(dv); dv.add(f"E{T0}:E{T1}")
    list_dv(inc, f"B{T0}:B{T1}", CB, "This name is not on the Clients tab. The payment still counts, but it will not show under a client.")
    list_dv(inc, f"C{T0}:C{T1}", SLIST, "This stream is not on the Settings tab. The payment still counts, but it will show under No stream picked.")
    LR = f"L{T0}:L{T1}"
    inc.conditional_formatting.add(LR, FormulaRule(formula=[f"$K{T0}=2"], font=red))
    inc.conditional_formatting.add(LR, FormulaRule(formula=[f"AND($K{T0}=1,$I{T0}=0)"], font=amber))
    inc.conditional_formatting.add(LR, FormulaRule(formula=[f"$K{T0}=1"], font=soft))
    IE, IG, IH, II, IJ, IK, IM = [f"Income!${c}${T0}:${c}${T1}" for c in "EGHIJKM"]
    side(inc, 15, "Your log", [
        (6, "Rows counted", f"=COUNTIF($K${T0}:$K${T1},1)", "0", False),
        (7, "Income counted", f"=ROUND(SUM($G${T0}:$G${T1}),2)", MONEY, True),
        (8, "Rows that need a look", f"=COUNTIF($K${T0}:$K${T1},2)", "0", False),
        (9, "Rows still free", f"={T1 - T0 + 1}-P6-P8", "0", False),
        (10, "Latest date typed", f'=IF(COUNT($A${T0}:$A${T1})>0,MAX($A${T0}:$A${T1}),"")', DATE, False)])
    for i, t in enumerate(("Income is the amount paid minus the fees.", "Every total in this file is built on it.", "The small grey columns sort each row into a", "month, a client and a stream. Please leave", "them as they are.",
                           "Log money when it arrives, not when you", "send the invoice.")):
        note(inc, 12 + i, 15, t)
    inc.freeze_panes = f"A{T0}"

    # ---------------------------------------------------------------- Months
    banner(mo, "Months", "The twelve months side by side: goal, income, fees, running totals and last year.", 21, 1)
    key(mo, "Only the two cream columns are yours. Month goals are optional: months you leave empty share what is left of your yearly goal. Last year is optional too.")
    for c, w in zip("ABCDEFGHIJKLMNOPQRSTU", (7, 12, 13, 13, 13, 10, 13, 11, 13, 13, 13, 13, 13, 13, 9, 7, 6, 9, 9, 10, 7)): mo.column_dimensions[c].width = w
    heads(mo, ["Month no.", "Month", "Your goal for the month", "Last year, same month", "Goal in use", "Payments", "Paid by clients", "Fees", "Income", "Against the goal",
               "Income, running total", "Goal, running total", "Against last year", "Average of the last 3 months", "Share of the year", "So far", "Now", "Sort key", "Sort key, finished", "Compared", "Label"],
          calc=(1, 2) + tuple(range(5, 22)), h=48)
    CR, PR = "$C$6:$C$17", "$P$6:$P$17"
    for m in range(1, 13):
        r = 5 + m
        calc(mo, r, 1, m, "0", "center"); calc(mo, r, 2, f"=Settings!$C${SM0 + m - 1}", MON, "center")
        inp(mo, r, 3, data["month_goals"][m - 1], MONEY0); inp(mo, r, 4, data["last_year"][m - 1], MONEY0)
        calc(mo, r, 5, f'=IF(ISNUMBER(C{r}),MAX(C{r},0),IF(COUNT({CR})<12,MAX(({GOAL}-SUMIF({CR},">0"))/(12-COUNT({CR})),0),0))', MONEY0)
        calc(mo, r, 6, f"=COUNTIF({IH},{m})", "0", "center")
        calc(mo, r, 7, f"=ROUND(SUMIFS({IE},{IH},{m}),2)", MONEY)
        calc(mo, r, 8, f"=ROUND(G{r}-I{r},2)", MONEY)
        calc(mo, r, 9, f"=ROUND(SUMIFS({IG},{IH},{m}),2)", MONEY, bold=True)
        calc(mo, r, 10, f'=IF(AND(P{r}=1,E{r}>0),ROUND(I{r}-E{r},2),"")', MONEY0)
        calc(mo, r, 11, f'=IF(P{r}=1,ROUND(SUM(I$6:I{r}),2),"")', MONEY)
        calc(mo, r, 12, f"=ROUND(SUM(E$6:E{r}),2)", MONEY0)
        calc(mo, r, 13, f'=IF(T{r}=1,ROUND(I{r}-D{r},2),"")', MONEY0)
        calc(mo, r, 14, f'=IF(P{r}=1,ROUND(SUM(I{max(6, r - 2)}:I{r})/{min(m, 3)},2),"")', MONEY0)
        calc(mo, r, 15, f'=IF($I$18>0,I{r}/$I$18,"")', PCT, "center")
        helper(mo, r, 16, f"=IF(A{r}<={SOFAR},1,0)"); helper(mo, r, 17, f"=IF({CM}=A{r},1,0)")
        helper(mo, r, 18, f'=IF(P{r}=1,I{r}-ROW()*0.0000001,"")', '0'); helper(mo, r, 19, f'=IF(AND(P{r}=1,Q{r}=0),I{r}+ROW()*0.0000001,"")', '0')
        helper(mo, r, 20, f"=IF(AND(P{r}=1,ISNUMBER(D{r})),1,0)")
        helper(mo, r, 21, f"=CHOOSE(MONTH(B{r}),{mnames})", "@")
        mo.row_dimensions[r].height = 22
    num_dv(mo, "C6:D17")
    def totrow(r, lab, cells):
        calc(mo, r, 1, None, "@"); calc(mo, r, 2, lab, "@", "left", bold=True); calc(mo, r, 3, None, "@")
        for c in range(4, 16): calc(mo, r, c, None, "@")
        for c, f, fmt in cells:
            x = calc(mo, r, c, f, fmt, "center" if fmt == "0" else "right", bold=True); x.fill = fill(CREAM)
        mo.row_dimensions[r].height = 22
    totrow(18, "Whole year", [(4, '=IF(COUNT(D6:D17)>0,ROUND(SUM(D6:D17),2),"")', MONEY0), (5, "=ROUND(SUM(E6:E17),2)", MONEY0), (6, "=SUM(F6:F17)", "0"),
                              (7, "=ROUND(SUM(G6:G17),2)", MONEY), (8, "=ROUND(SUM(H6:H17),2)", MONEY), (9, "=ROUND(SUM(I6:I17),2)", MONEY)])
    totrow(19, "So far", [(4, f'=IF(T19>0,ROUND(SUMIFS(D6:D17,{PR},1),2),"")', MONEY0), (5, f"=ROUND(SUMIFS(E6:E17,{PR},1),2)", MONEY0), (6, f"=SUMIFS(F6:F17,{PR},1)", "0"),
                          (7, f"=ROUND(SUMIFS(G6:G17,{PR},1),2)", MONEY), (8, f"=ROUND(SUMIFS(H6:H17,{PR},1),2)", MONEY), (9, f"=ROUND(SUMIFS(I6:I17,{PR},1),2)", MONEY),
                          (10, "=ROUND(I19-E19,2)", MONEY0), (13, '=IF(T19>0,ROUND(SUM(M6:M17),2),"")', MONEY0)])
    helper(mo, 19, 20, "=SUM(T6:T17)")
    for col in "JM":      # LibreOffice applies only the first rule that matches, so the combined rule comes first
        mo.conditional_formatting.add(f"{col}6:{col}17", FormulaRule(formula=[f"AND(ISNUMBER(${col}6),${col}6<0,$Q6=1)"], font=red, fill=fill(CREAM)))
        mo.conditional_formatting.add(f"{col}6:{col}19", FormulaRule(formula=[f"AND(ISNUMBER(${col}6),${col}6<0)"], font=red))
    mo.conditional_formatting.add("A6:O17", FormulaRule(formula=["$Q6=1"], fill=fill(CREAM)))
    sect(mo, 21, 1, "THE FOUR QUARTERS", 9)
    heads(mo, ["Quarter", "From", "To", "Last year", "Goal", "Payments", "Paid by clients", "Fees", "Income", "Share of the year"], calc=tuple(range(1, 11)), row=22, h=32)
    for qn in range(1, 5):
        r = 22 + qn; a, b = 6 + (qn - 1) * 3, 8 + (qn - 1) * 3
        calc(mo, r, 1, qn, "0", "center"); calc(mo, r, 2, f"=B{a}", MON, "center"); calc(mo, r, 3, f"=B{b}", MON, "center")
        calc(mo, r, 4, f'=IF(COUNT(D{a}:D{b})>0,ROUND(SUM(D{a}:D{b}),2),"")', MONEY0); calc(mo, r, 5, f"=ROUND(SUM(E{a}:E{b}),2)", MONEY0)
        calc(mo, r, 6, f"=SUM(F{a}:F{b})", "0", "center")
        for c in (7, 8, 9): calc(mo, r, c, f"=ROUND(SUM({L(c)}{a}:{L(c)}{b}),2)", MONEY, bold=c == 9)
        calc(mo, r, 10, f'=IF($I$18>0,I{r}/$I$18,"")', PCT, "center")
        mo.row_dimensions[r].height = 22
    note(mo, 28, 1, "The cream row is the month you are in. Against the goal and the running totals stop there.")
    note(mo, 29, 1, "Against last year compares a month only if you typed last year's figure for it. The month you are in is still filling up, so read it with care.")
    note(mo, 30, 1, "Goal in use: your own month goal if you typed one. Months you left empty share what remains of the yearly goal from the Settings tab.")
    mo.freeze_panes = "C6"
    MX = lambda col, r0=6, r1=17: f"Months!${col}${r0}:${col}${r1}"
    MI = lambda col: f"IF({CM}>0,INDEX({MX(col)},{CM}),0)"

    # ---------------------------------------------------------------- Clients
    banner(cl, "Clients", "Who your income comes from, and how much of it depends on each client.", 15, 1)
    key(cl, "Type each client once in the cream cells. Give every client a different name: the Income tab finds it by that name. Everything in grey is worked out from the Income tab.")
    for c, w in zip("ABCDEFGHIJKLMNO", (5, 28, 36, 7, 10, 14, 9, 13, 13, 10, 10, 6, 3, 32, 22)): cl.column_dimensions[c].width = w
    heads(cl, ["No.", "Client", "Note", "Listed", "Payments", "Income", "Share of income", "Average payment", "Last payment", "Days since", "Sort key", "Flag"],
          calc=(1,) + tuple(range(4, 13)), h=48)
    KR = f"$K${C0}:$K${C1}"
    for i in range(NC):
        r = C0 + i; row = get(data["clients"], i, 2); n = i + 1
        calc(cl, r, 1, n, "0", "center"); inp(cl, r, 2, row[0]); inp(cl, r, 3, row[1])
        helper(cl, r, 4, f'=IF(B{r}<>"",1,0)')
        calc(cl, r, 5, f'=IF(D{r}=1,COUNTIFS({II},{n},{IH},">0"),"")', "0", "center")
        calc(cl, r, 6, f'=IF(D{r}=1,ROUND(SUMIFS({IG},{II},{n}),2),"")', MONEY, bold=True)
        calc(cl, r, 7, f'=IF(AND(D{r}=1,$F${C1 + 2}>0),F{r}/$F${C1 + 2},"")', PCT, "center")
        calc(cl, r, 8, f'=IF(AND(D{r}=1,N(E{r})>0),ROUND(F{r}/E{r},2),"")', MONEY)
        calc(cl, r, 9, f'=IF(AND(D{r}=1,N(E{r})>0),SUMPRODUCT(MAX(({II}={n})*{IM})),"")', DATE, "center")
        calc(cl, r, 10, f'=IF(ISNUMBER(I{r}),MAX({NOW}-I{r},0),"")', "0", "center")
        helper(cl, r, 11, f'=IF(AND(D{r}=1,N(F{r})>0),F{r}-ROW()*0.0000001,"")', '0')
        helper(cl, r, 12, f"=IF(AND(ISNUMBER(G{r}),N(G{r})>={FLAG}),1,0)")
        cl.row_dimensions[r].height = 20
    RO, RA = C1 + 1, C1 + 2
    for r, lab in ((RO, "Not on this list"), (RA, "All income")):
        calc(cl, r, 1, None, "@"); calc(cl, r, 2, lab, "@", "left", bold=True); calc(cl, r, 3, "Client empty or not typed above" if r == RO else None, "@", "left")
        cl.cell(r, 3).font = font(9, color=GREY, italic=True); cl.row_dimensions[r].height = 22
        for c in range(4, 11): calc(cl, r, c, None, "@")
    calc(cl, RO, 5, f'=COUNTIFS({II},0,{IH},">0")', "0", "center"); calc(cl, RO, 6, f"=ROUND(SUMIFS({IG},{II},0),2)", MONEY, bold=True)
    calc(cl, RO, 7, f'=IF($F${RA}>0,F{RO}/$F${RA},"")', PCT, "center"); calc(cl, RO, 8, f'=IF(E{RO}>0,ROUND(F{RO}/E{RO},2),"")', MONEY)
    x = calc(cl, RA, 5, f"=SUM(E{C0}:E{RO})", "0", "center", bold=True); x.fill = fill(CREAM)
    x = calc(cl, RA, 6, f"=ROUND(SUM(F{C0}:F{RO}),2)", MONEY, bold=True); x.fill = fill(CREAM)
    calc(cl, RA, 8, f'=IF(E{RA}>0,ROUND(F{RA}/E{RA},2),"")', MONEY)
    cl.conditional_formatting.add(f"G{C0}:G{C1}", FormulaRule(formula=[f"$L{C0}=1"], font=red))
    date_like = f"MATCH(LARGE({KR},1),{KR},0)"
    top = lambda k: f"INDEX($F${C0}:$F${C1},MATCH(LARGE({KR},{k}),{KR},0))"
    side(cl, 14, "Your clients", [
        (6, "Clients listed", f"=SUM(D{C0}:D{C1})", "0", False),
        (7, "Clients who paid you this year", f'=COUNTIF(E{C0}:E{C1},">0")', "0", False),
        (8, "Your biggest client", f'=IF(COUNT({KR})>0,INDEX($B${C0}:$B${C1},{date_like})&"","")', "@", True),
        (9, "Share of your income", f'=IF(COUNT({KR})>0,INDEX($G${C0}:$G${C1},{date_like}),"")', PCT, True),
        (10, "Share of your three biggest", f'=IF(AND($F${RA}>0,COUNT({KR})>0),({top(1)}+IF(COUNT({KR})>=2,{top(2)},0)+IF(COUNT({KR})>=3,{top(3)},0))/$F${RA},"")', PCT, False),
        (11, "Flag level", f"={FLAG}", PCT, False)])
    for r in (8,): cl.cell(r, 15).alignment = Alignment(horizontal="right", vertical="center")
    for i, t in enumerate(("A share in red is at or above your flag level.", "Change the level on the Settings tab.", "Days since counts from the last payment to the", "date in use. A long gap from a good client is a",
                           "reason to say hello.")):
        note(cl, 13 + i, 14, t)
    cl.freeze_panes = f"C{C0}"
    CX = lambda col: f"Clients!${col}${C0}:${col}${C1}"

    # ---------------------------------------------------------------- Streams
    banner(sr, "Streams", "Your income by kind of work, for the year and month by month.", 18, 1)
    key(sr, "Nothing to type here. Rename the streams on the Settings tab. A stream with a small share and a lot of effort is worth a second look.")
    for c, w in zip("ABCDEFGHIJKLMNOPQR", (5, 24, 10, 14, 9, 13) + (10.5,) * 12): sr.column_dimensions[c].width = w
    heads(sr, ["No.", "Stream", "Payments", "Income", "Share", "Average payment"], calc=tuple(range(1, 19)), h=32)
    for m in range(1, 13):
        x = sr.cell(5, 6 + m, f"=Settings!$C${SM0 + m - 1}"); x.fill = fill(NAVY); x.font = font(10, True, WHITE); x.number_format = "mmm"
        x.alignment = Alignment(horizontal="center", vertical="center"); x.border = box
    RN, RT = 6 + NS, 7 + NS
    for i in range(NS + 1):
        r = 6 + i; n = i + 1 if i < NS else 0; g8 = (lambda f: f'=IF($B{r}="","",{f})') if i < NS else (lambda f: "=" + f)
        calc(sr, r, 1, n if n else None, "0", "center")
        calc(sr, r, 2, f'=Settings!$C${S0 + i}&""' if i < NS else "No stream picked", "@", "left", bold=i == NS)
        calc(sr, r, 3, g8(f'COUNTIFS({IJ},{n},{IH},">0")'), "0", "center")
        calc(sr, r, 4, g8(f"ROUND(SUMIFS({IG},{IJ},{n}),2)"), MONEY, bold=True)
        calc(sr, r, 5, f'=IF(AND(ISNUMBER(D{r}),$D${RT}>0),D{r}/$D${RT},"")', PCT, "center")
        calc(sr, r, 6, f'=IF(N(C{r})>0,ROUND(D{r}/C{r},2),"")', MONEY)
        for m in range(1, 13): calc(sr, r, 6 + m, g8(f"ROUND(SUMIFS({IG},{IJ},{n},{IH},{m}),2)"), MZ)
        sr.row_dimensions[r].height = 22
    calc(sr, RT, 1, None, "@"); calc(sr, RT, 2, "All income", "@", "left", bold=True); calc(sr, RT, 5, None, "@")
    x = calc(sr, RT, 3, f"=SUM(C6:C{RN})", "0", "center", bold=True); x.fill = fill(CREAM)
    x = calc(sr, RT, 4, f"=ROUND(SUM(D6:D{RN}),2)", MONEY, bold=True); x.fill = fill(CREAM)
    calc(sr, RT, 6, f'=IF(C{RT}>0,ROUND(D{RT}/C{RT},2),"")', MONEY)
    for m in range(1, 13):
        x = calc(sr, RT, 6 + m, f"=ROUND(SUM({L(6 + m)}6:{L(6 + m)}{RN}),2)", MZ, bold=True); x.fill = fill(CREAM)
    sr.row_dimensions[RT].height = 22
    note(sr, RT + 2, 1, "No stream picked collects payments whose Stream cell is empty or holds a name that is not on the Settings tab.")
    sr.freeze_panes = "C6"

    # ---------------------------------------------------------------- Dashboard
    db.column_dimensions["A"].width = 3
    for c in range(2, 14): db.column_dimensions[L(c)].width = 13.5
    db.column_dimensions["N"].width = 3
    banner(db, "Your Income at a Glance", None, 14)
    def Q(x): return f"FIXED(ROUND({x},0)+0,0)"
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
    YI, YG, YE, YF, YJ, YGO, YH, YM_, YT, YD = [f"Months!${c}$19" for c in "IGEFJEHMTD"]
    GY = "Months!$E$18"
    FM = f"({SOFAR}-IF({CM}>0,1,0))"
    card(5, 2, "INCOME SO FAR THIS YEAR", f"={YI}", f'=IF({GY}>0,"Goal for the year: "&{Q(GY)},"No goal set yet")', accent=NAVY)
    card(5, 5, "THIS MONTH", "=" + MI("I"), f'=IF({CM}=0,"Outside the year you track",IF({MI("E")}>0,"Goal this month: "&{Q(MI("E"))},"Payments this month: "&{MI("F")}))', accent=TEAL)
    card(5, 8, "AVERAGE FINISHED MONTH", f"=IF({FM}>0,ROUND(({YI}-{MI('I')})/{FM},2),0)", f'=IF({FM}>0,"Finished months counted: "&{FM},"No finished month yet")', accent=CORAL)
    card(5, 11, "AT THIS PACE THE YEAR ENDS NEAR", f"=IF({GONE}>0,ROUND({YI}*{DAYS}/{GONE},0),0)",
         f'=IF({GY}<=0,"Set a goal on the Settings tab",IF({YI}>={GY},"Goal reached",IF({CM}=0,"Still to earn: "&{Q(f"{GY}-{YI}")},"Needed a month from now: "&{Q(f"({GY}-{YI})/(13-{CM})")})))', accent=MUST)
    PACE = "$K$6"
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
    section(9, 2, "Month by month: income, goal and last year", 7); section(9, 10, "The year so far", 4)
    ch = BarChart(); ch.type = "col"; ch.grouping = "clustered"; ch.overlap = -10; ch.gapWidth = 55
    for j, (col, nm, color) in enumerate(((4, "Last year", SAGE), (5, "Goal", MUST), (9, "Income", NAVY))):
        ch.add_data(Reference(mo, min_col=col, min_row=6, max_row=17), titles_from_data=False)
        s_ = ch.series[j]; s_.tx = SeriesLabel(v=nm); s_.graphicalProperties.solidFill = color; s_.graphicalProperties.line.solidFill = color
    ch.set_categories(Reference(mo, min_col=21, min_row=6, max_row=17))
    ch.legend.position = "b"; ch.height = 9.9; ch.width = 19.3
    ch.y_axis.majorGridlines = None; ch.x_axis.delete = False; ch.y_axis.delete = False; ch.y_axis.numFmt = '#,##0'; ch.y_axis.scaling.min = 0
    db.add_chart(ch, "B10")
    MR, MS = MX("R"), MX("S")
    best = f"MATCH(LARGE({MR},1),{MR},0)"; low = f"MATCH(SMALL({MS},1),{MS},0)"
    year_rows = [("Income so far", f"={YI}", MONEY0, True), ("Goal so far", f"={YGO}", MONEY0, False), ("Against the goal", f'=IF({YGO}>0,{YJ},"")', MONEY0, True),
                 ("Paid by clients so far", f"={YG}", MONEY0, False), ("Fees so far", f"={YH}", MONEY0, False), ("Fees as a share of what clients paid", f'=IF({YG}>0,{YH}/{YG},"")', "0.0%", False),
                 ("Payments so far", f"={YF}", "0", False), ("Average payment", f'=IF({YF}>0,ROUND({YI}/{YF},2),"")', MONEY0, False),
                 ("Best month", f'=IF(AND({YF}>0,COUNT({MR})>0),INDEX({MX("B")},{best}),"")', MON, False), ("Income in the best month", f'=IF(AND({YF}>0,COUNT({MR})>0),INDEX({MX("I")},{best}),"")', MONEY0, False),
                 ("Lowest finished month", f'=IF(AND({YF}>0,COUNT({MS})>0),INDEX({MX("B")},{low}),"")', MON, False), ("Income in that month", f'=IF(AND({YF}>0,COUNT({MS})>0),INDEX({MX("I")},{low}),"")', MONEY0, False),
                 ("Same months last year", f'=IF({YT}>0,{YD},"")', MONEY0, False), ("Against last year", f'=IF({YT}>0,{YM_},"")', MONEY0, True)]
    for i, (lab, f, fmt, b) in enumerate(year_rows):
        r = 10 + i
        tcell(r, 10, lab, span=3, align="left", bold=b); tcell(r, 13, f, fmt, bold=b)
    db.conditional_formatting.add("M12", FormulaRule(formula=["AND(ISNUMBER($M$12),$M$12<0)"], font=red))
    db.conditional_formatting.add("M23", FormulaRule(formula=["AND(ISNUMBER($M$23),$M$23<0)"], font=red))
    for r in range(24, 26): db.row_dimensions[r].height = 12
    section(26, 2, "Your biggest clients", 7); section(26, 10, "Income by stream", 4)
    thead(27, 2, ["Client", "Income", "Share", "Payments", "Last payment"], [3, 1, 1, 1, 1])
    CK = CX("K")
    for k in range(1, NTOP + 1):
        r = 27 + k; pos = f"MATCH(LARGE({CK},{k}),{CK},0)"
        tcell(r, 2, f'=IF(COUNT({CK})>={k},INDEX({CX("B")},{pos})&"","")', span=3, align="left", bold=True)
        for c, col, fmt in ((5, "F", MONEY0), (6, "G", PCT), (7, "E", "0"), (8, "I", "d mmm")):
            tcell(r, c, f'=IF(COUNT({CK})>={k},INDEX({CX(col)},{pos}),"")', fmt, align="right" if c == 5 else "center")
    r = 28 + NTOP
    tcell(r, 2, "Everyone else", span=3, align="left", color=GREY); tcell(r, 5, f"=ROUND(Clients!$F${RA}-SUM(E28:E{27 + NTOP}),2)", MONEY0, color=GREY)
    tcell(r, 6, f'=IF(Clients!$F${RA}>0,E{r}/Clients!$F${RA},"")', PCT, align="center", color=GREY); tcell(r, 7, None); tcell(r, 8, None)
    db.conditional_formatting.add(f"F28:F{27 + NTOP}", FormulaRule(formula=[f"AND(ISNUMBER($F28),N($F28)>=$M$37)"], font=red))
    thead(27, 10, ["Stream", "Income", "Share"], [2, 1, 1])
    for i in range(NS + 1):
        r = 28 + i
        tcell(r, 10, f"=Streams!$B${6 + i}&\"\"", span=2, align="left", bold=i < NS, color=INK if i < NS else GREY)
        gate = f'J{r}=""' if i < NS else f"Streams!$C${6 + NS}=0"
        tcell(r, 12, f'=IF({gate},"",Streams!$D${6 + i})', MONEY0, color=INK if i < NS else GREY)
        tcell(r, 13, f'=IF({gate},"",Streams!$E${6 + i})', PCT, align="center", color=INK if i < NS else GREY)
    db.row_dimensions[37].height = 12
    x = db.cell(37, 13, f"={FLAG}"); x.font = font(8, color=WHITE); x.number_format = PCT        # flag level copy for the red share rule (same sheet)
    section(HC0 - 1, 2, "Health check", 12)
    TOPN, TOPS = "Clients!$O$8", "Clients!$O$9"
    lines = [
        f'=IF({YF}=0,"So far: no income logged yet for the year you track. Add your first payment on the Income tab.",'
        f'"So far: income of "&{Q(YI)}&" after fees of "&{Q(YH)}&". Payments logged: "&{YF}&".")',
        f'=IF({GY}<=0,"Goal: no goal set. Type a yearly goal on the Settings tab to see if you are on track.",IF({SOFAR}=0,"Goal: "&{Q(GY)}&" for the year. The year you track has not started yet.",'
        f'IF({YJ}>=0,"Goal: you are "&{Q(YJ)}&" ahead of your goal to date of "&{Q(YGO)}&".","Goal: you are "&{Q("-" + YJ)}&" behind your goal to date of "&{Q(YGO)}&". The goal to date counts this month in full.")))',
        f'=IF(OR({GONE}=0,{YF}=0),"Pace: not enough to go on yet.",IF({CM}=0,"Pace: the year you track is over. It ended at "&{Q(YI)}&".",IF({GY}<=0,"Pace: at this pace the year ends near "&{Q(PACE)}&".",'
        f'IF({PACE}>={GY},"Pace: at this pace the year ends near "&{Q(PACE)}&", at or above your goal of "&{Q(GY)}&".",'
        f'"Pace: at this pace the year ends near "&{Q(PACE)}&". To reach "&{Q(GY)}&" you need about "&{Q(f"({GY}-{YI})/(13-{CM})")}&" a month from now on, counting this month."))))',
        f'=IF(NOT(ISNUMBER({TOPS})),"Clients: nothing to show yet. List your clients on the Clients tab and log a payment from one of them.",'
        f'IF({TOPS}>={FLAG},"Clients: "&{TOPN}&" brings "&ROUND({TOPS}*100,0)&"% of your income. That is at or above your flag of "&ROUND({FLAG}*100,0)&"%. Losing this client would hurt.",'
        f'"Clients: your biggest client, "&{TOPN}&", brings "&ROUND({TOPS}*100,0)&"% of your income. No client is at your flag of "&ROUND({FLAG}*100,0)&"%."))',
        f'=IF({YT}=0,"Last year: type last year\'s months on the Months tab to see how this year compares.",'
        f'IF({YM_}>=0,"Last year: "&{Q(YM_)}&" more than in the same months last year. Months compared: "&{YT}&".","Last year: "&{Q("-" + YM_)}&" less than in the same months last year. Months compared: "&{YT}&"."))',
        f'=IF(Income!$P$8>0,"Income log: rows that need a look: "&Income!$P$8&". See the Check column on the Income tab.","Income log: every row you typed is counted. Rows counted: "&Income!$P$6&".")',
    ]
    for i, f in enumerate(lines):
        r = HC0 + i
        db.merge_cells(start_row=r, start_column=2, end_row=r, end_column=13)
        x = db.cell(r, 2, f); x.font = font(10); x.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        for c in range(2, 14): db.cell(r, c).border = bottom
        db.row_dimensions[r].height = 22
    db.conditional_formatting.add(f"B{HC0 + 1}", FormulaRule(formula=[f'ISNUMBER(SEARCH("behind your goal",$B${HC0 + 1}))'], font=amber))
    db.conditional_formatting.add(f"B{HC0 + 3}", FormulaRule(formula=[f'ISNUMBER(SEARCH("at or above your flag",$B${HC0 + 3}))'], font=red))
    db.conditional_formatting.add(f"B{HC0 + 5}", FormulaRule(formula=[f'ISNUMBER(SEARCH("need a look",$B${HC0 + 5}))'], font=red))
    n = db.cell(HC0 + 7, 2, "Nothing to type on this page. Every figure comes from the Income, Months and Clients tabs. Income always means the amount paid minus fees.")
    n.font = font(9, color=GREY, italic=True)
    db.page_setup.orientation = "portrait"; db.page_setup.fitToWidth = 1; db.page_setup.fitToHeight = 1; db.sheet_properties.pageSetUpPr.fitToPage = True
    db.print_area = f"A1:N{HC0 + 7}"

    # ---------------------------------------------------------------- Start Here
    st.column_dimensions["A"].width = 3; st.column_dimensions["B"].width = 5; st.column_dimensions["C"].width = 108; st.column_dimensions["D"].width = 3
    banner(st, "Freelance Income Tracker", "One place for every payment, and a clear picture of your year: goal, pace, clients and income streams. Works in Google Sheets and Excel.", 4)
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
    step(">", "Freelance income arrives in lumps: a big month, a thin month, three clients paying in one week and then nothing. That makes it hard to answer simple questions. Am I on track for the year? How much depends on one client? Which kind of work really pays? This file answers them. You log each payment in one row, and it builds the year for you: month by month against your goal and against last year, client by client, stream by stream.")
    gap()
    h("Set up in ten minutes")
    step(1, "Settings tab: type your business name and currency label. Type any date in the first month of the year you want to track.")
    step(2, "Still on Settings: type your income goal for the year, and rename the income streams to fit your work (for example Client projects, Retainers, Product sales).")
    step(3, "Clients tab: type each client once. A shop or a platform that pays you out can be a client too.")
    step(4, "Income tab: add a row each time money arrives. Date, client, stream, what it was for, the amount, and any fees that were taken off.")
    step(5, "Optional, on the Months tab: type what you earned in each month of last year, and your own goal for months you know will be slow or busy.")
    step(6, "Open the Dashboard.")
    gap()
    h("The habit")
    step(">", "Once a week, or whenever a payment lands: add the row. It takes a minute. Log money on the day it arrives, not on the day you send the invoice.")
    step(">", "Once a month: read the Health check on the Dashboard. Six plain sentences tell you where you stand against your goal, your pace, your biggest client and last year.")
    step(">", "At the end of the year: print the Dashboard as your year in review, save a copy of the file and start a new one.")
    gap()
    h("How the numbers are counted")
    step(">", "Income is the amount paid minus the fees taken off. Every total, share and average in the file is built on income, so it shows what really reached you.")
    step(">", "So far means from the first month up to and including the month you are in. Finished months leave out the month you are in.")
    step(">", "The goal: your yearly goal is spread evenly over the twelve months. If you type your own goal for some months, the other months share what is left.")
    step(">", "The pace takes your income so far and stretches it over the whole year by days. Early in the year one payment can swing it a lot. It is arithmetic, not a forecast.")
    step(">", "A client's share is their income divided by all your income this year. The file flags a client at 40% or more. You can change that level on the Settings tab.")
    step(">", "A refund you gave is typed as a minus amount in its own row, with the date you paid it back.")
    gap()
    h("What each tab gives you")
    step(">", "Dashboard: income so far, this month, your average month and your pace, a chart of the twelve months against goal and last year, your biggest clients, income by stream and a health check.")
    step(">", "Income: 800 rows. A Check column tells you if a row is counted, and why not if it is not.")
    step(">", "Months: goal, payments, fees and income for each month, running totals, a three month average, last year side by side and the four quarters.")
    step(">", "Clients: up to 40 clients with income, share of your income, average payment, last payment and days since.")
    step(">", "Streams: up to 8 kinds of income, for the year and month by month.")
    gap()
    h("Clearing the sample data")
    step(1, "The first file arrives filled in for a sample designer so you can see how everything reads. A second, blank file is included if you would rather start clean.")
    step(2, "To clear the sample yourself: select the CREAM cells on the Income, Clients and Months tabs and press Delete. Then put your own details on the Settings tab and empty the Report date.")
    step(3, "Leave the GREY cells alone. They hold the formulas. If you delete one by accident, copy the same cell from the row above and paste it back.")
    gap()
    h("Opening the file")
    step(">", "Google Sheets: upload the file to Google Drive, open it, then choose File, Save as Google Sheets.")
    step(">", "Excel: open the file directly (Excel 2010 or later, Windows or Mac). If you see Protected View, click Enable Editing.")
    step(">", "Dates: type them the way your computer writes dates.")
    gap()
    h("Good to know")
    step(">", "The file tracks one year of twelve months, starting in any month you like. For the next year, save a copy, clear the Income tab and move the first month on the Settings tab.")
    step(">", "It counts money received, in one currency. It is not an invoice tracker, a budget or a tax tool, and nothing in it is tax or financial advice.")
    step(">", "The names and amounts in the sample are invented. For personal and single business use. Please do not share or resell the file. Made by Inkwell and Co.")
    st.sheet_view.zoomScale = 110

    for ws in (inc, mo, cl, sr, se, st):
        ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    if os.environ.get("PREVIEW"):
        inc.print_area = "A1:P36"; mo.print_area = "A1:U30"; cl.print_area = f"A1:O{RA}"; sr.print_area = f"A1:R{RT + 2}"; se.print_area = f"A1:D{S0 + NS - 1}"; st.print_area = f"A1:D{R[0]}"
        for ws in (inc, mo, cl, sr, se, st): ws.page_setup.fitToHeight = 1
        st.page_setup.orientation = "portrait"
    wb.active = 0
    wb.save(out)
    return out

if __name__ == "__main__":
    print("saved", build(sys.argv[1], empty=len(sys.argv) > 2 and sys.argv[2] == "empty"))
