# Checks LibreOffice recalculated copies of the Freelance Tax Set Aside Calculator against plain Python arithmetic.
# Usage: python3 verify_tax_calculator.py     builds sample, blank and stress files in ./vt, recalculates, checks. Must print FAILURES 0.
# Every formula cell in the workbook must have an expected value in model(); a formula with none counts as a failure.
# The tax from the bands is worked out twice here: slice by slice (the textbook way) and with the rate step sum the sheet uses.
# When the bands are in order the two must agree, or it counts as a failure.
import sys, os, math, subprocess, datetime as dt
from decimal import Decimal, ROUND_HALF_UP, ROUND_CEILING
from openpyxl import load_workbook
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tax_calculator as tc
D = dt.date
FAIL = [0]; CHECKS = [0]
TODAY = dt.date.today()

def rnd(x, places=0):
    return Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)
def q(x):                                   # FIXED(ROUND(x,0)+0,0)
    s = "{:,}".format(rnd(x, 0))
    return "0" if s == "-0" else s
def p1(x):                                  # ROUND(x*100,1)&"%"
    v = rnd(x * 100, 1); s = format(v, "f").rstrip("0").rstrip(".")
    return ("0" if s in ("", "-0", "-") else s) + "%"
def num(v): return isinstance(v, (int, float)) and not isinstance(v, bool)
def isdate(v): return isinstance(v, dt.date)
def same(a, b): return isinstance(a, str) and isinstance(b, str) and a.casefold() == b.casefold()
def filled(v): return v is not None and v != ""
def txt(v): return "" if v is None else (v if isinstance(v, str) else str(v))
def get(seq, i): return seq[i] if i < len(seq) else None
def N(v): return v if num(v) else 0
def r2(x): return float(rnd(x, 2))
def clamp(v): return min(max(N(v), 0), 1)

def model(data):
    S, o = data["settings"], {}
    SE = "Settings"
    now = S["report"] if isdate(S["report"]) else TODAY
    start = D(S["start"].year, S["start"].month, min(S["start"].day, 28)) if isdate(S["start"]) else D(now.year, 1, 1)
    end = D(start.year + 1, start.month, start.day) - dt.timedelta(days=1)
    method = 2 if same(S["method"], tc.BANDS) else 1
    fr = clamp(S["flat"]); einc = max(N(S["income"]), 0); ecost = max(N(S["costs"]), 0); xr = clamp(S["extra"]); sr = clamp(S["sales"]); step = max(N(S["step"]), 0)
    eprofit = max(einc - ecost, 0); opening = N(S["opening"])
    # ---- bands
    th, rt = [], []
    for i in range(6):
        b = get(S["bands"], i) or (None, None)
        if i == 0: used = num(b[1]); lo = 0
        else: used = num(b[0]) and num(b[1]); lo = b[0]
        th.append(lo if used else th[-1]) if i else th.append(0)
        rt.append(clamp(b[1]) if used else (rt[-1] if i else 0))
    steps = [rt[0]] + [rt[i] - rt[i - 1] for i in range(1, 6)]
    in_order = all(th[i] >= th[i - 1] for i in range(1, 6))
    def band_tax(p):
        v = sum((p - th[i]) * steps[i] for i in range(6) if p > th[i])
        if in_order:                        # textbook check, slice by slice
            w = sum((min(p, th[i + 1] if i < 5 else float("inf")) - th[i]) * rt[i] for i in range(6) if p > th[i])
            CHECKS[0] += 1
            if abs(v - w) > 1e-6 * max(1, abs(w)): FAIL[0] += 1; print("  BAND SUM DISAGREES", p, v, w)
        return v
    def bill(p): return band_tax(p) + xr * p
    for i in range(6):
        r = tc.B0 + i
        if i: o[(SE, f"E{r}")] = th[i]
        o[(SE, f"F{r}")] = rt[i]; o[(SE, f"G{r}")] = steps[i]
    o[(SE, "C27")] = "Yes" if in_order else "No"
    ebill = fr * einc if method == 1 else bill(eprofit)
    rate = fr if method == 1 else (min(ebill / einc, 1) if einc > 0 else 0)
    gone = min(max(((now - start).days + 1) / ((end - start).days + 1), 0), 1)
    for r, w in zip(range(38, 53), (now, start, end, method, fr, einc, ecost, xr, sr, step, eprofit, ebill, rate, gone, opening)): o[(SE, f"C{r}")] = w
    dates = []
    for i in range(6):
        r = tc.D0 + i; x = get(S["dates"], i) or (None, None, None)
        k = (x[1] - now).days + r / 100000 if (isdate(x[1]) and x[1] >= now) else ""
        o[(SE, f"F{r}")] = k
        if k != "": dates.append((k, x))
    dates.sort(key=lambda t: t[0])
    # ---- income
    IC = "Income"; rows = []
    for i in range(tc.P1 - tc.P0 + 1):
        r = tc.P0 + i; x = get(data["income"], i) or (None,) * 7
        when, amt, yes, moved = x[0], x[3], x[4], x[5]
        h = 0
        if isdate(when) and num(amt):
            k = (when.year - start.year) * 12 + when.month - start.month + (1 if when.day >= start.day else 0)
            h = k if 1 <= k <= 12 else 0
        st_ = r2(amt * sr / (1 + sr)) if (h > 0 and same(yes, "Yes")) else 0
        inc = amt - st_ if h > 0 else 0
        t = 0
        if h > 0:
            t = inc * rate
            if step > 0 and t > 0:
                n_ = Decimal(repr(float(t / step))).quantize(Decimal("0.000001"), rounding=ROUND_HALF_UP)
                t = float(n_.to_integral_value(rounding=ROUND_CEILING)) * step
            else: t = r2(t)
        allin = st_ + t
        left = r2(allin - N(moved)) if h > 0 else 0
        if not filled(when) and not filled(amt): status = ""
        elif not num(amt): status = "Add an amount"
        elif not isdate(when): status = "Add a date"
        elif h == 0: status = "Not in this tax year"
        elif allin <= 0: status = "Nothing to set aside"
        elif left <= 0.005: status = "Moved"
        elif N(moved) > 0: status = "Partly moved"
        else: status = "Move to pot"
        for col, w in zip("HIJKLMN", (h, st_, inc, t, allin, left, status)): o[(IC, f"{col}{r}")] = w
        rows.append(dict(h=h, amt=amt if num(amt) else 0, st=st_, inc=inc, t=t, allin=allin, left=left, moved=moved if num(moved) else 0))
    # ---- tax paid
    TP = "Tax Paid"; paid = [0, 0, 0, 0, 0]
    for i in range(tc.T1 - tc.T0 + 1):
        r = tc.T0 + i; x = get(data["paid"], i) or (None,) * 5
        if not num(x[3]): kind = 0
        elif not filled(x[2]): kind = 1
        else: kind = next((k + 1 for k in range(3) if same(x[2], tc.KINDS[k])), 4)
        o[(TP, f"F{r}")] = kind
        if kind: paid[kind] += x[3]
    for k in range(1, 5): o[(TP, f"I{5 + k}")] = paid[k]
    allpaid = sum(paid); o[(TP, "I10")] = allpaid
    # ---- months
    MO = "Months"; M0 = tc.M0; MT = M0 + 12; tot = dict(D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0); months = []
    for i in range(12):
        r = M0 + i; k = i + 1; mine = [x for x in rows if x["h"] == k]
        y, m = start.year, start.month + i
        y += (m - 1) // 12; m = (m - 1) % 12 + 1
        o[(MO, f"C{r}")] = D(y, m, start.day); o[(MO, f"B{r}")] = tc.MONTHS[m - 1]
        cost = N(get(data["costs"], i))
        v = dict(D=len(mine), E=sum(x["amt"] for x in mine), F=sum(x["st"] for x in mine), G=sum(x["inc"] for x in mine), H=cost)
        v["I"] = v["G"] - cost; v["J"] = sum(x["allin"] for x in mine); v["K"] = sum(x["moved"] for x in mine); v["L"] = sum(x["left"] for x in mine)
        v = {c: (r2(w) if c not in "DH" else w) for c, w in v.items()}
        for c in "DEFGIJKL": o[(MO, f"{c}{r}")] = v[c]
        for c in tot: tot[c] += v[c]
        months.append(v)
    tot = {c: (r2(w) if c not in "DH" else w) for c, w in tot.items()}
    for c in tot: o[(MO, f"{c}{MT}")] = tot[c]
    inc_sofar, cost_sofar, profit = tot["G"], tot["H"], tot["I"]
    est = fr * max(inc_sofar, 0) if method == 1 else bill(max(profit, 0))
    setaside_tax = r2(sum(x["t"] for x in rows))
    should = r2(opening + tot["J"] - allpaid); bylog = r2(opening + tot["K"] - allpaid)
    waiting = sum(1 for x in rows if x["left"] > 0.005)
    ms = (inc_sofar, cost_sofar, profit, est, paid[1], max(est - paid[1], 0), tot["F"], paid[3], r2(tot["F"] - paid[3]), setaside_tax, should, bylog, tot["L"], waiting)
    for r, w in zip(range(6, 20), ms): o[(MO, f"O{r}")] = w
    # ---- what if
    WI = "What If"
    for j in range(3):
        c = "CDE"[j]; x = get(data["whatif"], j) or (None, None, None)
        inc, cst = N(x[1]), N(x[2]); prof = max(inc - cst, 0)
        t1 = fr * max(inc, 0) if method == 1 else band_tax(prof)
        t2 = 0 if method == 1 else xr * prof
        b = t1 + t2; left = inc - cst - b; at = rate * max(inc, 0)
        for r, w in zip(range(9, 19), (prof, t1, t2, b, min(b / inc, 1) if inc > 0 else 0, b / 12, left, left / 12, at, at - b)): o[(WI, f"{c}{r}")] = w
    o[(WI, "C20")] = rate
    # ---- dashboard
    DB = "Dashboard"; nm = S["name"] or ""
    o[(DB, "B3")] = ("" if nm == "" else nm + "   |   ") + "Amounts in " + (S["currency"] or "")
    def what(x): return txt(x[0]) if txt(x[0]) != "" else "Tax date"
    o[(DB, "B6")] = tot["L"]; o[(DB, "B7")] = f"Payments waiting: {waiting}"
    o[(DB, "E6")] = should; o[(DB, "E7")] = f"By your log it holds: {q(bylog)}"
    o[(DB, "H6")] = rate; o[(DB, "H7")] = "Your flat rate" if method == 1 else "From your bands and expected income"
    o[(DB, "K6")] = (dates[0][1][1] - now).days if dates else "None set"
    o[(DB, "K7")] = what(dates[0][1]) if dates else "Add your dates on the Settings tab"
    for k in range(3):
        r = 11 + k; t = get(dates, k)
        o[(DB, f"I{r}")] = what(t[1]) if t else ""; o[(DB, f"K{r}")] = t[1][1] if t else ""; o[(DB, f"L{r}")] = (t[1][1] - now).days if t else ""
        o[(DB, f"M{r}")] = t[1][2] if (t and num(t[1][2])) else ""
    for i, w in enumerate((inc_sofar, cost_sofar, profit, est, paid[1], r2(tot["F"] - paid[3]), should, bylog)): o[(DB, f"L{16 + i}")] = w
    gap = tot["L"]
    if tot["D"] == 0: s = "Tax pot: no payments logged yet. Add your first one on the Income tab."
    elif gap > 0.005: s = f"Tax pot: still to move: {q(gap)}, from payments: {waiting}."
    elif gap < -0.005: s = f"Tax pot: all caught up, and ahead by {q(-gap)}."
    else: s = "Tax pot: all caught up. Nothing is waiting to be moved."
    o[(DB, "B27")] = s
    if method == 1: s = f"Set aside: {p1(rate)} of every payment, your own flat rate."
    elif einc <= 0: s = "Set aside: not worked out yet. Type the income you expect this tax year on the Settings tab."
    else: s = f"Set aside: {p1(rate)} of every payment, from your bands and an expected income of {q(einc)}. Expected bill: {q(ebill)}."
    o[(DB, "B28")] = s
    if einc <= 0: s = "Pace: add the income you expect this tax year on the Settings tab to see how the year is going."
    elif inc_sofar > einc: s = "Pace: you have passed the income you expected for the whole year. Raise it on the Settings tab so your share stays right."
    else: s = f"Pace: you have received {p1(inc_sofar / einc)} of the income you expect, with {p1(gone)} of the tax year gone."
    o[(DB, "B29")] = s
    o[(DB, "B30")] = f"Estimate: if the tax year ended today the bill would be about {q(est)}. Paid for this tax year: {q(paid[1])}. Set aside for it so far: {q(setaside_tax)}."
    o[(DB, "B31")] = "Sales tax: not in use." if sr <= 0 else f"Sales tax: collected {q(tot['F'])}, paid {q(paid[3])}, still held for the tax office {q(r2(tot['F'] - paid[3]))}."
    o[(DB, "B32")] = (f"Next tax date: {what(dates[0][1])}, days left: {(dates[0][1][1] - now).days}." if dates else "Next tax date: none set. Add your payment dates on the Settings tab.")
    o[(DB, "B33")] = ("Bands: not in use with the Flat rate method." if method == 1 else "Bands: in order." if in_order else
                      "Bands: check the Settings tab. A band starts lower than the band above it, so the estimate is not reliable.")
    return o

BAN = [chr(0x2014), chr(0x2013), chr(0xB7)]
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
    errs = 0; nform = 0; missing = 0; banned = 0
    for ws in wb:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str):
                    if c.value.startswith("#") or "Err:" in c.value: errs += 1; print("  ERROR VALUE", label, ws.title, c.coordinate, c.value)
                    if any(b in c.value for b in BAN): banned += 1; print("  BANNED CHARACTER", label, ws.title, c.coordinate)
    wf = load_workbook(path.replace("recalc/", ""))
    for ws in wf:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str) and c.value.startswith("="):
                    nform += 1
                    if (ws.title, c.coordinate) not in exp:
                        missing += 1
                        if missing <= 8: print("  NOT MODELLED", label, ws.title, c.coordinate)
    FAIL[0] += bad + errs + missing + banned
    print(f"{label}: {len(exp)} cells compared, {nform} formulas in file, mismatches {bad}, error values {errs}, formulas without a check {missing}, banned characters {banned}")

class LCG:
    def __init__(s, seed): s.x = seed
    def n(s, k): s.x = (s.x * 1103515245 + 12345) % 2147483648; return (s.x >> 8) % k

def stress_full(now, fixed=True, start=None, method=tc.BANDS, seed=7):
    g = LCG(seed); s = tc.sample(); start = start or D(now.year, 1, 1)
    s["settings"].update(name="Stress Studio", currency="EUR", report=now if fixed else None, start=start, opening=1234.56, method=method, flat=0.3, income=180000, costs=22000,
                         extra=0.09, sales=0.2, step=[0, 1, 10, 0.5][seed % 4] or None,
                         bands=[(0, 0.0), (9500, 0.1), (28000, 0.2), (60000, 0.3), (120000, 0.4), (250000, 0.45)],
                         dates=[("Date %d" % i, now + dt.timedelta(days=g.n(300) - 60), g.n(5000) if g.n(3) else None) for i in range(6)])
    inc = []
    for i in range(200):
        when = start + dt.timedelta(days=g.n(420) - 25)
        amt = g.n(900000) / 100 - (300 if g.n(15) == 0 else 0)
        yes = ["Yes", "No", None, "yes"][g.n(4)]
        moved = [None, round(amt * 0.3, 2), g.n(200000) / 100, 0][g.n(4)]
        inc.append((when if g.n(25) else None, "Client %d" % g.n(30), "Job %d" % i, amt if g.n(25) else None, yes, moved, None))
    s["income"] = inc; s["costs"] = [g.n(300000) / 100 if g.n(6) else None for _ in range(12)]
    s["paid"] = [(start + dt.timedelta(days=g.n(360)), "Payment %d" % i, [tc.KINDS[0], tc.KINDS[1], tc.KINDS[2], None][g.n(4)], g.n(400000) / 100 if g.n(10) else None, None) for i in range(40)]
    s["whatif"] = [("A", 20000, 30000), ("B", 181234.5, 20000.25), ("C", 900000, 1)]
    return s

def stress_odd():
    s = tc.sample(); S = s["settings"]; NOW = D(2027, 2, 14); day = dt.timedelta(days=1)
    S.update(name=None, currency=None, report=NOW, start=D(2026, 4, 6), opening="none", method="tax bands", flat=1.4, income=40000, costs=45000, extra=-0.2, sales=0.175, step=-3,
             bands=[(0, 0.2), (None, 0.5), (30000, None), (50000, 0.4), (20000, 0.3), ("lots", 0.9)],          # gaps, text, and one band out of order
             dates=[(None, NOW, 100), ("Before today", NOW - day, 5), ("Same day, later row", NOW, "soon"), ("Far", NOW + 300 * day, None), ("text date", "March", 7), (None, None, None)])
    e = list(s["income"])
    e[0] = (D(2026, 4, 5), "Day before the tax year", None, 1000, "Yes", None, None)
    e[1] = (D(2026, 4, 6), "First day", None, 1000, "Yes", 0, None)
    e[2] = (D(2027, 4, 5), "Last day", None, 1000, "YES", 5000, None)
    e[3] = (D(2027, 4, 6), "Day after the tax year", None, 1000, None, 100, None)
    e[4] = (D(2026, 5, 5), "Still month one", None, 117.5, "Yes", None, None)
    e[5] = (D(2026, 5, 6), "Month two", None, 117.5, "Maybe", "all of it", None)
    e[6] = (None, "No date", None, 500, None, None, None)
    e[7] = (D(2026, 6, 1), "No amount", None, None, "Yes", 20, None)
    e[8] = (D(2026, 6, 2), "Amount as text", None, "five hundred", None, None, None)
    e[9] = (D(2026, 7, 1), "Refund", None, -400, "Yes", None, None)
    e[10] = (D(2026, 7, 2), "Zero", None, 0, None, None, None)
    e[11] = ("next week", "Date as text", None, 300, None, None, None)
    s["income"] = e[:14]
    s["costs"] = [100, "none", None, 250.5] + [None] * 8
    s["paid"] = [(None, "No date", None, 100, None), (D(2026, 5, 1), "Odd kind", "Fine", 55, None), (D(2026, 5, 2), "Lower case", "sales tax", 30, None),
                 (D(2026, 5, 3), "No amount", tc.KINDS[0], None, None), (D(2026, 5, 4), "Text amount", tc.KINDS[1], "ten", None), (D(2026, 5, 5), "Refund from the tax office", tc.KINDS[1], -80, None)]
    s["whatif"] = [(None, None, None), ("Text", "a lot", 5), ("Loss", 1000, 5000)]
    return s

def main():
    os.makedirs("vt/recalc", exist_ok=True); sets = {}
    sets["sample"] = tc.sample(); sets["blank"] = tc.blank(); sets["odd"] = stress_odd()
    s = tc.sample(); s["settings"]["report"] = None; s["settings"]["start"] = None; sets["today"] = s                  # dates follow today's date
    s = tc.sample(); s["settings"]["method"] = tc.FLAT; s["settings"]["step"] = None; s["settings"]["sales"] = None; sets["flat"] = s
    s = tc.sample(); s["settings"]["income"] = None; s["settings"]["dates"] = []; s["income"] = [x[:5] + (None, None) for x in s["income"]]; sets["noplan"] = s
    s = tc.sample(); s["settings"]["income"] = 30000; s["income"] = [x[:5] + (round(x[3] * 0.9, 2), None) for x in s["income"]]; sets["ahead"] = s    # past the expected income, pot ahead
    sets["full"] = stress_full(D(2027, 6, 15), start=D(2027, 1, 1))
    sets["fullflat"] = stress_full(D(2026, 11, 30), start=D(2026, 7, 31), method=tc.FLAT, seed=9)                       # start day 31 counts as 28
    sets["fulltoday"] = stress_full(TODAY, fixed=False, start=D(TODAY.year, 3, 15), seed=10)
    s = tc.blank(); s["income"] = [(TODAY, "Only payment", "One job", 800, None, None, None)]; sets["tiny"] = s
    paths = [tc.build(f"vt/{k}.xlsx", data=d) for k, d in sets.items()]
    subprocess.run(["soffice", "--headless", "--convert-to", "xlsx", "--outdir", "vt/recalc"] + paths, check=True, capture_output=True)
    for k, d in sets.items(): check(f"vt/recalc/{k}.xlsx", d, k)
    print("TOTAL CHECKS", CHECKS[0]); print("FAILURES", FAIL[0])

if __name__ == "__main__": main()
