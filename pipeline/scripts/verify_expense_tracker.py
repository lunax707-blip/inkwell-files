# Checks LibreOffice recalculated copies of the Freelance Expense Tracker against plain Python arithmetic.
# Usage: python3 verify_expense_tracker.py     builds sample, blank and stress files in ./vt, recalculates, checks. Must print FAILURES 0.
# Every formula cell in the workbook must have an expected value in model(); a formula with none counts as a failure.
import sys, os, subprocess, datetime as dt
from decimal import Decimal, ROUND_HALF_UP
from openpyxl import load_workbook
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import expense_tracker as xt
D = dt.date
FAIL = [0]; CHECKS = [0]
TODAY = dt.date.today()

def rnd(x, places=0):
    return Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)
def t0(x):
    s = "{:,}".format(rnd(x, 0))
    return "-0" if s == "-0" else s
def t2(x): return "{:,.2f}".format(rnd(x, 2))
def num(v): return isinstance(v, (int, float)) and not isinstance(v, bool)
def isdate(v): return isinstance(v, dt.date)
def same(a, b): return isinstance(a, str) and isinstance(b, str) and a.casefold() == b.casefold()
def filled(v): return v is not None and v != ""
def istr(x): return str(int(x)) if float(x) == int(x) else repr(x)

def model(data):
    S, o = data["settings"], {}
    yr = int(S["year"]) if (num(S["year"]) and S["year"] > 0) else TODAY.year
    now = S["report"] if isdate(S["report"]) else TODAY
    o[("Settings", "C11")] = yr; o[("Settings", "C12")] = now
    cats = [(S["cats"][i] if i < len(S["cats"]) else None) or "" for i in range(12)]
    pays = [(S["pays"][i] if i < len(S["pays"]) else None) or "" for i in range(6)]
    # expenses: one record per row with what the sheet should count
    rows = []
    for i in range(xt.X1 - xt.X0 + 1):
        e = data["exp"][i] if i < len(data["exp"]) else (None,) * 11
        date, cat, amt, pay, use, rec, client, reb = e[0], e[3], e[4], e[5], e[6], e[7], e[8], e[9]
        month = date.month if (isdate(date) and num(amt) and date.year == yr) else 0
        share = min(max(use, 0), 1) if num(use) else 1
        biz = amt * share if month else 0; full = amt if month else 0
        r = xt.X0 + i
        o[("Expenses", f"L{r}")] = month; o[("Expenses", f"M{r}")] = biz; o[("Expenses", f"N{r}")] = full
        rows.append(dict(month=month, cat=cat, biz=biz, full=full, pay=pay, rec=same(rec, "Yes"), client=client, reb=same(reb, "Yes"),
                         hasamt=num(amt), hasdate=isdate(date)))
    counted = [x for x in rows if x["month"]]
    # monthly summary
    MS = "Monthly Summary"; M0 = xt.M0; TOT, FULL, CNT = M0 + 13, M0 + 14, M0 + 15
    grid = [[0 if c == "" else sum(x["biz"] for x in counted if x["month"] == m and same(x["cat"], c)) for m in range(1, 13)] for c in cats]
    mtot = [sum(x["biz"] for x in counted if x["month"] == m) for m in range(1, 13)]
    grid.append([mtot[m] - sum(grid[i][m] for i in range(12)) for m in range(12)])
    ytot = sum(mtot); names = cats + [xt.NOCAT]; year = [sum(g) for g in grid]; keys = []
    for i in range(13):
        r = M0 + i
        if i < 12: o[(MS, f"A{r}")] = cats[i]
        for m in range(12): o[(MS, f"{xt.L(m + 2)}{r}")] = grid[i][m]
        o[(MS, f"N{r}")] = year[i]; o[(MS, f"O{r}")] = 0 if ytot <= 0 else year[i] / ytot
        keys.append(year[i] - r * 0.0000001); o[(MS, f"P{r}")] = keys[-1]
    mfull = [sum(x["full"] for x in counted if x["month"] == m) for m in range(1, 13)]
    mcnt = [sum(1 for x in counted if x["month"] == m) for m in range(1, 13)]
    for m in range(12):
        c = xt.L(m + 2); o[(MS, f"{c}{TOT}")] = mtot[m]; o[(MS, f"{c}{FULL}")] = mfull[m]; o[(MS, f"{c}{CNT}")] = mcnt[m]
    o[(MS, f"N{TOT}")] = ytot; o[(MS, f"O{TOT}")] = 0 if ytot <= 0 else 1; o[(MS, f"N{FULL}")] = sum(mfull); o[(MS, f"N{CNT}")] = sum(mcnt)
    fulltot, n = sum(mfull), len(counted)
    # tax time
    T = "Tax Time"; T0 = xt.T0; TT = T0 + 13; cols = {c: [] for c in "CDEFG"}
    for i in range(12):
        r = T0 + i; c = cats[i]; mine = [x for x in counted if same(x["cat"], c)] if c != "" else []
        v = dict(C=sum(x["full"] for x in mine), D=year[i], E=len(mine), F=sum(1 for x in mine if not x["rec"]), G=sum(x["full"] for x in mine if not x["rec"]))
        o[(T, f"B{r}")] = c
        for k in "CDEFG": o[(T, f"{k}{r}")] = v[k]; cols[k].append(v[k])
    tot = dict(C=fulltot, D=ytot, E=n, F=sum(1 for x in counted if not x["rec"]), G=sum(x["full"] for x in counted if not x["rec"]))
    for k in "CDEFG": o[(T, f"{k}{T0 + 12}")] = tot[k] - sum(cols[k]); o[(T, f"{k}{TT}")] = tot[k]
    for q in range(4):
        mine = [x for x in counted if q * 3 + 1 <= x["month"] <= q * 3 + 3]
        o[(T, f"J{6 + q}")] = sum(x["biz"] for x in mine); o[(T, f"K{6 + q}")] = len(mine)
    pj = pk = 0
    for i in range(6):
        r = 12 + i; p = pays[i]; mine = [x for x in counted if same(x["pay"], p)] if p != "" else []
        o[(T, f"I{r}")] = p; o[(T, f"J{r}")] = sum(x["full"] for x in mine); o[(T, f"K{r}")] = len(mine); pj += o[(T, f"J{r}")]; pk += len(mine)
    o[(T, "J18")] = fulltot - pj; o[(T, "K18")] = n - pk
    withamt = sum(1 for x in rows if x["hasamt"]); both = sum(1 for x in rows if x["hasamt"] and x["hasdate"])
    nodate, other = withamt - both, both - n
    o[(T, "C22")] = withamt; o[(T, "C23")] = n; o[(T, "C24")] = nodate; o[(T, "C25")] = other
    # subscriptions
    SU = "Subscriptions"; mult = {"Weekly": 52, "Monthly": 12, "Quarterly": 4}; subs = []
    for i in range(xt.U1 - xt.U0 + 1):
        s = data["subs"][i] if i < len(data["subs"]) else (None,) * 7; r = xt.U0 + i
        name, amt, freq, nxt, keep = s[0], s[2], s[3], s[4], s[5]
        ayear = amt * next((v for k, v in mult.items() if same(freq, k)), 1) if num(amt) else 0
        days = (nxt - now).days if (num(amt) and isdate(nxt)) else ""
        cancel, unsure = same(keep, "Cancel"), same(keep, "Not sure"); big = not (same(freq, "Monthly") or same(freq, "Weekly"))
        if not num(amt): status = ""
        elif days != "":
            if days < 0: status = "Past its date, update it"
            elif cancel: status = "Cancel, days left: %d" % days
            elif days <= 30 and big: status = "Renews soon, days left: %d" % days
            elif unsure: status = "Not sure, review it"
            else: status = "Fine for now"
        else: status = "Cancel, add the renewal date" if cancel else ("Not sure, review it" if unsure else "Add the renewal date")
        sk = days + r / 100000 if (days != "" and days >= 0 and big) else ""
        for col, v in zip("HIJKL", (ayear, ayear / 12, days, status, sk)): o[(SU, f"{col}{r}")] = v
        subs.append(dict(name=name, amt=amt, ayear=ayear, days=days, cancel=cancel, unsure=unsure, key=sk, isnum=num(amt), big=big))
    soon = [s for s in subs if s["days"] != "" and 0 <= s["days"] <= 30 and s["big"]]
    O = {6: sum(s["ayear"] for s in subs), 8: sum(1 for s in subs if s["isnum"]), 9: sum(1 for s in subs if s["cancel"] and s["isnum"]),
         10: sum(s["ayear"] for s in subs if s["cancel"]), 11: sum(1 for s in subs if s["unsure"] and s["isnum"]), 12: sum(s["ayear"] for s in subs if s["unsure"]),
         13: len(soon), 14: sum(s["amt"] for s in soon), 15: sum(1 for s in subs if s["days"] != "" and s["days"] < 0)}
    O[7] = O[6] / 12
    for r, v in O.items(): o[(SU, f"O{r}")] = v
    o[(T, "K19")] = O[6]
    # rebill
    RB = "Rebill"; sums = {c: 0 for c in "BCDEF"}
    marked = [x for x in rows if filled(x["client"])]          # full is 0 on rows that are not counted
    for i in range(xt.R1 - xt.R0 + 1):
        r = xt.R0 + i; c = data["clients"][i] if i < len(data["clients"]) else None
        mine = [x for x in marked if same(x["client"], c)] if filled(c) else []
        v = dict(B=sum(x["full"] for x in mine), C=sum(x["full"] for x in mine if x["reb"]), E=sum(1 for x in mine if x["month"]),
                 F=sum(1 for x in mine if x["month"] and not x["reb"]))
        v["D"] = v["B"] - v["C"]
        for k in "BCDEF": o[(RB, f"{k}{r}")] = v[k]; sums[k] += v[k]
    rt = dict(B=sum(x["full"] for x in marked), C=sum(x["full"] for x in marked if x["reb"]), E=sum(1 for x in marked if x["month"]),
              F=sum(1 for x in marked if x["month"] and not x["reb"]))
    rt["D"] = rt["B"] - rt["C"]
    for k in "BCDEF": o[(RB, f"{k}{xt.R1 + 1}")] = rt[k] - sums[k]; o[(RB, f"{k}{xt.R1 + 2}")] = rt[k]
    # dashboard
    DB = "Dashboard"; nm = S["name"] or ""
    o[(DB, "B3")] = ("" if nm == "" else nm + "   |   ") + "Year %d" % yr + "   |   Amounts in " + (S["currency"] or "")
    on = sum(1 for c in mcnt if c > 0)
    o[(DB, "B6")] = ytot; o[(DB, "B7")] = f"Paid in full {t0(fulltot)}   |   Expenses: {n}"
    o[(DB, "E6")] = 0 if on == 0 else ytot / on; o[(DB, "E7")] = f"Months with expenses: {on}"
    o[(DB, "H6")] = O[6]; o[(DB, "H7")] = f"{t0(O[7])} a month   |   Listed: {O[8]}"
    o[(DB, "K6")] = rt["D"]; o[(DB, "K7")] = f"Expenses waiting: {rt['F']}"
    order = sorted(range(13), key=lambda i: -keys[i])
    for k in range(6):
        r = 11 + k; i = order[k]; v = year[i]
        o[(DB, f"I{r}")] = "" if v <= 0 else names[i]; o[(DB, f"L{r}")] = "" if v <= 0 else v
        o[(DB, f"M{r}")] = "" if (v <= 0 or ytot <= 0) else v / ytot
    up = sorted([s for s in subs if s["key"] != ""], key=lambda s: s["key"])
    for k in range(5):
        r = 20 + k; s = up[k] if k < len(up) else None
        o[(DB, f"I{r}")] = "" if s is None else (s["name"] if isinstance(s["name"], str) else ("" if s["name"] is None else istr(s["name"])))
        o[(DB, f"L{r}")] = "" if s is None else s["days"]; o[(DB, f"M{r}")] = "" if s is None else s["amt"]
    o[(DB, "B27")] = (f"Year: no expenses dated in {yr} yet. Add them on the Expenses tab." if n == 0 else
                      f"Year: {t0(ytot)} spent on the business in {yr}. Expenses counted: {n}. Biggest category: {names[order[0]]}.")
    if n == 0: s = "Receipts: nothing to check yet."
    elif tot["F"] == 0: s = "Receipts: every counted expense has a receipt saved."
    else: s = f"Receipts: expenses without a saved receipt: {tot['F']}, worth {t0(tot['G'])}. Find them before tax time."
    o[(DB, "B28")] = s
    o[(DB, "B29")] = ("Subscriptions: none listed yet. Add what repeats on the Subscriptions tab." if O[8] == 0 else
                      f"Subscriptions: {t0(O[6])} a year. Marked Cancel: {O[9]}, saving {t0(O[10])} a year. Not sure: {O[11]}. Past their date: {O[15]}.")
    if rt["E"] == 0: s = "Rebill: no expenses marked for a client."
    elif rt["F"] == 0: s = "Rebill: everything marked for a client has been passed on."
    else: s = f"Rebill: {t2(rt['D'])} still to pass on to clients. Expenses waiting: {rt['F']}."
    o[(DB, "B30")] = s
    o[(DB, "B31")] = (f"Log: every row with an amount is dated in {yr} and counted." if nodate + other == 0 else
                      f"Log: rows with an amount but no date: {nodate}. Rows dated in another year: {other}. Neither is counted.")
    return o

def check(path, data, label):
    wb = load_workbook(path, data_only=True); exp = model(data); bad = 0
    for (sheet, cell), want in exp.items():
        got = wb[sheet][cell].value; CHECKS[0] += 1
        if isinstance(got, dt.datetime): got = got.date()
        if got is None: got = ""
        ok = abs(got - want) <= 1e-6 * max(1, abs(want)) if (num(got) and num(want)) else got == want
        if not ok:
            bad += 1
            if bad <= 12: print("  MISMATCH", label, sheet, cell, "sheet:", repr(got), "python:", repr(want))
    errs = 0; nform = 0; missing = 0
    for ws in wb:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str) and (c.value.startswith("#") or "Err:" in c.value): errs += 1; print("  ERROR VALUE", label, ws.title, c.coordinate, c.value)
    wf = load_workbook(path.replace("recalc/", ""))
    for ws in wf:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str) and c.value.startswith("="):
                    nform += 1
                    if (ws.title, c.coordinate) not in exp:
                        missing += 1
                        if missing <= 8: print("  NOT MODELLED", label, ws.title, c.coordinate)
    FAIL[0] += bad + errs + missing
    print(f"{label}: {len(exp)} cells compared, {nform} formulas in file, mismatches {bad}, error values {errs}, formulas without a check {missing}")

class LCG:
    def __init__(s, seed): s.x = seed
    def n(s, k): s.x = (s.x * 1103515245 + 12345) % 2147483648; return (s.x >> 8) % k

def stress_full(year=2027):
    g = LCG(7); s = xt.sample(); cl = ["Client %02d" % i for i in range(20)]
    s["settings"].update(name="Stress Studio", currency="EUR", year=year, report=D(year, 6, 15))
    s["clients"] = cl; e = []
    for i in range(600):
        d = D(year, 1, 1) + dt.timedelta(days=g.n(365))
        e.append((d, "Vendor %d" % g.n(40), "Item %d" % i, xt.CATS[g.n(12)], (g.n(90000) - 2000) / 100, xt.PAYS[g.n(6)], [None, None, 0.5, 0.25, 1, 0][g.n(6)],
                  ["Yes", "Yes", "No", None][g.n(4)], cl[g.n(20)] if g.n(4) == 0 else None, ["Yes", "No", None][g.n(3)], None))
    s["exp"] = e
    s["subs"] = [("Sub %02d" % i, xt.CATS[g.n(12)], 1 + g.n(50000) / 100, xt.FREQS[g.n(4)], D(year, 6, 15) + dt.timedelta(days=g.n(120) - 20), xt.KEEPS[g.n(3)], None) for i in range(40)]
    return s

def stress_odd():
    s = xt.sample(); e = list(s["exp"]); SW = xt.CATS[0]
    e[0] = (None, "No date", "Amount but no date", SW, 50, "Cash", None, "Yes", None, None, None)
    e[1] = ("March", "Date as text", "x", SW, 20, "Cash", None, "Yes", None, None, None)
    e[2] = (D(2025, 12, 30), "Last year", "x", SW, 75, "Cash", None, "Yes", "Lumen Labs", "No", None)
    e[3] = (D(2027, 1, 2), "Next year", "x", SW, 80, "Cash", None, "No", None, None, None)
    e[4] = (D(2026, 1, 3), "Amount as text", "x", SW, "about 40", "Cash", None, "Yes", None, None, None)
    e[5] = (D(2026, 1, 4), "Unknown category", "x", "Not on the list", 33.33, "Crypto", None, "yes", None, None, None)
    e[6] = (D(2026, 1, 5), "No category", "x", None, 12.5, None, None, None, None, None, None)
    e[7] = (D(2026, 1, 6), "Lower case category", "x", "equipment and hardware", 100, "business card", 1.5, "YES", "lumen labs", "yes", None)
    e[8] = (D(2026, 1, 7), "Negative use", "x", SW, 60, "Cash", -0.2, "No", "Someone Else", "No", None)
    e[9] = (D(2026, 1, 8), "Use as text", "x", SW, 60, "Cash", "half", "Maybe", "Someone Else", "Yes", None)
    e[10] = (D(2026, 1, 9), "Zero amount", "x", SW, 0, "Cash", None, "No", "Kite Analytics", None, None)
    e[11] = (D(2026, 2, 28), "Refund", "x", xt.CATS[4], -500, "Bank transfer", None, "No", "Kite Analytics", "No", None)
    e[12] = (D(2026, 3, 1), None, None, xt.CATS[9], 0.1, None, 0.3, None, None, "Yes", None)
    s["exp"] = e
    s["settings"]["cats"] = xt.CATS[:3] + [None, "Taxes and fees"] + xt.CATS[5:]
    s["settings"]["pays"] = ["Business card", None, "Bank transfer", "Wise", "Cash", None]
    s["settings"]["name"] = None; s["settings"]["currency"] = None
    s["clients"] = ["Lumen Labs", None, "Kite Analytics", "Nobody Yet"]
    u = list(s["subs"])
    u[0] = (None, None, 10, "Monthly", D(2026, 12, 8), "Cancel", None)             # renews today, no name
    u[1] = ("No amount", None, None, "Monthly", D(2026, 12, 20), "Cancel", None)
    u[2] = ("Amount as text", None, "ten", "Monthly", D(2026, 12, 20), "Keep", None)
    u[3] = ("No frequency", None, 100, None, None, None, None)
    u[4] = ("Cancel without a date", None, 5, "Weekly", None, "cancel", None)
    u[5] = ("Not sure without a date", None, 5, "weekly", "soon", "Not sure", None)
    u[6] = ("Exactly 30 days", None, 5, "Quarterly", D(2027, 1, 7), "Keep", None)
    u[7] = ("31 days, not sure", None, 5, "Quarterly", D(2027, 1, 8), "Not sure", None)
    u[8] = ("Same day as the first", None, 44, "Yearly", D(2026, 12, 8), "Keep", None)
    u[9] = ("Past and cancel", None, 9, "Monthly", D(2026, 12, 7), "Cancel", None)
    s["subs"] = u
    return s

def main():
    os.makedirs("vt/recalc", exist_ok=True); sets = {}
    sets["sample"] = xt.sample(); sets["blank"] = xt.blank(); sets["full"] = stress_full(); sets["odd"] = stress_odd()
    s = xt.sample(); s["settings"]["year"] = None; s["settings"]["report"] = None; sets["today"] = s          # year and date follow today's date
    s = stress_full(TODAY.year); s["settings"]["report"] = None; s["settings"]["year"] = None; sets["fulltoday"] = s
    s = xt.blank(); s["settings"]["year"] = 2026; s["exp"] = [(D(2026, 5, 5), "One", "Only expense", xt.CATS[11], 10, "Cash", 0.5, None, "Solo Client", None, None)]
    s["subs"] = [("Only one", xt.CATS[0], 12, "Monthly", TODAY + dt.timedelta(days=400), "Keep", None)]; sets["tiny"] = s
    s = xt.sample(); s["settings"]["year"] = 2025; sets["wrongyear"] = s                                        # nothing dated in the year: all zero, all rows flagged
    s = xt.sample(); s["exp"] = [(D(2026, 4, 1), "Refund only", "x", xt.CATS[1], -100, "Cash", None, "Yes", None, None, None),
                                 (D(2026, 4, 2), "Small", "x", xt.CATS[2], 40, "Cash", None, "Yes", None, None, None)]
    s["subs"] = []; sets["negative"] = s                                                                       # year total below zero
    paths = [xt.build(f"vt/{k}.xlsx", data=d) for k, d in sets.items()]
    subprocess.run(["soffice", "--headless", "--convert-to", "xlsx", "--outdir", "vt/recalc"] + paths, check=True, capture_output=True)
    for k, d in sets.items(): check(f"vt/recalc/{k}.xlsx", d, k)
    print("TOTAL CHECKS", CHECKS[0]); print("FAILURES", FAIL[0])

if __name__ == "__main__": main()
