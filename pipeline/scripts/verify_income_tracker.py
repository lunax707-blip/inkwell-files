# Checks LibreOffice recalculated copies of the Freelance Income Tracker against plain Python arithmetic.
# Usage: python3 verify_income_tracker.py            builds sample, blank and stress files in ./vt, recalculates, checks. Must print FAILURES 0.
#        python3 verify_income_tracker.py mutate     also changes the model's input on purpose, one change at a time, and expects mismatches each time.
# Every formula cell in the workbook must have an expected value in model(); a formula with none counts as a failure.
import sys, os, subprocess, copy, datetime as dt
from decimal import Decimal, ROUND_HALF_UP
from openpyxl import load_workbook
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import income_tracker as it
D = dt.date
FAIL = [0]; CHECKS = [0]
TODAY = dt.date.today()
EPOCH = D(1899, 12, 30)

def rnd(x, places=0):                       # spreadsheets round the 15 digit value
    return Decimal("%.15g" % float(x)).quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)
def q(x):
    s = "{:,}".format(rnd(x, 0))
    return "0" if s == "-0" else s
def dec(v):
    s = format(v, "f")
    if "." in s: s = s.rstrip("0").rstrip(".")
    return "0" if s in ("", "-0", "-") else s
def num(v): return isinstance(v, (int, float)) and not isinstance(v, bool)
def isdate(v): return isinstance(v, dt.date)
def same(a, b): return str(a).casefold() == str(b).casefold()
def get(seq, i, n): return seq[i] if i < len(seq) else (None,) * n
def r2(x): return float(rnd(x, 2))
def empty(v): return v is None or v == ""
def addm(d, k):
    m = d.month - 1 + k
    return D(d.year + m // 12, m % 12 + 1, 1)

def model(data):
    S, o = data["settings"], {}
    SE, IN, MO, CL, SR, DB = "Settings", "Income", "Months", "Clients", "Streams", "Dashboard"
    now = S["report"] if isdate(S["report"]) else TODAY
    first = D(S["first"].year, S["first"].month, 1) if isdate(S["first"]) else D(now.year, 1, 1)
    after = addm(first, 12)
    cm = (now.year - first.year) * 12 + now.month - first.month + 1 if first <= now < after else 0
    sofar = 0 if now < first else (12 if cm == 0 else cm)
    f = S["flag"]; flag = (f / 100 if f > 1 else f) if (num(f) and f > 0) else 0.4
    goal = max(S["goal"], 0) if num(S["goal"]) else 0
    days = (after - first).days
    gone = 0 if now < first else min((now - first).days + 1, days)
    months = [addm(first, i) for i in range(12)]
    for r, v in zip(range(13, 22), (now, first, after, cm, sofar, flag, goal, gone, days)): o[(SE, f"C{r}")] = v
    for i in range(12): o[(SE, f"C{it.SM0 + i}")] = months[i]
    streams = [S["streams"][i] if i < len(S["streams"]) else None for i in range(it.NS)]
    cnames = [get(data["clients"], i, 2)[0] for i in range(it.NC)]
    def match(v, names):
        if empty(v): return 0
        for i, nme in enumerate(names):
            if not empty(nme) and same(v, nme): return i + 1
        return 0
    # ---- income log
    rows = []; counted = 0; look = 0; dates = []
    for i in range(it.T1 - it.T0 + 1):
        r = it.T0 + i; a, b, c, d, e, fe = get(data["log"], i, 6)
        h = 0
        if isdate(a) and num(e) and first <= a < after: h = (a.year - first.year) * 12 + a.month - first.month + 1
        ci = match(b, cnames); si = match(c, streams)
        k = 0 if (empty(a) and empty(b) and empty(e)) else (1 if h > 0 else 2)
        g = r2(e - (fe if num(fe) else 0)) if k == 1 else ""
        chk = "" if k == 0 else ((it.C_NOCLIENT if empty(b) else (it.C_UNLISTED if ci == 0 else it.C_OK)) if k == 1 else
                                 (it.C_AMOUNT if not num(e) else (it.C_DATE if not isdate(a) else it.C_YEAR)))
        mk = (a - EPOCH).days if k == 1 else 0
        for col, v in zip("GHIJKLM", (g, h, ci, si, k, chk, mk)): o[(IN, f"{col}{r}")] = v
        if k == 1: counted += 1; rows.append(dict(m=h, c=ci, s=si, e=e, g=g, a=a))
        if k == 2: look += 1
        if isdate(a): dates.append(a)
    total_g = r2(sum(x["g"] for x in rows))
    for r, v in zip(range(6, 11), (counted, total_g, look, it.T1 - it.T0 + 1 - counted - look, max(dates) if dates else "")): o[(IN, f"P{r}")] = v
    # ---- months
    mg, ly = data["month_goals"], data["last_year"]
    cnt = sum(1 for x in mg if num(x)); sumpos = sum(x for x in mg if num(x) and x > 0)
    E, F, G, H, I, P, T = ([0] * 13 for _ in range(7))
    for m in range(1, 13):
        c = mg[m - 1]
        E[m] = max(c, 0) if num(c) else (max((goal - sumpos) / (12 - cnt), 0) if cnt < 12 else 0)
        sel = [x for x in rows if x["m"] == m]
        F[m] = len(sel); G[m] = r2(sum(x["e"] for x in sel)); I[m] = r2(sum(x["g"] for x in sel)); H[m] = r2(G[m] - I[m])
        P[m] = 1 if m <= sofar else 0; T[m] = 1 if (P[m] and num(ly[m - 1])) else 0
    I18 = r2(sum(I[1:])); keysR, keysS = [], []
    for m in range(1, 13):
        r = 5 + m; qn = 1 if cm == m else 0; d = ly[m - 1]
        kr = I[m] - r * 0.0000001 if P[m] else ""; ks = I[m] + r * 0.0000001 if (P[m] and not qn) else ""
        if kr != "": keysR.append((kr, m))
        if ks != "": keysS.append((ks, m))
        vals = dict(B=months[m - 1], E=E[m], F=F[m], G=G[m], H=H[m], I=I[m], J=r2(I[m] - E[m]) if (P[m] and E[m] > 0) else "",
                    K=r2(sum(I[1:m + 1])) if P[m] else "", L=r2(sum(E[1:m + 1])), M=r2(I[m] - d) if T[m] else "",
                    N=r2(sum(I[max(1, m - 2):m + 1]) / min(m, 3)) if P[m] else "", O=I[m] / I18 if I18 > 0 else "", P=P[m], Q=qn, R=kr, S=ks, T=T[m], U=it.MONTHS[months[m - 1].month - 1])
        for col, v in vals.items(): o[(MO, f"{col}{r}")] = v
    lynum = [x for x in ly if num(x)]
    E18 = r2(sum(E[1:])); F18 = sum(F[1:]); G18 = r2(sum(G[1:])); H18 = r2(sum(H[1:]))
    for col, v in zip("DEFGHI", (r2(sum(lynum)) if lynum else "", E18, F18, G18, H18, I18)): o[(MO, f"{col}18")] = v
    sf = [m for m in range(1, 13) if P[m]]
    T19 = sum(T[1:]); D19 = r2(sum(ly[m - 1] for m in sf if num(ly[m - 1]))) if T19 > 0 else ""
    E19 = r2(sum(E[m] for m in sf)); F19 = sum(F[m] for m in sf); G19 = r2(sum(G[m] for m in sf)); H19 = r2(sum(H[m] for m in sf)); I19 = r2(sum(I[m] for m in sf))
    J19 = r2(I19 - E19); M19 = r2(sum(r2(I[m] - ly[m - 1]) for m in range(1, 13) if T[m])) if T19 > 0 else ""
    for col, v in zip("DEFGHIJMT", (D19, E19, F19, G19, H19, I19, J19, M19, T19)): o[(MO, f"{col}19")] = v
    for qn in range(1, 5):
        r = 22 + qn; ms = range(3 * qn - 2, 3 * qn + 1); lq = [ly[m - 1] for m in ms if num(ly[m - 1])]; iq = r2(sum(I[m] for m in ms))
        for col, v in zip("BCDEFGHIJ", (months[3 * qn - 3], months[3 * qn - 1], r2(sum(lq)) if lq else "", r2(sum(E[m] for m in ms)), sum(F[m] for m in ms),
                                        r2(sum(G[m] for m in ms)), r2(sum(H[m] for m in ms)), iq, iq / I18 if I18 > 0 else "")): o[(MO, f"{col}{r}")] = v
    # ---- clients
    RO, RA = it.C1 + 1, it.C1 + 2
    CLI = []
    for i in range(it.NC):
        nme = cnames[i]; listed = 0 if empty(nme) else 1; sel = [x for x in rows if x["c"] == i + 1]
        CLI.append(dict(name=nme, listed=listed, E=len(sel) if listed else "", F=r2(sum(x["g"] for x in sel)) if listed else "", last=max(x["a"] for x in sel) if (listed and sel) else ""))
    sel0 = [x for x in rows if x["c"] == 0]; E46 = len(sel0); F46 = r2(sum(x["g"] for x in sel0))
    F47 = r2(sum(x["F"] for x in CLI if x["listed"]) + F46); E47 = sum(x["E"] for x in CLI if x["listed"]) + E46
    keys = []
    for i, x in enumerate(CLI):
        r = it.C0 + i
        x["G"] = x["F"] / F47 if (x["listed"] and F47 > 0) else ""
        x["H"] = r2(x["F"] / x["E"]) if (x["listed"] and x["E"] > 0) else ""
        x["J"] = max((now - x["last"]).days, 0) if x["last"] != "" else ""
        x["K"] = x["F"] - r * 0.0000001 if (x["listed"] and x["F"] > 0) else ""
        x["L"] = 1 if (num(x["G"]) and x["G"] >= flag) else 0
        if x["K"] != "": keys.append((x["K"], i))
        for col, v in zip("DEFGHIJKL", (x["listed"], x["E"], x["F"], x["G"], x["H"], x["last"], x["J"], x["K"], x["L"])): o[(CL, f"{col}{r}")] = v
    keys.sort(reverse=True)
    for col, v in zip("EFGH", (E46, F46, F46 / F47 if F47 > 0 else "", r2(F46 / E46) if E46 > 0 else "")): o[(CL, f"{col}{RO}")] = v
    o[(CL, f"E{RA}")] = E47; o[(CL, f"F{RA}")] = F47; o[(CL, f"H{RA}")] = r2(F47 / E47) if E47 > 0 else ""
    topc = CLI[keys[0][1]] if keys else None
    tops = topc["G"] if topc else ""
    top3 = sum(CLI[i]["F"] for _, i in keys[:3]) / F47 if (F47 > 0 and keys) else ""
    for r, v in zip(range(6, 12), (sum(x["listed"] for x in CLI), sum(1 for x in CLI if x["listed"] and x["E"] > 0), str(topc["name"]) if topc else "", tops, top3, flag)): o[(CL, f"O{r}")] = v
    # ---- streams
    RN, RT = 6 + it.NS, 7 + it.NS
    SC, SD, SMm = [], [], [[] for _ in range(13)]
    STR = []
    for i in range(it.NS + 1):
        r = 6 + i; n = i + 1 if i < it.NS else 0
        nme = ("" if empty(streams[i]) else str(streams[i])) if i < it.NS else "No stream picked"
        sel = [x for x in rows if x["s"] == n]; on = nme != ""
        c = len(sel) if on else ""; d = r2(sum(x["g"] for x in sel)) if on else ""
        mv = [(r2(sum(x["g"] for x in sel if x["m"] == m)) if on else "") for m in range(1, 13)]
        STR.append(dict(name=nme, C=c, D=d, M=mv)); o[(SR, f"C{r}")] = c; o[(SR, f"D{r}")] = d
        if i < it.NS: o[(SR, f"B{r}")] = nme
        for m in range(1, 13): o[(SR, f"{it.L(6 + m)}{r}")] = mv[m - 1]
    C15 = sum(x["C"] for x in STR if num(x["C"])); D15 = r2(sum(x["D"] for x in STR if num(x["D"])))
    for i, x in enumerate(STR):
        r = 6 + i
        x["E"] = x["D"] / D15 if (num(x["D"]) and D15 > 0) else ""
        o[(SR, f"E{r}")] = x["E"]; o[(SR, f"F{r}")] = r2(x["D"] / x["C"]) if (num(x["C"]) and x["C"] > 0) else ""
    o[(SR, f"C{RT}")] = C15; o[(SR, f"D{RT}")] = D15; o[(SR, f"F{RT}")] = r2(D15 / C15) if C15 > 0 else ""
    for m in range(1, 13):
        o[(SR, f"{it.L(6 + m)}{RT}")] = r2(sum(x["M"][m - 1] for x in STR if num(x["M"][m - 1]))); o[(SR, f"{it.L(6 + m)}5")] = months[m - 1]
    # ---- dashboard
    nm = S["name"] or ""; cur = S["currency"] or ""
    mlabel = f"{it.MONTHS[now.month - 1]} {now.year}"
    o[(DB, "B3")] = ("" if nm == "" else nm + "   |   ") + "Amounts in " + cur + (f"   |   Month shown: {mlabel}" if cm > 0 else "")
    Icm = I[cm] if cm > 0 else 0; Ecm = E[cm] if cm > 0 else 0; Fcm = F[cm] if cm > 0 else 0
    o[(DB, "B6")] = I19; o[(DB, "B7")] = f"Goal for the year: {q(E18)}" if E18 > 0 else "No goal set yet"
    o[(DB, "E6")] = Icm; o[(DB, "E7")] = "Outside the year you track" if cm == 0 else (f"Goal this month: {q(Ecm)}" if Ecm > 0 else f"Payments this month: {Fcm}")
    fm = sofar - (1 if cm > 0 else 0)
    o[(DB, "H6")] = r2((I19 - Icm) / fm) if fm > 0 else 0; o[(DB, "H7")] = f"Finished months counted: {fm}" if fm > 0 else "No finished month yet"
    pace = float(rnd(I19 * days / gone, 0)) if gone > 0 else 0
    need = (E18 - I19) / (13 - cm) if cm > 0 else None
    o[(DB, "K6")] = pace
    o[(DB, "K7")] = "Set a goal on the Settings tab" if E18 <= 0 else ("Goal reached" if I19 >= E18 else (f"Still to earn: {q(E18 - I19)}" if cm == 0 else f"Needed a month from now: {q(need)}"))
    best = max(keysR) if (keysR and F19 > 0) else None; low = min(keysS) if (keysS and F19 > 0) else None      # an empty file shows no best month
    yr = [I19, E19, J19 if E19 > 0 else "", G19, H19, H19 / G19 if G19 > 0 else "", F19, r2(I19 / F19) if F19 > 0 else "",
          months[best[1] - 1] if best else "", I[best[1]] if best else "", months[low[1] - 1] if low else "", I[low[1]] if low else "", D19 if T19 > 0 else "", M19 if T19 > 0 else ""]
    for i, v in enumerate(yr): o[(DB, f"M{10 + i}")] = v
    shown = 0
    for k in range(1, it.NTOP + 1):
        r = 27 + k; x = CLI[keys[k - 1][1]] if len(keys) >= k else None
        for col, v in zip("BEFGH", ((str(x["name"]), x["F"], x["G"], x["E"], x["last"]) if x else ("",) * 5)): o[(DB, f"{col}{r}")] = v
        if x: shown += x["F"]
    r = 28 + it.NTOP; e36 = r2(F47 - shown)
    o[(DB, f"E{r}")] = e36; o[(DB, f"F{r}")] = e36 / F47 if F47 > 0 else ""
    o[(DB, "M37")] = flag
    for i, x in enumerate(STR):
        r = 28 + i
        off = x["name"] == "" if i < it.NS else x["C"] == 0
        o[(DB, f"J{r}")] = x["name"]; o[(DB, f"L{r}")] = "" if off else x["D"]; o[(DB, f"M{r}")] = "" if off else x["E"]
    H0 = it.HC0
    o[(DB, f"B{H0}")] = ("So far: no income logged yet for the year you track. Add your first payment on the Income tab." if F19 == 0 else
                         f"So far: income of {q(I19)} after fees of {q(H19)}. Payments logged: {F19}.")
    if E18 <= 0: s = "Goal: no goal set. Type a yearly goal on the Settings tab to see if you are on track."
    elif sofar == 0: s = f"Goal: {q(E18)} for the year. The year you track has not started yet."
    elif J19 >= 0: s = f"Goal: you are {q(J19)} ahead of your goal to date of {q(E19)}."
    else: s = f"Goal: you are {q(-J19)} behind your goal to date of {q(E19)}. The goal to date counts this month in full."
    o[(DB, f"B{H0 + 1}")] = s
    if gone == 0 or F19 == 0: s = "Pace: not enough to go on yet."
    elif cm == 0: s = f"Pace: the year you track is over. It ended at {q(I19)}."
    elif E18 <= 0: s = f"Pace: at this pace the year ends near {q(pace)}."
    elif pace >= E18: s = f"Pace: at this pace the year ends near {q(pace)}, at or above your goal of {q(E18)}."
    else: s = f"Pace: at this pace the year ends near {q(pace)}. To reach {q(E18)} you need about {q(need)} a month from now on, counting this month."
    o[(DB, f"B{H0 + 2}")] = s
    pc = lambda x: dec(rnd(x * 100, 0))
    if not num(tops): s = "Clients: nothing to show yet. List your clients on the Clients tab and log a payment from one of them."
    elif tops >= flag: s = f"Clients: {topc['name']} brings {pc(tops)}% of your income. That is at or above your flag of {pc(flag)}%. Losing this client would hurt."
    else: s = f"Clients: your biggest client, {topc['name']}, brings {pc(tops)}% of your income. No client is at your flag of {pc(flag)}%."
    o[(DB, f"B{H0 + 3}")] = s
    if T19 == 0: s = "Last year: type last year's months on the Months tab to see how this year compares."
    elif M19 >= 0: s = f"Last year: {q(M19)} more than in the same months last year. Months compared: {T19}."
    else: s = f"Last year: {q(-M19)} less than in the same months last year. Months compared: {T19}."
    o[(DB, f"B{H0 + 4}")] = s
    o[(DB, f"B{H0 + 5}")] = (f"Income log: rows that need a look: {look}. See the Check column on the Income tab." if look > 0 else
                             f"Income log: every row you typed is counted. Rows counted: {counted}.")
    return o

BAN = [chr(0x2014), chr(0x2013), chr(0xB7)]
def check(path, data, label, quiet=False):
    wb = load_workbook(path, data_only=True); exp = model(data); bad = 0
    for (sheet, cell), want in exp.items():
        got = wb[sheet][cell].value; CHECKS[0] += 1
        if isinstance(got, dt.datetime): got = got.date()
        if got is None: got = ""
        ok = abs(got - want) <= 1e-6 * max(1, abs(want)) if (num(got) and num(want)) else got == want
        if not ok:
            bad += 1
            if bad <= 12 and not quiet: print("  MISMATCH", label, sheet, cell, "sheet:", repr(got), "python:", repr(want))
    if quiet: return bad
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

def stress_full(now, first, seed, rows=800, fixed=True):
    g = it.LCG(seed)
    f0 = D(first.year, first.month, 1) if first else D(now.year, 1, 1)
    streams = [["Projects", "Retainers", None, "Shop", "retainers", "Talks", None, "Other"], ["A", "B", "C", "D", "E", "F", "G", "H"], [None] * 8, ["Only one"]][seed % 4]
    S = dict(name="Stress Studio", currency="EUR", report=now if fixed else None, first=first, goal=[60000, None, 0, 123456.78, -5][seed % 5], flag=[0.4, 25, None, 0.05, 0.9][seed % 5], streams=streams)
    clients = []
    for i in range(40):
        if g.n(7) == 0: clients.append((None, "gap")); continue
        clients.append(("Client %d" % (i if g.n(12) else max(i - 3, 0)), None))
    names = [c[0] for c in clients if c[0]] + ["Stranger", "client 1", None]
    snames = [s for s in streams if s] + ["Unknown", None]
    log = []
    for i in range(rows):
        if g.n(40) == 0: log.append((None,) * 6); continue
        d = f0 + dt.timedelta(days=g.n(430) - 30)
        amt = [g.n(500000) / 100, g.n(900), -g.n(30000) / 100, 0, 1234.565, 0.005][g.n(6)] if g.n(50) else [None, "soon"][g.n(2)]
        fee = [None, None, g.n(9000) / 100, "n/a", 0, 12.345][g.n(6)]
        log.append((d if g.n(45) else [None, "last week"][g.n(2)], names[g.n(len(names))] if g.n(3) else names[g.n(5)], snames[g.n(len(snames))], "Job %d" % i, amt, fee))
    ly = [[None, g.n(900000) / 100, 0, 4000][g.n(4)] for _ in range(12)]
    mg = [[None, None, g.n(800000) / 100, 0, -50][g.n(5)] for _ in range(12)] if seed % 3 else [1000.0 * (i + 1) for i in range(12)]
    return dict(settings=S, clients=clients, log=log, last_year=ly, month_goals=mg)

def stress_odd():
    s = it.sample(); S = s["settings"]
    S.update(name=None, currency=None, report=D(2026, 7, 20), first=D(2026, 4, 18), goal="a lot", flag=-3, streams=["Design", "design", None, "Shop"])
    s["clients"] = [("Alpha", None), ("alpha", "Same name again"), (None, "No name"), ("Beta", None), ("Gamma", "Never pays"), ("Delta", None)]
    s["log"] = [(D(2026, 4, 1), "Alpha", "Design", "First day of the year", 400, None), (D(2026, 4, 30), "ALPHA", "DESIGN", "Upper case", 250.5, 10), (D(2026, 5, 2), "alpha ", "Shop", "Trailing space", 100, 3.33),
                (None, "Alpha", "Design", "No date", 100, None), (D(2026, 5, 3), "Alpha", "Design", "No amount", None, 5), (D(2026, 5, 4), None, None, "No client, no stream", 220, None),
                ("yesterday", "Alpha", "Design", "Text date", 200, None), (D(2026, 5, 5), "Alpha", "Design", "Text amount", "two", None), (D(2026, 3, 31), "Alpha", "Design", "Day before the year", 300, None),
                (D(2027, 4, 1), "Alpha", "Design", "Day after the year", 300, None), (D(2027, 3, 31), "Beta", "Shop", "Last day", 125.25, 200), (None, None, None, "Only a description", None, None),
                (D(2026, 6, 6), "Beta", "Unknown stream", None, -500, None), (D(2026, 6, 7), "Delta", "Shop", "Zero", 0, None), (D(2026, 7, 1), "Delta", "Shop", "Fee as text", 80, "ten"),
                (D(2026, 7, 19), "Stranger", "Design", "Not listed", 999.99, 0.01), (None, None, None, None, 50, None), (D(2026, 7, 21), "Beta", "Design", "After the report date", 60, None)]
    s["last_year"] = [100, None, "none", 0, 250.5, None, None, None, None, None, None, 75]
    s["month_goals"] = [None, 500, None, "x", 0, None, None, None, None, None, None, None]
    return s

def sets_():
    sets = {}
    sets["sample"] = it.sample(); sets["blank"] = it.blank(); sets["odd"] = stress_odd()
    s = it.sample(); s["settings"]["report"] = None; sets["today"] = s
    s = it.sample(); s["settings"].update(report=None, first=None); sets["noyear"] = s
    s = it.sample(); s["settings"]["report"] = D(2027, 3, 1); sets["past"] = s
    s = it.sample(); s["settings"]["report"] = D(2025, 6, 1); sets["before"] = s
    s = it.sample(); s["settings"].update(first=D(2026, 4, 15), report=D(2026, 12, 14)); sets["fiscal"] = s
    s = it.sample(); s["settings"]["report"] = D(2026, 1, 1); sets["firstday"] = s
    s = it.sample(); s["log"] = []; sets["nolog"] = s
    s = it.sample(); s["clients"] = []; s["settings"]["streams"] = []; sets["nolists"] = s
    s = it.sample(); s["settings"]["goal"] = None; s["last_year"] = [None] * 12; s["month_goals"] = [None] * 12; sets["nogoal"] = s
    s = it.sample(); s["settings"]["goal"] = None; s["month_goals"][2] = 9000; sets["monthgoalsonly"] = s
    s = it.sample(); s["log"] = [(D(2026, 2, 3), "Harbor and Pine", "Retainers", "Refund", -400, None), (D(2026, 2, 9), "Juniper Legal", "Other", "Small", 100, None)]; sets["negative"] = s
    s = it.sample(); s["last_year"] = [200000] * 12; s["settings"]["goal"] = 1000000; sets["behind"] = s
    s = it.sample(); s["settings"]["report"] = D(2026, 3, 10); sets["march"] = s
    sets["full1"] = stress_full(D(2026, 8, 15), D(2026, 1, 1), 7)
    sets["full2"] = stress_full(D(2027, 2, 28), D(2026, 7, 1), 9)
    sets["full3"] = stress_full(TODAY, None, 10, fixed=False)
    sets["full4"] = stress_full(D(2026, 12, 31), D(2026, 1, 31), 13)
    sets["full5"] = stress_full(D(2026, 1, 1), D(2026, 1, 1), 21, rows=300)
    sets["full6"] = stress_full(D(2028, 2, 29), D(2027, 3, 1), 34)
    sets["full7"] = stress_full(D(2026, 5, 31), D(2025, 6, 1), 47, rows=500)
    s = it.blank(); s["clients"] = [("Only client", None)]; s["log"] = [(TODAY, "Only client", "Client projects", "One payment", 500, None)]; sets["tiny"] = s
    return sets

def mutations(d):
    def m1(x): x["log"][10] = x["log"][10][:4] + (x["log"][10][4] + 0.01,) + x["log"][10][5:]
    def m2(x): x["log"][20] = x["log"][20][:5] + (1.0,)
    def m3(x): x["log"][5] = (x["log"][5][0] + dt.timedelta(days=40),) + x["log"][5][1:]
    def m4(x): x["log"][30] = x["log"][30][:1] + ("Kite Analytics" if x["log"][30][1] != "Kite Analytics" else "Fieldnote Press",) + x["log"][30][2:]
    def m5(x): x["log"][40] = x["log"][40][:2] + ("Other" if x["log"][40][2] != "Other" else "Licensing",) + x["log"][40][3:]
    def m6(x): x["settings"]["goal"] += 12
    def m7(x): x["month_goals"][3] = 5000
    def m8(x): x["last_year"][8] += 1
    def m9(x): x["settings"]["flag"] = 0.3
    def m10(x): x["settings"]["report"] = D(2026, 11, 30)
    def m11(x): x["clients"][0] = ("Harbor & Pine", None)
    def m12(x): x["settings"]["streams"][1] = "Monthly retainers"
    def m13(x): x["log"].append((D(2026, 12, 13), None, None, None, 1, None))
    def m14(x): x["settings"]["first"] = D(2026, 2, 1)
    out = []
    for f in (m1, m2, m3, m4, m5, m6, m7, m8, m9, m10, m11, m12, m13, m14):
        x = copy.deepcopy(d); f(x); out.append((f.__name__, x))
    return out

def main():
    os.makedirs("vt/recalc", exist_ok=True)
    sets = sets_()
    paths = [it.build(f"vt/{k}.xlsx", data=d) for k, d in sets.items()]
    subprocess.run(["soffice", "--headless", "--convert-to", "xlsx", "--outdir", "vt/recalc"] + paths, check=True, capture_output=True)
    for k, d in sets.items(): check(f"vt/recalc/{k}.xlsx", d, k)
    print("TOTAL CHECKS", CHECKS[0]); print("FAILURES", FAIL[0])
    if len(sys.argv) > 1 and sys.argv[1] == "mutate":
        missed = 0
        for name, x in mutations(sets["sample"]):
            bad = check("vt/recalc/sample.xlsx", x, name, quiet=True)
            print(f"  mutation {name}: {bad} mismatches reported")
            if bad == 0: missed += 1
        print("MUTATIONS NOT NOTICED", missed)

if __name__ == "__main__": main()
