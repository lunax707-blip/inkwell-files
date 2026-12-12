# Freelance Client and Lead Tracker workbook (rotation A, sixth spreadsheet).
# Usage: python3 lead_tracker.py out.xlsx [empty]      (PREVIEW=1 adds tight print areas for rendering tabs)
# Or import and call build(out, empty=False, data=None) with a data dict (used by the verify script for stress files).
# Tabs: Start Here, Dashboard, Leads, Follow Ups, Clients, Review, Settings.
# Only functions that exist in both Excel and Google Sheets are used.
import sys, os, datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter as L

NAVY, CREAM, CORAL, MUST, TEAL, SAGE = "2B3A67", "F4E9D8", "D9583B", "E8A33D", "1F6F78", "9DB5A0"
INPUT, CALC, WHITE, LINE, INK, GREY = "FBF5EA", "EEF0F4", "FFFFFF", "D9D3C7", "1E2745", "6B7088"
HEAD, BODY = "Georgia", "Arial"
P0, P1 = 6, 305          # lead rows (300)
C0, C1 = 6, 65           # client rows (60)
F1, F2, F3 = 6, 24, 37   # follow ups tab: first row of the three lists (15, 10 and 8 rows)
N1, N2, N3 = 15, 10, 8
G0 = 6                   # review: six stage rows 6 to 11, not on the list 12, open total 13
R0 = 23                  # review: ten source rows 23 to 32, not on the list 33, all 34
S_ST0, S_SRC0 = 18, 28   # settings: first of 6 stage rows, first of 10 source rows
MONEY, MONEY0, DATE, PCT = '#,##0.00', '#,##0', 'd mmm yyyy', '0%'
MONEY0Z, INTZ = '#,##0;-#,##0;', '0;-0;'     # zero shows as an empty cell
D = dt.date
STAGES = ["New lead", "Contacted", "In talks", "Proposal sent", "Won", "Lost"]
CHANCES = [0.10, 0.25, 0.50, 0.70]
SOURCES = ["Referral", "Past client", "LinkedIn", "Instagram", "Portfolio site", "Cold email", "Job board", "Marketplace", "Event or meetup", "Other"]
NOSTAGE = "A stage not on the list"
NOSRC = "No source, or one not on the list"

def fill(c): return PatternFill("solid", start_color=c, end_color=c)
def font(size=10, bold=False, color=INK, name=BODY, italic=False): return Font(name=name, size=size, bold=bold, color=color, italic=italic)
thin = Side(style="thin", color=LINE)
box = Border(left=thin, right=thin, top=thin, bottom=thin)
bottom = Border(bottom=thin)

# ------------------------------------------------------------------ sample data
def sample():
    NL, CO, TK, PS, WON, LOST = STAGES
    REF, PAST, LI, IG, PORT, COLD, JOB, MKT, EV, OT = SOURCES
    Y = 2026
    def d(m, day, y=Y): return D(y, m, day)
    leads = [
        (d(1, 8), "Harbor and Pine Studio", "Maya Lindqvist", "maya@harborandpine.example", "Brand refresh", REF, WON, 3200, d(1, 22), None, d(1, 22), None),
        (d(1, 19), "Kite Analytics", "Omar Haddad", "omar@kiteanalytics.example", "Annual report design", LI, WON, 2400, d(2, 6), None, d(2, 6), None),
        (d(1, 27), "Quickcart", "Dev Malik", "dev@quickcart.example", "App icon set", MKT, LOST, 400, d(2, 2), None, d(2, 2), "Budget too low"),
        (d(2, 3), "Tidewater Architects", "Priya Nair", "priya@tidewater.example", "Website redesign", REF, WON, 5800, d(3, 2), None, d(3, 2), "Came through Maya"),
        (d(2, 24), "Lumen Labs", "Jonas Weber", "jonas@lumenlabs.example", "Product photos and landing page", PORT, WON, 1900, d(3, 10), None, d(3, 10), None),
        (d(3, 9), "Verdant Yoga", "Isla Moreno", "isla@verdantyoga.example", "Small website", IG, LOST, 1800, d(4, 1), None, d(4, 1), "Went with a template"),
        (d(3, 16), "Harbor and Pine Studio", "Maya Lindqvist", "maya@harborandpine.example", "Packaging labels", PAST, WON, 1400, d(3, 20), None, d(3, 20), None),
        (d(4, 7), "Fernhill Bakery", "Clara Mendes", "clara@fernhillbakery.example", "Logo and menu", IG, WON, 1250, d(4, 21), None, d(4, 21), None),
        (d(4, 20), "Ironbridge Logistics", "Paul Sorensen", "paul@ironbridge.example", "Pitch deck", COLD, LOST, 2200, d(5, 12), None, d(5, 12), "No reply after the proposal"),
        (d(5, 5), "Northgate Dental", "Samir Aziz", "samir@northgatedental.example", "Brochure website", COLD, WON, 2700, d(6, 9), None, d(6, 9), None),
        (d(5, 26), "Kite Analytics", "Omar Haddad", "omar@kiteanalytics.example", "Investor deck", PAST, WON, 1800, d(6, 1), None, d(6, 1), None),
        (d(6, 8), "Pebble and Co", "Nina Frost", "nina@pebbleandco.example", "Logo", MKT, LOST, 600, d(6, 15), None, d(6, 15), "Price"),
        (d(6, 22), "Saltmarsh Coffee Roasters", "Elin Brandt", "elin@saltmarshcoffee.example", "Packaging range", REF, WON, 3600, d(7, 15), None, d(7, 15), "Referred by Clara"),
        (d(7, 6), "Maple Street Clinic", "Owen Hart", "owen@maplestreetclinic.example", "Patient brochure", JOB, LOST, 1500, d(7, 30), None, d(7, 30), "Chose an agency"),
        (d(8, 10), "Tidewater Architects", "Priya Nair", "priya@tidewater.example", "Signage system", PAST, WON, 2200, d(8, 18), None, d(8, 18), None),
        (d(8, 24), "Novawave", "Lena Fischer", "lena@novawave.example", "Landing page", LI, LOST, 2500, d(9, 14), None, d(9, 14), "Project cancelled"),
        (d(9, 7), "Bright Orchard School", "Hannah Cole", "hannah@brightorchard.example", "School prospectus", EV, WON, 2900, d(10, 5), None, d(10, 5), "Met at the design meetup"),
        (d(9, 21), "Tallgrass Outfitters", "Marco Silva", "marco@tallgrass.example", "Autumn catalogue", COLD, LOST, 3000, d(10, 19), None, d(10, 19), None),
        (d(10, 5), "Hollis and Reed Accountants", "Sarah Hollis", "sarah@hollisreed.example", "Website refresh", REF, PS, 4500, d(11, 20), d(1, 11, 2027), None, "Asked to talk again in January"),
        (d(10, 12), "Lumen Labs", "Jonas Weber", "jonas@lumenlabs.example", "Launch campaign", PAST, WON, 4200, d(10, 26), None, d(10, 26), None),
        (d(10, 26), "Greyfriars Law", "Edward Lowe", "edward@greyfriarslaw.example", "Website", JOB, LOST, 4000, d(11, 16), None, d(11, 16), "Timeline too tight"),
        (d(11, 2), "Cedar and Stone Interiors", "Leila Farouk", "leila@cedarandstone.example", "Brand identity", REF, WON, 4800, d(11, 24), None, d(11, 24), None),
        (d(11, 9), "Juniper Wellness", "Rosa Calder", "rosa@juniperwellness.example", "Brand identity and website", REF, PS, 5200, d(12, 3), d(12, 10), None, "Proposal sent 3 Dec"),
        (d(11, 12), "Copperline Events", "Ben Archer", "ben@copperline.example", "Event branding", JOB, CO, 2000, d(11, 14), None, None, None),
        (d(11, 16), "Kite Analytics", "Omar Haddad", "omar@kiteanalytics.example", "Year end report", PAST, WON, 2600, d(11, 20), None, d(11, 20), None),
        (d(11, 18), "Bluefin Software", "Tomas Ilves", "tomas@bluefin.example", "Illustrations for a dashboard", LI, TK, 3800, d(12, 8), d(12, 12), None, "Wants two style options"),
        (d(11, 23), "Old Mill Pottery", "Greta Olsen", "greta@oldmillpottery.example", "Product labels", IG, PS, 1600, d(11, 30), d(12, 7), None, None),
        (d(11, 25), "Harbor and Pine Studio", "Maya Lindqvist", "maya@harborandpine.example", "Spring campaign", PAST, TK, 2800, d(12, 9), d(12, 15), None, None),
        (d(11, 30), "Atlas Tutoring", "Daniel Reyes", "daniel@atlastutoring.example", "Website", PORT, CO, 2400, d(12, 1), None, None, None),
        (d(12, 1), "Foxglove Florist", "Amy Tran", "amy@foxgloveflorist.example", "Logo", IG, CO, 900, d(12, 5), d(12, 16), None, None),
        (d(12, 2), "Meridian Coworking", "Karim Saleh", "karim@meridiancowork.example", "Signage and print", EV, TK, 3400, d(12, 10), d(12, 18), None, "Site visit booked"),
        (d(12, 4), "Pinecrest Realty", "Julia Stone", "julia@pinecrest.example", "Brochure templates", COLD, CO, 1200, d(12, 4), d(12, 11), None, None),
        (d(12, 7), "Sunward Solar", "Noor Rahman", "noor@sunwardsolar.example", "Annual report", LI, NL, 3000, None, None, None, "Found my portfolio post"),
        (d(12, 9), "Little Fern Nursery", "Ada Quinn", "ada@littlefern.example", "Plant care packaging", REF, NL, 1500, None, d(12, 14), None, "Referred by Elin"),
        (d(12, 10), "Tidewater Architects", "Priya Nair", "priya@tidewater.example", "Award submission boards", PAST, NL, 1100, d(12, 10), d(12, 17), None, None),
    ]
    clients = [
        ("Harbor and Pine Studio", "Maya Lindqvist", "maya@harborandpine.example", d(3, 10, 2025), d(12, 9), "Yes", "Refers others. Send a thank you."),
        ("Kite Analytics", "Omar Haddad", "omar@kiteanalytics.example", d(2, 6), d(11, 20), "Yes", "Reports every quarter"),
        ("Tidewater Architects", "Priya Nair", "priya@tidewater.example", d(3, 2), d(12, 10), "Yes", None),
        ("Lumen Labs", "Jonas Weber", "jonas@lumenlabs.example", d(3, 10), d(10, 26), "Yes", None),
        ("Fernhill Bakery", "Clara Mendes", "clara@fernhillbakery.example", d(4, 21), d(4, 28), "Yes", "Seasonal menus?"),
        ("Northgate Dental", "Samir Aziz", "samir@northgatedental.example", d(6, 9), d(6, 30), "Yes", None),
        ("Saltmarsh Coffee Roasters", "Elin Brandt", "elin@saltmarshcoffee.example", d(7, 15), d(9, 2), "Yes", "New blend in spring"),
        ("Bright Orchard School", "Hannah Cole", "hannah@brightorchard.example", d(10, 5), d(10, 20), "Yes", "Prospectus is yearly"),
        ("Cedar and Stone Interiors", "Leila Farouk", "leila@cedarandstone.example", d(11, 24), d(12, 1), "Yes", None),
        ("Willow Lane Books", "Peter Marsh", "peter@willowlanebooks.example", d(6, 2, 2025), d(11, 14, 2025), "Yes", "Catalogue each autumn"),
        ("Parkside Physio", "Dana Whitlock", "dana@parksidephysio.example", d(9, 15, 2025), d(1, 12), "No", "Paid three months late"),
        ("Amberfield Farm Shop", "Ruth Ellery", "ruth@amberfield.example", d(8, 4, 2025), None, None, None),
    ]
    return dict(settings=dict(name="Your Name Studio", currency="USD", report=D(2026, 12, 12), quiet=10, check=90, target=18000,
                              stages=STAGES[:4], chances=list(CHANCES), sources=list(SOURCES)), leads=leads, clients=clients)

def blank():
    return dict(settings=dict(name="", currency="USD", report=None, quiet=10, check=90, target=None, stages=STAGES[:4], chances=list(CHANCES), sources=list(SOURCES)),
                leads=[], clients=[])

# ------------------------------------------------------------------ workbook
def build(out, empty=False, data=None):
    data = data or (blank() if empty else sample())
    S = data["settings"]
    wb = Workbook()
    wb.properties.title = "Freelance Client and Lead Tracker"; wb.properties.creator = "Inkwell and Co"
    st = wb.active; st.title = "Start Here"
    db = wb.create_sheet("Dashboard"); le = wb.create_sheet("Leads"); fu = wb.create_sheet("Follow Ups")
    cl = wb.create_sheet("Clients"); rv = wb.create_sheet("Review"); se = wb.create_sheet("Settings")
    for ws, col in ((st, NAVY), (db, CORAL), (le, TEAL), (fu, MUST), (cl, SAGE), (rv, CORAL), (se, "8A8FA3")):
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
    def list_dv(ws, rng, items=None, ref=None, strict=True, msg=None):
        dv = DataValidation(type="list", formula1=('"%s"' % ",".join(items)) if items else f"={ref}", allow_blank=True, showErrorMessage=strict, error=msg)
        ws.add_data_validation(dv); dv.add(rng)
    def date_dv(ws, rng):
        dv = DataValidation(type="date", operator="greaterThan", formula1="36525", allow_blank=True, showErrorMessage=True,
                            error="Type a date the way your computer writes dates, for example 14/3/2027 or 3/14/2027.")
        ws.add_data_validation(dv); dv.add(rng)
    def num_dv(ws, rng, lo="0", msg="Type a number."):
        dv = DataValidation(type="decimal", operator="greaterThanOrEqual", formula1=lo, allow_blank=True, showErrorMessage=True, error=msg)
        ws.add_data_validation(dv); dv.add(rng)

    # ---------------------------------------------------------------- Settings
    for c, w in zip("ABCDE", (3, 34, 30, 12, 84)): se.column_dimensions[c].width = w
    banner(se, "Settings", "Fill this in once. Every other tab reads from here.", 5)
    sect(se, 4, 2, "YOUR DETAILS", 5)
    def srow(r, lab, n_):
        label(se, r, 2, lab); note(se, r, 5, n_)
    srow(5, "Business name", "Shown on the dashboard."); inp(se, 5, 3, S["name"], align="left")
    srow(6, "Currency label", "Text only, for example USD, EUR, GBP, SAR."); inp(se, 6, 3, S["currency"], align="left")
    srow(7, "Report date (optional)", "Leave empty to use today's date. The sample file has a fixed date so it stays readable."); inp(se, 7, 3, S["report"], DATE, "left")
    srow(8, "A lead has gone quiet after (days)", "Open leads with no follow up date and no contact for longer than this are flagged. Empty means 10."); inp(se, 8, 3, S["quiet"], "0", "left")
    srow(9, "Check in with a client after (days)", "Clients you have not contacted for longer than this appear on the Follow Ups tab. Empty means 90."); inp(se, 9, 3, S["check"], "0", "left")
    srow(10, "Target for new work (optional)", "The value of new work you want to win. The dashboard compares your weighted pipeline with it."); inp(se, 10, 3, S["target"], MONEY0, "left")
    date_dv(se, "C7"); num_dv(se, "C8:C10")
    sect(se, 12, 2, "WORKED OUT FOR YOU (PLEASE LEAVE)", 5)
    srow(13, "Date in use", "The report date typed above, or today."); calc(se, 13, 3, "=IF(ISNUMBER($C$7),$C$7,TODAY())", DATE, "left")
    srow(14, "Quiet after, in use", "Whole days."); calc(se, 14, 3, "=IF(N($C$8)>0,INT($C$8),10)", "0", "left")
    srow(15, "Check in after, in use", "Whole days."); calc(se, 15, 3, "=IF(N($C$9)>0,INT($C$9),90)", "0", "left")
    sect(se, 16, 2, "STAGES AND THE CHANCE OF WINNING", 5)
    note(se, 17, 2, "Rename the four open stages to match how you work, and set how likely a lead at each stage is to become paid work. Won and Lost stay as they are.")
    for i in range(6):
        r = S_ST0 + i
        label(se, r, 2, "Stage %d" % (i + 1), h=20)
        if i < 4:
            inp(se, r, 3, S["stages"][i] if i < len(S["stages"]) else None, align="left"); inp(se, r, 4, S["chances"][i] if i < len(S["chances"]) else None, PCT, "center")
        else:
            calc(se, r, 3, STAGES[i], "@", "left"); calc(se, r, 4, 1 if i == 4 else 0, PCT, "center")
    note(se, S_ST0, 5, "The first stage. A lead with an empty Stage cell counts here.")
    note(se, S_ST0 + 3, 5, "Chance: your own estimate. Value times chance gives the weighted pipeline.")
    note(se, S_ST0 + 4, 5, "Fixed. Pick it when the client says yes.")
    note(se, S_ST0 + 5, 5, "Fixed. Pick it when the lead says no or stops replying.")
    dvp = DataValidation(type="decimal", operator="between", formula1="0", formula2="1", allow_blank=True, showErrorMessage=True, error="Type a percentage between 0% and 100%, for example 50%.")
    se.add_data_validation(dvp); dvp.add(f"D{S_ST0}:D{S_ST0 + 3}")
    sect(se, 26, 2, "WHERE LEADS COME FROM", 5)
    note(se, 27, 2, "The list you pick from in the Source column of the Leads tab. Rename any of the ten. Give each one its own name.")
    for i in range(10):
        r = S_SRC0 + i
        label(se, r, 2, "Source %d" % (i + 1), h=20); inp(se, r, 3, S["sources"][i] if i < len(S["sources"]) else None, align="left")
    NAME, CUR, NOW, QUIET, CHECK, TARGET = "Settings!$C$5", "Settings!$C$6", "Settings!$C$13", "Settings!$C$14", "Settings!$C$15", "Settings!$C$10"
    STRNG = f"Settings!$C${S_ST0}:$C${S_ST0 + 5}"; CH4 = f"Settings!$D${S_ST0}:$D${S_ST0 + 3}"; SRCRNG = f"Settings!$C${S_SRC0}:$C${S_SRC0 + 9}"

    # ---------------------------------------------------------------- Leads
    banner(le, "Leads", "One row for every possible project, from the first message to Won or Lost.", 21, 1)
    key(le, "Cream cells are yours to fill in. Grey cells work themselves out. A row is counted once it has a name in the Lead or company column. An empty Stage counts as the first stage.")
    for c, w in zip("ABCDEFGHIJKLMNOPQRSTU", (13, 27, 20, 30, 30, 16, 15, 12, 13, 13, 13, 30, 7, 8, 12, 12, 9, 37, 11, 11, 8)): le.column_dimensions[c].width = w
    heads(le, ["Date added", "Lead or company", "Contact person", "Email or link", "What they need", "Source", "Stage", "Estimated value", "Last contact", "Next follow up",
               "Closed on", "Note", "Stage no.", "Chance", "Open value", "Weighted value", "Days since contact", "Follow up", "Sort key (please leave)", "Sort key (please leave)", "Days to win"],
          calc=tuple(range(13, 22)), h=44)
    for i in range(P1 - P0 + 1):
        r = P0 + i; row = data["leads"][i] if i < len(data["leads"]) else (None,) * 12
        inp(le, r, 1, row[0], DATE, "center"); inp(le, r, 2, row[1]); inp(le, r, 3, row[2]); inp(le, r, 4, row[3]); inp(le, r, 5, row[4]); inp(le, r, 6, row[5]); inp(le, r, 7, row[6], align="center")
        inp(le, r, 8, row[7], MONEY0); inp(le, r, 9, row[8], DATE, "center"); inp(le, r, 10, row[9], DATE, "center"); inp(le, r, 11, row[10], DATE, "center"); inp(le, r, 12, row[11])
        OPEN = f"M{r}>=1,M{r}<>5,M{r}<>6"
        calc(le, r, 13, f'=IF(B{r}="",0,IF(G{r}="",1,IFERROR(MATCH(G{r},{STRNG},0),7)))', '0;;', "center")
        calc(le, r, 14, f"=IF(M{r}=5,1,IF(AND(M{r}>=1,M{r}<=4),MIN(MAX(N(INDEX({CH4},M{r})),0),1),0))", '0%;;', "center")
        calc(le, r, 15, f"=IF(AND({OPEN}),IF(ISNUMBER(H{r}),H{r},0),0)", MONEY0Z)
        calc(le, r, 16, f"=O{r}*N{r}", MONEY0Z)
        calc(le, r, 17, f'=IF(AND({OPEN}),IF(ISNUMBER(I{r}),{NOW}-I{r},IF(ISNUMBER(A{r}),{NOW}-A{r},"")),"")', "0", "center")
        calc(le, r, 18, f'=IF(AND({OPEN}),IF(ISNUMBER(J{r}),IF(J{r}<{NOW},"Overdue, days late: "&({NOW}-J{r}),IF(J{r}={NOW},"Due today",'
                        f'IF(J{r}-{NOW}<=7,"This week, days left: "&(J{r}-{NOW}),"Planned, days left: "&(J{r}-{NOW})))),'
                        f'IF(ISNUMBER(Q{r}),IF(Q{r}>{QUIET},"Gone quiet, days since contact: "&Q{r},"No follow up set"),"No dates yet")),"")', "@", "left")
        k = calc(le, r, 19, f'=IF(AND({OPEN},ISNUMBER(J{r})),J{r}-{NOW}+ROW()/100000,"")', "0.00000", "center"); k.font = font(8, color=GREY)
        k = calc(le, r, 20, f'=IF(AND({OPEN},NOT(ISNUMBER(J{r}))),IF(ISNUMBER(Q{r}),Q{r},-1)-ROW()/100000,"")', "0.00000", "center"); k.font = font(8, color=GREY)
        calc(le, r, 21, f'=IF(AND(M{r}=5,ISNUMBER(A{r}),ISNUMBER(K{r})),K{r}-A{r},"")', "0", "center")
    LR = lambda c: f"Leads!${c}${P0}:${c}${P1}"
    LA, LB, LC, LD, LF, LG, LH, LJ, LK, LM, LO, LP, LQ, LRR, LS, LT, LU = [LR(c) for c in "ABCDFGHJKMOPQRSTU"]
    for col in "AIJK": date_dv(le, f"{col}{P0}:{col}{P1}")
    num_dv(le, f"H{P0}:H{P1}", "-1000000000")
    list_dv(le, f"F{P0}:F{P1}", ref=SRCRNG, strict=False); list_dv(le, f"G{P0}:G{P1}", ref=STRNG, msg="Pick a stage from the list. You can rename the stages on the Settings tab.")
    RR = f"R{P0}:R{P1}"
    le.conditional_formatting.add(RR, FormulaRule(formula=[f'OR(LEFT($R{P0},7)="Overdue",LEFT($R{P0},3)="Due")'], font=red))
    le.conditional_formatting.add(RR, FormulaRule(formula=[f'OR(LEFT($R{P0},4)="Gone",LEFT($R{P0},2)="No")'], font=amber))
    le.conditional_formatting.add(RR, FormulaRule(formula=[f'OR(LEFT($R{P0},4)="This",LEFT($R{P0},7)="Planned")'], font=green))
    le.conditional_formatting.add(f"G{P0}:G{P1}", FormulaRule(formula=[f"$M{P0}=5"], font=Font(name=BODY, size=10, bold=True, color="2F5D46"), fill=PatternFill("solid", start_color="DDE8DF", end_color="DDE8DF", fill_type="solid")))
    le.conditional_formatting.add(f"G{P0}:G{P1}", FormulaRule(formula=[f"$M{P0}=6"], font=soft))
    le.conditional_formatting.add(f"G{P0}:G{P1}", FormulaRule(formula=[f"$M{P0}=7"], fill=PatternFill("solid", start_color="F6D5CC", end_color="F6D5CC", fill_type="solid")))
    le.freeze_panes = f"C{P0}"

    # ---------------------------------------------------------------- Clients
    banner(cl, "Clients", "Everyone you have worked with. The cheapest new project is one from a client who already trusts you.", 16, 1)
    key(cl, "List each client once, spelled the same way as on the Leads tab, so won projects and open leads are matched to them. An empty Keep in touch counts as Yes.")
    for c, w in zip("ABCDEFGHIJKLMNOP", (30, 22, 32, 13, 13, 10, 32, 9, 12, 8, 9, 34, 11, 3, 40, 13)): cl.column_dimensions[c].width = w
    heads(cl, ["Client", "Contact person", "Email or link", "Client since", "Last contact", "Keep in touch?", "Note", "Won projects", "Won value", "Open leads", "Days since contact", "Status",
               "Sort key (please leave)"], calc=tuple(range(8, 14)), h=44)
    for i in range(C1 - C0 + 1):
        r = C0 + i; row = data["clients"][i] if i < len(data["clients"]) else (None,) * 7
        inp(cl, r, 1, row[0]); inp(cl, r, 2, row[1]); inp(cl, r, 3, row[2]); inp(cl, r, 4, row[3], DATE, "center"); inp(cl, r, 5, row[4], DATE, "center"); inp(cl, r, 6, row[5], align="center"); inp(cl, r, 7, row[6])
        calc(cl, r, 8, f'=IF($A{r}="",0,COUNTIFS({LB},$A{r},{LM},5))', INTZ, "center")
        calc(cl, r, 9, f'=IF($A{r}="",0,SUMIFS({LH},{LB},$A{r},{LM},5))', MONEY0Z)
        calc(cl, r, 10, f'=IF($A{r}="",0,COUNTIFS({LB},$A{r},{LM},">=1",{LM},"<=4")+COUNTIFS({LB},$A{r},{LM},7))', INTZ, "center")
        calc(cl, r, 11, f'=IF(AND($A{r}<>"",ISNUMBER(E{r})),{NOW}-E{r},"")', "0", "center")
        calc(cl, r, 12, f'=IF($A{r}="","",IF(F{r}="No","Not keeping in touch",IF(J{r}>0,"Open lead in the pipeline",IF(ISNUMBER(K{r}),IF(K{r}>{CHECK},"Check in, days since contact: "&K{r},"In touch"),"Add a last contact date"))))', "@", "left")
        k = calc(cl, r, 13, f'=IF(AND($A{r}<>"",F{r}<>"No",J{r}=0,ISNUMBER(K{r})),IF(K{r}>{CHECK},K{r}-ROW()/100000,""),"")', "0.00000", "center"); k.font = font(8, color=GREY)
    date_dv(cl, f"D{C0}:E{C1}"); list_dv(cl, f"F{C0}:F{C1}", items=["Yes", "No"], msg="Pick Yes or No.")
    CL = f"L{C0}:L{C1}"
    cl.conditional_formatting.add(CL, FormulaRule(formula=[f'LEFT($L{C0},5)="Check"'], font=red))
    cl.conditional_formatting.add(CL, FormulaRule(formula=[f'LEFT($L{C0},3)="Add"'], font=amber))
    cl.conditional_formatting.add(CL, FormulaRule(formula=[f'OR(LEFT($L{C0},2)="In",LEFT($L{C0},4)="Open")'], font=green))
    cl.conditional_formatting.add(CL, FormulaRule(formula=[f'LEFT($L{C0},3)="Not"'], font=soft))
    cl.freeze_panes = f"B{C0}"
    CR = lambda c: f"${c}${C0}:${c}${C1}"
    heads(cl, ["Your client list", "Value"], calc=(15, 16), col0=15, h=44)
    sums = [(6, "Clients listed", f'=SUMPRODUCT(--({CR("A")}<>""))', "0", True), (7, "Time to check in with", f'=COUNT({CR("M")})', "0", True),
            (8, "With an open lead right now", f'=COUNTIF({CR("J")},">0")', "0", False), (9, "With more than one won project", f'=COUNTIF({CR("H")},">=2")', "0", False),
            (10, "Won value from listed clients", f'=SUM({CR("I")})', MONEY0, True)]
    for r, lab, f, fmt, b in sums:
        calc(cl, r, 15, lab, "@", "left", bold=b); y = calc(cl, r, 16, f, fmt, bold=b)
        if b: y.fill = fill(CREAM)
    note(cl, 12, 15, "After you write or call, update Last contact.")
    note(cl, 13, 15, "Pick No under Keep in touch for clients you")
    note(cl, 14, 15, "would rather not work with again.")
    CLO = lambda r: f"Clients!$P${r}"
    CA, CB, CC, CH_, CI, CK, CLS, CM = [f"Clients!${c}${C0}:${c}${C1}" for c in "ABCHIKLM"]

    # ---------------------------------------------------------------- Review
    banner(rv, "Review", "What your pipeline is worth, how often you win, and where your best work comes from.", 13)
    key(rv, "Nothing to type here. Read it once a month.", col=2)
    for c, w in zip("ABCDEFGHIJKLM", (3, 34, 11, 11, 14, 15, 11, 14, 11, 3, 46, 15, 3)): rv.column_dimensions[c].width = w
    heads(rv, ["Stage", "Chance", "Leads", "Value", "Weighted value"], calc=(2, 3, 4, 5, 6), col0=2, h=32)
    rv.cell(5, 2).alignment = Alignment(horizontal="left", vertical="center", indent=1)
    GT = G0 + 7
    for i in range(6):
        r = G0 + i; n = i + 1
        calc(rv, r, 2, f'=Settings!$C${S_ST0 + i}&""', "@", "left", bold=True)
        calc(rv, r, 3, f"=MIN(MAX(N(Settings!$D${S_ST0 + i}),0),1)" if i < 4 else (1 if i == 4 else 0), PCT, "center")
        calc(rv, r, 4, f"=COUNTIF({LM},{n})", "0", "center"); calc(rv, r, 5, f"=SUMIFS({LH},{LM},{n})", MONEY0); calc(rv, r, 6, f"=SUMIFS({LP},{LM},{n})", MONEY0)
    r = G0 + 6
    calc(rv, r, 2, NOSTAGE, "@", "left", bold=True); calc(rv, r, 3, 0, PCT, "center")
    calc(rv, r, 4, f"=COUNTIF({LM},7)", "0", "center"); calc(rv, r, 5, f"=SUMIFS({LH},{LM},7)", MONEY0); calc(rv, r, 6, f"=SUMIFS({LP},{LM},7)", MONEY0)
    tlabel(rv, GT, 2, "Open pipeline", 3)
    total(rv, GT, 4, f"=SUM(D{G0}:D{G0 + 3})+D{G0 + 6}", "0", "center"); total(rv, GT, 5, f"=SUM({LO})", MONEY0); total(rv, GT, 6, f"=SUM({LP})", MONEY0)
    rv.conditional_formatting.add(f"D{G0 + 6}", FormulaRule(formula=[f"$D${G0 + 6}>0"], font=red))
    sect(rv, R0 - 2, 2, "WHERE YOUR LEADS COME FROM", 9)
    heads(rv, ["Source", "Leads", "Open", "Won", "Lost", "Win rate", "Won value", "Sort key (please leave)"], calc=tuple(range(2, 10)), col0=2, row=R0 - 1, h=44)
    rv.cell(R0 - 1, 2).alignment = Alignment(horizontal="left", vertical="center", indent=1)
    RN, RT = R0 + 10, R0 + 11
    for i in range(10):
        r = R0 + i
        calc(rv, r, 2, f'=Settings!$C${S_SRC0 + i}&""', "@", "left", bold=True)
        calc(rv, r, 3, f'=IF($B{r}="",0,COUNTIFS({LF},$B{r},{LM},">=1"))', "0", "center")
        calc(rv, r, 4, f'=IF($B{r}="",0,COUNTIFS({LF},$B{r},{LM},">=1",{LM},"<=4")+COUNTIFS({LF},$B{r},{LM},7))', "0", "center")
        calc(rv, r, 5, f'=IF($B{r}="",0,COUNTIFS({LF},$B{r},{LM},5))', "0", "center")
        calc(rv, r, 6, f'=IF($B{r}="",0,COUNTIFS({LF},$B{r},{LM},6))', "0", "center")
        calc(rv, r, 8, f'=IF($B{r}="",0,SUMIFS({LH},{LF},$B{r},{LM},5))', MONEY0)
    calc(rv, RN, 2, NOSRC, "@", "left", bold=True)
    for c in (3, 4, 5, 6, 8): calc(rv, RN, c, f"={L(c)}{RT}-SUM({L(c)}{R0}:{L(c)}{R0 + 9})", MONEY0 if c == 8 else "0", "right" if c == 8 else "center")
    for r in range(R0, RN + 1):
        calc(rv, r, 7, f'=IF(E{r}+F{r}=0,"",E{r}/(E{r}+F{r}))', PCT, "center")
        k = calc(rv, r, 9, f"=H{r}-ROW()*0.0000001", "0.00", "center"); k.font = font(8, color=GREY)
    tlabel(rv, RT, 2, "All sources")
    total(rv, RT, 3, f'=COUNTIF({LM},">=1")', "0", "center"); total(rv, RT, 4, f"=$D${GT}", "0", "center"); total(rv, RT, 5, f"=$D${G0 + 4}", "0", "center")
    total(rv, RT, 6, f"=$D${G0 + 5}", "0", "center"); total(rv, RT, 7, f'=IF(E{RT}+F{RT}=0,"",E{RT}/(E{RT}+F{RT}))', PCT, "center"); total(rv, RT, 8, f"=$E${G0 + 4}", MONEY0)
    heads(rv, ["Key numbers", "Value"], calc=(11, 12), col0=11, h=32)
    rv.cell(5, 11).alignment = Alignment(horizontal="left", vertical="center", indent=1)
    keys_ = [(6, "Leads logged", f"=$C${RT}", "0", False), (7, "Open leads", f"=$D${GT}", "0", False), (8, "Open pipeline value", f"=$E${GT}", MONEY0, True),
             (9, "Weighted pipeline value", f"=$F${GT}", MONEY0, True), (10, "Won", f"=$D${G0 + 4}", "0", False), (11, "Lost", f"=$D${G0 + 5}", "0", False),
             (12, "Win rate", "=IF($L$10+$L$11=0,0,$L$10/($L$10+$L$11))", PCT, True), (13, "Won value, all leads in this file", f"=$E${G0 + 4}", MONEY0, True),
             (14, "Average won project", "=IF($L$10=0,0,$L$13/$L$10)", MONEY0, False),
             (15, "Average days from added to won", f"=IF(COUNT({LU})=0,0,SUM({LU})/COUNT({LU}))", "0", False),
             (16, "Won in the last 90 days", f'=SUMIFS({LH},{LM},5,{LK},">="&({NOW}-90),{LK},"<="&{NOW})', MONEY0, True),
             (17, "Projects won in the last 90 days", f'=COUNTIFS({LM},5,{LK},">="&({NOW}-90),{LK},"<="&{NOW})', "0", False),
             (18, "Target for new work", f"=MAX(N({TARGET}),0)", MONEY0, False),
             (19, "Weighted pipeline as a share of the target", "=IF($L$18<=0,0,$L$9/$L$18)", PCT, True)]
    for r, lab, f, fmt, b in keys_:
        calc(rv, r, 11, lab, "@", "left", bold=b); y = calc(rv, r, 12, f, fmt, bold=b)
        if b: y.fill = fill(CREAM)
    note(rv, R0 + 0, 11, "Weighted value is the value times the chance of its stage.")
    note(rv, R0 + 1, 11, "Win rate counts only leads marked Won or Lost.")
    note(rv, R0 + 2, 11, "The last 90 days use the Closed on date of won leads.")
    note(rv, R0 + 3, 11, "A red count in the stage table means a Stage cell on the")
    note(rv, R0 + 4, 11, "Leads tab holds a name that is not on the Settings list.")
    RVL = lambda r: f"Review!$L${r}"
    RSB, RSE, RSH, RSI = [f"Review!${c}${R0}:${c}${RN}" for c in "BEHI"]

    # ---------------------------------------------------------------- Follow Ups
    banner(fu, "Follow Ups", "Your call sheet. Who to write to today, who has gone quiet, and which clients are due a check in.", 13)
    key(fu, "Nothing to type here. Open it at the start of the week, work down the lists, then update the dates on the Leads and Clients tabs.", col=2)
    for c, w in zip("ABCDEFGHIJKLM", (3, 5, 30, 22, 16, 14, 34, 12, 34, 3, 42, 10, 3)): fu.column_dimensions[c].width = w
    def fhead(r, labels):
        heads(fu, labels, calc=tuple(range(2, 10)), col0=2, row=r, h=30)
        for c in (3, 4): fu.cell(r, c).alignment = Alignment(horizontal="left", vertical="center", indent=1)
    def frow(r, k, cells):
        x = calc(fu, r, 2, k, "0", "center"); x.font = font(9, color=GREY)
        for c, f, fmt, al, b in cells: calc(fu, r, c, f, fmt, al, bold=b)
        fu.row_dimensions[r].height = 20
    fhead(5, ["No.", "Follow ups, most overdue first", "Contact person", "Stage", "Next follow up", "Status", "Value", "Email or link"])
    for k in range(1, N1 + 1):
        mt = f"MATCH(SMALL({LS},{k}),{LS},0)"
        frow(F1 + k - 1, k, [(3, f'=IFERROR(INDEX({LB},{mt})&"","")', "@", "left", True), (4, f'=IFERROR(INDEX({LC},{mt})&"","")', "@", "left", False),
                             (5, f'=IFERROR(INDEX({LG},{mt})&"","")', "@", "center", False), (6, f'=IFERROR(INDEX({LJ},{mt}),"")', DATE, "center", False),
                             (7, f'=IFERROR(INDEX({LRR},{mt})&"","")', "@", "left", False), (8, f'=IFERROR(INDEX({LO},{mt}),"")', MONEY0, "right", False),
                             (9, f'=IFERROR(INDEX({LD},{mt})&"","")', "@", "left", False)])
    sect(fu, F2 - 2, 2, "NO DATE SET", 9)
    fhead(F2 - 1, ["No.", "No date set, quietest first", "Contact person", "Stage", "Days since contact", "Status", "Value", "Email or link"])
    for k in range(1, N2 + 1):
        mt = f"MATCH(LARGE({LT},{k}),{LT},0)"
        frow(F2 + k - 1, k, [(3, f'=IFERROR(INDEX({LB},{mt})&"","")', "@", "left", True), (4, f'=IFERROR(INDEX({LC},{mt})&"","")', "@", "left", False),
                             (5, f'=IFERROR(INDEX({LG},{mt})&"","")', "@", "center", False), (6, f'=IFERROR(INDEX({LQ},{mt}),"")', "0", "center", False),
                             (7, f'=IFERROR(INDEX({LRR},{mt})&"","")', "@", "left", False), (8, f'=IFERROR(INDEX({LO},{mt}),"")', MONEY0, "right", False),
                             (9, f'=IFERROR(INDEX({LD},{mt})&"","")', "@", "left", False)])
    sect(fu, F3 - 2, 2, "PAST CLIENTS", 9)
    fhead(F3 - 1, ["No.", "Clients to check in with", "Contact person", "Won projects", "Days since contact", "Status", "Won value", "Email or link"])
    for k in range(1, N3 + 1):
        mt = f"MATCH(LARGE({CM},{k}),{CM},0)"
        frow(F3 + k - 1, k, [(3, f'=IFERROR(INDEX({CA},{mt})&"","")', "@", "left", True), (4, f'=IFERROR(INDEX({CB},{mt})&"","")', "@", "left", False),
                             (5, f'=IFERROR(INDEX({CH_},{mt}),"")', "0", "center", False), (6, f'=IFERROR(INDEX({CK},{mt}),"")', "0", "center", False),
                             (7, f'=IFERROR(INDEX({CLS},{mt})&"","")', "@", "left", False), (8, f'=IFERROR(INDEX({CI},{mt}),"")', MONEY0, "right", False),
                             (9, f'=IFERROR(INDEX({CC},{mt})&"","")', "@", "left", False)])
    for a, b in ((F1, F1 + N1 - 1), (F2, F2 + N2 - 1), (F3, F3 + N3 - 1)):
        G = f"G{a}:G{b}"
        fu.conditional_formatting.add(G, FormulaRule(formula=[f'OR(LEFT($G{a},7)="Overdue",LEFT($G{a},3)="Due",LEFT($G{a},5)="Check")'], font=red))
        fu.conditional_formatting.add(G, FormulaRule(formula=[f'OR(LEFT($G{a},4)="Gone",LEFT($G{a},2)="No")'], font=amber))
        fu.conditional_formatting.add(G, FormulaRule(formula=[f'OR(LEFT($G{a},4)="This",LEFT($G{a},7)="Planned")'], font=green))
    heads(fu, ["This week in numbers", "Count"], calc=(11, 12), col0=11, h=30)
    fu.cell(5, 11).alignment = Alignment(horizontal="left", vertical="center", indent=1)
    fsum = [(6, "Follow ups overdue", f'=COUNTIF({LS},"<0")', True), (7, "Due today", f'=COUNTIFS({LS},">=0",{LS},"<1")', True),
            (8, "Due in the next 7 days", f'=COUNTIFS({LS},">=1",{LS},"<8")', False), (9, "Open leads without a next follow up", f"=COUNT({LT})", False),
            (10, "Of those, gone quiet", f'=COUNTIF({LT},">"&{QUIET})', True), (11, "Clients to check in with", f"={CLO(7)}", False)]
    for r, lab, f, b in fsum:
        calc(fu, r, 11, lab, "@", "left", bold=b); y = calc(fu, r, 12, f, "0", "center", bold=b)
        if b: y.fill = fill(CREAM)
    for i, t in enumerate(("The first list shows the 15 nearest follow up dates.", "The second shows up to 10 open leads with no date.",
                           "The third shows up to 8 clients you have not", "contacted for longer than your check in setting.",
                           "A lead leaves these lists once it is Won or Lost.")):
        note(fu, 13 + i, 11, t)
    FUL = lambda r: f"'Follow Ups'!$L${r}"

    # ---------------------------------------------------------------- Dashboard
    db.column_dimensions["A"].width = 3
    for c in range(2, 14): db.column_dimensions[L(c)].width = 13.5
    db.column_dimensions["N"].width = 3
    banner(db, "Your Pipeline at a Glance", None, 14)
    Q = '"#,##0"'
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
    card(5, 2, "OPEN PIPELINE", f"={RVL(8)}", f'="Open leads: "&{RVL(7)}&"   |   Weighted: "&TEXT({RVL(9)},{Q})', accent=CORAL)
    card(5, 5, "FOLLOW UPS DUE NOW", f"={FUL(6)}+{FUL(7)}", f'="Overdue: "&{FUL(6)}&"   |   Next 7 days: "&{FUL(8)}', fmt="0", accent=NAVY)
    card(5, 8, "WIN RATE", f"={RVL(12)}", f'="Won: "&{RVL(10)}&"   |   Lost: "&{RVL(11)}', fmt=PCT, accent=TEAL)
    card(5, 11, "WON, LAST 90 DAYS", f"={RVL(16)}", f'="Projects: "&{RVL(17)}&"   |   Average: "&TEXT({RVL(14)},{Q})', accent=MUST)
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
    section(9, 2, "Open pipeline by stage", 6); section(9, 9, "Next follow ups", 5)
    ch = BarChart(); ch.type = "col"; ch.grouping = "clustered"; ch.gapWidth = 60
    ch.add_data(Reference(rv, min_col=5, min_row=G0, max_row=G0 + 3), titles_from_data=False)
    ch.set_categories(Reference(rv, min_col=2, min_row=G0, max_row=G0 + 3))
    ch.series[0].graphicalProperties.solidFill = TEAL; ch.series[0].graphicalProperties.line.solidFill = TEAL
    ch.legend = None; ch.height = 10.2; ch.width = 15.6
    ch.y_axis.majorGridlines = None; ch.x_axis.delete = False; ch.y_axis.delete = False; ch.y_axis.numFmt = '#,##0'
    db.add_chart(ch, "B10")
    thead(10, 9, ["Lead", "Status"], [2, 3])
    for k in range(1, 7):
        r = 10 + k
        tcell(r, 9, f"='Follow Ups'!$C${F1 + k - 1}&\"\"", span=2, align="left", bold=True); tcell(r, 11, f"='Follow Ups'!$G${F1 + k - 1}&\"\"", span=3, align="left")
    db.conditional_formatting.add("K11:K16", FormulaRule(formula=['OR(LEFT($K11,7)="Overdue",LEFT($K11,3)="Due")'], font=red))
    db.row_dimensions[17].height = 10
    section(18, 9, "Where won work comes from", 5)
    thead(19, 9, ["Source", "Won", "Won value"], [3, 1, 1])
    for k in range(1, 6):
        r = 19 + k; mt = f"MATCH(LARGE({RSI},{k}),{RSI},0)"; v = f"INDEX({RSH},{mt})"
        tcell(r, 9, f'=IF({v}<=0,"",INDEX({RSB},{mt})&"")', span=3, align="left", bold=True)
        tcell(r, 12, f'=IF({v}<=0,"",INDEX({RSE},{mt}))', "0"); tcell(r, 13, f'=IF({v}<=0,"",{v})', MONEY0)
    db.row_dimensions[25].height = 10
    section(26, 2, "Health check", 12)
    lines = [
        f'=IF({RVL(6)}=0,"Pipeline: no leads yet. Add your first one on the Leads tab.",IF({RVL(7)}=0,"Pipeline: no open leads right now. Time to reach out.","Pipeline: open leads: "&{RVL(7)}&", worth "&TEXT({RVL(8)},{Q})&". Weighted by stage: "&TEXT({RVL(9)},{Q})&"."))',
        f'=IF({RVL(7)}=0,"Follow ups: nothing due.",IF({FUL(6)}+{FUL(7)}+{FUL(8)}=0,"Follow ups: nothing due in the next 7 days.","Follow ups: overdue: "&{FUL(6)}&". Due today: "&{FUL(7)}&". In the next 7 days: "&{FUL(8)}&"."))',
        f'=IF({RVL(7)}=0,"No date: nothing to check.",IF({FUL(9)}=0,"No date: every open lead has a next follow up date.","No date: open leads without a next follow up: "&{FUL(9)}&". Of those, quiet for more than "&{QUIET}&" days: "&{FUL(10)}&". Set a date or mark them Lost."))',
        f'=IF({RVL(10)}+{RVL(11)}=0,"Results: no leads closed yet. Mark a lead Won or Lost to see your win rate.","Results: won "&{RVL(10)}&" of "&({RVL(10)}+{RVL(11)})&" closed leads, win rate "&TEXT({RVL(12)},"0%")&". Average won project: "&TEXT({RVL(14)},{Q})&". Average days to win: "&TEXT({RVL(15)},"0")&".")',
        f'=IF({CLO(6)}=0,"Clients: none listed yet. Add past clients on the Clients tab to get check in reminders.","Clients: listed: "&{CLO(6)}&". Time to check in with: "&{CLO(7)}&". With more than one won project: "&{CLO(9)}&".")',
        f'=IF({RVL(18)}<=0,"Target: not set. Add one on the Settings tab to see how far your pipeline goes.","Target: your weighted pipeline covers "&TEXT({RVL(19)},"0%")&" of your target of "&TEXT({RVL(18)},{Q})&".")',
    ]
    for i, f in enumerate(lines):
        r = 27 + i
        db.merge_cells(start_row=r, start_column=2, end_row=r, end_column=13)
        x = db.cell(r, 2, f); x.font = font(10); x.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        for c in range(2, 14): db.cell(r, c).border = bottom
        db.row_dimensions[r].height = 22
    n = db.cell(34, 2, "Nothing to type on this page. It updates when you edit the Leads and Clients tabs."); n.font = font(9, color=GREY, italic=True)
    db.page_setup.orientation = "portrait"; db.page_setup.fitToWidth = 1; db.page_setup.fitToHeight = 1; db.sheet_properties.pageSetUpPr.fitToPage = True
    db.print_area = "A1:N34"

    # ---------------------------------------------------------------- Start Here
    st.column_dimensions["A"].width = 3; st.column_dimensions["B"].width = 5; st.column_dimensions["C"].width = 108; st.column_dimensions["D"].width = 3
    banner(st, "Freelance Client and Lead Tracker", "Every lead, follow up and past client in one place, so paid work stops slipping away. Works in Google Sheets and Excel.", 4)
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
    step(">", "Most freelance work is not lost to a better freelancer. It is lost to silence: a proposal nobody followed up, an enquiry answered a week late, a happy client who never heard from you again. This file is a simple CRM that fixes that. You log each lead once, in one row, and move it through your stages. The file tells you who to write to today, which leads have gone quiet, which past clients are due a check in, what your pipeline is worth and where your best work comes from.")
    gap()
    h("Set up in ten minutes")
    step(1, "Settings tab: type your business name and currency label. Rename the four open stages and the ten sources if you like, and set your own chance of winning for each stage.")
    step(2, "Clients tab: list the clients you have already worked with, each one once, with the date you last spoke.")
    step(3, "Leads tab: add one row for every possible project you are talking about right now. A name is enough to start.")
    step(4, "Open the Follow Ups tab. That is your call sheet for the week.")
    step(5, "Open the Dashboard. Read the four numbers at the top and the health check at the bottom.")
    gap()
    h("Working a lead")
    step(">", "Stage: pick where the lead stands. An empty Stage counts as the first stage. Pick Won when the client says yes and Lost when they say no or stop replying. Both take the lead off your follow up lists.")
    step(">", "Estimated value: your best guess of what the project would pay. The file multiplies it by the chance of its stage to give a weighted value, a more honest picture than adding everything up.")
    step(">", "Last contact and Next follow up: update both every time you write or call. The Follow up column then reads Overdue, Due today, This week or Planned.")
    step(">", "No follow up date: the lead appears on the second list of the Follow Ups tab. Once it has been silent for longer than your setting (10 days to start with) it is flagged Gone quiet.")
    step(">", "Closed on: the date a lead was won or lost. It feeds the won in the last 90 days number and the average days to win.")
    gap()
    h("What each tab gives you")
    step(">", "Dashboard: open pipeline, follow ups due now, win rate, work won in the last 90 days, pipeline by stage, your next follow ups, your best sources and a health check in plain sentences.")
    step(">", "Follow Ups: three ready lists. Follow ups by date with the most overdue first, open leads with no date, and past clients to check in with. Print it on Monday.")
    step(">", "Clients: won projects, won value and open leads for each client, matched by name from the Leads tab, and how long since you last spoke.")
    step(">", "Review: leads and value at every stage, win rate and won value for every source, average project size and average days to win.")
    gap()
    h("A routine that takes ten minutes a week")
    step(">", "Every Monday: open Follow Ups and work down the lists. After each message, update Last contact and set the next date.")
    step(">", "Every new enquiry: add a row straight away, even if it looks small. Pick the source so you learn what works.")
    step(">", "Once a month: read the Review tab. Put more time into the sources that win and less into the ones that only keep you busy.")
    gap()
    h("Clearing the sample data")
    step(1, "The first file arrives filled in for a sample designer so you can see how everything reads. A second, blank file is included if you would rather start clean.")
    step(2, "To clear the sample yourself: select the CREAM cells on the Leads and Clients tabs and press Delete. On the Settings tab, empty the Report date and the Target.")
    step(3, "Leave the GREY cells alone. They hold the formulas. If you delete one by accident, copy the same cell from the row above and paste it back.")
    gap()
    h("Opening the file")
    step(">", "Google Sheets: upload the file to Google Drive, open it, then choose File, Save as Google Sheets.")
    step(">", "Excel: open the file directly (Excel 2010 or later, Windows or Mac). If you see Protected View, click Enable Editing.")
    step(">", "Dates: type them the way your computer writes dates. Percentages: type them with the percent sign, for example 50%.")
    gap()
    h("Good to know")
    step(">", "The file holds 300 leads and 60 clients, with four open stages of your own plus Won and Lost, and ten sources.")
    step(">", "The chance of winning at each stage is your own estimate, so the weighted pipeline is a guide and not a promise of income.")
    step(">", "The names in the sample are invented. For personal and single business use. Please do not share or resell the file. Made by Inkwell and Co.")
    st.sheet_view.zoomScale = 110

    for ws in (le, fu, cl, rv, se, st):
        ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    le.print_title_rows = "5:5"; le.print_area = f"A1:R{P1}"
    fu.print_area = f"A1:M{F3 + N3}"; fu.page_setup.fitToHeight = 1
    rv.print_area = f"A1:M{RT + 1}"; rv.page_setup.fitToHeight = 1
    if os.environ.get("PREVIEW"):
        le.print_area = "A1:R42"; cl.print_area = "A1:P20"; se.print_area = f"A1:E{S_SRC0 + 10}"; st.print_area = f"A1:D{R[0]}"
        for ws in (le, cl, se, st): ws.page_setup.fitToHeight = 1
        st.page_setup.orientation = "portrait"; le.print_title_rows = None
    wb.active = 0
    wb.save(out)
    return out

if __name__ == "__main__":
    print("saved", build(sys.argv[1], empty=len(sys.argv) > 2 and sys.argv[2] == "empty"))
