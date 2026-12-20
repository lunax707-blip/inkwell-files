# Checks LibreOffice recalculated copies of the Freelance Savings Runway Calculator against plain Python arithmetic.
# Usage: python3 verify_runway_calculator.py     builds sample, blank and stress files in ./vt, recalculates, checks. Must print FAILURES 0.
# Every formula cell in the workbook must have an expected value in model(); a formula with none counts as a failure.
# The months covered are worked out twice here: from the running balances the sheet uses, and by a plain month by month walk.
import sys, os, subprocess, datetime as dt
from decimal import Decimal, ROUND_HALF_UP, ROUND_CEILING
from openpyxl import load_workbook
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import runway_calculator as rc
D = dt.date
FAIL = [0]; CHECKS = [0]
TODAY = dt.date.today()

def rnd(x, places=0):                       # spreadsheets round the 15 digit value, so 255.89499999999998 counts as 255.895
    return Decimal("%.15g" % float(x)).quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)
def q(x):                                   # FIXED(ROUND(x,0)+0,0)
    s = "{:,}".format(rnd(x, 0))
    return "0" if s == "-0" else s
def dec(v):
    s = format(v, "f")
    if "." in s: s = s.rstrip("0").rstrip(".")
    return "0" if s in ("", "-0", "-") else s
def p1(x): return dec(rnd(x * 100, 1)) + "%"          # ROUND(x*100,1)&"%"
def m1(x): return dec(rnd(x, 1))                       # ROUND(x,1)&""
def num(v): return isinstance(v, (int, float)) and not isinstance(v, bool)
def isdate(v): return isinstance(v, dt.date)
def same(a, b): return isinstance(a, str) and isinstance(b, str) and a.casefold() == b.casefold()
def get(seq, i, n): return seq[i] if i < len(seq) else (None,) * n
def N(v): return v if num(v) else 0
def r2(x): return float(rnd(x, 2))
def addm(d, k):
    m = d.month - 1 + k
    return D(d.year + m // 12, m % 12 + 1, 1)
def roundup(x):
    n_ = Decimal("%.15g" % float(x)).quantize(Decimal("0.000001"), rounding=ROUND_HALF_UP)
    return int(n_.to_integral_value(rounding=ROUND_CEILING))

def model(data):
    S, o = data["settings"], {}
    SE, AC, CO, RW, GO, LG, DB = "Settings", "Accounts", "Costs", "Runway", "Goal", "Log", "Dashboard"
    now = S["report"] if isdate(S["report"]) else TODAY
    first = D(now.year, now.month, 1)
    gm = max(N(S["months"]), 0); basis = 2 if same(S["basis"], rc.LEAN_M) else 1; save = max(N(S["save"]), 0)
    warn = max(S["warn"], 0) if num(S["warn"]) else 3
    # ---- accounts
    counted = 0; allbal = 0; ncount = 0
    for i in range(rc.A1 - rc.A0 + 1):
        r = rc.A0 + i; x = get(data["accounts"], i, 5)
        flag = 1 if (num(x[2]) and not same(x[3], "No")) else 0
        amt = x[2] if flag else 0
        o[(AC, f"F{r}")] = flag; o[(AC, f"G{r}")] = amt
        counted += amt; ncount += flag; allbal += N(x[2])
    start = r2(counted)
    o[(AC, "J6")] = start; o[(AC, "J7")] = r2(allbal - start); o[(AC, "J8")] = r2(allbal); o[(AC, "J9")] = ncount
    # ---- costs
    tot = {(1, "n"): 0, (2, "n"): 0, (1, "l"): 0, (2, "l"): 0}; listed = 0
    for i in range(rc.C1 - rc.C0 + 1):
        r = rc.C0 + i; x = get(data["costs"], i, 6)
        t = 0 if not num(x[2]) else (2 if same(x[1], rc.TYPES[1]) else 1)
        k = x[3] if (num(x[3]) and x[3] >= 1) else 1
        n_ = r2(x[2] / k) if t else ""
        l_ = r2((x[4] if num(x[4]) else x[2]) / k) if t else ""
        o[(CO, f"G{r}")] = t; o[(CO, f"H{r}")] = n_; o[(CO, f"I{r}")] = l_; o[(CO, f"J{r}")] = r2(n_ - l_) if t else ""
        if t: tot[(t, "n")] += n_; tot[(t, "l")] += l_; listed += 1
    m6, m7, m9, m10 = r2(tot[(1, "n")]), r2(tot[(2, "n")]), r2(tot[(1, "l")]), r2(tot[(2, "l")])
    normal = r2(m6 + m7); lean = r2(m9 + m10); cut = r2(normal - lean)
    for r, w in zip(range(6, 15), (m6, m7, normal, m9, m10, lean, cut, cut / normal if normal > 0 else 0, listed)): o[(CO, f"M{r}")] = w
    base = lean if basis == 2 else normal
    rn = max(start, 0) / normal if normal > 0 else 0
    rl = max(start, 0) / lean if lean > 0 else 0
    for r, w in zip(range(15, 27), (now, first, gm, basis, save, warn, start, normal, lean, base, rn, rl)): o[(SE, f"C{r}")] = w
    # ---- runway
    bal = [start] * 4; ok = [1] * 4; cov = [0] * 4; tinc = 0; tone = 0; plan = []; months = []
    walk = [start] * 4; walk_cov = [None] * 4
    for i in range(rc.NM):
        r = rc.R0 + i; x = get(data["plan"], i, 3); inc, one = N(x[0]), N(x[1])
        mdate = addm(first, i); months.append(mdate); o[(RW, f"C{r}")] = mdate
        for j, (use_inc, cost) in enumerate(((1, normal), (1, lean), (0, normal), (0, lean))):
            bal[j] = r2(bal[j] + (inc if use_inc else 0) - cost - one)
            ok[j] = 1 if (ok[j] == 1 and bal[j] >= 0) else 0
            cov[j] += ok[j]
            o[(RW, f"{'GHIJ'[j]}{r}")] = bal[j]; o[(RW, f"{'LMNO'[j]}{r}")] = ok[j]
            walk[j] = r2(walk[j] + (inc if use_inc else 0) - cost - one)        # second count: first month below zero
            if walk[j] < 0 and walk_cov[j] is None: walk_cov[j] = i
        plan.append(bal[0])
        o[(RW, f"K{r}")] = "" if (start == 0 and normal == 0) else ("Out of money" if bal[0] < 0 else ("Below your warning level" if bal[0] < warn * normal else "OK"))
        tinc += inc; tone += one
        if i == 5: after6 = list(bal)
        if i == 11: after12 = list(bal)
    for j in range(4):
        CHECKS[0] += 1
        if (rc.NM if walk_cov[j] is None else walk_cov[j]) != cov[j]: FAIL[0] += 1; print("  MONTHS COVERED DISAGREE", j, cov[j], walk_cov[j])
    low = min(plan); empty = start == 0 and normal == 0
    out_in = "" if empty else ("Not in these 24 months" if cov[0] >= rc.NM else months[cov[0]])
    for r, w in zip(range(6, 17), (start, normal, lean, r2(tinc), r2(tone), cov[0], cov[1], cov[2], cov[3], low, out_in)): o[(RW, f"R{r}")] = w
    # ---- goal
    goal = r2(gm * base); togo = max(r2(goal - start), 0); share = min(max(start, 0) / goal, 1) if goal > 0 else 0
    def months_at(x): return 0 if x <= 0 else (roundup(x / save) if save > 0 else "")
    n14 = months_at(togo); c15 = addm(D(now.year, now.month, 1), n14) if num(n14) else ""
    c17 = S["by"] if isdate(S["by"]) else ""
    c18 = max((c17.year - now.year) * 12 + c17.month - now.month, 0) if c17 != "" else ""
    c19 = "" if c18 == "" else (0 if togo <= 0 else (r2(togo / c18) if c18 > 0 else togo))
    for r, w in zip(range(6, 20), (gm, base, goal, start, togo, share, None, save, n14, c15, None, c17, c18, c19)):
        if w is not None: o[(GO, f"C{r}")] = w
    for i in range(7):
        r = rc.G0 + i; amt = r2(rc.MILES[i] * base) if i < 6 else goal
        o[(GO, f"C{r}")] = amt; o[(GO, f"D{r}")] = "" if amt <= 0 else ("Reached" if start >= amt else "Not yet")
        e = max(r2(amt - start), 0); o[(GO, f"E{r}")] = e; o[(GO, f"F{r}")] = months_at(e)
    # ---- log
    vals = []; prev = "header"
    for i in range(rc.K1 - rc.K0 + 1):
        r = rc.K0 + i; x = get(data["log"], i, 3); b = x[1]
        o[(LG, f"D{r}")] = r2(b - prev) if (num(b) and num(prev)) else ""
        o[(LG, f"E{r}")] = b / normal if (num(b) and normal > 0) else ""
        o[(LG, f"F{r}")] = r if num(b) else 0
        if num(b): vals.append((b, x[0]))
        prev = b
    nlog = len(vals)
    lfirst = vals[0][0] if nlog else ""; llast = vals[-1][0] if nlog else ""; lchange = r2(llast - lfirst) if nlog else ""
    for r, w in zip(range(6, 13), (nlog, lfirst, llast, lchange, max(v[0] for v in vals) if nlog else "", (vals[-1][1] if isdate(vals[-1][1]) else "") if nlog else "", start)): o[(LG, f"I{r}")] = w
    # ---- dashboard
    nm = S["name"] or ""
    o[(DB, "B3")] = ("" if nm == "" else nm + "   |   ") + "Amounts in " + (S["currency"] or "")
    o[(DB, "B6")] = rn; o[(DB, "B7")] = f"On lean spending: {m1(rl)} months"
    o[(DB, "E6")] = start; o[(DB, "E7")] = f"Accounts counted: {ncount}"
    o[(DB, "H6")] = normal; o[(DB, "H7")] = f"A lean month: {q(lean)}"
    o[(DB, "K6")] = share; o[(DB, "K7")] = f"Goal: {q(goal)}" if goal > 0 else "Set your goal on the Settings tab"
    for k in range(4):
        r = 11 + k
        o[(DB, f"K{r}")] = "" if empty else ("24 or more" if cov[k] >= rc.NM else cov[k]); o[(DB, f"L{r}")] = after6[k]; o[(DB, f"M{r}")] = after12[k]
    for i, w in enumerate((gm, goal, togo, save, n14, c19, out_in)): o[(DB, f"L{17 + i}")] = w
    nodata = normal <= 0 or start <= 0
    if normal <= 0: s = "Runway: add your monthly costs on the Costs tab to see how long your savings last."
    elif start <= 0: s = "Runway: add your balances on the Accounts tab to see how long your savings last."
    else: s = f"Runway: with no income at all, your savings cover {m1(rn)} months of normal spending, or {m1(rl)} months of lean spending."
    o[(DB, "B27")] = s
    if nodata: s = "Warning level: not checked yet."
    elif rn < warn: s = f"Warning level: you are below the {m1(warn)} months you set. Time to line up work or switch to lean spending."
    else: s = f"Warning level: you are above the {m1(warn)} months you set."
    o[(DB, "B28")] = s
    if nodata: s = "Plan: not worked out yet."
    elif cov[0] >= rc.NM: s = f"Plan: with the income you count on, your money lasts the full 24 months. Lowest point: {q(low)}."
    else: s = f"Plan: with the income you count on, your money runs out in {rc.MONTHS[out_in.month - 1]} {out_in.year}. Months covered: {cov[0]}."
    o[(DB, "B29")] = s
    if normal <= 0: s = "Going lean: not worked out yet."
    elif cut <= 0.005: s = "Going lean: no lean amounts typed yet. Add them on the Costs tab to see what cutting back would buy you."
    else: s = f"Going lean: a lean month costs {q(cut)} less than a normal one. With no income that adds {m1(rl - rn)} months."
    o[(DB, "B30")] = s
    if goal <= 0: s = "Goal: not set yet. Type the months of costs you want saved on the Settings tab."
    elif togo <= 0: s = f"Goal: reached. You hold {m1(gm)} months of costs or more."
    else: s = f"Goal: {m1(gm)} months of costs is {q(goal)}. You have {p1(share)} of it, with {q(togo)} still to save."
    o[(DB, "B31")] = s
    if goal <= 0: s = "Saving: set a goal first."
    elif togo <= 0: s = "Saving: nothing more is needed for the goal."
    elif save <= 0: s = "Saving: type what you can save each month on the Settings tab to see when you get there."
    else: s = f"Saving: at {q(save)} a month you reach the goal in {n14} months."
    o[(DB, "B32")] = s
    o[(DB, "B33")] = "Check ins: none yet. Once a month, type your savings on the Log tab." if nlog == 0 else f"Check ins: {nlog} logged. Since the first one your savings changed by {q(lchange)}."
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

def stress_full(now, fixed=True, seed=7, basis=rc.LEAN_M, rich=1):
    g = LCG(seed); s = rc.sample()
    s["settings"].update(name="Stress Studio", currency="EUR", report=now if fixed else None, months=[4.5, 12, 0.5][seed % 3], basis=basis,
                         save=g.n(90000) / 100 + 1, by=now + dt.timedelta(days=g.n(900) - 100), warn=[2, 0, 7.5][seed % 3])
    s["accounts"] = [("Account %d" % i, rc.KINDS[g.n(6)], (g.n(3000000) / 100 - 4000) * rich if g.n(8) else None, ["Yes", "No", None, "no", "yes"][g.n(5)], None) for i in range(12)]
    s["costs"] = [("Cost %d" % i, [rc.TYPES[0], rc.TYPES[1], None, "business"][g.n(4)], g.n(200000) / 100 if g.n(12) else None, [None, 1, 3, 12, 6, 0, 2.5][g.n(7)],
                   [None, 0, g.n(90000) / 100][g.n(3)], None) for i in range(40)]
    s["plan"] = [(g.n(900000) / 100 if g.n(3) else None, g.n(300000) / 100 if g.n(4) == 0 else None, None) for i in range(24)]
    s["log"] = [(now - dt.timedelta(days=30 * (36 - i)), g.n(5000000) / 100 - 2000, None) for i in range(36)]
    return s

def stress_odd():
    s = rc.sample(); S = s["settings"]
    S.update(name=None, currency=None, report=D(2027, 11, 30), months="six", basis="lean month", save=-50, by="soon", warn=-2)
    s["accounts"] = [("Text balance", None, "a lot", "Yes", None), ("Overdraft", rc.KINDS[1], -900, None, None), ("Zero", None, 0, "Yes", None),
                     ("Not counted", None, 5000, "NO", None), ("Odd choice", None, 1200.555, "Maybe", None), (None, None, None, "Yes", None)]
    s["costs"] = [("Text amount", "Personal", "lots", None, None, None), ("Zero", "Personal", 0, None, None, None), ("Lean higher", "Business", 100, None, 150, None),
                  ("Every as text", "Personal", 300, "yearly", 30, None), ("Every below one", None, 120, 0.5, None, None), ("Thirds", "BUSINESS", 100, 3, 50, None),
                  ("Lean as text", "Personal", 80, 12, "none", None), (None, None, None, 12, 40, None)]
    s["plan"] = [("some", None, None), (500, "big", None), (None, 2000, None)] + [(None, None, None)] * 9 + [(100000, None, None)]
    s["log"] = [(None, 100, None), (D(2027, 1, 1), None, None), ("text", 300, None), (D(2027, 3, 1), "x", None), (D(2027, 4, 1), 250, None), (D(2027, 5, 1), 250, None)]
    return s

def main():
    os.makedirs("vt/recalc", exist_ok=True); sets = {}
    sets["sample"] = rc.sample(); sets["blank"] = rc.blank(); sets["odd"] = stress_odd()
    s = rc.sample(); s["settings"]["report"] = None; sets["today"] = s                                   # dates follow today's date
    s = rc.sample(); s["settings"].update(basis=rc.LEAN_M, months=3, save=None, by=None, warn=6); sets["reached"] = s          # goal reached, below the warning level
    s = rc.sample(); s["plan"] = [(4200, None, None)] * 24; s["costs"] = [c[:4] + (None, None) for c in s["costs"]]; sets["steady"] = s   # plan never runs out, no lean amounts
    s = rc.sample(); s["accounts"] = []; s["log"] = []; sets["nosavings"] = s
    s = rc.sample(); s["costs"] = []; s["settings"]["months"] = None; sets["nocosts"] = s
    s = rc.sample(); s["settings"]["by"] = D(2026, 12, 20); sets["duesoon"] = s                           # goal date in the report month
    sets["full"] = stress_full(D(2027, 6, 15))
    sets["fullnormal"] = stress_full(D(2026, 11, 30), seed=9, basis=rc.NORMAL_M, rich=40)
    sets["fulltoday"] = stress_full(TODAY, fixed=False, seed=10, rich=8)
    sets["fullpoor"] = stress_full(D(2028, 1, 31), seed=11, rich=0.2)
    s = rc.blank(); s["accounts"] = [("Only account", None, 800, None, None)]; sets["tiny"] = s
    paths = [rc.build(f"vt/{k}.xlsx", data=d) for k, d in sets.items()]
    subprocess.run(["soffice", "--headless", "--convert-to", "xlsx", "--outdir", "vt/recalc"] + paths, check=True, capture_output=True)
    for k, d in sets.items(): check(f"vt/recalc/{k}.xlsx", d, k)
    print("TOTAL CHECKS", CHECKS[0]); print("FAILURES", FAIL[0])

if __name__ == "__main__": main()
