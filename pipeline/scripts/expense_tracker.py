# Freelance Expense Tracker workbook (rotation A, fifth spreadsheet).
# Usage: python3 expense_tracker.py out.xlsx [empty]      (PREVIEW=1 adds tight print areas for rendering tabs)
# Or import and call build(out, empty=False, data=None) with a data dict (used by the verify script for stress files).
# Tabs: Start Here, Dashboard, Expenses, Subscriptions, Monthly Summary, Tax Time, Rebill, Settings.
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
X0, X1 = 6, 605          # expense rows (600)
U0, U1 = 6, 45           # subscription rows (40)
M0 = 6                   # monthly summary: first of 12 category rows (6 to 17), no category 18, total 19, paid in full 20, count 21
T0 = 6                   # tax time: same row layout as the monthly summary (6 to 17, 18, total 19)
R0, R1 = 6, 25           # rebill client rows (20), not on the list 26, total 27
S_CAT0, S_PAY0 = 16, 31  # settings: first of 12 category rows, first of 6 paid with rows
MONEY, MONEY0, DATE, PCT = '#,##0.00', '#,##0', 'd mmm yyyy', '0%'
MONEYZ, MONEY0Z, INTZ = '#,##0.00;-#,##0.00;', '#,##0;-#,##0;', '0;-0;'     # zero shows as an empty cell
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
D = dt.date
CATS = ["Software and subscriptions", "Equipment and hardware", "Workspace and rent", "Internet and phone", "Insurance", "Accounting and legal",
        "Marketing and website", "Learning and books", "Travel and transport", "Meals with clients", "Bank and payment fees", "Other"]
PAYS = ["Business card", "Personal card", "Bank transfer", "PayPal", "Cash", "Other"]
FREQS = ["Weekly", "Monthly", "Quarterly", "Yearly"]
KEEPS = ["Keep", "Cancel", "Not sure"]
NOCAT = "No category, or one not on the list"

def fill(c): return PatternFill("solid", start_color=c, end_color=c)
def font(size=10, bold=False, color=INK, name=BODY, italic=False): return Font(name=name, size=size, bold=bold, color=color, italic=italic)
thin = Side(style="thin", color=LINE)
box = Border(left=thin, right=thin, top=thin, bottom=thin)
bottom = Border(bottom=thin)

# ------------------------------------------------------------------ sample data
def sample():
    SW, EQ, WS, IP, INS, ACC, MK, LB, TR, ML, BF, OT = CATS
    BC, PC, BT, PP, CASH = PAYS[:5]
    exp = []
    fees = [41.2, 47.6, 52.9, 96.4, 39.1, 33.8, 99.5, 24.3, 86.7, 35.2, 58.4]
    for m in range(1, 13):
        rec = [(1, "Northside Cowork", "Hot desk, two days a week", WS, 140, BT, None),
               (3, "Pixel Suite", "Design software plan", SW, 59.99, BC, None),
               (5, "Framekit", "Interface design tool", SW, 15, BC, None),
               (6, "Letterbird", "Newsletter tool", MK, 9, BC, None),
               (9, "Fibernet", "Home internet, half is work", IP, 48, PC, 0.5),
               (12, "Mobile One", "Phone plan, part is work", IP, 32, PC, 0.4),
               (15, "Cloudbox", "Email and cloud storage", SW, 7.2, BC, None),
               (19, "Stockroom", "Stock photo plan", SW, 29, BC, None),
               (27, "Billwise", "Invoicing app", SW, 12, BC, None)]
        if m <= 11: rec.append((28, "Payflow", "Payment processing fees", BF, fees[m - 1], PP, None))
        for day, v, w, c, a, p, use in rec:
            if m == 12 and day > 6: continue
            got = "Yes" if (m < 11 or day < 15) else (None if m == 12 else "No")
            exp.append((D(2026, m, day), v, w, c, a, p, use, got, None, None, None))
    one = [
        (D(2026, 1, 14), "Desk and Co", "Laptop stand and keyboard", EQ, 118, BC, None, "Yes", None, None, None),
        (D(2026, 1, 20), "Harbor Print Shop", "Printed proofs for brand refresh", OT, 64.5, BC, None, "Yes", "Harbor and Pine Studio", "Yes", "Added to invoice 2026-004"),
        (D(2026, 2, 10), "Shieldwise", "Liability insurance, one year", INS, 420, BT, None, "Yes", None, None, None),
        (D(2026, 2, 14), "Hostfield", "Portfolio hosting, one year", MK, 180, BC, None, "Yes", None, None, None),
        (D(2026, 2, 26), "Typeworks", "Font licence for brand refresh", SW, 89, BC, None, "Yes", "Harbor and Pine Studio", "Yes", "Added to invoice 2026-006"),
        (D(2026, 3, 4), "City Rail", "Train to client workshop", TR, 46.8, PC, None, "Yes", "Kite Analytics", "Yes", None),
        (D(2026, 3, 20), "Ledger and Lane", "Accountant, first quarter", ACC, 250, BT, None, "Yes", None, None, None),
        (D(2026, 3, 24), "Olive Table", "Lunch with a new client", ML, 38.4, PC, None, "Yes", None, None, None),
        (D(2026, 4, 8), "Brightscreen", "27 inch monitor", EQ, 329, BC, None, "Yes", None, None, None),
        (D(2026, 4, 17), "Skillpath", "Motion design course", LB, 149, BC, None, "Yes", None, None, None),
        (D(2026, 4, 22), "Corner Books", "Two books on pricing", LB, 41.9, CASH, None, "No", None, None, "Lost the till receipt"),
        (D(2026, 5, 6), "City Rail", "Train to site visit", TR, 52.3, PC, None, "Yes", "Tidewater Architects", "Yes", None),
        (D(2026, 5, 13), "Skillpath", "Refund, second course cancelled", LB, -29, BC, None, "Yes", None, None, None),
        (D(2026, 5, 29), "Inkjet Supplies", "Printer ink and paper", OT, 57.6, BC, None, "Yes", None, None, None),
        (D(2026, 6, 11), "Design Week", "Conference ticket", LB, 210, BC, None, "Yes", None, None, None),
        (D(2026, 6, 12), "Station Hotel", "One night for the conference", TR, 124, BC, None, "Yes", None, None, None),
        (D(2026, 6, 19), "Ledger and Lane", "Accountant, second quarter", ACC, 250, BT, None, "Yes", None, None, None),
        (D(2026, 7, 2), "Domainly", "Domain name, one year", MK, 18, BC, None, "Yes", None, None, None),
        (D(2026, 7, 16), "Harbor Print Shop", "Signage samples", OT, 96, BC, None, "Yes", "Tidewater Architects", "Yes", "Added to invoice 2026-019"),
        (D(2026, 7, 23), "Olive Table", "Lunch, project kickoff", ML, 44.1, BC, None, "Yes", None, None, None),
        (D(2026, 8, 5), "Datasafe", "External backup drive", EQ, 92, BC, None, "Yes", None, None, None),
        (D(2026, 1, 2), "Typeworks", "Font library, one year", SW, 99, BC, None, "Yes", None, None, None),
        (D(2026, 9, 3), "Seatwell", "Desk chair", EQ, 265, BC, None, "Yes", None, None, None),
        (D(2026, 9, 18), "Ledger and Lane", "Accountant, third quarter", ACC, 250, BT, None, "Yes", None, None, None),
        (D(2026, 9, 25), "Card and Print", "Business cards, 250", MK, 39, BC, None, "Yes", None, None, None),
        (D(2026, 10, 7), "City Rail", "Train to photo shoot location", TR, 38.6, PC, None, "Yes", "Lumen Labs", "No", None),
        (D(2026, 10, 21), "Propstore", "Props for product photos", OT, 73.25, BC, None, "Yes", "Lumen Labs", "No", None),
        (D(2026, 11, 4), "Olive Table", "Coffee with a referral partner", ML, 12.8, CASH, None, "No", None, None, None),
        (D(2026, 11, 12), "Stockroom", "Extended image licence", MK, 79, BC, None, "Yes", "Kite Analytics", "No", "Year end report"),
        (D(2026, 11, 20), "Scheduly", "Scheduling tool, one year", SW, 96, BC, None, "No", None, None, None),
        (D(2026, 11, 26), "City Cabs", "Taxi with printed boards", TR, 21.5, CASH, None, "No", "Tidewater Architects", "No", None),
        (D(2026, 12, 2), "Harbor Print Shop", "Printed year end report, 20 copies", OT, 138, BC, None, None, "Kite Analytics", "No", None),
        (D(2026, 12, 4), "Parcel Point", "Courier to client", OT, 18.9, CASH, None, None, "Kite Analytics", "No", None),
    ]
    exp = sorted(exp + one, key=lambda r: r[0])
    subs = [("Pixel Suite, design software", SW, 59.99, "Monthly", D(2027, 1, 3), "Keep", None),
            ("Framekit, interface design", SW, 15, "Monthly", D(2027, 1, 5), "Keep", None),
            ("Cloudbox, email and storage", SW, 7.2, "Monthly", D(2026, 12, 15), "Keep", None),
            ("Stockroom, stock photos", SW, 29, "Monthly", D(2026, 12, 19), "Cancel", "Used twice this year"),
            ("Billwise, invoicing app", SW, 12, "Monthly", D(2026, 12, 27), "Not sure", "Compare with the free plan"),
            ("Letterbird, newsletter tool", MK, 9, "Monthly", D(2027, 1, 6), "Keep", None),
            ("Northside Cowork, hot desk", WS, 140, "Monthly", D(2027, 1, 1), "Keep", None),
            ("Fibernet, internet work share", IP, 24, "Monthly", D(2027, 1, 9), "Keep", "Half of 48"),
            ("Mobile One, phone work share", IP, 12.8, "Monthly", D(2026, 12, 12), "Keep", "40% of 32"),
            ("Ledger and Lane, accountant", ACC, 250, "Quarterly", D(2026, 12, 18), "Keep", None),
            ("Shieldwise, liability insurance", INS, 420, "Yearly", D(2027, 2, 10), "Keep", None),
            ("Hostfield, portfolio hosting", MK, 180, "Yearly", D(2027, 2, 14), "Keep", None),
            ("Domainly, domain name", MK, 18, "Yearly", D(2027, 7, 2), "Keep", None),
            ("Typeworks, font library", SW, 99, "Yearly", D(2027, 1, 2), "Not sure", "Only three fonts in use"),
            ("Scheduly, scheduling tool", SW, 96, "Yearly", D(2026, 11, 20), "Keep", "Renewed, date not updated yet")]
    clients = ["Harbor and Pine Studio", "Kite Analytics", "Lumen Labs", "Tidewater Architects"]
    return dict(settings=dict(name="Your Name Studio", currency="USD", year=2026, report=D(2026, 12, 8), cats=list(CATS), pays=list(PAYS)),
                exp=exp, subs=subs, clients=clients)

def blank():
    return dict(settings=dict(name="", currency="USD", year=None, report=None, cats=list(CATS), pays=list(PAYS)), exp=[], subs=[], clients=[])

# ------------------------------------------------------------------ workbook
def build(out, empty=False, data=None):
    data = data or (blank() if empty else sample())
    S = data["settings"]
    wb = Workbook()
    wb.properties.title = "Freelance Expense Tracker"; wb.properties.creator = "Inkwell and Co"
    st = wb.active; st.title = "Start Here"
    db = wb.create_sheet("Dashboard"); ex = wb.create_sheet("Expenses"); su = wb.create_sheet("Subscriptions")
    ms = wb.create_sheet("Monthly Summary"); tt = wb.create_sheet("Tax Time"); rb = wb.create_sheet("Rebill"); se = wb.create_sheet("Settings")
    for ws, col in ((st, NAVY), (db, CORAL), (ex, TEAL), (su, MUST), (ms, SAGE), (tt, CORAL), (rb, TEAL), (se, "8A8FA3")):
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
    def total(ws, r, c, v, fmt=MONEY, align="right"):
        x = ws.cell(r, c, v); x.fill = fill(CREAM); x.border = box; x.font = font(10, True); x.number_format = fmt
        x.alignment = Alignment(horizontal=align, vertical="center")
        return x
    def tlabel(ws, r, c, text, c2=None):
        t = ws.cell(r, c, text); t.font = font(10, True, WHITE); t.alignment = Alignment(indent=1, vertical="center")
        for cc in range(c, (c2 or c) + 1): ws.cell(r, cc).fill = fill(NAVY); ws.cell(r, cc).border = box
        ws.row_dimensions[r].height = 22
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
    green = Font(name=BODY, size=10, bold=False, color="2F5D46")
    def list_dv(ws, rng, items=None, ref=None, strict=True, msg=None):
        dv = DataValidation(type="list", formula1=('"%s"' % ",".join(items)) if items else f"={ref}", allow_blank=True, showErrorMessage=strict, error=msg)
        ws.add_data_validation(dv); dv.add(rng)
    def date_dv(ws, rng):
        dv = DataValidation(type="date", operator="greaterThan", formula1="36525", allow_blank=True, showErrorMessage=True,
                            error="Type a date the way your computer writes dates, for example 14/3/2026 or 3/14/2026.")
        ws.add_data_validation(dv); dv.add(rng)
    def num_dv(ws, rng):
        dv = DataValidation(type="decimal", operator="greaterThanOrEqual", formula1="-1000000000", allow_blank=True, showErrorMessage=True, error="Type a number.")
        ws.add_data_validation(dv); dv.add(rng)

    # ---------------------------------------------------------------- Settings
    for c, w in zip("ABCD", (3, 38, 32, 84)): se.column_dimensions[c].width = w
    banner(se, "Settings", "Fill this in once. Every other tab reads from here.", 4)
    sect(se, 4, 2, "YOUR DETAILS", 4)
    def srow(r, lab, n_):
        label(se, r, 2, lab); note(se, r, 4, n_)
    srow(5, "Business name", "Shown on the dashboard."); inp(se, 5, 3, S["name"], align="left")
    srow(6, "Currency label", "Text only, for example USD, EUR, GBP, SAR."); inp(se, 6, 3, S["currency"], align="left")
    srow(7, "Year of this file", "For example 2027. Only expenses dated in this year are counted. Empty means this year."); inp(se, 7, 3, S["year"], "0", "left")
    srow(8, "Report date (optional)", "Leave empty to use today's date for renewals. The sample file has a fixed date so it stays readable."); inp(se, 8, 3, S["report"], DATE, "left")
    date_dv(se, "C8")
    sect(se, 10, 2, "WORKED OUT FOR YOU (PLEASE LEAVE)", 4)
    srow(11, "Year in use", "The year typed above, or the current year."); calc(se, 11, 3, "=IF(N($C$7)>0,INT($C$7),YEAR(TODAY()))", "0", "left")
    srow(12, "Date in use", "The report date typed above, or today."); calc(se, 12, 3, "=IF(ISNUMBER($C$8),$C$8,TODAY())", DATE, "left")
    sect(se, 14, 2, "EXPENSE CATEGORIES", 4)
    note(se, 15, 2, "The list you pick from on the Expenses tab. Rename any of the twelve to match your tax return. Give each one its own name.")
    for i in range(12):
        r = S_CAT0 + i
        label(se, r, 2, "Category %d" % (i + 1), h=20); inp(se, r, 3, S["cats"][i] if i < len(S["cats"]) else None, align="left")
    sect(se, 29, 2, "PAID WITH", 4)
    note(se, 30, 2, "Cards and accounts you pay from. Useful when you match expenses to bank statements.")
    for i in range(6):
        r = S_PAY0 + i
        label(se, r, 2, "Paid with %d" % (i + 1), h=20); inp(se, r, 3, S["pays"][i] if i < len(S["pays"]) else None, align="left")
    NAME, CUR, YR, NOW = "Settings!$C$5", "Settings!$C$6", "Settings!$C$11", "Settings!$C$12"
    CATRNG = f"Settings!$C${S_CAT0}:$C${S_CAT0 + 11}"; PAYRNG = f"Settings!$C${S_PAY0}:$C${S_PAY0 + 5}"

    # ---------------------------------------------------------------- Expenses
    banner(ex, "Expenses", "One row for every business expense. The other tabs add them up for you.", 14, 1)
    key(ex, "Cream cells are yours to fill in. Grey cells work themselves out. A row is counted when it has a date in the year of this file and an amount. An empty Business use counts as 100%.")
    for c, w in zip("ABCDEFGHIJKLMN", (13, 22, 32, 27, 12, 15, 10, 10, 24, 10, 26, 9, 13, 13)): ex.column_dimensions[c].width = w
    heads(ex, ["Date", "Paid to", "What for", "Category", "Amount", "Paid with", "Business use", "Receipt saved?", "Client to rebill (optional)", "Rebilled?", "Note",
               "Month counted", "Business share", "Paid in full, counted"], calc=(12, 13, 14), h=44)
    for i in range(X1 - X0 + 1):
        r = X0 + i; row = data["exp"][i] if i < len(data["exp"]) else (None,) * 11
        inp(ex, r, 1, row[0], DATE, "center"); inp(ex, r, 2, row[1]); inp(ex, r, 3, row[2]); inp(ex, r, 4, row[3]); inp(ex, r, 5, row[4], MONEY)
        inp(ex, r, 6, row[5], align="center"); inp(ex, r, 7, row[6], PCT, "center"); inp(ex, r, 8, row[7], align="center"); inp(ex, r, 9, row[8]); inp(ex, r, 10, row[9], align="center"); inp(ex, r, 11, row[10])
        calc(ex, r, 12, f"=IF(AND(ISNUMBER(A{r}),ISNUMBER(E{r})),IF(YEAR(A{r})={YR},MONTH(A{r}),0),0)", '0;;', "center")
        calc(ex, r, 13, f"=IF(L{r}>0,E{r}*IF(ISNUMBER(G{r}),MIN(MAX(G{r},0),1),1),0)", MONEYZ)
        calc(ex, r, 14, f"=IF(L{r}>0,E{r},0)", MONEYZ)
    XR = lambda c: f"Expenses!${c}${X0}:${c}${X1}"
    XA, XD, XE, XF, XH, XI, XJ, XL, XM, XN = [XR(c) for c in "ADEFHIJLMN"]
    date_dv(ex, f"A{X0}:A{X1}"); num_dv(ex, f"E{X0}:E{X1}")
    list_dv(ex, f"D{X0}:D{X1}", ref=CATRNG, strict=False); list_dv(ex, f"F{X0}:F{X1}", ref=PAYRNG, strict=False)
    list_dv(ex, f"I{X0}:I{X1}", ref=f"Rebill!$A${R0}:$A${R1}", strict=False)
    list_dv(ex, f"H{X0}:H{X1}", items=["Yes", "No"], msg="Pick Yes or No."); list_dv(ex, f"J{X0}:J{X1}", items=["Yes", "No"], msg="Pick Yes or No.")
    dvp = DataValidation(type="decimal", operator="between", formula1="0", formula2="1", allow_blank=True, showErrorMessage=True, error="Type a percentage between 0% and 100%, for example 50%.")
    ex.add_data_validation(dvp); dvp.add(f"G{X0}:G{X1}")
    ex.conditional_formatting.add(f"H{X0}:H{X1}", CellIsRule(operator="equal", formula=['"No"'], font=red))
    ex.conditional_formatting.add(f"A{X0}:A{X1}", FormulaRule(formula=[f"AND(ISNUMBER($E{X0}),$L{X0}=0)"], fill=PatternFill("solid", start_color="F6D5CC", end_color="F6D5CC", fill_type="solid")))
    ex.conditional_formatting.add(f"J{X0}:J{X1}", FormulaRule(formula=[f'AND($I{X0}<>"",$J{X0}<>"Yes",$L{X0}>0)'], fill=PatternFill("solid", start_color="FBE7C2", end_color="FBE7C2", fill_type="solid")))
    ex.freeze_panes = f"C{X0}"

    # ---------------------------------------------------------------- Subscriptions
    banner(su, "Subscriptions", "Everything that renews on its own. See what it adds up to, and catch renewals before they charge you.", 15, 1)
    key(su, "Cream cells are yours to fill in. Grey cells work themselves out. An empty How often counts as once a year. Each payment still goes on the Expenses tab when it is charged.")
    for c, w in zip("ABCDEFGHIJKLMNO", (32, 27, 12, 12, 14, 12, 28, 12, 12, 9, 28, 11, 3, 46, 14)): su.column_dimensions[c].width = w
    heads(su, ["Subscription", "Category", "Amount", "How often", "Next renewal", "Keep or cancel?", "Note", "A year", "A month", "Days left", "Status", "Sort key (please leave)"],
          calc=(8, 9, 10, 11, 12), h=44)
    for i in range(U1 - U0 + 1):
        r = U0 + i; row = data["subs"][i] if i < len(data["subs"]) else (None,) * 7
        inp(su, r, 1, row[0]); inp(su, r, 2, row[1]); inp(su, r, 3, row[2], MONEY); inp(su, r, 4, row[3], align="center"); inp(su, r, 5, row[4], DATE, "center")
        inp(su, r, 6, row[5], align="center"); inp(su, r, 7, row[6])
        calc(su, r, 8, f'=IF(ISNUMBER(C{r}),C{r}*IF(D{r}="Weekly",52,IF(D{r}="Monthly",12,IF(D{r}="Quarterly",4,1))),0)', MONEYZ)
        calc(su, r, 9, f"=H{r}/12", MONEYZ)
        calc(su, r, 10, f'=IF(AND(ISNUMBER(C{r}),ISNUMBER(E{r})),E{r}-{NOW},"")', "0", "center")
        calc(su, r, 11, f'=IF(NOT(ISNUMBER(C{r})),"",IF(ISNUMBER(J{r}),IF(J{r}<0,"Past its date, update it",IF(F{r}="Cancel","Cancel, days left: "&J{r},'
                        f'IF(AND(J{r}<=30,D{r}<>"Monthly",D{r}<>"Weekly"),"Renews soon, days left: "&J{r},IF(F{r}="Not sure","Not sure, review it","Fine for now")))),'
                        f'IF(F{r}="Cancel","Cancel, add the renewal date",IF(F{r}="Not sure","Not sure, review it","Add the renewal date"))))', "@", "left")
        k = calc(su, r, 12, f'=IF(ISNUMBER(J{r}),IF(AND(J{r}>=0,D{r}<>"Monthly",D{r}<>"Weekly"),J{r}+ROW()/100000,""),"")', "0.00000", "center"); k.font = font(8, color=GREY)
    num_dv(su, f"C{U0}:C{U1}"); date_dv(su, f"E{U0}:E{U1}")
    list_dv(su, f"B{U0}:B{U1}", ref=CATRNG, strict=False)
    list_dv(su, f"D{U0}:D{U1}", items=FREQS, msg="Pick Weekly, Monthly, Quarterly or Yearly."); list_dv(su, f"F{U0}:F{U1}", items=KEEPS, msg="Pick Keep, Cancel or Not sure.")
    KR = f"K{U0}:K{U1}"
    su.conditional_formatting.add(KR, FormulaRule(formula=[f'OR(LEFT($K{U0},4)="Past",LEFT($K{U0},6)="Cancel")'], font=red))
    su.conditional_formatting.add(KR, FormulaRule(formula=[f'OR(LEFT($K{U0},6)="Renews",LEFT($K{U0},3)="Not",LEFT($K{U0},3)="Add")'], font=amber))
    su.conditional_formatting.add(KR, FormulaRule(formula=[f'LEFT($K{U0},4)="Fine"'], font=green))
    su.freeze_panes = f"B{U0}"
    UR = lambda c: f"${c}${U0}:${c}${U1}"
    heads(su, ["What it adds up to", "Value"], calc=(14, 15), col0=14, h=44)
    sums = [(6, "All subscriptions, a year", f"=SUM({UR('H')})", MONEY, True), (7, "All subscriptions, a month", "=$O$6/12", MONEY, False),
            (8, "Subscriptions listed", f"=COUNT({UR('C')})", "0", False),
            (9, "Marked Cancel", f'=SUMPRODUCT(--({UR("F")}="Cancel"),--ISNUMBER({UR("C")}))', "0", False),
            (10, "Saved in a year once those are cancelled", f'=SUMIFS({UR("H")},{UR("F")},"Cancel")', MONEY, True),
            (11, "Marked Not sure", f'=SUMPRODUCT(--({UR("F")}="Not sure"),--ISNUMBER({UR("C")}))', "0", False),
            (12, "A year, for the Not sure ones", f'=SUMIFS({UR("H")},{UR("F")},"Not sure")', MONEY, False),
            (13, "Yearly and quarterly renewals in the next 30 days", f'=COUNTIFS({UR("J")},">=0",{UR("J")},"<=30",{UR("D")},"<>Monthly",{UR("D")},"<>Weekly")', "0", False),
            (14, "Charged at those renewals", f'=SUMIFS({UR("C")},{UR("J")},">=0",{UR("J")},"<=30",{UR("D")},"<>Monthly",{UR("D")},"<>Weekly")', MONEY, True),
            (15, "Past their date, to update", f'=COUNTIF({UR("J")},"<0")', "0", False)]
    for r, lab, f, fmt, b in sums:
        x = calc(su, r, 14, lab, "@", "left", bold=b); x.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        y = calc(su, r, 15, f, fmt, bold=b)
        if b: y.fill = fill(CREAM)
    note(su, 17, 14, "After a renewal, move the date on to the next one.")
    note(su, 18, 14, "Shared costs: enter only the work share of the amount.")
    note(su, 19, 14, "Renews soon flags yearly and quarterly renewals that are")
    note(su, 20, 14, "30 days away or less. Those are the ones that surprise you.")
    SUO = lambda r: f"Subscriptions!$O${r}"
    SUA, SUC, SUJ, SUL = [f"Subscriptions!${c}${U0}:${c}${U1}" for c in "ACJL"]

    # ---------------------------------------------------------------- Monthly Summary
    banner(ms, "Monthly Summary", "Your business share of every category, month by month. Nothing to type here.", 16, 1)
    key(ms, "Counts the Business share column of the Expenses tab for the year of this file.")
    ms.column_dimensions["A"].width = 36
    for c in range(2, 14): ms.column_dimensions[L(c)].width = 10.5
    ms.column_dimensions["N"].width = 13; ms.column_dimensions["O"].width = 9; ms.column_dimensions["P"].width = 13
    heads(ms, ["Category"] + MONTHS + ["Year", "Share", "Sort key (please leave)"], calc=tuple(range(1, 17)), h=34)
    ms.cell(5, 1).alignment = Alignment(horizontal="left", vertical="center", indent=1)
    TOT, FULL, CNT = M0 + 13, M0 + 14, M0 + 15
    for i in range(13):
        r = M0 + i
        a = calc(ms, r, 1, f'=Settings!$C${S_CAT0 + i}&""' if i < 12 else NOCAT, "@", "left", bold=True); a.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        for m in range(1, 13):
            c = L(m + 1)
            calc(ms, r, m + 1, f'=IF($A{r}="",0,SUMIFS({XM},{XD},$A{r},{XL},{m}))' if i < 12 else f"={c}{TOT}-SUM({c}{M0}:{c}{M0 + 11})", MONEY0Z)
        calc(ms, r, 14, f"=SUM(B{r}:M{r})", MONEY0, bold=True); calc(ms, r, 15, f"=IF($N${TOT}<=0,0,N{r}/$N${TOT})", PCT, "center")
        k = calc(ms, r, 16, f"=N{r}-ROW()*0.0000001", "0.00", "center"); k.font = font(8, color=GREY)
    tlabel(ms, TOT, 1, "All categories, business share")
    for m in range(1, 13): total(ms, TOT, m + 1, f"=SUMIFS({XM},{XL},{m})", MONEY0)
    total(ms, TOT, 14, f"=SUM(B{TOT}:M{TOT})", MONEY0); total(ms, TOT, 15, f"=IF($N${TOT}<=0,0,1)", PCT, "center")
    for r, lab, rng in ((FULL, "Paid in full, before the business share", XN), (CNT, "Expenses counted", None)):
        a = calc(ms, r, 1, lab, "@", "left"); a.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        for m in range(1, 13): calc(ms, r, m + 1, f"=SUMIFS({rng},{XL},{m})" if rng else f"=COUNTIF({XL},{m})", MONEY0)
        calc(ms, r, 14, f"=SUM(B{r}:M{r})", MONEY0, bold=True)
    note(ms, CNT + 2, 1, "Business share is the amount times the Business use percentage. Home internet at 50% counts for half.")
    ms.freeze_panes = "B6"
    MSA, MSN, MSP = [f"'Monthly Summary'!${c}${M0}:${c}${M0 + 12}" for c in "ANP"]
    MST = f"'Monthly Summary'!$N${TOT}"; MSF = f"'Monthly Summary'!$N${FULL}"; MSC = f"'Monthly Summary'!$N${CNT}"
    MONTHS_ON = f"COUNTIF('Monthly Summary'!$B${CNT}:$M${CNT},\">0\")"

    # ---------------------------------------------------------------- Tax Time
    banner(tt, "Tax Time", "The year on one page, ready for your tax return or your accountant.", 12)
    for c, w in zip("ABCDEFGHIJKL", (3, 38, 14, 14, 11, 12, 15, 3, 30, 14, 11, 3)): tt.column_dimensions[c].width = w
    key(tt, "Nothing to type here. Print it or save it as a PDF at the end of the year.", col=2)
    heads(tt, ["Category", "Paid in full", "Business share", "Expenses", "Without a receipt", "Amount without a receipt"], calc=(2, 3, 4, 5, 6, 7), col0=2, h=44)
    tt.cell(5, 2).alignment = Alignment(horizontal="left", vertical="center", indent=1)
    TT = T0 + 13
    for i in range(12):
        r = T0 + i
        a = calc(tt, r, 2, f'=Settings!$C${S_CAT0 + i}&""', "@", "left", bold=True); a.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        calc(tt, r, 3, f'=IF($B{r}="",0,SUMIFS({XN},{XD},$B{r}))', MONEY)
        calc(tt, r, 4, f"='Monthly Summary'!$N${M0 + i}", MONEY)
        calc(tt, r, 5, f'=IF($B{r}="",0,COUNTIFS({XD},$B{r},{XL},">0"))', "0", "center")
        calc(tt, r, 6, f'=IF($B{r}="",0,E{r}-COUNTIFS({XD},$B{r},{XL},">0",{XH},"Yes"))', "0", "center")
        calc(tt, r, 7, f'=IF($B{r}="",0,C{r}-SUMIFS({XN},{XD},$B{r},{XH},"Yes"))', MONEY)
    r = T0 + 12
    a = calc(tt, r, 2, NOCAT, "@", "left", bold=True); a.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    for c, fmt, al in ((3, MONEY, "right"), (4, MONEY, "right"), (5, "0", "center"), (6, "0", "center"), (7, MONEY, "right")):
        calc(tt, r, c, f"={L(c)}{TT}-SUM({L(c)}{T0}:{L(c)}{T0 + 11})", fmt, al)
    tlabel(tt, TT, 2, "The whole year")
    total(tt, TT, 3, f"=SUM({XN})"); total(tt, TT, 4, f"=SUM({XM})"); total(tt, TT, 5, f'=COUNTIF({XL},">0")', "0", "center")
    total(tt, TT, 6, f'=$E${TT}-COUNTIFS({XL},">0",{XH},"Yes")', "0", "center"); total(tt, TT, 7, f'=$C${TT}-SUMIFS({XN},{XH},"Yes")')
    tt.conditional_formatting.add(f"F{T0}:G{TT}", CellIsRule(operator="greaterThan", formula=["0"], font=red))
    heads(tt, ["By quarter", "Business share", "Expenses"], calc=(9, 10, 11), col0=9, h=44)
    tt.cell(5, 9).alignment = Alignment(horizontal="left", vertical="center", indent=1)
    for q in range(4):
        r = 6 + q; lo, hi = q * 3 + 1, q * 3 + 3
        a = calc(tt, r, 9, "%s to %s" % (MONTHS[lo - 1], MONTHS[hi - 1]), "@", "left", bold=True); a.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        calc(tt, r, 10, f'=SUMIFS({XM},{XL},">={lo}",{XL},"<={hi}")', MONEY); calc(tt, r, 11, f'=COUNTIFS({XL},">={lo}",{XL},"<={hi}")', "0", "center")
    heads(tt, ["Paid with", "Paid in full", "Expenses"], calc=(9, 10, 11), col0=9, row=11, h=20)
    for r in range(6, 19):
        if r != 11: tt.row_dimensions[r].height = 20
    tt.cell(11, 9).alignment = Alignment(horizontal="left", vertical="center", indent=1)
    for i in range(6):
        r = 12 + i
        a = calc(tt, r, 9, f'=Settings!$C${S_PAY0 + i}&""', "@", "left", bold=True); a.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        calc(tt, r, 10, f'=IF($I{r}="",0,SUMIFS({XN},{XF},$I{r}))', MONEY); calc(tt, r, 11, f'=IF($I{r}="",0,COUNTIFS({XF},$I{r},{XL},">0"))', "0", "center")
    a = calc(tt, 18, 9, "Not filled in, or not on the list", "@", "left", bold=True); a.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    calc(tt, 18, 10, f"=$C${TT}-SUM(J12:J17)", MONEY); calc(tt, 18, 11, f"=$E${TT}-SUM(K12:K17)", "0", "center")
    tlabel(tt, 19, 9, "All subscriptions, a year", 10); total(tt, 19, 11, f"={SUO(6)}", MONEY0)
    tt.merge_cells("I19:J19")
    sect(tt, 21, 2, "LOG CHECK", 7)
    BOTH = f"SUMPRODUCT(--ISNUMBER({XA}),--ISNUMBER({XE}))"
    for r, lab, f in ((22, "Rows with an amount on the Expenses tab", f"=COUNT({XE})"), (23, "Counted in the year of this file", f"=$E${TT}"),
                      (24, "No date, so not counted", f"=$C$22-{BOTH}"), (25, "Dated in another year, so not counted", f"={BOTH}-$C$23")):
        label(tt, r, 2, lab, bold=False); calc(tt, r, 3, f, "0", "center")
    tt.conditional_formatting.add("C24:C25", CellIsRule(operator="greaterThan", formula=["0"], font=red))
    note(tt, 27, 2, "The business share is your own estimate of how much of each cost was for work. What you may deduct depends on the")
    note(tt, 28, 2, "tax rules where you live. This page organises your numbers. It is not tax advice.")
    TTC = lambda c, r=TT: f"'Tax Time'!${c}${r}"

    # ---------------------------------------------------------------- Rebill
    banner(rb, "Rebill", "Costs you paid for a client project. See what you still have to pass on.", 8, 1)
    key(rb, "List your clients in the cream cells, each one once. Then pick the client on the Expenses tab and mark Rebilled Yes once it is on an invoice.")
    for c, w in zip("ABCDEFGH", (46, 15, 15, 15, 11, 11, 3, 56)): rb.column_dimensions[c].width = w
    heads(rb, ["Client", "To pass on", "Already rebilled", "Still to rebill", "Expenses", "Still open"], calc=(2, 3, 4, 5, 6), h=34)
    RT = R1 + 2
    for i in range(R1 - R0 + 1):
        r = R0 + i
        inp(rb, r, 1, data["clients"][i] if i < len(data["clients"]) else None)
        calc(rb, r, 2, f'=IF($A{r}="",0,SUMIFS({XN},{XI},$A{r}))', MONEYZ)
        calc(rb, r, 3, f'=IF($A{r}="",0,SUMIFS({XN},{XI},$A{r},{XJ},"Yes"))', MONEYZ)
        calc(rb, r, 4, f"=B{r}-C{r}", MONEYZ, bold=True)
        calc(rb, r, 5, f'=IF($A{r}="",0,COUNTIFS({XI},$A{r},{XL},">0"))', INTZ, "center")
        calc(rb, r, 6, f'=IF($A{r}="",0,E{r}-COUNTIFS({XI},$A{r},{XL},">0",{XJ},"Yes"))', INTZ, "center")
    r = R1 + 1
    a = calc(rb, r, 1, "A client typed on Expenses but not listed here", "@", "left", bold=True); a.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    for c, fmt, al in ((2, MONEY, "right"), (3, MONEY, "right"), (4, MONEY, "right"), (5, "0", "center"), (6, "0", "center")):
        calc(rb, r, c, f"={L(c)}{RT}-SUM({L(c)}{R0}:{L(c)}{R1})", fmt, al, bold=(c == 4))
    tlabel(rb, RT, 1, "All clients")
    total(rb, RT, 2, f'=SUMIFS({XN},{XI},"<>")'); total(rb, RT, 3, f'=SUMIFS({XN},{XI},"<>",{XJ},"Yes")'); total(rb, RT, 4, f"=B{RT}-C{RT}")
    total(rb, RT, 5, f'=COUNTIFS({XI},"<>",{XL},">0")', "0", "center"); total(rb, RT, 6, f'=E{RT}-COUNTIFS({XI},"<>",{XL},">0",{XJ},"Yes")', "0", "center")
    rb.conditional_formatting.add(f"D{R0}:D{RT}", CellIsRule(operator="greaterThan", formula=["0"], font=red))
    for i, t in enumerate(("Amounts are the full amount paid, for the year of this file.", "On the Expenses tab, rows still to rebill show", "an amber Rebilled cell.",
                           "Add them to your next invoice, then pick Yes.")):
        note(rb, R0 + i, 8, t)
    rb.freeze_panes = f"B{R0}"
    RBT = lambda c: f"Rebill!${c}${RT}"

    # ---------------------------------------------------------------- Dashboard
    db.column_dimensions["A"].width = 3
    for c in range(2, 14): db.column_dimensions[L(c)].width = 13.5
    db.column_dimensions["N"].width = 3
    banner(db, "Your Expenses at a Glance", None, 14)
    Q, Q2 = '"#,##0"', '"#,##0.00"'
    db["B3"] = f'=IF({NAME}="","",{NAME}&"   |   ")&"Year "&TEXT({YR},"0")&"   |   Amounts in "&{CUR}'
    def card(r, c, lab, formula, sub, fmt=MONEY0, accent=NAVY, size=20):
        for k in range(3): db.merge_cells(start_row=r + k, start_column=c, end_row=r + k, end_column=c + 2)
        for rr in range(r, r + 3):
            for cc in range(c, c + 3):
                x = db.cell(rr, cc); x.fill = fill(CREAM); x.border = Border(left=Side(style="thick", color=accent) if cc == c else None)
        a = db.cell(r, c, lab); a.font = font(9, True, GREY); a.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        v = db.cell(r + 1, c, formula); v.font = font(size, False, accent, HEAD); v.number_format = fmt; v.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        s = db.cell(r + 2, c, sub); s.font = font(9, color=GREY); s.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        db.row_dimensions[r].height = 20; db.row_dimensions[r + 1].height = 32; db.row_dimensions[r + 2].height = 20
    card(5, 2, "BUSINESS SPEND THIS YEAR", f"={MST}", f'="Paid in full "&TEXT({MSF},{Q})&"   |   Expenses: "&{MSC}', accent=CORAL)
    card(5, 5, "AVERAGE A MONTH", f"=IF({MONTHS_ON}=0,0,{MST}/{MONTHS_ON})", f'="Months with expenses: "&{MONTHS_ON}', accent=NAVY)
    card(5, 8, "SUBSCRIPTIONS A YEAR", f"={SUO(6)}", f'=TEXT({SUO(7)},{Q})&" a month   |   Listed: "&{SUO(8)}', accent=TEAL)
    card(5, 11, "STILL TO REBILL", f"={RBT('D')}", f'="Expenses waiting: "&{RBT("F")}', accent=MUST)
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
    section(9, 2, "Business spend, month by month", 6); section(9, 9, "Biggest categories", 5)
    ch = BarChart(); ch.type = "col"; ch.grouping = "clustered"; ch.gapWidth = 45
    ch.add_data(Reference(ms, min_col=2, max_col=13, min_row=TOT), from_rows=True, titles_from_data=False)
    ch.set_categories(Reference(ms, min_col=2, max_col=13, min_row=5))
    ch.series[0].graphicalProperties.solidFill = TEAL; ch.series[0].graphicalProperties.line.solidFill = TEAL
    ch.legend = None; ch.height = 10.2; ch.width = 15.6
    ch.y_axis.majorGridlines = None; ch.x_axis.delete = False; ch.y_axis.delete = False; ch.y_axis.numFmt = '#,##0'
    db.add_chart(ch, "B10")
    thead(10, 9, ["Category", "Business share", "Share"], [3, 1, 1])
    for k in range(1, 7):
        r = 10 + k; mt = f"MATCH(LARGE({MSP},{k}),{MSP},0)"; v = f"INDEX({MSN},{mt})"
        tcell(r, 9, f'=IF({v}<=0,"",INDEX({MSA},{mt})&"")', span=3, align="left", bold=True)
        tcell(r, 12, f'=IF({v}<=0,"",{v})', MONEY0); tcell(r, 13, f'=IF(OR({v}<=0,{MST}<=0),"",{v}/{MST})', PCT)
    db.row_dimensions[17].height = 10
    section(18, 9, "Coming up: yearly and quarterly renewals", 5)
    thead(19, 9, ["Subscription", "Days left", "Amount"], [3, 1, 1])
    for k in range(1, 6):
        r = 19 + k; mt = f"MATCH(SMALL({SUL},{k}),{SUL},0)"
        tcell(r, 9, f'=IFERROR(INDEX({SUA},{mt})&"","")', span=3, align="left", bold=True)
        tcell(r, 12, f'=IFERROR(INDEX({SUJ},{mt}),"")', "0"); tcell(r, 13, f'=IFERROR(INDEX({SUC},{mt}),"")', MONEY)
    db.row_dimensions[25].height = 10
    section(26, 2, "Health check", 12)
    YT = f'TEXT({YR},"0")'
    BIG = f"INDEX({MSA},MATCH(LARGE({MSP},1),{MSP},0))"
    lines = [
        f'=IF({MSC}=0,"Year: no expenses dated in "&{YT}&" yet. Add them on the Expenses tab.","Year: "&TEXT({MST},{Q})&" spent on the business in "&{YT}&". Expenses counted: "&{MSC}&". Biggest category: "&{BIG}&".")',
        f'=IF({MSC}=0,"Receipts: nothing to check yet.",IF({TTC("F")}=0,"Receipts: every counted expense has a receipt saved.","Receipts: expenses without a saved receipt: "&{TTC("F")}&", worth "&TEXT({TTC("G")},{Q})&". Find them before tax time."))',
        f'=IF({SUO(8)}=0,"Subscriptions: none listed yet. Add what repeats on the Subscriptions tab.","Subscriptions: "&TEXT({SUO(6)},{Q})&" a year. Marked Cancel: "&{SUO(9)}&", saving "&TEXT({SUO(10)},{Q})&" a year. Not sure: "&{SUO(11)}&". Past their date: "&{SUO(15)}&".")',
        f'=IF({RBT("E")}=0,"Rebill: no expenses marked for a client.",IF({RBT("F")}=0,"Rebill: everything marked for a client has been passed on.","Rebill: "&TEXT({RBT("D")},{Q2})&" still to pass on to clients. Expenses waiting: "&{RBT("F")}&"."))',
        f'=IF({TTC("C", 24)}+{TTC("C", 25)}=0,"Log: every row with an amount is dated in "&{YT}&" and counted.","Log: rows with an amount but no date: "&{TTC("C", 24)}&". Rows dated in another year: "&{TTC("C", 25)}&". Neither is counted.")',
    ]
    for i, f in enumerate(lines):
        r = 27 + i
        db.merge_cells(start_row=r, start_column=2, end_row=r, end_column=13)
        x = db.cell(r, 2, f); x.font = font(10); x.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        for c in range(2, 14): db.cell(r, c).border = bottom
        db.row_dimensions[r].height = 22
    n = db.cell(33, 2, "Nothing to type on this page. It updates when you edit the Expenses, Subscriptions and Rebill tabs."); n.font = font(9, color=GREY, italic=True)
    db.page_setup.orientation = "portrait"; db.page_setup.fitToWidth = 1; db.page_setup.fitToHeight = 1; db.sheet_properties.pageSetUpPr.fitToPage = True
    db.print_area = "A1:N33"

    # ---------------------------------------------------------------- Start Here
    st.column_dimensions["A"].width = 3; st.column_dimensions["B"].width = 5; st.column_dimensions["C"].width = 108; st.column_dimensions["D"].width = 3
    banner(st, "Freelance Expense Tracker", "Every business cost in one place: expenses, subscriptions, receipts and costs to rebill. Works in Google Sheets and Excel.", 4)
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
    step(">", "Freelancers lose money in three quiet ways: expenses that never reach the tax return because the receipt is gone, subscriptions that renew without being used, and project costs that were paid for a client and never put on an invoice. This file catches all three. You log each expense once, in one row. The other tabs add everything up by month, by category and by client, and tell you what still needs your attention.")
    gap()
    h("Set up in ten minutes")
    step(1, "Settings tab: type your business name, your currency label and the year this file is for. Rename the twelve categories to match your tax return if you like.")
    step(2, "Subscriptions tab: list everything that renews on its own, with the amount, how often you pay and the next renewal date.")
    step(3, "Rebill tab: list the clients you sometimes buy things for, each one once.")
    step(4, "Expenses tab: add one row for every business expense. Date, who you paid, what for, category and amount are enough.")
    step(5, "Open the Dashboard. Read the four numbers at the top and the health check at the bottom.")
    gap()
    h("Logging an expense")
    step(">", "Business use: leave it empty when the whole cost is for work. Type 50% for something you also use privately, such as home internet. Only that share is counted as business spend.")
    step(">", "Receipt saved: pick Yes once the receipt or invoice is in your folder. The dashboard counts every expense that is not marked Yes, so nothing is missing at tax time.")
    step(">", "Client to rebill: pick a client when you paid for something that belongs on their invoice. Pick Yes under Rebilled once it is invoiced. Until then the cell stays amber.")
    step(">", "Refunds: type the amount with a minus sign, in the same category as the original expense.")
    step(">", "A date cell turns red when a row has an amount but no date in the year of this file. Those rows are not counted until you fix the date.")
    gap()
    h("What each tab gives you")
    step(">", "Dashboard: business spend this year, the average month, what your subscriptions cost in a year, what you still have to rebill, your biggest categories and the next renewals.")
    step(">", "Monthly Summary: every category month by month, with the year total and its share.")
    step(">", "Tax Time: the year on one page. Totals by category, by quarter and by payment method, and how many expenses still have no receipt.")
    step(">", "Subscriptions: days left until each renewal, a flag on yearly and quarterly ones that are close, and what you save in a year by cancelling the ones marked Cancel.")
    step(">", "Rebill: what you paid for each client, what is already invoiced and what is still open.")
    gap()
    h("A routine that takes five minutes a week")
    step(">", "Once a week: open your bank and card statements, add the new expenses and save the receipts.")
    step(">", "Once a month: read the health check. Chase missing receipts, update renewal dates that have passed, and add open client costs to your next invoices.")
    step(">", "Once a year: print the Tax Time tab or save it as a PDF. Then start a fresh copy of the blank file for the new year.")
    gap()
    h("Clearing the sample data")
    step(1, "The first file arrives filled in for a sample designer so you can see how everything reads. A second, blank file is included if you would rather start clean.")
    step(2, "To clear the sample yourself: select the CREAM cells on the Expenses, Subscriptions and Rebill tabs and press Delete. On the Settings tab, empty the Report date and type your year.")
    step(3, "Leave the GREY cells alone. They hold the formulas. If you delete one by accident, copy the same cell from the row above and paste it back.")
    gap()
    h("Opening the file")
    step(">", "Google Sheets: upload the file to Google Drive, open it, then choose File, Save as Google Sheets.")
    step(">", "Excel: open the file directly (Excel 2010 or later, Windows or Mac). If you see Protected View, click Enable Editing.")
    step(">", "Dates: type them the way your computer writes dates. Percentages: type them with the percent sign, for example 50%.")
    gap()
    h("Good to know")
    step(">", "The file holds 600 expenses, 40 subscriptions, 20 clients, twelve categories and six ways to pay. One file covers one year.")
    step(">", "This is a record keeping tool, not tax or financial advice. What you may deduct depends on the rules where you live. Check with an accountant.")
    step(">", "For personal and single business use. Please do not share or resell the file. Made by Inkwell and Co.")
    st.sheet_view.zoomScale = 110

    for ws in (ex, su, ms, tt, rb, se, st):
        ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    ex.print_title_rows = "5:5"
    tt.print_area = "A1:L29"; tt.page_setup.fitToHeight = 1
    if os.environ.get("PREVIEW"):
        ex.print_area = "A1:N40"; su.print_area = "A1:O22"; ms.print_area = "A1:P24"; rb.print_area = "A1:H28"
        se.print_area = f"A1:D{S_PAY0 + 6}"; st.print_area = f"A1:D{R[0]}"
        for ws in (ex, su, ms, rb, se, st): ws.page_setup.fitToHeight = 1
        st.page_setup.orientation = "portrait"; ex.print_title_rows = None
    wb.active = 0
    wb.save(out)
    return out

if __name__ == "__main__":
    print("saved", build(sys.argv[1], empty=len(sys.argv) > 2 and sys.argv[2] == "empty"))
