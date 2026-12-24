# Checks LibreOffice recalculated copies of the Freelance Retainer Tracker against plain Python arithmetic.
# Usage: python3 verify_retainer_tracker.py     builds sample, blank and stress files in ./vt, recalculates, checks. Must print FAILURES 0.
# Every formula cell in the workbook must have an expected value in model(); a formula with none counts as a failure.
# The roll over is worked out twice here: with the one line rule the sheet uses, and by a plain walk that spends carried hours first.
import sys, os, subprocess, datetime as dt
from decimal import Decimal, ROUND_HALF_UP
from openpyxl import load_workbook
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import retainer_tracker as rc
D = dt.date
FAIL = [0]; CHECKS = [0]
TODAY = dt.date.today()

def rnd(x, places=0):                       # spreadsheets round the 15 digit value
    return Decimal("%.15g" % float(x)).quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)
def q(x):
    s = "{:,}".format(rnd(x, 0))
    return "0" if s == "-0" else s
def q2(x):
    s = "{:,.2f}".format(rnd(x, 2))
    return "0.00" if s == "-0.00" else s
def dec(v):
    s = format(v, "f")
    if "." in s: s = s.rstrip("0").rstrip(".")
    return "0" if s in ("", "-0", "-") else s
def h2(x): return dec(rnd(x, 2))
def num(v): return isinstance(v, (int, float)) and not isinstance(v, bool)
def isdate(v): return isinstance(v, dt.date)
def same(a, b): return isinstance(a, str) and isinstance(b, str) and a.casefold() == b.casefold()
def get(seq, i, n): return seq[i] if i < len(seq) else (None,) * n
def N(v): return v if num(v) else 0
def r2(x): return float(rnd(x, 2))
def empty(v): return v is None or v == ""
def addm(d, k):
    m = d.month - 1 + k
    return D(d.year + m // 12, m % 12 + 1, 1)

def model(data):
    S, o = data["settings"], {}
    SE, RT, TL, MO, YR, SM, DB = "Settings", "Retainers", "Time Log", "Months", "Year", "Statement", "Dashboard"
    now = S["report"] if isdate(S["report"]) else TODAY
    first = D(S["first"].year, S["first"].month, 1) if isdate(S["first"]) else D(now.year, 1, 1)
    after = addm(first, 12)
    cm = (now.year - first.year) * 12 + now.month - first.month + 1 if first <= now < after else 0
    sofar = 0 if now < first else (12 if cm == 0 else cm)
    w = S["warn"]; warn = (w / 100 if w > 1 else w) if (num(w) and w > 0) else 0.8
    months = [addm(first, i) for i in range(12)]
    for r, v in zip(range(12, 18), (now, first, after, cm, sofar, warn)): o[(SE, f"C{r}")] = v
    for i in range(12): o[(SE, f"C{19 + i}")] = months[i]
    # ---- retainers
    R = []; names = []
    for i in range(rc.NR):
        r = rc.RT0 + i; x = get(data["retainers"], i, 10)
        listed = 0 if empty(x[0]) else 1
        fee, hrs = max(N(x[2]), 0), max(N(x[3]), 0)
        per = r2(fee / N(x[3])) if (listed and N(x[3]) > 0) else ""
        extra = ((max(x[4], 0) if num(x[4]) else (r2(fee / N(x[3])) if N(x[3]) > 0 else 0)) if listed else "")
        cap = (((min(max(x[6], 0), hrs) if num(x[6]) else hrs) if same(x[5], "Yes") else 0) if listed else "")
        status = "" if not listed else ("Ended" if (isdate(x[8]) and x[8] < now) else ("Not started" if (isdate(x[7]) and x[7] > now) else "Active"))
        for c, v in zip("LMNOP", (listed, per, extra, cap, status)): o[(RT, f"{c}{r}")] = v
        R.append(dict(name=x[0], service=x[1], listed=listed, fee=fee, hrs=hrs, extra=extra, cap=cap, status=status, start=x[7], end=x[8], rawfee=x[2], rawhrs=x[3]))
        names.append(x[0])
    act = [x for x in R if x["status"] == "Active"]
    s8 = r2(sum(N(x["rawfee"]) for x in act)); s9 = r2(sum(N(x["rawhrs"]) for x in act))
    for r, v in zip(range(6, 11), (sum(x["listed"] for x in R), len(act), s8, s9, r2(s8 / s9) if s9 > 0 else "")): o[(RT, f"S{r}")] = v
    def match(v):
        if empty(v): return 0
        for i, nme in enumerate(names):
            if same(str(v), str(nme)) and not empty(nme): return i + 1
        return 0
    # ---- statement keys
    sc, sd = data["stmt"]
    f5 = match(sc)
    f6 = 0
    if isdate(sd):
        d1 = D(sd.year, sd.month, 1)
        f6 = months.index(d1) + 1 if d1 in months else 0
    f7 = f5 * 100 + f6 if (f5 > 0 and f6 > 0) else -1
    f8 = (f5 - 1) * 12 + f6 if f7 > 0 else 0
    # ---- time log
    used = {}; entries = {}; counted = 0; hcount = 0; look = 0; dates = []; seq = 0; lines = {}
    for i in range(rc.T1 - rc.T0 + 1):
        r = rc.T0 + i; a, b, c, d = get(data["log"], i, 4)
        e = match(b)
        f = 0
        if isdate(a) and num(d) and first <= a < after: f = (a.year - first.year) * 12 + a.month - first.month + 1
        g = e * 100 + f if (e > 0 and f > 0) else 0
        st = 0 if (empty(a) and empty(b) and empty(d)) else (1 if g > 0 else 2)
        chk = "" if st == 0 else (rc.C_OK if st == 1 else (rc.C_HOURS if not num(d) else (rc.C_DATE if not isdate(a) else (rc.C_PICK if empty(b) else (rc.C_CLIENT if e == 0 else rc.C_YEAR)))))
        j = 0
        if g > 0:
            used.setdefault(g, []).append(d); entries[g] = entries.get(g, 0) + 1
            if g == f7: seq += 1; j = seq; lines[j] = (a, c, d)
        for col, v in zip("EFGHIJ", (e, f, g, st, chk, j)): o[(TL, f"{col}{r}")] = v
        if st == 1: counted += 1; hcount += d
        if st == 2: look += 1
        if isdate(a): dates.append(a)
    for r, v in zip(range(6, 11), (counted, r2(hcount), look, rc.T1 - rc.T0 + 1 - counted - look, max(dates) if dates else "")): o[(TL, f"M{r}")] = v
    # ---- months
    MM = {}
    for c in range(1, rc.NR + 1):
        x = R[c - 1]; prev_carry = 0
        bank_old = 0.0                                                  # plain walk: carried hours wait here and are spent first
        for m in range(1, 13):
            r = rc.M0 + (c - 1) * 12 + m - 1; md = months[m - 1]
            run = 1 if (x["listed"] and (not isdate(x["start"]) or x["start"] < addm(md, 1)) and (not isdate(x["end"]) or x["end"] >= md)) else 0
            fee = x["fee"] if run else 0; inc = x["hrs"] if run else 0
            cin = 0 if m == 1 else (prev_carry if run else 0)
            avail = r2(inc + cin)
            u = r2(sum(used.get(c * 100 + m, [])))
            left = max(r2(avail - u), 0); over = max(r2(u - avail), 0)
            xb = r2(over * N(x["extra"])); bill = r2(fee + xb)
            share = u / avail if avail > 0 else ""
            status = "" if not x["listed"] else (rc.S_OFF if (run == 0 and u == 0) else (rc.S_OVER if over > 0 else (rc.S_NONE if u == 0 else (rc.S_NEAR if u >= r2(warn * avail) else rc.S_OK))))
            cnt = 1 if m <= sofar else 0
            carry = min(N(x["cap"]), left) if run else 0
            # second count of the roll over
            if run:
                old = bank_old if m > 1 else 0.0
                rest = max(u - old, 0)                                   # hours that eat into this month's own allowance
                own_left = max(inc - rest, 0)
                walk_carry = min(N(x["cap"]), own_left)
                CHECKS[0] += 1
                if abs(walk_carry - carry) > 0.011 or abs(old - cin) > 0.011: FAIL[0] += 1; print("  ROLL OVER DISAGREES", c, m, carry, walk_carry, cin, old)
                bank_old = walk_carry
            else: bank_old = 0.0
            vals = dict(C=x["name"] if x["listed"] else "", D=md, E=run, F=fee, G=inc, I=avail, J=u, K=left, L=over, M=xb, N=bill, O=share, P=status, Q=cnt, R=carry)
            if m > 1: vals["H"] = cin
            for col, v in vals.items(): o[(MO, f"{col}{r}")] = v
            vals["H"] = cin; MM[(c, m)] = vals; prev_carry = carry
    # ---- year
    T = dict(B=0, C=0, D=0, F=0, G=0, J=0); keys = []
    for c in range(1, rc.NR + 1):
        r = 5 + c; x = R[c - 1]; sf = [MM[(c, m)] for m in range(1, 13) if m <= sofar]
        b = sum(v["E"] for v in sf); cc = r2(sum(v["F"] for v in sf)); dd = r2(sum(v["M"] for v in sf)); ee = r2(cc + dd)
        ff = r2(sum(v["G"] for v in sf)); gg = r2(sum(v["J"] for v in sf)); jj = r2(sum(MM[(c, m)]["F"] for m in range(1, 13)))
        rate = r2(ee / gg) if gg > 0 else ""
        k = rate + r * 0.0000001 if rate != "" else ""
        for col, v in zip("ABCDEFGHIJK", (x["name"] if x["listed"] else "", b, cc, dd, ee, ff, gg, gg / ff if ff > 0 else "", rate, jj, k)): o[(YR, f"{col}{r}")] = v
        for kk, v in zip("BCDFGJ", (b, cc, dd, ff, gg, jj)): T[kk] += v
        if k != "": keys.append((k, c, rate))
    tb, tc, td, tf, tg, tj = T["B"], r2(T["C"]), r2(T["D"]), r2(T["F"]), r2(T["G"]), r2(T["J"]); te = r2(sum(o[(YR, f"E{r}")] for r in range(6, 16)))
    trate = r2(te / tg) if tg > 0 else ""
    for col, v in zip("BCDEFGHIJ", (tb, tc, td, te, tf, tg, tg / tf if tf > 0 else "", trate, tj)): o[(YR, f"{col}16")] = v
    Y = []; yt = [0] * 6
    for m in range(1, 13):
        r = 19 + m; col = [MM[(c, m)] for c in range(1, rc.NR + 1)]
        run = sum(v["E"] for v in col); fe = r2(sum(v["F"] for v in col)); xb = r2(sum(v["M"] for v in col)); av = r2(sum(v["I"] for v in col))
        us = r2(sum(v["J"] for v in col)); ov = r2(sum(v["L"] for v in col)); tot = r2(fe + xb)
        for cl, v in zip("ABCDEFGHIJ", (rc.MONTHS[months[m - 1].month - 1], months[m - 1], run, fe, xb, tot, av, us, ov, us / av if av > 0 else "")): o[(YR, f"{cl}{r}")] = v
        o[(YR, f"K{r}")] = 1 if m == cm else 0
        Y.append(dict(C=run, D=fe, E=xb, F=tot, G=av, H=us, I=ov))
        for i, v in enumerate((fe, xb, tot, av, us, ov)): yt[i] += v
    for cl, v in zip("DEFGHI", yt):
        if cl != "G": o[(YR, f"{cl}32")] = r2(v)
    # ---- statement
    o[(SM, "F5")] = f5; o[(SM, "F6")] = f6; o[(SM, "F7")] = f7; o[(SM, "F8")] = f8; nent = entries.get(f7, 0); o[(SM, "F9")] = nent
    o[(SM, "C9")] = S["name"] or ""; o[(SM, "C10")] = str(R[f5 - 1]["name"]) if f5 > 0 else "Pick a client above"
    o[(SM, "C11")] = (R[f5 - 1]["service"] or "") if f5 > 0 else ""
    o[(SM, "C12")] = months[f6 - 1] if f6 > 0 else "Pick a month above"; o[(SM, "C13")] = S["currency"] or ""
    mv = MM[(f5, f6)] if f8 > 0 else None
    for r, col in ((15, "G"), (16, "H"), (17, "I"), (18, "J"), (19, "K"), (20, "R"), (21, "L"), (23, "F"), (25, "M"), (26, "N")): o[(SM, f"D{r}")] = mv[col] if mv else ""
    o[(SM, "D24")] = R[f5 - 1]["extra"] if f5 > 0 else ""
    tot = 0
    for n in range(1, rc.NSL + 1):
        r = rc.SL0 + n - 1; a, c, d = lines.get(n, ("", "", ""))
        o[(SM, f"B{r}")] = a if a is not None else ""; o[(SM, f"C{r}")] = c or ""; o[(SM, f"D{r}")] = d
        if n in lines: tot += d
    RE = rc.SL0 + rc.NSL
    o[(SM, f"D{RE}")] = r2(tot)
    o[(SM, f"B{RE + 1}")] = "" if f7 < 0 else (f"Showing the first {rc.NSL} of {nent} entries. Hours used counts all of them." if nent > rc.NSL else f"Entries this month: {nent}")
    # ---- dashboard
    nm = S["name"] or ""; cur = S["currency"] or ""
    ym = Y[cm - 1] if cm > 0 else dict(C=0, D=0, E=0, F=0, G=0, H=0, I=0)
    mlabel = f"{rc.MONTHS[now.month - 1]} {now.year}"
    o[(DB, "B3")] = ("" if nm == "" else nm + "   |   ") + "Amounts in " + cur + (f"   |   Month shown: {mlabel}" if cm > 0 else "")
    o[(DB, "B6")] = ym["D"]; o[(DB, "B7")] = f"Retainers running: {ym['C']}"
    o[(DB, "E6")] = ym["H"]; o[(DB, "E7")] = f"Of {h2(ym['G'])} available"
    o[(DB, "H6")] = ym["E"]; o[(DB, "H7")] = f"Extra hours this month: {h2(ym['I'])}"
    o[(DB, "K6")] = te; o[(DB, "K7")] = f"Real hourly rate: {q2(trate)}" if trate != "" else "No hours logged yet"
    for i in range(rc.NR):
        r = 11 + i; x = R[i]
        o[(DB, f"B{r}")] = str(x["name"]) if x["listed"] else ""
        for cl, col in zip("EFGHIJKL", "GHJKLMNP"): o[(DB, f"{cl}{r}")] = MM[(i + 1, cm)][col] if (cm > 0 and x["listed"]) else ""
    low = min(keys) if keys else None
    for r, v in zip(range(23, 32), (tc, td, te, tg, tg / tf if tf > 0 else "", trate, low[2] if low else "", str(R[low[1] - 1]["name"]) if low else "", tj)): o[(DB, f"L{r}")] = v
    cnt = lambda s: sum(1 for c in range(1, rc.NR + 1) if cm > 0 and MM[(c, cm)]["P"] == s)
    if cm == 0: s = "This month: the date in use is outside the year you track. Check the first month on the Settings tab."
    else: s = f"This month: fees of {q(ym['D'])} from retainers, plus {q(ym['E'])} to bill for extra hours. Retainers running: {ym['C']}."
    o[(DB, f"B{rc.HC0 + 0}")] = s
    if cm == 0: s = "Over their hours: not checked."
    elif cnt(rc.S_OVER) == 0: s = "Over their hours: no client is over this month."
    else: s = f"Over their hours: {cnt(rc.S_OVER)} this month, with {h2(ym['I'])} extra hours so far. Tell the client before the invoice does."
    o[(DB, f"B{rc.HC0 + 1}")] = s
    if cm == 0: s = "Nearly used: not checked."
    elif cnt(rc.S_NEAR) == 0: s = "Nearly used: nobody is close to the limit yet."
    else: s = f"Nearly used: {cnt(rc.S_NEAR)} this month, at {dec(rnd(warn * 100, 0))}% of the hours or more. A good moment for a heads up."
    o[(DB, f"B{rc.HC0 + 2}")] = s
    if cm == 0: s = "No hours yet: not checked."
    elif ym["C"] == 0: s = "No hours yet: no retainer is running this month."
    elif cnt(rc.S_NONE) == 0: s = "No hours yet: every running retainer has hours logged this month."
    else: s = f"No hours yet: {cnt(rc.S_NONE)} running this month with nothing logged. Unused hours are fine, forgotten ones are not."
    o[(DB, f"B{rc.HC0 + 3}")] = s
    if trate != "": s = f"Real hourly rate: {q2(trate)} across all retainers so far. Lowest: {R[low[1] - 1]['name']} at {q2(low[2])}."
    else: s = "Real hourly rate: log some hours to see what an hour of retainer work really earns you."
    o[(DB, f"B{rc.HC0 + 4}")] = s
    o[(DB, f"B{rc.HC0 + 5}")] = f"Time log: {look} rows need a look. See the Check column on the Time Log tab." if look > 0 else f"Time log: every row you typed is counted. Rows counted: {counted}."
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
                    if any(b in c.value for b in BAN) or any(ord(ch) > 126 for ch in c.value): banned += 1; print("  BANNED CHARACTER", label, ws.title, c.coordinate)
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

def stress_full(now, first, seed, rows=1000, fixed=True):
    g = rc.LCG(seed)
    S = dict(name="Stress Studio", currency="EUR", report=now if fixed else None, first=first, warn=[0.8, 0.5, 90, None, 0.95][seed % 5])
    f0 = D(first.year, first.month, 1) if first else D(now.year, 1, 1)
    ret = []
    for i in range(10):
        if g.n(9) == 0: ret.append((None,) * 10); continue
        st = f0 + dt.timedelta(days=g.n(500) - 150) if g.n(3) else None
        en = (st or f0) + dt.timedelta(days=g.n(400)) if g.n(3) == 0 else None
        ret.append(("Client %d" % i, "Service %d" % i, g.n(400000) / 100 if g.n(10) else None, [5, 8, 10, 12.5, 20, 40, 7.25, 0, None][g.n(9)],
                    [None, g.n(20000) / 100, 0][g.n(3)], ["Yes", "No", None, "yes"][g.n(4)], [None, 2, 5, 100, 0, 3.5][g.n(6)], st, en, None))
    names = [r[0] for r in ret if r[0]] + ["Stranger", "client 1", None]
    log = []
    for i in range(rows):
        if g.n(40) == 0: log.append((None, None, None, None)); continue
        d = f0 + dt.timedelta(days=g.n(430) - 30)
        log.append((d if g.n(50) else None, names[g.n(len(names))], "Task %d" % i, [0.25, 0.5, 0.75, 1, 1.5, 2, 3, 0.1, 1.35, 4][g.n(10)] if g.n(60) else None))
    return dict(settings=S, retainers=ret, log=log, stmt=(names[g.n(4)], addm(f0, g.n(12)) + dt.timedelta(days=g.n(20))))

def stress_odd():
    s = rc.sample(); S = s["settings"]
    S.update(name=None, currency=None, report=D(2026, 7, 20), first=D(2026, 4, 18), warn=-3)
    s["retainers"] = [("Alpha", None, 1000, 10, None, "Yes", None, None, None, None), ("alpha", "Same name again", 500, 5, 50, "No", None, None, None, None),
                      ("Text fee", "x", "lots", "many", "more", "Maybe", "all", "soon", "later", None), ("Zero hours", "x", 300, 0, None, "Yes", 4, D(2026, 5, 10), None, None),
                      ("Ends before it starts", "x", 700, 7, 80, "Yes", 20, D(2026, 9, 1), D(2026, 6, 30), None), (None, "No name", 900, 9, 90, "Yes", None, None, None, None),
                      ("Negative", "x", -200, -4, -30, "Yes", -2, D(2026, 6, 1), D(2026, 6, 1), None), ("Tiny cap", "x", 640, 8, 75.5, "YES", 0.5, D(2026, 4, 30), None, None)]
    s["log"] = [(D(2026, 4, 18), "Alpha", "First", 4), (D(2026, 4, 30), "ALPHA", "Upper case name", 2.5), (D(2026, 5, 2), "alpha ", "Trailing space", 1), (None, "Alpha", "No date", 1),
                (D(2026, 5, 3), "Alpha", "No hours", None), (D(2026, 5, 4), None, "No client", 2), ("yesterday", "Alpha", "Text date", 2), (D(2026, 5, 5), "Alpha", "Text hours", "two"),
                (D(2026, 3, 31), "Alpha", "Day before the year", 3), (D(2027, 4, 1), "Alpha", "Day after the year", 3), (D(2027, 3, 31), "Alpha", "Last day", 1.25),
                (None, None, "Only a description", None), (D(2026, 5, 6), "Alpha", None, 12), (D(2026, 6, 1), "Zero hours", "All extra", 2), (D(2026, 7, 1), "Ends before it starts", "Never running", 1.5),
                (D(2026, 6, 1), "Negative", "x", 1), (D(2026, 5, 9), "Tiny cap", "x", 7.75), (D(2026, 6, 9), "Tiny cap", "x", 8.4), (D(2026, 7, 9), "Tiny cap", "x", 8.6), (D(2026, 7, 10), "Text fee", "x", 3)]
    s["stmt"] = ("ALPHA", D(2026, 5, 20))
    return s

def main():
    os.makedirs("vt/recalc", exist_ok=True); sets = {}
    sets["sample"] = rc.sample(); sets["blank"] = rc.blank(); sets["odd"] = stress_odd()
    s = rc.sample(); s["settings"]["report"] = None; sets["today"] = s
    s = rc.sample(); s["settings"].update(report=None, first=None); sets["noyear"] = s
    s = rc.sample(); s["settings"]["report"] = D(2027, 3, 1); s["stmt"] = ("Nobody", D(2026, 5, 1)); sets["past"] = s
    s = rc.sample(); s["settings"]["report"] = D(2025, 6, 1); s["stmt"] = ("Kite Analytics", D(2028, 1, 1)); sets["before"] = s
    s = rc.sample(); s["settings"]["first"] = D(2026, 4, 15); s["stmt"] = ("Kite Analytics", D(2026, 12, 14)); sets["fiscal"] = s
    s = rc.sample(); s["log"] = []; s["stmt"] = ("Northwind Studio", D(2026, 2, 1)); sets["nolog"] = s
    s = rc.sample(); s["retainers"] = []; sets["noretainers"] = s
    s = rc.sample(); s["log"] = [(D(2026, 12, 1 + i % 14), "Kite Analytics", "Entry %d" % i, 0.5) for i in range(45)]; s["stmt"] = ("Kite Analytics", D(2026, 12, 1)); sets["manylines"] = s
    sets["full1"] = stress_full(D(2026, 8, 15), D(2026, 1, 1), 7)
    sets["full2"] = stress_full(D(2027, 2, 28), D(2026, 7, 1), 9)
    sets["full3"] = stress_full(TODAY, None, 10, fixed=False)
    sets["full4"] = stress_full(D(2026, 12, 31), D(2026, 1, 31), 13)
    sets["full5"] = stress_full(D(2026, 1, 1), D(2026, 1, 1), 21, rows=400)
    s = rc.blank(); s["retainers"] = [("Only client", None, 500, 5, None, None, None, None, None, None)]; s["log"] = [(TODAY, "Only client", "One entry", 2)]; sets["tiny"] = s
    paths = [rc.build(f"vt/{k}.xlsx", data=d) for k, d in sets.items()]
    subprocess.run(["soffice", "--headless", "--convert-to", "xlsx", "--outdir", "vt/recalc"] + paths, check=True, capture_output=True)
    for k, d in sets.items(): check(f"vt/recalc/{k}.xlsx", d, k)
    print("TOTAL CHECKS", CHECKS[0]); print("FAILURES", FAIL[0])

if __name__ == "__main__": main()
