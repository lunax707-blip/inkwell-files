# Checks LibreOffice recalculated copies of the Freelance Time Off Planner against plain Python arithmetic.
# Usage: python3 verify_time_off_planner.py            builds sample, blank and stress files in ./vt, recalculates, checks. Must print FAILURES 0.
#        python3 verify_time_off_planner.py mutate     also changes the model's input on purpose, one change at a time, and expects mismatches each time.
# Every formula cell in the workbook must have an expected value in model(); a formula with none counts as a failure.
# The model works from the calendar (datetime), not from the spreadsheet's own helper columns.
import sys, os, subprocess, copy, datetime as dt
from decimal import Decimal, ROUND_HALF_UP
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter as L
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import time_off_planner as tp
D = dt.date
FAIL = [0]; CHECKS = [0]
TODAY = dt.date.today()
EPOCH = D(1899, 12, 30)
ONE = dt.timedelta(days=1)

def rnd(x, places=0):                       # spreadsheets round the 15 digit value
    return Decimal("%.15g" % float(x)).quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)
def q(x):
    s = "{:,}".format(rnd(x, 0))
    return "0" if s == "-0" else s
def g15(x):                                 # a number joined to text
    s = "%.15g" % float(x)
    return "0" if s == "-0" else s
def num(v): return isinstance(v, (int, float)) and not isinstance(v, bool)
def isdate(v): return isinstance(v, dt.date)
def same(a, b): return str(a).casefold() == str(b).casefold()
def get(seq, i, n): return seq[i] if i < len(seq) else (None,) * n
def r2(x): return float(rnd(x, 2))
def empty(v): return v is None or v == ""
def N(v): return v if num(v) else 0
def addm(d, k):
    m = d.month - 1 + k
    return D(d.year + m // 12, m % 12 + 1, 1)
def mname(d): return "%s %d" % (tp.MONTHS[d.month - 1], d.year)

def model(data):
    S, o = data["settings"], {}
    SE, DY, TO, YR, FU, DB = "Settings", "Days", "Time Off", "Year", "Fund", "Dashboard"
    now = S["report"] if isdate(S["report"]) else TODAY
    ys = D(S["first"].year, S["first"].month, 1) if isdate(S["first"]) else D(now.year, 1, 1)
    ye = addm(ys, 12) - ONE
    ndays = (ye - ys).days + 1
    week = [same(S["week"][i], "Yes") if i < len(S["week"]) and not empty(S["week"][i]) else False for i in range(7)]
    o[(SE, "C10")] = ys; o[(SE, "C11")] = ye; o[(SE, "C12")] = now; o[(SE, "C13")] = ndays; o[(SE, "C22")] = sum(week)
    # ---- never work list
    hol = [get(data["holidays"], i, 2) for i in range(tp.H1 - tp.H0 + 1)]
    nlook = 0; holdates = set()
    for i, (nme, dte) in enumerate(hol):
        r = tp.H0 + i
        if empty(nme) and empty(dte): chk = ""
        elif not isdate(dte): chk = tp.N_DATE
        elif dte < ys or dte > ye: chk = tp.N_OUT
        elif sum(1 for _, d2 in hol[:i + 1] if isdate(d2) and d2 == dte) > 1: chk = tp.N_TWICE
        elif not week[dte.weekday()]: chk = tp.N_OFF
        else: chk = tp.N_OK
        st = 0 if chk == "" else (1 if chk in (tp.N_OK, tp.N_OFF) else 2)
        nlook += st == 2
        o[(SE, f"D{r}")] = chk; o[(SE, f"E{r}")] = st
        if isdate(dte): holdates.add(dte)
    # ---- time off rows
    rows = []
    for i in range(tp.T1 - tp.T0 + 1):
        a, b, c, d, e, f = get(data["off"], i, 6)
        if isdate(c): last = d if isdate(d) else c
        else: last = None
        if not isdate(c) or last < c or last < ys or c > ye: state = 0
        else: state = 1 if (not empty(e) and same(e, "Yes")) else 2
        rows.append(dict(a=a, b=b, c=c, d=d, e=e, last=last, state=state))
    # ---- every day of the year, from the calendar
    days = []
    for i in range(366):
        d = ys + dt.timedelta(days=i)
        if d > ye: days.append(None); continue
        wk = week[d.weekday()]
        nev = wk and d in holdates
        can = wk and not nev
        full = sum(1 for x in rows if x["state"] == 2 and x["c"] <= d <= x["last"]) if can else 0
        half = sum(1 for x in rows if x["state"] == 1 and x["c"] <= d <= x["last"]) if can else 0
        off = 1 if full else (0.5 if half else 0)
        taken = off if d < now else 0
        code = "w" if not wk else ("H" if nev else (("T" if d < now else "P") if off else ""))
        days.append(dict(d=d, m=(d.year - ys.year) * 12 + d.month - ys.month + 1, wk=int(wk), nev=int(nev), can=int(can), full=full, half=half, off=off, taken=taken,
                         come=off - taken, code=code, worked=int(can) - off))
    for i, x in enumerate(days):
        r = tp.D0 + i
        vals = ("", 0, 0, 0, 0, 0, 0, 0, 0, 0, "", 0) if x is None else (x["d"], x["m"], x["wk"], x["nev"], x["can"], x["full"], x["half"], x["off"], x["taken"], x["come"], x["code"], x["worked"])
        for c, v in enumerate(vals, start=1): o[(DY, f"{L(c)}{r}")] = v
    live = [x for x in days if x]
    byday = {x["d"]: x for x in live}
    WK = sum(x["wk"] for x in live); PH = sum(x["nev"] for x in live); TOFF = sum(x["off"] for x in live); LEFT = WK - PH - TOFF
    TAKEN = sum(x["taken"] for x in live); COME = sum(x["come"] for x in live)
    goal = max(N(S["goal"]), 0)
    dayv = r2(goal / LEFT) if LEFT > 0 and goal > 0 else 0
    dayp = r2(goal / WK) if WK > 0 and LEFT > 0 and goal > 0 else 0
    lift = WK / LEFT - 1 if LEFT > 0 and WK > 0 else 0
    share = (PH + TOFF) / WK if WK > 0 and LEFT > 0 else 0
    hours = N(S["hours"])
    hourv = r2(dayv / hours) if hours > 0 and dayv > 0 else 0
    cm = 0 if now < ys else (12 if now > ye else (now.year - ys.year) * 12 + now.month - ys.month + 1)
    start = N(S["start"])
    kinds = [S["kinds"][i] if i < len(S["kinds"]) else None for i in range(tp.NK)]
    # ---- time off tab
    keys = []; allg = 0; bykind = [0] * (tp.NK + 1); tlook = tok = 0
    for i, x in enumerate(rows):
        r = tp.T0 + i; c, last, state = x["c"], x["last"], x["state"]
        g = 0
        if state:
            dd = c
            while dd <= last:
                if dd in byday: g += byday[dd]["can"]
                dd += ONE
            g = g * state / 2
        h = (last - c).days + 1 if state else 0
        when = "" if not state else ("Taken" if last < now else ("Now" if c <= now else (c - now).days))
        n = sum(1 for y in rows if y["state"] > 0 and y["c"] <= last and y["last"] >= c) if state else 0
        if all(empty(x[k]) for k in "abcde"): chk = ""
        elif not isdate(c): chk = tp.K_FIRST
        elif last < c: chk = tp.K_ORDER
        elif state == 0: chk = tp.K_OUT
        elif n > 1: chk = tp.K_OVER
        elif g == 0: chk = tp.K_NONE
        elif c < ys or last > ye: chk = tp.K_PART
        else: chk = tp.K_OK
        key = (c - EPOCH).days + r / 100000 if state and last >= now else ""
        kno = 0
        if not empty(x["b"]):
            for j, kn in enumerate(kinds):
                if not empty(kn) and same(x["b"], kn): kno = j + 1; break
        rc = 0 if chk == "" else (1 if chk.startswith("Counted") else 2)
        tlook += rc == 2; tok += rc == 1
        allg += g; bykind[kno] += g
        if key != "": keys.append((key, x, g, when))
        for col, v in zip("GHIJKLMNOPQ", (g, h, r2(g * dayp), when, chk, last if last else "", state, n, key, kno, rc)): o[(TO, f"{col}{r}")] = v
    # ---- year
    months = [addm(ys, k) for k in range(12)]
    mt = []
    for k, m0 in enumerate(months):
        r = 6 + k; o[(YR, f"A{r}")] = m0
        for dn in range(1, 32):
            d = m0 + dt.timedelta(days=dn - 1)
            o[(YR, f"{L(1 + dn)}{r}")] = byday[d]["code"] if d.month == m0.month else "/"
        inm = [x for x in live if x["m"] == k + 1]
        a, b, c = sum(x["wk"] for x in inm), sum(x["nev"] for x in inm), sum(x["off"] for x in inm)
        mt.append((a, b, c, a - b - c))
        for col, v in zip(("AG", "AH", "AI", "AJ", "AK"), (a, b, c, a - b - c, tp.MONTHS[m0.month - 1])): o[(YR, f"{col}{r}")] = v
    for j, col in enumerate(("AG", "AH", "AI", "AJ")): o[(YR, f"{col}18")] = sum(m[j] for m in mt)
    # ---- fund
    fund = [get(data["fund"], k, 2) for k in range(12)]
    cin = cout = ain = aout = 0; plan = []; actual = []; tin = tout = 0
    for k in range(12):
        r = 6 + k; worked, away = mt[k][3], mt[k][1] + mt[k][2]
        pin = r2(worked * dayv * share); pout = r2(away * dayp)
        cin += pin; cout += pout; tin += pin; tout += pout
        pb = r2(start + cin - cout); plan.append(pb)
        ain += N(fund[k][0]); aout += N(fund[k][1])
        ab = r2(start + ain - aout) if k + 1 <= cm else ""
        actual.append(ab)
        for col, v in zip("ABCDEFIJ", (months[k], worked, away, pin, pout, pb, ab, r2(ab - pb) if ab != "" else "")): o[(FU, f"{col}{r}")] = v
    for col, v in zip("BCDEGH", (LEFT, PH + TOFF, tin, tout, ain, aout)): o[(FU, f"{col}18")] = v
    bal = start if cm == 0 else actual[cm - 1]
    planbal = start if cm == 0 else plan[cm - 1]
    low = min(plan)
    upnev = sum(1 for x in live if x["nev"] and x["d"] >= now)
    need = r2((COME + upnev) * dayp)
    for r, v in zip(range(6, 22), (WK, PH, TOFF, LEFT, goal, dayv, dayp, lift, share, hourv, cm, bal, planbal, low, need, start)): o[(FU, f"M{r}")] = v
    # ---- dashboard
    name, cur = S["name"], S["currency"]
    o[(DB, "B3")] = ("" if empty(name) else f"{name}   |   ") + ("" if empty(cur) else f"Amounts in {cur}   |   ") + f"Year planned: {mname(ys)} to {mname(ye)}"
    want = N(S["want"])
    o[(DB, "B6")] = TOFF; o[(DB, "B7")] = f"Days off you want: {g15(want)}" if want > 0 else f"Never work days on top: {g15(PH)}"
    o[(DB, "E6")] = TAKEN; o[(DB, "E7")] = f"Still to come: {g15(COME)}"
    o[(DB, "H6")] = dayv; o[(DB, "H7")] = f"With no time off: {q(dayp)}" if dayv > 0 else "Set an income goal on the Settings tab"
    o[(DB, "K6")] = bal
    o[(DB, "K7")] = f"Plan for the year end: {q(plan[11])}" if dayv <= 0 or cm == 0 else (f"Ahead of the plan by {q(bal - planbal)}" if bal >= planbal else f"Behind the plan by {q(planbal - bal)}")
    wkn = sum(week)
    yv = [WK, PH, TOFF, LEFT, float(rnd((PH + TOFF) / wkn, 1)) if wkn > 0 else "", TAKEN, COME, goal, dayv, dayp, lift, hourv if hourv > 0 else "", share, need]
    for i, v in enumerate(yv): o[(DB, f"M{10 + i}")] = v
    keys.sort(key=lambda t: t[0])
    for k in range(tp.NNEXT):
        r = 28 + k
        if k < len(keys):
            _, x, g, when = keys[k]
            vals = ("" if empty(x["a"]) else str(x["a"]), "" if empty(x["b"]) else str(x["b"]), x["c"], x["last"], g, when)
        else: vals = ("",) * 6
        for col, v in zip("BDEFGH", vals): o[(DB, f"{col}{r}")] = v
    for i in range(tp.NK):
        r = 28 + i; kn = "" if empty(kinds[i]) else str(kinds[i])
        o[(DB, f"J{r}")] = kn; o[(DB, f"L{r}")] = "" if kn == "" else bykind[i + 1]
        o[(DB, f"M{r}")] = "" if kn == "" or allg == 0 else bykind[i + 1] / allg
    r = 28 + tp.NK; o[(DB, f"L{r}")] = bykind[0]; o[(DB, f"M{r}")] = "" if allg == 0 else bykind[0] / allg
    lowm = months[plan.index(low)]
    p1 = lambda x: g15(rnd(x * 100, 1))
    H = tp.HC0
    o[(DB, f"B{H}")] = ("Time off: your working week is empty. Choose Yes for the days you work on the Settings tab." if WK == 0 else
                        "Time off: nothing planned yet. Add your first break on the Time Off tab." if TOFF == 0 and PH == 0 else
                        f"Time off: {g15(TOFF)} working days off in this year. Taken: {g15(TAKEN)}. Still to come: {g15(COME)}. Never work days on top: {g15(PH)}.")
    o[(DB, f"B{H + 1}")] = ("Your target: none set. Type the days off you want on the Settings tab to see how your plan compares." if want <= 0 else
                            f"Your target: you have planned {g15(TOFF)} of the {g15(want)} days off you want. Target met." if TOFF >= want else
                            f"Your target: you have planned {g15(TOFF)} of the {g15(want)} days off you want. Days still to plan: {g15(want - TOFF)}.")
    o[(DB, f"B{H + 2}")] = ("Rates: set an income goal on the Settings tab to see what each working day must bring in." if goal <= 0 else
                            "Rates: no working days are left in this plan. Check your working week on the Settings tab." if LEFT <= 0 else
                            f"Rates: to reach {q(goal)} in {g15(LEFT)} working days, each one must bring in {q(dayv)}. That is {p1(lift)}% more than with no time off.")
    o[(DB, f"B{H + 3}")] = ("Set aside: no plan yet. It needs an income goal and at least one working day." if goal <= 0 or LEFT <= 0 else
                            f"Set aside: {p1(share)}% of every payment. Over the year that moves {q(tin)} into the fund and pays for {g15(PH + TOFF)} days away from work.")
    o[(DB, f"B{H + 4}")] = (f"Fund: it holds {q(bal)}. The comparison with the plan starts in the first month of your year, once there is a plan." if dayv <= 0 or cm == 0 else
                            f"Fund: it holds {q(bal)}. That is {q(bal - planbal)} ahead of the plan for this month end." if bal >= planbal else
                            f"Fund: it holds {q(bal)}. That is {q(planbal - bal)} behind the plan for this month end. See the Fund tab.")
    o[(DB, f"B{H + 5}")] = ("Lowest point: no plan yet." if dayv <= 0 else
                            f"Lowest point: if you follow the plan, the fund falls {q(-low)} below zero in {mname(lowm)}. Start the year with more, or move a break later." if low < 0 else
                            f"Lowest point: the plan never runs dry. Its lowest month end is {q(low)} in {mname(lowm)}.")
    o[(DB, f"B{H + 6}")] = (f"Time Off tab: rows that need a look: {tlook}. See the Check column." if tlook > 0 else f"Time Off tab: every row you typed is counted. Rows counted: {tok}.")
    o[(DB, f"B{H + 7}")] = (f"Never work days: rows that need a look: {nlook}. See the list on the Settings tab." if nlook > 0 else f"Never work days: {g15(PH)} fall on your working days and are counted.")
    return o

def norm(v):
    if isinstance(v, dt.datetime): return v.date() if (v.hour, v.minute, v.second) == (0, 0, 0) else v
    return v
def agree(exp, act):
    act = norm(act)
    if empty(exp): return empty(act)
    if isdate(exp): return isdate(act) and act == exp
    if num(exp):
        if isdate(act): return False
        if isinstance(act, bool) or not num(act): return False
        return abs(act - exp) <= 1e-6 * max(1, abs(exp))
    return isinstance(act, str) and act == exp

def check(path, data, tag, quiet=False):
    exp = model(data)
    wbf = load_workbook(path); wbv = load_workbook(path, data_only=True)
    bad = 0; seen = set()
    for ws in wbf:
        wv = wbv[ws.title]
        for row in ws.iter_rows():
            for c in row:
                v = c.value
                if isinstance(v, str):
                    if any(ord(ch) > 126 for ch in v):
                        bad += 1
                        if not quiet: print("NON ASCII", tag, ws.title, c.coordinate)
                if not (isinstance(v, str) and v.startswith("=")): continue
                k = (ws.title, c.coordinate); act = wv[c.coordinate].value
                if isinstance(act, str) and (act.startswith("#") or act.startswith("Err:")):
                    bad += 1
                    if not quiet: print("ERROR VALUE", tag, k, act)
                    continue
                if k not in exp:
                    bad += 1
                    if not quiet: print("NO CHECK", tag, k)
                    continue
                seen.add(k)
                if not quiet: CHECKS[0] += 1
                if not agree(exp[k], act):
                    bad += 1
                    if not quiet and bad < 40: print("MISMATCH", tag, k, "expected", repr(exp[k]), "got", repr(norm(act)))
    for k in exp:
        if k not in seen:
            bad += 1
            if not quiet: print("MODEL VALUE WITH NO FORMULA", tag, k)
    if not quiet: FAIL[0] += bad
    return bad

class LCG:
    def __init__(s, seed): s.x = seed
    def n(s, k): s.x = (s.x * 1103515245 + 12345) % 2147483648; return (s.x >> 8) % k

def stress(report, first, seed, rows=40, nhol=14):
    g = LCG(seed)
    ys = D(first.year, first.month, 1) if first else D((report or TODAY).year, 1, 1)
    pick = lambda span=430, back=30: ys + dt.timedelta(days=g.n(span) - back)
    week = [["Yes", "Yes", "Yes", None, "yes", "No"][g.n(6)] for _ in range(7)]
    kinds = [["Holiday", "Rest", "Family", "Sick", None, "rest", "Study leave"][g.n(7)] for _ in range(6)]
    S = dict(name=[None, "Studio %d" % seed][g.n(2)], currency=[None, "EUR", "SAR"][g.n(3)], report=report, first=first, week=week,
             hours=[None, 0, 4.5, 6, "five"][g.n(5)], goal=[None, 0, 48000, 91234.56, -100, "lots", 120000][g.n(7)], start=[None, 0, 2500, 99.99, "none"][g.n(5)],
             want=[None, 0, 20, 33.5, 400][g.n(5)], kinds=kinds)
    hol = []
    for i in range(nhol):
        t = g.n(8)
        d = pick() if t else [None, "tbc"][g.n(2)]
        if t == 7 and hol and isdate(hol[-1][1]): d = hol[-1][1]
        hol.append((None if g.n(5) == 0 else "Day %d" % i, d))
    off = []
    for i in range(rows):
        t = g.n(12)
        c = pick()
        d = [None, c, c + dt.timedelta(days=g.n(4)), c + dt.timedelta(days=g.n(25)), c + dt.timedelta(days=g.n(4))][g.n(5)]
        if t == 0: c = [None, "soon"][g.n(2)]
        if t == 1: d = c - dt.timedelta(days=1 + g.n(5))
        if t == 2: d = "later"
        if t == 3: off.append((None, None, None, None, None, "only a note" if g.n(2) else None)); continue
        kind = ["Holiday", "Rest", "family", "Sick", None, "Something else", "Study leave", "REST"][g.n(8)]
        off.append(("Break %d" % i if g.n(6) else None, kind, c, d, [None, None, "Yes", "yes", "No"][g.n(5)], None))
    fund = [([None, g.n(200000) / 100, 0, "x"][g.n(4)], [None, g.n(150000) / 100, 0, 500][g.n(4)]) for _ in range(12)]
    return dict(settings=S, holidays=hol, off=off, fund=fund)

def sets_():
    sets = {}
    sets["sample"] = tp.sample(); sets["blank"] = tp.blank()
    s = tp.sample(); s["settings"]["report"] = None; sets["today"] = s
    s = tp.sample(); s["settings"].update(report=None, first=None); sets["noyear"] = s
    s = tp.sample(); s["settings"]["report"] = D(2028, 3, 1); sets["past"] = s
    s = tp.sample(); s["settings"]["report"] = D(2026, 6, 1); sets["before"] = s
    s = tp.sample(); s["settings"]["report"] = D(2027, 1, 1); sets["firstday"] = s
    s = tp.sample(); s["settings"]["report"] = D(2027, 12, 31); sets["lastday"] = s
    s = tp.sample(); s["settings"].update(first=D(2027, 4, 18), report=D(2027, 9, 20)); sets["fiscal"] = s
    s = tp.sample(); s["settings"].update(first=D(2028, 1, 10), report=D(2028, 2, 29)); s["off"] = [(a, b, c.replace(year=2028), d.replace(year=2028) if d else None, e, f) for a, b, c, d, e, f in s["off"]]; sets["leap"] = s
    s = tp.sample(); s["off"] = []; sets["nooff"] = s
    s = tp.sample(); s["off"] = []; s["holidays"] = []; sets["nothing"] = s
    s = tp.sample(); s["settings"]["goal"] = None; sets["nogoal"] = s
    s = tp.sample(); s["settings"]["week"] = [None] * 7; sets["noweek"] = s
    s = tp.sample(); s["settings"]["week"] = ["Yes"] * 7; s["settings"]["want"] = 12; sets["sevenday"] = s
    s = tp.sample(); s["off"] = [("Everything", "Holiday", D(2026, 12, 1), D(2028, 2, 1), None, None)]; sets["alloff"] = s
    s = tp.sample(); s["off"].insert(0, ("Early trip", "Holiday", D(2027, 1, 4), D(2027, 2, 26), None, None)); s["settings"]["start"] = None; sets["dip"] = s
    s = tp.sample(); s["fund"] = [(100, 900)] * 12; sets["behind"] = s
    s = tp.sample(); s["off"] += [("Overlap", "Rest", D(2027, 7, 30), D(2027, 8, 10), "Yes", None), ("Weekend only", None, D(2027, 6, 5), D(2027, 6, 6), None, None),
                                  ("Before the year", "Sick", D(2026, 12, 28), D(2027, 1, 5), None, None), ("After", "Sick", D(2028, 1, 3), None, None, None),
                                  ("No date", "Sick", None, None, None, None), (None, None, None, None, None, "note only"), ("Backwards", "Rest", D(2027, 6, 10), D(2027, 6, 8), None, None),
                                  ("Text", "Rest", "next week", None, None, None), ("Half over full", "Family", D(2027, 12, 22), D(2027, 12, 23), "Yes", None)]; sets["odd"] = s
    sets["full1"] = stress(D(2027, 8, 15), D(2027, 1, 1), 7)
    sets["full2"] = stress(D(2028, 2, 28), D(2027, 7, 1), 9, rows=60, nhol=24)
    sets["full3"] = stress(None, None, 10)
    sets["full4"] = stress(D(2027, 12, 31), D(2027, 1, 31), 13, rows=25)
    sets["full5"] = stress(D(2028, 1, 1), D(2028, 1, 1), 21, rows=60, nhol=24)
    sets["full6"] = stress(D(2028, 2, 29), D(2027, 3, 1), 34)
    sets["full7"] = stress(D(2026, 5, 31), D(2025, 6, 1), 47, rows=55)
    sets["full8"] = stress(D(2029, 5, 31), D(2028, 12, 1), 58, rows=12, nhol=5)
    sets["full9"] = stress(D(2027, 3, 3), D(2027, 2, 1), 63, rows=60, nhol=20)
    sets["full10"] = stress(D(2030, 1, 1), D(2027, 10, 1), 77, rows=30)
    s = tp.blank(); s["off"] = [("One day", None, TODAY, None, None, None)]; sets["tiny"] = s
    return sets

def mutations(d):
    def sw(x, i, j, v): t = list(x["off"][i]); t[j] = v; x["off"][i] = tuple(t)
    def m1(x): sw(x, 5, 3, D(2027, 8, 9))
    def m2(x): sw(x, 2, 2, D(2027, 3, 30))
    def m3(x): sw(x, 3, 4, None)
    def m4(x): sw(x, 0, 4, "Yes")
    def m5(x): sw(x, 6, 1, "Rest")
    def m6(x): x["settings"]["goal"] += 12
    def m7(x): x["settings"]["start"] += 1
    def m8(x): x["settings"]["want"] = 41
    def m9(x): x["settings"]["hours"] = 6
    def m10(x): x["settings"]["report"] = D(2027, 4, 22)
    def m11(x): x["settings"]["week"][5] = "Yes"
    def m12(x): x["settings"]["week"][0] = None
    def m13(x): x["holidays"][1] = ("Spring bank holiday", D(2027, 5, 4))
    def m14(x): x["holidays"].append(("Extra", D(2027, 6, 16)))
    def m15(x): x["holidays"][4] = ("Town festival", D(2027, 11, 5))
    def m16(x): x["fund"][1] = (1100, 551)
    def m17(x): x["fund"][3] = (600.01, 1100)
    def m18(x): x["settings"]["first"] = D(2027, 2, 1)
    def m19(x): x["settings"]["kinds"][1] = "Recovery"
    def m20(x): x["off"].append(("New", "Rest", D(2027, 6, 18), None, None, None))
    def m21(x): x["off"].append(("Dup", "Rest", D(2027, 7, 20), None, None, None))
    def m22(x): x["settings"]["name"] = "Another Studio"
    def m23(x): sw(x, 9, 2, D(2027, 12, 21))
    def m24(x): x["holidays"][7] = ("Studio closed for the year end", D(2027, 12, 30))
    out = []
    for f in (m1, m2, m3, m4, m5, m6, m7, m8, m9, m10, m11, m12, m13, m14, m15, m16, m17, m18, m19, m20, m21, m22, m23, m24):
        x = copy.deepcopy(d); f(x)
        out.append((f.__name__, x, model(x) != model(d)))
    return out

def main():
    os.makedirs("vt/recalc", exist_ok=True)
    sets = sets_()
    paths = [tp.build(f"vt/{k}.xlsx", data=d) for k, d in sets.items()]
    subprocess.run(["soffice", "--headless", "--convert-to", "xlsx", "--outdir", "vt/recalc"] + paths, check=True, capture_output=True)
    for k, d in sets.items():
        b = check(f"vt/recalc/{k}.xlsx", d, k)
        print(f"  {k}: {'ok' if b == 0 else str(b) + ' FAILED'}")
    print("TOTAL CHECKS", CHECKS[0]); print("FAILURES", FAIL[0])
    if len(sys.argv) > 1 and sys.argv[1] == "mutate":
        missed = same_data = 0
        for name, x, changed in mutations(sets["sample"]):
            bad = check("vt/recalc/sample.xlsx", x, name, quiet=True)
            print(f"  mutation {name}: {bad} mismatches reported" + ("" if changed else "  (THE CHANGE DID NOT ALTER THE MODEL)"))
            if bad == 0: missed += 1
            if not changed: same_data += 1
        print("MUTATIONS NOT NOTICED", missed); print("MUTATIONS THAT CHANGED NOTHING", same_data)

if __name__ == "__main__": main()
