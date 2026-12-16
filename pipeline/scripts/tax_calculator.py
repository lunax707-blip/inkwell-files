# Freelance Tax Set Aside Calculator workbook (rotation A, seventh spreadsheet).
# Usage: python3 tax_calculator.py out.xlsx [empty]      (PREVIEW=1 adds tight print areas for rendering tabs)
# Or import and call build(out, empty=False, data=None) with a data dict (used by the verify script for stress files).
# Tabs: Start Here, Dashboard, Income, Months, Tax Paid, What If, Settings.
# Only functions that exist in both Excel and Google Sheets are used. Amounts inside sentences use FIXED(), which follows
# the language of the spreadsheet, and never TEXT() with a number format.
import sys, os, math, datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter as L

NAVY, CREAM, CORAL, MUST, TEAL, SAGE = "2B3A67", "F4E9D8", "D9583B", "E8A33D", "1F6F78", "9DB5A0"
INPUT, CALC, WHITE, LINE, INK, GREY = "FBF5EA", "EEF0F4", "FFFFFF", "D9D3C7", "1E2745", "6B7088"
HEAD, BODY = "Georgia", "Arial"
P0, P1 = 6, 205          # income rows (200)
T0, T1 = 6, 45           # tax paid rows (40)
M0 = 6                   # months tab: twelve month rows 6 to 17, total 18
B0 = 21                  # settings: six band rows 21 to 26
D0 = 31                  # settings: six tax date rows 31 to 36
MONEY, MONEY0, DATE, PCT, PCT1 = '#,##0.00', '#,##0', 'd mmm yyyy', '0%', '0.0%'
MONEYZ, INTZ = '#,##0.00;-#,##0.00;', '0;-0;'     # zero shows as an empty cell
D = dt.date
FLAT, BANDS = "Flat rate", "Tax bands"
KINDS = ["This tax year", "An earlier year", "Sales tax"]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

def fill(c): return PatternFill("solid", start_color=c, end_color=c)
def font(size=10, bold=False, color=INK, name=BODY, italic=False): return Font(name=name, size=size, bold=bold, color=color, italic=italic)
thin = Side(style="thin", color=LINE)
box = Border(left=thin, right=thin, top=thin, bottom=thin)
bottom = Border(bottom=thin)

# ------------------------------------------------------------------ sample data
def sample():
    Y = 2026
    def d(m, day, y=Y): return D(y, m, day)
    S = dict(name="Your Name Studio", currency="USD", report=d(10, 16), start=d(1, 1), opening=3400, method=BANDS, flat=0.25,
             income=78000, costs=9000, extra=0.04, sales=0.10, step=5,
             bands=[(0, 0.0), (12000, 0.15), (40000, 0.25), (85000, 0.35), (None, None), (None, None)],
             dates=[("First quarterly payment", d(4, 30), 2400), ("Second quarterly payment", d(7, 31), 2400), ("Third quarterly payment", d(10, 31), 2400),
                    ("Sales tax return, quarter 3", d(11, 20), None), ("Fourth quarterly payment", d(1, 31, 2027), 2400), ("Tax return and final payment", d(4, 30, 2027), None)])
    raw = [
        (d(1, 9), "Harbor and Pine Studio", "Brand refresh, deposit", 1760, "Yes"), (d(1, 21), "Kite Analytics", "Annual report design", 2400, None),
        (d(1, 30), "Fernhill Bakery", "Menu update", 462, "Yes"), (d(2, 6), "Harbor and Pine Studio", "Brand refresh, final", 1760, "Yes"),
        (d(2, 17), "Tidewater Architects", "Website redesign, deposit", 2900, None), (d(2, 26), "Lumen Labs", "Product photos", 1045, "Yes"),
        (d(3, 5), "Kite Analytics", "Investor deck", 1800, None), (d(3, 16), "Tidewater Architects", "Website redesign, stage 2", 1450, None),
        (d(3, 27), "Saltmarsh Coffee Roasters", "Packaging range, deposit", 1980, "Yes"), (d(4, 8), "Northgate Dental", "Brochure website", 2970, "Yes"),
        (d(4, 17), "Tidewater Architects", "Website redesign, final", 1450, None), (d(4, 29), "Fernhill Bakery", "Spring menu and signs", 715, "Yes"),
        (d(5, 7), "Saltmarsh Coffee Roasters", "Packaging range, final", 1980, "Yes"), (d(5, 19), "Kite Analytics", "Quarterly report", 1600, None),
        (d(5, 28), "Bright Orchard School", "Prospectus, deposit", 1595, "Yes"), (d(6, 4), "Lumen Labs", "Landing page", 2090, "Yes"),
        (d(6, 15), "Cedar and Stone Interiors", "Brand identity, deposit", 2640, "Yes"), (d(6, 26), "Online print shop", "Refund to a customer", -120, None),
        (d(6, 30), "Kite Analytics", "Conference slides", 950, None), (d(7, 9), "Bright Orchard School", "Prospectus, final", 1595, "Yes"),
        (d(7, 20), "Cedar and Stone Interiors", "Brand identity, final", 2640, "Yes"), (d(7, 31), "Online print shop", "Template sales, July", 386, None),
        (d(8, 11), "Tidewater Architects", "Signage system", 2200, None), (d(8, 24), "Kite Analytics", "Quarterly report", 1600, None),
        (d(8, 31), "Online print shop", "Template sales, August", 412, None), (d(9, 8), "Juniper Wellness", "Brand identity and website, deposit", 2860, "Yes"),
        (d(9, 18), "Lumen Labs", "Launch campaign, deposit", 2310, "Yes"), (d(9, 30), "Online print shop", "Template sales, September", 455, None),
        (d(10, 5), "Bluefin Software", "Dashboard illustrations", 3800, None), (d(10, 9), "Juniper Wellness", "Brand identity and website, stage 2", 2860, "Yes"),
        (d(10, 13), "Lumen Labs", "Launch campaign, final", 2310, "Yes"), (d(10, 15), "Old Mill Pottery", "Product labels", 1760, "Yes"),
    ]
    # the amount moved to the pot, worked out the same way the sheet does, so the sample reads as a kept habit
    profit = max(S["income"] - S["costs"], 0); used = [b for b in S["bands"] if b[0] is not None]
    tax = sum(max(0, min(profit, (used[i + 1][0] if i + 1 < len(used) else 1e18)) - lo) * r for i, (lo, r) in enumerate(used)) + S["extra"] * profit
    rate = tax / S["income"]
    income = []
    for i, (when, who, what, amt, yes) in enumerate(raw):
        st = round(amt * S["sales"] / (1 + S["sales"]), 2) if yes else 0
        t = (amt - st) * rate
        t = math.ceil(round(t / S["step"], 6)) * S["step"] if t > 0 else round(t, 2)
        moved = round(st + t, 2)
        if i == len(raw) - 1: moved = None                  # newest payment, nothing moved yet
        elif i == len(raw) - 2: moved = 200                 # partly moved
        elif i == len(raw) - 4: moved = None
        income.append((when, who, what, amt, yes, moved, "Waiting for the next transfer day" if i == len(raw) - 4 else None))
    costs = [820, 760, 905, 690, 730, 1120, 640, 580, 870, 410, None, None]
    paid = [(d(1, 30), "Final payment for last year", KINDS[1], 3150, "From the pot I carried over"), (d(4, 20), "Sales tax return, quarter 1", KINDS[2], 637, None),
            (d(4, 30), "First quarterly payment", KINDS[0], 2400, None), (d(7, 20), "Sales tax return, quarter 2", KINDS[2], 1090, None),
            (d(7, 31), "Second quarterly payment", KINDS[0], 2400, None)]
    whatif = [("Lean year", 52000, 8000), ("Expected year", 78000, 9000), ("Strong year", 110000, 11000)]
    return dict(settings=S, income=income, costs=costs, paid=paid, whatif=whatif)

def blank():
    S = dict(name="", currency="USD", report=None, start=None, opening=None, method=FLAT, flat=0.25, income=None, costs=None, extra=None, sales=None, step=None,
             bands=[(0, None)] + [(None, None)] * 5, dates=[(None, None, None)] * 6)
    return dict(settings=S, income=[], costs=[None] * 12, paid=[], whatif=[("Lean year", None, None), ("Expected year", None, None), ("Strong year", None, None)])

# ------------------------------------------------------------------ workbook
def build(out, empty=False, data=None):
    data = data or (blank() if empty else sample())
    S = data["settings"]
    wb = Workbook()
    wb.properties.title = "Freelance Tax Set Aside Calculator"; wb.properties.creator = "Inkwell and Co"
    st = wb.active; st.title = "Start Here"
    db = wb.create_sheet("Dashboard"); ic = wb.create_sheet("Income"); mo = wb.create_sheet("Months")
    tp = wb.create_sheet("Tax Paid"); wi = wb.create_sheet("What If"); se = wb.create_sheet("Settings")
    for ws, col in ((st, NAVY), (db, CORAL), (ic, TEAL), (mo, MUST), (tp, SAGE), (wi, CORAL), (se, "8A8FA3")):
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
    soft = Font(name=BODY, size=10, bold=False, color="8A8FA3")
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
    def pct_dv(ws, rng):
        dv = DataValidation(type="decimal", operator="between", formula1="0", formula2="1", allow_blank=True, showErrorMessage=True,
                            error="Type a percentage between 0% and 100%, for example 25%.")
        ws.add_data_validation(dv); dv.add(rng)

    # ---------------------------------------------------------------- Settings
    for c, w in zip("ABCDEFGH", (3, 36, 30, 14, 15, 13, 13, 88)): se.column_dimensions[c].width = w
    banner(se, "Settings", "Fill this in once a year. Every other tab reads from here. The rates are yours: use the ones your tax office or accountant gives you.", 8)
    sect(se, 4, 2, "YOUR DETAILS", 8)
    def srow(r, lab, n_):
        label(se, r, 2, lab); note(se, r, 4, n_)
    srow(5, "Business name", "Shown on the dashboard."); inp(se, 5, 3, S["name"], align="left")
    srow(6, "Currency label", "Text only, for example USD, EUR, GBP, SAR."); inp(se, 6, 3, S["currency"], align="left")
    srow(7, "Report date (optional)", "Leave empty to use today's date. The sample file has a fixed date so it stays readable."); inp(se, 7, 3, S["report"], DATE, "left")
    srow(8, "Tax year starts on", "The first day of your tax year, for example 1 January or 6 April. Empty means 1 January of this year. Use one file for each tax year."); inp(se, 8, 3, S["start"], DATE, "left")
    srow(9, "In the tax pot at the start", "What your tax savings account held on the first day of the tax year. Empty means nothing."); inp(se, 9, 3, S["opening"], MONEY, "left")
    sect(se, 10, 2, "HOW MUCH TO SET ASIDE", 8)
    srow(11, "Method", "Flat rate: one share of every payment, the quick way. Tax bands: the file works the share out from your bands and the income you expect. Empty means Flat rate.")
    inp(se, 11, 3, S["method"], align="left"); list_dv(se, "C11", [FLAT, BANDS], "Pick Flat rate or Tax bands.")
    srow(12, "Flat rate", "Flat rate method only: this share of every payment, before sales tax, goes to the tax pot."); inp(se, 12, 3, S["flat"], PCT1, "left")
    srow(13, "Income you expect this tax year", "Before sales tax. Needed for the Tax bands method, and for the pace check on the dashboard."); inp(se, 13, 3, S["income"], MONEY0, "left")
    srow(14, "Business costs you expect this tax year", "Costs your tax rules let you take off your income. Tax bands method only. Empty means none."); inp(se, 14, 3, S["costs"], MONEY0, "left")
    srow(15, "Extra rate on all profit (optional)", "For a contribution charged on your whole profit on top of the bands, such as a social or health contribution. Tax bands method only."); inp(se, 15, 3, S["extra"], PCT1, "left")
    srow(16, "Sales tax rate (optional)", "VAT, GST or sales tax you add to your invoices. That part of a payment is never yours, so all of it goes to the pot. Empty if you charge none."); inp(se, 16, 3, S["sales"], PCT1, "left")
    srow(17, "Round each set aside up to (optional)", "For example 5 turns 131.20 into 135. Empty means no rounding."); inp(se, 17, 3, S["step"], MONEY, "left")
    date_dv(se, "C7:C8"); num_dv(se, "C9", "-1000000000"); pct_dv(se, "C12"); num_dv(se, "C13:C14"); pct_dv(se, "C15:C16"); num_dv(se, "C17")
    sect(se, 18, 2, "TAX BANDS (TAX BANDS METHOD ONLY)", 8)
    note(se, 19, 2, "Each band says: profit above this amount is taxed at this rate, up to the start of the next band. A tax free allowance is a first band at 0%. Leave unused rows empty.")
    heads(se, ["Band", "Profit from", "Rate", "From, in use", "Rate, in use", "Rate step"], calc=(5, 6, 7), row=20, h=30, col0=2)
    se.cell(20, 2).alignment = Alignment(horizontal="left", vertical="center", indent=1)
    for i in range(6):
        r = B0 + i; lo, rt = S["bands"][i] if i < len(S["bands"]) else (None, None)
        label(se, r, 2, "Band %d" % (i + 1), h=20)
        if i == 0:
            calc(se, r, 3, 0, MONEY0, "left"); inp(se, r, 4, rt, PCT1, "center")
            calc(se, r, 5, 0, MONEY0, "center"); calc(se, r, 6, f"=IF(ISNUMBER(D{r}),MIN(MAX(D{r},0),1),0)", PCT1, "center"); calc(se, r, 7, f"=F{r}", PCT1, "center")
        else:
            inp(se, r, 3, lo, MONEY0, "left"); inp(se, r, 4, rt, PCT1, "center")
            u = f"AND(ISNUMBER(C{r}),ISNUMBER(D{r}))"
            calc(se, r, 5, f"=IF({u},C{r},E{r - 1})", MONEY0, "center"); calc(se, r, 6, f"=IF({u},MIN(MAX(D{r},0),1),F{r - 1})", PCT1, "center")
            calc(se, r, 7, f"=F{r}-F{r - 1}", PCT1, "center")
    note(se, B0, 8, "The first band always starts at 0. Type its rate, for example 0% if the first part of your profit is tax free.")
    note(se, B0 + 1, 8, "A band counts once it has both an amount and a rate. The amounts must go up from one row to the next.")
    num_dv(se, f"C{B0 + 1}:C{B0 + 5}"); pct_dv(se, f"D{B0}:D{B0 + 5}")
    label(se, 27, 2, "Bands in order?"); calc(se, 27, 3, f'=IF(SUMPRODUCT(--(E{B0 + 1}:E{B0 + 5}<E{B0}:E{B0 + 4}))=0,"Yes","No")', "@", "left", bold=True)
    note(se, 27, 8, "Must read Yes. No means a band starts lower than the band above it.")
    se.conditional_formatting.add("C27", FormulaRule(formula=['$C$27="No"'], font=red))
    sect(se, 28, 2, "TAX DATES", 8)
    note(se, 29, 2, "The dates your tax office expects money or paperwork. The dashboard counts down to the next ones. The amount is optional.")
    heads(se, ["No.", "What is due", "Date", "Amount if known", "Sort key (please leave)"], calc=(6,), row=30, h=30, col0=2)
    se.cell(30, 2).alignment = Alignment(horizontal="left", vertical="center", indent=1)
    for i in range(6):
        r = D0 + i; what, when, amt = S["dates"][i] if i < len(S["dates"]) else (None, None, None)
        label(se, r, 2, "Tax date %d" % (i + 1), h=20); inp(se, r, 3, what, align="left"); inp(se, r, 4, when, DATE, "center"); inp(se, r, 5, amt, MONEY0)
        k = calc(se, r, 6, f'=IF(ISNUMBER(D{r}),IF(D{r}>=$C$38,D{r}-$C$38+ROW()/100000,""),"")', "0.00000", "center"); k.font = font(8, color=GREY)
    date_dv(se, f"D{D0}:D{D0 + 5}"); num_dv(se, f"E{D0}:E{D0 + 5}")
    sect(se, 37, 2, "WORKED OUT FOR YOU (PLEASE LEAVE)", 8)
    TH, STEPS = f"$E${B0}:$E${B0 + 5}", f"$G${B0}:$G${B0 + 5}"
    def bill_bands(p, pre=""):     # tax from the bands plus the extra rate, for a profit expression that is never negative
        return f"(SUMPRODUCT(({p}>{pre}{TH})*({p}-{pre}{TH})*{pre}{STEPS})+{pre}$C$45*{p})"
    worked = [
        (38, "Date in use", "=IF(ISNUMBER($C$7),$C$7,TODAY())", DATE, "The report date typed above, or today."),
        (39, "Tax year starts, in use", "=IF(ISNUMBER($C$8),DATE(YEAR($C$8),MONTH($C$8),MIN(DAY($C$8),28)),DATE(YEAR($C$38),1,1))", DATE, "A start day after the 28th counts as the 28th."),
        (40, "Tax year ends", "=DATE(YEAR($C$39)+1,MONTH($C$39),DAY($C$39))-1", DATE, "Twelve months after the start."),
        (41, "Method in use", f'=IF($C$11="{BANDS}",2,1)', "0", "1 is Flat rate, 2 is Tax bands."),
        (42, "Flat rate, in use", "=MIN(MAX(N($C$12),0),1)", PCT1, None),
        (43, "Expected income, in use", "=MAX(N($C$13),0)", MONEY0, None),
        (44, "Expected costs, in use", "=MAX(N($C$14),0)", MONEY0, None),
        (45, "Extra rate, in use", "=MIN(MAX(N($C$15),0),1)", PCT1, None),
        (46, "Sales tax rate, in use", "=MIN(MAX(N($C$16),0),1)", PCT1, None),
        (47, "Rounding step, in use", "=MAX(N($C$17),0)", MONEY, None),
        (48, "Expected profit", "=MAX($C$43-$C$44,0)", MONEY0, "Expected income less expected costs."),
        (49, "Expected bill for the tax year", f"=IF($C$41=1,$C$42*$C$43,{bill_bands('$C$48')})", MONEY0, "Flat rate: the rate times the expected income. Tax bands: the bands and the extra rate applied to the expected profit."),
        (50, "Share of every payment to set aside", "=IF($C$41=1,$C$42,IF($C$43>0,MIN($C$49/$C$43,1),0))", PCT1, "The number the whole file runs on. Tax bands: the expected bill divided by the expected income."),
        (51, "Share of the tax year gone", "=MIN(MAX(($C$38-$C$39+1)/($C$40-$C$39+1),0),1)", PCT, None),
        (52, "Tax pot at the start, in use", "=N($C$9)", MONEY, None),
    ]
    for r, lab, f, fmt, n_ in worked:
        label(se, r, 2, lab); calc(se, r, 3, f, fmt, "left", bold=r == 50)
        if n_: note(se, r, 4, n_)
    se.cell(50, 3).fill = fill(CREAM)
    SX = lambda r: f"Settings!$C${r}"
    NAME, CUR, NOW, START, END, METHOD, FR, EINC, XR, SR, STEP, EBILL, RATE, GONE, OPEN = [SX(r) for r in (5, 6, 38, 39, 40, 41, 42, 43, 45, 46, 47, 49, 50, 51, 52)]
    def bill_x(p): return f"(SUMPRODUCT(({p}>Settings!{TH})*({p}-Settings!{TH})*Settings!{STEPS})+{XR}*{p})"
    def band_x(p): return f"SUMPRODUCT(({p}>Settings!{TH})*({p}-Settings!{TH})*Settings!{STEPS})"
    DKEY, DWHAT, DWHEN, DAMT = [f"Settings!${c}${D0}:${c}${D0 + 5}" for c in "FCDE"]

    # ---------------------------------------------------------------- Income
    banner(ic, "Income", "One row for every payment that reaches you. The file tells you how much of it to move to your tax pot.", 14, 1)
    key(ic, "Cream cells are yours to fill in. Grey cells work themselves out. A payment is counted once it has a date inside your tax year and an amount. Type a refund you gave as a minus amount.")
    for c, w in zip("ABCDEFGHIJKLMN", (13, 27, 34, 14, 10, 14, 34, 7, 12, 13, 13, 14, 13, 21)): ic.column_dimensions[c].width = w
    heads(ic, ["Date received", "Client", "What for", "Amount received", "Sales tax in it?", "Moved to tax pot", "Note", "Month no.", "Sales tax part", "Income",
               "Set aside for tax", "Set aside in all", "Still to move", "Status"], calc=tuple(range(8, 15)), h=44)
    for i in range(P1 - P0 + 1):
        r = P0 + i; row = data["income"][i] if i < len(data["income"]) else (None,) * 7
        inp(ic, r, 1, row[0], DATE, "center"); inp(ic, r, 2, row[1]); inp(ic, r, 3, row[2]); inp(ic, r, 4, row[3], MONEY); inp(ic, r, 5, row[4], align="center")
        inp(ic, r, 6, row[5], MONEY); inp(ic, r, 7, row[6])
        k = f"((YEAR(A{r})-YEAR({START}))*12+MONTH(A{r})-MONTH({START})+IF(DAY(A{r})>=DAY({START}),1,0))"
        calc(ic, r, 8, f"=IF(AND(ISNUMBER(A{r}),ISNUMBER(D{r})),IF(AND({k}>=1,{k}<=12),{k},0),0)", '0;;', "center")
        calc(ic, r, 9, f'=IF(H{r}>0,IF(E{r}="Yes",ROUND(D{r}*{SR}/(1+{SR}),2),0),0)', MONEYZ)
        calc(ic, r, 10, f"=IF(H{r}>0,D{r}-I{r},0)", MONEYZ)
        calc(ic, r, 11, f"=IF(H{r}>0,IF(AND({STEP}>0,J{r}*{RATE}>0),ROUNDUP(ROUND(J{r}*{RATE}/{STEP},6),0)*{STEP},ROUND(J{r}*{RATE},2)),0)", MONEYZ)
        calc(ic, r, 12, f"=I{r}+K{r}", MONEYZ, bold=True)
        calc(ic, r, 13, f"=IF(H{r}>0,ROUND(L{r}-N(F{r}),2),0)", MONEYZ)
        calc(ic, r, 14, f'=IF(AND(A{r}="",D{r}=""),"",IF(NOT(ISNUMBER(D{r})),"Add an amount",IF(NOT(ISNUMBER(A{r})),"Add a date",IF(H{r}=0,"Not in this tax year",'
                        f'IF(L{r}<=0,"Nothing to set aside",IF(M{r}<=0.005,"Moved",IF(N(F{r})>0,"Partly moved","Move to pot")))))))', "@", "left")
    date_dv(ic, f"A{P0}:A{P1}"); num_dv(ic, f"D{P0}:D{P1}", "-1000000000"); num_dv(ic, f"F{P0}:F{P1}", "-1000000000")
    list_dv(ic, f"E{P0}:E{P1}", ["Yes", "No"], "Pick Yes or No.")
    NN = f"N{P0}:N{P1}"
    ic.conditional_formatting.add(NN, FormulaRule(formula=[f'OR($N{P0}="Move to pot",LEFT($N{P0},3)="Add")'], font=red))
    ic.conditional_formatting.add(NN, FormulaRule(formula=[f'OR($N{P0}="Partly moved",LEFT($N{P0},6)="Not in")'], font=amber))
    ic.conditional_formatting.add(NN, FormulaRule(formula=[f'$N{P0}="Moved"'], font=green))
    ic.conditional_formatting.add(NN, FormulaRule(formula=[f'LEFT($N{P0},7)="Nothing"'], font=soft))
    ic.freeze_panes = f"C{P0}"
    IR = lambda c: f"Income!${c}${P0}:${c}${P1}"
    ID, IF_, IH, II, IJ, IK, IL, IM = [IR(c) for c in "DFHIJKLM"]

    # ---------------------------------------------------------------- Tax Paid
    banner(tp, "Tax Paid", "Every payment that leaves your tax pot: tax for this year, a bill from an earlier year, or sales tax you passed on.", 9, 1)
    key(tp, "A payment is counted once it has an amount. An empty Counts as cell counts as This tax year.")
    for c, w in zip("ABCDEFGHI", (13, 36, 18, 14, 36, 8, 3, 40, 15)): tp.column_dimensions[c].width = w
    heads(tp, ["Date paid", "Paid to, or what for", "Counts as", "Amount", "Note", "Kind no."], calc=(6,), h=32)
    for i in range(T1 - T0 + 1):
        r = T0 + i; row = data["paid"][i] if i < len(data["paid"]) else (None,) * 5
        inp(tp, r, 1, row[0], DATE, "center"); inp(tp, r, 2, row[1]); inp(tp, r, 3, row[2], align="center"); inp(tp, r, 4, row[3], MONEY); inp(tp, r, 5, row[4])
        calc(tp, r, 6, f'=IF(ISNUMBER(D{r}),IF(C{r}="",1,IF(C{r}="{KINDS[0]}",1,IF(C{r}="{KINDS[1]}",2,IF(C{r}="{KINDS[2]}",3,4)))),0)', '0;;', "center")
    date_dv(tp, f"A{T0}:A{T1}"); num_dv(tp, f"D{T0}:D{T1}", "-1000000000"); list_dv(tp, f"C{T0}:C{T1}", KINDS, "Pick one of the three from the list.")
    TD, TF = f"$D${T0}:$D${T1}", f"$F${T0}:$F${T1}"
    heads(tp, ["Out of the pot so far", "Amount"], calc=(8, 9), col0=8, h=32)
    tp.cell(5, 8).alignment = Alignment(horizontal="left", vertical="center", indent=1)
    psum = [(6, "Paid for this tax year", f"=SUMIFS({TD},{TF},1)", False), (7, "Paid for an earlier year", f"=SUMIFS({TD},{TF},2)", False),
            (8, "Sales tax paid", f"=SUMIFS({TD},{TF},3)", False), (9, "Counts as something not on the list", f"=SUMIFS({TD},{TF},4)", False),
            (10, "All paid out of the pot", "=SUM(I6:I9)", True)]
    for r, lab, f, b in psum:
        calc(tp, r, 8, lab, "@", "left", bold=b); y = calc(tp, r, 9, f, MONEY, bold=b)
        if b: y.fill = fill(CREAM)
    tp.conditional_formatting.add("I9", FormulaRule(formula=["$I$9<>0"], font=red))
    for i, t in enumerate(("This tax year: payments on account and other", "payments toward the bill for the year in this file.",
                           "An earlier year: a bill for a year before this one,", "paid from what the pot held at the start.",
                           "Sales tax: VAT, GST or sales tax you passed on.")):
        note(tp, 12 + i, 8, t)
    tp.freeze_panes = f"A{T0}"
    PAID = lambda r: f"'Tax Paid'!$I${r}"

    # ---------------------------------------------------------------- Months
    banner(mo, "Months", "Your tax year month by month: what came in, what it cost you to earn it, and what went to the pot.", 16)
    key(mo, "Type one number a month in the cream Costs column: the business costs your tax rules let you take off your income. The rest fills itself in.", col=2)
    for c, w in zip("ABCDEFGHIJKLMNOP", (3, 9, 14, 10, 14, 13, 14, 13, 14, 13, 13, 13, 3, 46, 15, 3)): mo.column_dimensions[c].width = w
    heads(mo, ["Month", "From", "Payments", "Received", "Sales tax part", "Income", "Costs", "Profit", "Set aside in all", "Moved to pot", "Still to move"],
          calc=(2, 3, 4, 5, 6, 7, 9, 10, 11, 12), col0=2, h=32)
    MT = M0 + 12
    for i in range(12):
        r = M0 + i; k = i + 1
        calc(mo, r, 3, f"=DATE(YEAR({START}),MONTH({START})+{i},DAY({START}))", DATE, "center")
        calc(mo, r, 2, "=CHOOSE(MONTH(C%d),%s)" % (r, ",".join('"%s"' % m for m in MONTHS)), "@", "left", bold=True)
        calc(mo, r, 4, f"=COUNTIF({IH},{k})", INTZ, "center")
        calc(mo, r, 5, f"=ROUND(SUMIFS({ID},{IH},{k}),2)", MONEYZ); calc(mo, r, 6, f"=ROUND(SUMIFS({II},{IH},{k}),2)", MONEYZ); calc(mo, r, 7, f"=ROUND(SUMIFS({IJ},{IH},{k}),2)", MONEYZ)
        inp(mo, r, 8, data["costs"][i] if i < len(data["costs"]) else None, MONEY)
        calc(mo, r, 9, f"=ROUND(G{r}-N(H{r}),2)", MONEYZ); calc(mo, r, 10, f"=ROUND(SUMIFS({IL},{IH},{k}),2)", MONEYZ)
        calc(mo, r, 11, f"=ROUND(SUMIFS({IF_},{IH},{k}),2)", MONEYZ); calc(mo, r, 12, f"=ROUND(SUMIFS({IM},{IH},{k}),2)", MONEYZ)
        mo.row_dimensions[r].height = 20
    num_dv(mo, f"H{M0}:H{M0 + 11}")
    tlabel(mo, MT, 2, "Tax year", 3)
    total(mo, MT, 4, f"=SUM(D{M0}:D{M0 + 11})", "0", "center")
    for c in (5, 6, 7, 9, 10, 11, 12): total(mo, MT, c, f"=ROUND(SUM({L(c)}{M0}:{L(c)}{M0 + 11}),2)")
    total(mo, MT, 8, f"=SUM(H{M0}:H{M0 + 11})")
    mo.conditional_formatting.add(f"L{M0}:L{MT}", FormulaRule(formula=[f"$L{M0}>0.005"], font=red))
    heads(mo, ["The tax year so far", "Amount"], calc=(14, 15), col0=14, h=32)
    mo.cell(5, 14).alignment = Alignment(horizontal="left", vertical="center", indent=1)
    msum = [
        (6, "Income so far, before sales tax", f"=G{MT}", MONEY, False),
        (7, "Costs so far", f"=H{MT}", MONEY, False),
        (8, "Profit so far", f"=I{MT}", MONEY, True),
        (9, "Estimated bill if the tax year ended today", f"=IF({METHOD}=1,{FR}*MAX(O6,0),{bill_x('MAX(O8,0)')})", MONEY, True),
        (10, "Paid for this tax year", f"={PAID(6)}", MONEY, False),
        (11, "Of that estimate, still to pay", "=MAX(O9-O10,0)", MONEY, False),
        (12, "Sales tax collected", f"=F{MT}", MONEY, False),
        (13, "Sales tax paid", f"={PAID(8)}", MONEY, False),
        (14, "Sales tax still held", "=ROUND(O12-O13,2)", MONEY, True),
        (15, "Set aside for tax so far, without sales tax", f"=ROUND(SUM({IK}),2)", MONEY, False),
        (16, "The tax pot should hold", f"=ROUND({OPEN}+J{MT}-{PAID(10)},2)", MONEY, True),
        (17, "The tax pot by your log", f"=ROUND({OPEN}+K{MT}-{PAID(10)},2)", MONEY, True),
        (18, "Still to move", f"=L{MT}", MONEY, True),
        (19, "Payments with something still to move", f'=COUNTIF({IM},">"&0.005)', "0", False),
    ]
    for r, lab, f, fmt, b in msum:
        calc(mo, r, 14, lab, "@", "left", bold=b); y = calc(mo, r, 15, f, fmt, bold=b)
        if b: y.fill = fill(CREAM)
    for i, t in enumerate(("Should hold: the pot at the start, plus everything", "this file told you to set aside, less what you paid out.",
                           "By your log: the same, counting only what you", "typed in the Moved to tax pot column.",
                           "The estimate is a guide worked out from your own rates.", "It is not a tax return.")):
        note(mo, 21 + i, 14, t)
    MOX = lambda r: f"Months!$O${r}"

    # ---------------------------------------------------------------- What If
    banner(wi, "What If", "Three versions of your year side by side. See what each would mean for your tax bill before it happens.", 7)
    key(wi, "Type a yearly income and yearly costs in the cream cells. Change them as often as you like. Nothing here touches the other tabs.", col=2)
    for c, w in zip("ABCDEFG", (3, 48, 18, 18, 18, 3, 3)): wi.column_dimensions[c].width = w
    heads(wi, ["", "Scenario 1", "Scenario 2", "Scenario 3"], calc=(2, 3, 4, 5), col0=2, h=28)
    rows_wi = [(6, "Name"), (7, "Income for the year, before sales tax"), (8, "Business costs for the year"), (9, "Profit"),
               (10, "Tax from your bands, or your flat rate"), (11, "Extra rate on profit"), (12, "Estimated bill for the year"),
               (13, "Share of income the bill takes"), (14, "To set aside each month, on average"), (15, "Left for you after costs and tax"),
               (16, "Left for you each month, on average"), (17, "Set aside at the share you use now"), (18, "Over, or short if minus, at that share")]
    for r, lab in rows_wi:
        calc(wi, r, 2, lab, "@", "left", bold=r in (12, 13, 18)); wi.row_dimensions[r].height = 22
    for j in range(3):
        c = 3 + j; cl = L(c); nm, inc, cst = data["whatif"][j] if j < len(data["whatif"]) else (None, None, None)
        inp(wi, 6, c, nm, align="center"); inp(wi, 7, c, inc, MONEY0); inp(wi, 8, c, cst, MONEY0)
        calc(wi, 9, c, f"=MAX(N({cl}7)-N({cl}8),0)", MONEY0)
        calc(wi, 10, c, f"=IF({METHOD}=1,{FR}*MAX(N({cl}7),0),{band_x(cl + '9')})", MONEY0)
        calc(wi, 11, c, f"=IF({METHOD}=1,0,{XR}*{cl}9)", MONEY0)
        total(wi, 12, c, f"={cl}10+{cl}11", MONEY0)
        total(wi, 13, c, f"=IF(N({cl}7)>0,MIN({cl}12/N({cl}7),1),0)", PCT1)
        calc(wi, 14, c, f"={cl}12/12", MONEY0)
        calc(wi, 15, c, f"=N({cl}7)-N({cl}8)-{cl}12", MONEY0); calc(wi, 16, c, f"={cl}15/12", MONEY0)
        calc(wi, 17, c, f"={RATE}*MAX(N({cl}7),0)", MONEY0); total(wi, 18, c, f"={cl}17-{cl}12", MONEY0)
    num_dv(wi, "C7:E8")
    wi.conditional_formatting.add("C18:E18", FormulaRule(formula=["C$18<-0.5"], font=red))
    label(wi, 20, 2, "The share you use now"); calc(wi, 20, 3, f"={RATE}", PCT1, "right", bold=True)
    for i, t in enumerate(("How to read it: the last row shows what happens if you keep setting aside the same share",
                           "of every payment and the year turns out like that scenario. A minus number means the pot",
                           "would come up short by that amount. If a strong year looks likely, raise the income you",
                           "expect on the Settings tab. With the Flat rate method the bill is simply your flat rate",
                           "times the income, so the last row is always zero.")):
        note(wi, 22 + i, 2, t)

    # ---------------------------------------------------------------- Dashboard
    db.column_dimensions["A"].width = 3
    for c in range(2, 14): db.column_dimensions[L(c)].width = 13.5
    db.column_dimensions["N"].width = 3
    banner(db, "Your Tax Pot at a Glance", None, 14)
    def Q(x): return f"FIXED(ROUND({x},0)+0,0)"
    def P1_(x): return f'ROUND(({x})*100,1)&"%"'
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
    mt1 = f"MATCH(SMALL({DKEY},1),{DKEY},0)"
    card(5, 2, "STILL TO MOVE TO THE POT", f"={MOX(18)}", f'="Payments waiting: "&{MOX(19)}', accent=CORAL)
    card(5, 5, "THE POT SHOULD HOLD", f"={MOX(16)}", f'="By your log it holds: "&{Q(MOX(17))}', accent=NAVY)
    card(5, 8, "SET ASIDE FROM EVERY PAYMENT", f"={RATE}", f'=IF({METHOD}=1,"Your flat rate","From your bands and expected income")', fmt=PCT1, accent=TEAL)
    card(5, 11, "DAYS TO THE NEXT TAX DATE", f'=IFERROR(INDEX({DWHEN},{mt1})-{NOW},"None set")', f'=IFERROR(IF(INDEX({DWHAT},{mt1})&""="","Tax date",INDEX({DWHAT},{mt1})&""),"Add your dates on the Settings tab")', fmt="0", accent=MUST)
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
    section(9, 2, "Income and set aside by month", 6); section(9, 9, "Next tax dates", 5)
    ch = BarChart(); ch.type = "col"; ch.grouping = "clustered"; ch.gapWidth = 60; ch.overlap = -10
    ch.add_data(Reference(mo, min_col=7, min_row=M0, max_row=M0 + 11), titles_from_data=False)
    ch.add_data(Reference(mo, min_col=10, min_row=M0, max_row=M0 + 11), titles_from_data=False)
    ch.set_categories(Reference(mo, min_col=2, min_row=M0, max_row=M0 + 11))
    from openpyxl.chart.series import SeriesLabel
    for s_, col, nm in ((ch.series[0], TEAL, "Income"), (ch.series[1], CORAL, "Set aside")):
        s_.graphicalProperties.solidFill = col; s_.graphicalProperties.line.solidFill = col; s_.tx = SeriesLabel(v=nm)
    ch.legend.position = "b"; ch.height = 10.2; ch.width = 15.6
    ch.y_axis.majorGridlines = None; ch.x_axis.delete = False; ch.y_axis.delete = False; ch.y_axis.numFmt = '#,##0'
    db.add_chart(ch, "B10")
    thead(10, 9, ["What is due", "Date", "Days left", "Amount"], [2, 1, 1, 1])
    for k in range(1, 4):
        r = 10 + k; mt = f"MATCH(SMALL({DKEY},{k}),{DKEY},0)"
        tcell(r, 9, f'=IFERROR(IF(INDEX({DWHAT},{mt})&""="","Tax date",INDEX({DWHAT},{mt})&""),"")', span=2, align="left", bold=True)
        tcell(r, 11, f'=IFERROR(INDEX({DWHEN},{mt}),"")', DATE, align="center"); tcell(r, 12, f'=IFERROR(INDEX({DWHEN},{mt})-{NOW},"")', "0", align="center")
        tcell(r, 13, f'=IFERROR(IF(ISNUMBER(INDEX({DAMT},{mt})),INDEX({DAMT},{mt}),""),"")', MONEY0)
    db.conditional_formatting.add("L11:L13", FormulaRule(formula=['AND(ISNUMBER($L11),$L11<=14)'], font=red))
    db.row_dimensions[14].height = 10
    section(15, 9, "This tax year so far", 5)
    sofar = [("Income, before sales tax", 6, False), ("Business costs", 7, False), ("Profit", 8, True), ("Bill if the tax year ended today", 9, True),
             ("Paid for this tax year", 10, False), ("Sales tax still held", 14, False), ("The pot should hold", 16, True), ("The pot by your log", 17, False)]
    for i, (lab, src, b) in enumerate(sofar):
        r = 16 + i
        tcell(r, 9, lab, span=3, align="left", bold=b); tcell(r, 12, f"={MOX(src)}", MONEY0, span=2, bold=b)
    db.row_dimensions[24].height = 10; db.row_dimensions[25].height = 10
    section(26, 2, "Health check", 12)
    lines = [
        f'=IF(Months!$D${MT}=0,"Tax pot: no payments logged yet. Add your first one on the Income tab.",IF({MOX(18)}>0.005,"Tax pot: still to move: "&{Q(MOX(18))}&", from payments: "&{MOX(19)}&".",'
        f'IF({MOX(18)}<-0.005,"Tax pot: all caught up, and ahead by "&{Q("-" + MOX(18))}&".","Tax pot: all caught up. Nothing is waiting to be moved.")))',
        f'=IF({METHOD}=1,"Set aside: "&{P1_(RATE)}&" of every payment, your own flat rate.",IF({EINC}<=0,"Set aside: not worked out yet. Type the income you expect this tax year on the Settings tab.",'
        f'"Set aside: "&{P1_(RATE)}&" of every payment, from your bands and an expected income of "&{Q(EINC)}&". Expected bill: "&{Q(EBILL)}&"."))',
        f'=IF({EINC}<=0,"Pace: add the income you expect this tax year on the Settings tab to see how the year is going.",IF({MOX(6)}>{EINC},"Pace: you have passed the income you expected for the whole year. Raise it on the Settings tab so your share stays right.",'
        f'"Pace: you have received "&{P1_(MOX(6) + "/" + EINC)}&" of the income you expect, with "&{P1_(GONE)}&" of the tax year gone."))',
        f'="Estimate: if the tax year ended today the bill would be about "&{Q(MOX(9))}&". Paid for this tax year: "&{Q(MOX(10))}&". Set aside for it so far: "&{Q(MOX(15))}&"."',
        f'=IF({SR}<=0,"Sales tax: not in use.","Sales tax: collected "&{Q(MOX(12))}&", paid "&{Q(MOX(13))}&", still held for the tax office "&{Q(MOX(14))}&".")',
        f'=IFERROR("Next tax date: "&IF(INDEX({DWHAT},{mt1})&""="","Tax date",INDEX({DWHAT},{mt1})&"")&", days left: "&(INDEX({DWHEN},{mt1})-{NOW})&".","Next tax date: none set. Add your payment dates on the Settings tab.")',
        f'=IF({METHOD}=1,"Bands: not in use with the Flat rate method.",IF(Settings!$C$27="Yes","Bands: in order.","Bands: check the Settings tab. A band starts lower than the band above it, so the estimate is not reliable."))',
    ]
    for i, f in enumerate(lines):
        r = 27 + i
        db.merge_cells(start_row=r, start_column=2, end_row=r, end_column=13)
        x = db.cell(r, 2, f); x.font = font(10); x.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        for c in range(2, 14): db.cell(r, c).border = bottom
        db.row_dimensions[r].height = 22
    db.conditional_formatting.add("B33", FormulaRule(formula=['LEFT($B$33,12)="Bands: check"'], font=red))
    n = db.cell(35, 2, "Nothing to type on this page. All figures are estimates from the rates you typed on the Settings tab, not tax advice."); n.font = font(9, color=GREY, italic=True)
    db.page_setup.orientation = "portrait"; db.page_setup.fitToWidth = 1; db.page_setup.fitToHeight = 1; db.sheet_properties.pageSetUpPr.fitToPage = True
    db.print_area = "A1:N35"

    # ---------------------------------------------------------------- Start Here
    st.column_dimensions["A"].width = 3; st.column_dimensions["B"].width = 5; st.column_dimensions["C"].width = 108; st.column_dimensions["D"].width = 3
    banner(st, "Freelance Tax Set Aside Calculator", "Know what to move to your tax pot from every payment, so the bill never comes as a shock. Works in Google Sheets and Excel.", 4)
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
    step(">", "Nobody takes tax off a freelance payment before it reaches you. The money sits in your account looking like yours, and the bill arrives months later. This file fixes that with one habit: every time a payment lands, you type it in one row, and the file tells you how much of it to move to a separate savings account, your tax pot. It keeps count of what the pot should hold, what you still have to move, what you have already paid, and how many days are left until the next tax date.")
    gap()
    h("Set up in ten minutes")
    step(1, "Settings tab: type your business name, currency label and the first day of your tax year. If your tax savings account already holds money, type that too.")
    step(2, "Pick a method. Flat rate: type one share, for example 25%, and every payment is split that way. Tax bands: type your own bands and the income and costs you expect, and the file works the share out for you.")
    step(3, "If you add VAT, GST or sales tax to your invoices, type the rate. That part of each payment goes to the pot in full.")
    step(4, "Type the dates your tax office expects money or paperwork, so the dashboard can count down to them.")
    step(5, "Income tab: add one row for every payment you have received so far this tax year.")
    gap()
    h("The habit: every time you get paid")
    step(">", "Income tab: type the date, the client and the amount that reached your account. Pick Yes under Sales tax in it? if the amount includes sales tax.")
    step(">", "Read the Set aside in all column. Move that amount to your tax pot, then type what you moved in the Moved to tax pot column. The Status turns to Moved.")
    step(">", "If you cannot move it all today, type what you did move. The row reads Partly moved and the rest stays on the dashboard until it is done.")
    gap()
    h("Where the rates come from")
    step(">", "The rates are yours. This file holds no tax rules of any country. Use the bands, allowances and contribution rates your tax office publishes for your situation, or the single percentage your accountant gives you.")
    step(">", "Tax bands: each band says that profit above an amount is taxed at a rate, up to the start of the next band. A tax free allowance is a first band at 0%. The extra rate is for a contribution charged on your whole profit.")
    step(">", "Early in the tax year the bill if the year ended today is lower than what you have set aside. That is expected: the lower bands fill up first, and the share is built for the whole year.")
    step(">", "The share of every payment is the expected bill for the year divided by the expected income. Check the Pace line on the dashboard now and then. If the year is going better than planned, raise the expected income so the share stays right.")
    gap()
    h("What each tab gives you")
    step(">", "Dashboard: what is still to move, what the pot should hold, your share, days to the next tax date, income and set aside by month, the year so far and a health check in plain sentences.")
    step(">", "Income: one row for each payment, with the sales tax part, the amount to set aside and whether it has been moved.")
    step(">", "Months: each month of your tax year, with one cream cell for that month's business costs, and the estimated bill if the year ended today.")
    step(">", "Tax Paid: what has left the pot, for this tax year, for an earlier year, or as sales tax.")
    step(">", "What If: three versions of your year side by side, with the bill, the share of income it takes and what would be left for you.")
    gap()
    h("Clearing the sample data")
    step(1, "The first file arrives filled in for a sample designer so you can see how everything reads. A second, blank file is included if you would rather start clean.")
    step(2, "To clear the sample yourself: select the CREAM cells on the Income, Months, Tax Paid and What If tabs and press Delete. Then put your own details on the Settings tab and empty the Report date.")
    step(3, "Leave the GREY cells alone. They hold the formulas. If you delete one by accident, copy the same cell from the row above and paste it back.")
    gap()
    h("Opening the file")
    step(">", "Google Sheets: upload the file to Google Drive, open it, then choose File, Save as Google Sheets.")
    step(">", "Excel: open the file directly (Excel 2010 or later, Windows or Mac). If you see Protected View, click Enable Editing.")
    step(">", "Dates: type them the way your computer writes dates. Percentages: type them with the percent sign, for example 25%.")
    gap()
    h("Good to know")
    step(">", "This is a savings tool, not a tax return and not tax, legal or financial advice. Every figure is an estimate worked out from the rates you type. Tax rules differ by country and change every year, so check your real bill with your tax office or an accountant.")
    step(">", "The file holds 200 payments, 40 tax payments, six tax bands and six tax dates for one tax year. Start a fresh copy of the blank file each tax year.")
    step(">", "The rates, bands and names in the sample are invented and belong to no country. For personal and single business use. Please do not share or resell the file. Made by Inkwell and Co.")
    st.sheet_view.zoomScale = 110

    for ws in (ic, mo, tp, wi, se, st):
        ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    ic.print_title_rows = "5:5"; ic.print_area = f"A1:N{P1}"
    mo.print_area = "A1:P27"; mo.page_setup.fitToHeight = 1
    wi.print_area = "A1:F27"; wi.page_setup.fitToHeight = 1
    if os.environ.get("PREVIEW"):
        ic.print_area = "A1:N40"; tp.print_area = "A1:I18"; se.print_area = "A1:H52"; st.print_area = f"A1:D{R[0]}"
        for ws in (ic, tp, se, st): ws.page_setup.fitToHeight = 1
        st.page_setup.orientation = "portrait"; ic.print_title_rows = None
    wb.active = 0
    wb.save(out)
    return out

if __name__ == "__main__":
    print("saved", build(sys.argv[1], empty=len(sys.argv) > 2 and sys.argv[2] == "empty"))
