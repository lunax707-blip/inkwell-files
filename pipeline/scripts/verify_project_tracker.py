# Checks a LibreOffice recalculated copy of the Project Profit Tracker against plain Python arithmetic.
# Usage: python3 verify_project_tracker.py            builds sample, blank and stress files in ./vt, recalculates, checks. Must print FAILURES 0.
import sys, os, subprocess, datetime as dt
from decimal import Decimal, ROUND_HALF_UP
from openpyxl import load_workbook
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import project_tracker as pt
D = dt.date
FAIL = [0]; CHECKS = [0]

def rnd(x, places=0):
    q = Decimal(1).scaleb(-places)
    return Decimal(repr(float(x))).quantize(q, rounding=ROUND_HALF_UP)
def t0(x): return "{:,}".format(rnd(x, 0))
def t1(x): return "{:.1f}".format(rnd(x, 1))
def pct(x): return "{}%".format(rnd(x * 100, 0))
def num(v): return isinstance(v, (int, float)) and not isinstance(v, bool)
def eq_name(a, b): return (a or "").casefold() == (b or "").casefold()

def model(data, today):
    S = data["settings"]; out = {}
    target = S["target"] or 0; weekly = S["weekly"] or 0
    report = S["report"] or today
    shift = 1 if S["weekstart"] == "Sunday" else 0
    wk = lambda d: d - dt.timedelta(days=(d.isoweekday() - 1 + shift) % 7)
    thisweek = wk(report)
    log = [r for r in data["log"]]
    hrs = lambda r: r[3] if num(r[3]) else 0
    H_all = sum(hrs(r) for r in log); H_no = sum(hrs(r) for r in log if r[4] == "No")
    proj = []
    for i, p in enumerate(data["projects"]):
        name, client, typ, status, start, due, fee, rate, est, costs = p
        row = pt.P0 + i
        if not name: proj.append(None); continue
        K = sum(hrs(r) for r in log if eq_name(r[1], name)); Lb = K - sum(hrs(r) for r in log if eq_name(r[1], name) and r[4] == "No")
        M = Lb * (rate or 0) if typ == "Hourly" else (fee or 0)
        N = M - (costs or 0)
        basis = max(K, est or 0) if (typ != "Hourly" and status != "Done") else K
        O = "" if basis == 0 else N / basis
        P = "" if (est or 0) <= 0 else K / est
        Q = "" if (typ == "Hourly" or status == "Done" or target <= 0) else N / target - K
        if status == "Done": R = "Finished"
        elif status == "Lead": R = "Lead"
        elif status == "On hold": R = "On hold"
        elif due is not None and due < report: R = "Overdue"
        elif typ != "Hourly" and (est or 0) > 0 and K > est: R = "Over estimate"
        elif O != "" and target > 0 and O < target: R = "Under target rate"
        else: R = "On track"
        cnt = typ == "Hourly" or status == "Done"
        Sv, Tv, Uv = (M, N, K) if cnt else (0, 0, 0)
        V = "" if (O == "" or K == 0) else O + row / 10000000
        W = M if (typ != "Hourly" and status not in ("Done", "Lead")) else 0
        proj.append(dict(row=row, name=name, client=client, status=status, K=K, L=Lb, M=M, N=N, O=O, P=P, Q=Q, R=R, S=Sv, T=Tv, U=Uv, V=V, W=W))
        for col, key in zip("KLMNOPQRSTUVW", "KLMNOPQRSTUVW"): out[("Projects", f"{col}{row}")] = proj[-1][key]
    named = [p for p in proj if p]
    tot = pt.P1 + 1
    out[("Projects", f"J{tot}")] = sum((p[9] or 0) for p in data["projects"])
    for col in "KLMN": out[("Projects", f"{col}{tot}")] = sum(p[col] for p in named)
    out[("Projects", f"G{tot}")] = sum((p[6] or 0) for p in data["projects"] if p[0]); out[("Projects", f"I{tot}")] = sum((p[8] or 0) for p in data["projects"] if p[0])
    # clients
    Ftot = 0; crow = []
    for i, (cn, note) in enumerate(data["clients"]):
        if not cn: crow.append(None); continue
        mine = [p for p in named if eq_name(p["client"], cn)]
        c = dict(row=pt.C0 + i, name=cn, B=len(mine), C=len(mine) - sum(1 for p in mine if p["status"] == "Done") - sum(1 for p in mine if p["status"] == "Lead"),
                 D=sum(p["K"] for p in mine), E=sum(p["L"] for p in mine), F=sum(p["S"] for p in mine), G=sum(p["T"] for p in mine), U=sum(p["U"] for p in mine))
        c["H"] = "" if c["U"] == 0 else c["G"] / c["U"]; crow.append(c); Ftot += c["F"]
    for c in crow:
        if not c: continue
        c["I"] = "" if Ftot == 0 else c["F"] / Ftot
        c["K"] = "" if c["H"] == "" else c["H"] + c["row"] / 10000000
        for col in "BCDEFGHIK": out[("Clients", f"{col}{c['row']}")] = c[col]
    ct = pt.C1 + 1
    for col in "BCDEFG": out[("Clients", f"{col}{ct}")] = sum(c[col] for c in crow if c)
    # time log
    nbad = 0
    for i, r in enumerate(log):
        row = pt.T0 + i
        if r[1]:
            m = [p for p in named if eq_name(p["name"], r[1])]
            g = (m[0]["client"] or "") if m else "Not on Projects tab"; nbad += 0 if m else 1
        else: g = ""
        out[("Time Log", f"G{row}")] = g
        out[("Time Log", f"H{row}")] = wk(r[0]) if isinstance(r[0], dt.date) else ""
    # time review
    weeks = []
    for i in range(12):
        a = thisweek - dt.timedelta(days=7 * (11 - i)); b = a + dt.timedelta(days=7)
        inw = [r for r in log if isinstance(r[0], dt.date) and a <= r[0] < b]
        B = sum(hrs(r) for r in inw); C = B - sum(hrs(r) for r in inw if r[4] == "No")
        w = dict(A=a, B=B, C=C, D=B - C, E="" if B == 0 else C / B, F="" if weekly <= 0 else C - weekly); weeks.append(w)
        for col in "ABCDEF": out[("Time Review", f"{col}{pt.W0 + i}")] = w[col]
    ws = pt.W0 + 12
    WB, WC, WD = sum(w["B"] for w in weeks), sum(w["C"] for w in weeks), sum(w["D"] for w in weeks)
    out[("Time Review", f"B{ws}")] = WB; out[("Time Review", f"C{ws}")] = WC; out[("Time Review", f"D{ws}")] = WD
    out[("Time Review", f"E{ws}")] = "" if WB == 0 else WC / WB
    out[("Time Review", f"F{ws}")] = "" if weekly <= 0 else sum(w["F"] for w in weeks)
    lo4, hi4 = thisweek - dt.timedelta(days=21), thisweek + dt.timedelta(days=7)
    in4 = lambda r: isinstance(r[0], dt.date) and lo4 <= r[0] < hi4
    sums = [0, 0, 0, 0]
    tasks = (S["tasks"] + [None] * 12)[:12]
    for i, tname in enumerate(tasks):
        row = pt.K0 + i
        if not tname:
            for col in "ABCDEF": out[("Time Review", f"{col}{row}")] = ""
            continue
        mine = [r for r in log if eq_name(r[2], tname)]
        B = sum(hrs(r) for r in mine); C = B - sum(hrs(r) for r in mine if r[4] == "No"); F = sum(hrs(r) for r in mine if in4(r))
        vals = dict(A=tname, B=B, C=C, D=B - C, E="" if H_all == 0 else B / H_all, F=F)
        for col in "ABCDEF": out[("Time Review", f"{col}{row}")] = vals[col]
        sums[0] += B; sums[1] += C; sums[2] += B - C; sums[3] += F
    ko, ka = pt.K0 + 12, pt.K0 + 13
    oB = H_all - sums[0]; oC = H_all - H_no - sums[1]; oF = sum(hrs(r) for r in log if in4(r)) - sums[3]
    out[("Time Review", f"B{ko}")] = oB; out[("Time Review", f"C{ko}")] = oC; out[("Time Review", f"D{ko}")] = oB - oC
    out[("Time Review", f"E{ko}")] = "" if H_all == 0 else oB / H_all; out[("Time Review", f"F{ko}")] = oF
    out[("Time Review", f"B{ka}")] = H_all; out[("Time Review", f"C{ka}")] = H_all - H_no; out[("Time Review", f"D{ka}")] = H_no
    out[("Time Review", f"E{ka}")] = "" if H_all == 0 else (H_all - H_no) / H_all; out[("Time Review", f"F{ka}")] = sum(hrs(r) for r in log if in4(r))
    # dashboard
    d = lambda cell, v: out.__setitem__(("Dashboard", cell), v)
    hb = H_all - H_no
    d("B3", ((S["name"] + "   |   ") if S["name"] else "") + "Amounts in " + (S["currency"] or "") + "   |   Target " + t0(target) + " an hour")
    d("B6", H_all); d("B7", "Time entries: %d" % sum(1 for r in log if num(r[3])))
    share = 0 if H_all == 0 else hb / H_all
    d("E6", share); d("E7", t1(hb) + " billable, " + t1(H_all - hb) + " not")
    earned = sum(p["S"] for p in named); d("H6", earned); d("H7", "Finished fixed fee work plus hourly work")
    den = H_all - sum(p["K"] for p in named) + sum(p["U"] for p in named)
    rate = 0 if den <= 0 else sum(p["T"] for p in named) / den
    d("K6", rate); d("K7", "Set a target rate on the Settings tab" if target <= 0 else ("At or above" if rate >= target else "Below") + " your target of " + t0(target))
    nopen = len(named) - sum(1 for p in named if p["status"] == "Done") - sum(1 for p in named if p["status"] == "Lead")
    d("B10", nopen); d("B11", "Fixed fees still in progress: " + t0(sum(p["W"] for p in named)))
    d("E10", weeks[11]["B"]); d("E11", t1(weeks[11]["C"]) + " billable" + ("" if weekly <= 0 else " of your " + t1(weekly) + " target"))
    nw = sum(1 for w in weeks if w["B"] > 0)
    d("H10", 0 if nw == 0 else WB / nw); d("H11", "No time logged in the last twelve weeks" if nw == 0 else "Billable " + t1(WC / nw) + " a week, weeks with time logged")
    ranked = [c for c in crow if c and c["K"] != ""]
    if ranked:
        best = max(ranked, key=lambda c: c["K"]); d("K10", best["name"]); d("K11", t0(best["H"]) + " an hour after costs")
    else: d("K10", "None yet"); d("K11", "Needs finished or hourly work")
    for i, w in enumerate(weeks):
        for col, key in zip("BCDEFG", "ABCDEF"): d(f"{col}{15 + i}", w[key])
    for col, key in zip("CDEFG", "BCDEF"): d(f"{col}27", out[("Time Review", f"{key}{ws}")])
    pv = sorted([p for p in named if p["V"] != ""], key=lambda p: p["V"])
    for n in range(5):
        r = 31 + n
        if n < len(pv):
            top = pv[-1 - n]; low = pv[n]
            d(f"B{r}", top["name"]); d(f"E{r}", top["K"]); d(f"F{r}", top["O"]); d(f"G{r}", "" if target <= 0 else top["O"] - target)
            d(f"I{r}", low["name"]); d(f"L{r}", low["K"]); d(f"M{r}", low["O"])
        else:
            for col in "BEFGILM": d(f"{col}{r}", "")
    nover = sum(1 for p in named if p["R"] == "Over estimate"); nlate = sum(1 for p in named if p["R"] == "Overdue"); nunder = sum(1 for p in named if p["R"] == "Under target rate")
    if target <= 0: l1 = "Rate: type your target hourly rate on the Settings tab to measure your projects against it."
    elif den <= 0: l1 = "Rate: log time on a finished or hourly project to see your real hourly rate."
    else: l1 = "Rate: every hour you worked earned " + t0(rate) + " after costs, against a target of " + t0(target) + ". " + ("You are on target." if rate >= target else "To close the gap, raise your quotes or cut the hours you cannot bill.")
    d("B38", l1)
    d("B39", "Time: nothing logged yet. Add your first row on the Time Log tab." if H_all == 0 else "Time: " + pct(share) + " of your hours were billable. Hours you could not charge to a client: " + t1(H_all - hb) + ".")
    d("B40", "Estimates: no open fixed fee project has gone past its hour estimate." if nover == 0 else "Estimates: open fixed fee projects past their hour estimate: %d. See the Health column on the Projects tab." % nover)
    d("B41", ("Deadlines: no open project is past its due date." if nlate == 0 else "Deadlines: open projects past their due date: %d." % nlate) + ("" if nunder == 0 else " Open projects on course to pay less than your target rate: %d." % nunder))
    d("B42", "Log: every time entry with a project matches the Projects tab." if nbad == 0 else "Log: time entries whose project is not on the Projects tab: %d. They count as general time until fixed." % nbad)
    return out

def check(path, data, label, today):
    wb = load_workbook(path, data_only=True); exp = model(data, today); bad = 0
    for (sheet, cell), want in exp.items():
        got = wb[sheet][cell].value; CHECKS[0] += 1
        if isinstance(got, dt.datetime): got = got.date()
        if got is None: got = ""
        ok = abs(got - want) < 1e-6 if (num(got) and num(want)) else got == want
        if not ok:
            bad += 1
            if bad <= 12: print("  MISMATCH", label, sheet, cell, "sheet:", repr(got), "python:", repr(want))
    errs = 0; nform = 0
    wf = load_workbook(path.replace("recalc/", ""))
    for ws in wb:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str) and (c.value.startswith("#") or "Err:" in c.value): errs += 1; print("  ERROR VALUE", label, ws.title, c.coordinate, c.value)
    for ws in wf:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str) and c.value.startswith("="): nform += 1
    FAIL[0] += bad + errs
    print(f"{label}: {len(exp)} cells compared, {nform} formulas in file, mismatches {bad}, error values {errs}")

class LCG:
    def __init__(s, seed): s.x = seed
    def n(s, k): s.x = (s.x * 1103515245 + 12345) % 2147483648; return (s.x >> 8) % k

def stress_full(today):
    g = LCG(7); clients = [("Client %02d" % i, "") for i in range(1, 41)]
    projects = []
    for i in range(60):
        typ = "Hourly" if g.n(4) == 0 else "Fixed fee"; status = ["Lead", "Active", "On hold", "Done", "Done", "Active"][g.n(6)]
        due = D(2026, 6, 1) + dt.timedelta(days=g.n(400)) if g.n(3) else None
        projects.append(("Project %02d" % (i + 1), clients[g.n(40)][0], typ, status, D(2026, 1, 1) + dt.timedelta(days=g.n(300)), due,
                         (500 + 50 * g.n(120)) if typ == "Fixed fee" else None, (40 + 5 * g.n(12)) if typ == "Hourly" else None, [None, 0, 10, 20, 35, 60][g.n(6)], [None, 0, 45.5, 120, 300][g.n(5)]))
    log = []
    for i in range(1000):
        d = D(2026, 8, 1) + dt.timedelta(days=g.n(125)); p = projects[g.n(60)][0] if g.n(8) else None
        log.append((d, p, pt.TASKS[g.n(12)] if g.n(15) else None, 0.25 * (1 + g.n(20)), [None, "Yes", "No", "Yes"][g.n(4)], ""))
    return dict(settings=dict(name="Stress Studio", currency="EUR", target=72.5, weekly=30, weekstart="Monday", report=D(2026, 11, 27), tasks=list(pt.TASKS)), clients=clients, projects=projects, log=log)

def stress_odd():
    s = pt.sample(); pr = list(s["projects"]); lg = list(s["log"])
    pr[2] = pr[2][:2] + (None, None) + pr[2][4:]                 # no type, no status
    pr[4] = (pr[4][0], None) + pr[4][2:]                         # no client
    pr[5] = (pr[5][0], "Client not on the list") + pr[5][2:]
    pr[6] = pr[6][:8] + (0, None)                                # zero estimate
    pr.append((None, "Lumen Labs", "Fixed fee", "Done", None, None, 999, None, 5, 10))   # row with no name
    pr.append(("Free favour for a friend", None, "Fixed fee", "Done", None, None, None, None, None, 25))
    pr.append(("Hourly with no rate", "Lumen Labs", "Hourly", "Active", None, D(2026, 11, 27), None, None, None, None))
    lg[3] = (lg[3][0], "A project that does not exist") + lg[3][2:]
    lg[10] = (None,) + lg[10][1:]                                # no date
    lg[20] = lg[20][:3] + (None,) + lg[20][4:]                   # no hours
    lg[30] = lg[30][:2] + ("A task that is not on the list",) + lg[30][3:]
    lg[40] = lg[40][:4] + (None,) + lg[40][5:]                   # billable empty
    lg.append((D(2026, 11, 26), "Free favour for a friend", "Design", 6, "No", "")); lg.append((D(2026, 11, 25), "Hourly with no rate", "Design", 2, "Yes", ""))
    lg.append((D(2025, 3, 3), "Lumen Labs monthly retainer", "Design", 4, "Yes", "old entry")); lg.append((D(2027, 2, 1), None, "Learning", 1.25, "No", "future entry"))
    s["projects"] = pr; s["log"] = lg; s["settings"]["tasks"] = pt.TASKS[:5] + [None, None] + pt.TASKS[7:]
    return s

def main():
    today = dt.date.today(); os.makedirs("vt/recalc", exist_ok=True); sets = {}
    sets["sample"] = pt.sample(); sets["blank"] = pt.blank(); sets["full"] = stress_full(today); sets["odd"] = stress_odd()
    s = pt.sample(); s["settings"]["weekstart"] = "Sunday"; s["settings"]["report"] = D(2026, 11, 22); sets["sunday"] = s
    s = pt.sample(); s["settings"]["target"] = None; s["settings"]["weekly"] = None; sets["notarget"] = s
    s = pt.sample(); s["settings"]["report"] = None; sets["today"] = s
    s = pt.sample(); shiftd = (today - D(2026, 11, 27)).days
    s["log"] = [(r[0] + dt.timedelta(days=shiftd),) + r[1:] for r in s["log"]]; s["settings"]["report"] = None; sets["shifted"] = s
    s = pt.blank(); s["settings"]["target"] = 50; s["clients"] = [("Only Client", "")]; s["projects"] = [("Only project", "Only Client", "Fixed fee", "Active", None, None, 400, None, None, None)]
    s["log"] = [(today, "Only project", "Design", 3, None, "")]; sets["tiny"] = s
    paths = []
    for k, data in sets.items():
        paths.append(pt.build(f"vt/{k}.xlsx", data=data))
    subprocess.run(["soffice", "--headless", "--convert-to", "xlsx", "--outdir", "vt/recalc"] + paths, check=True, capture_output=True)
    for k, data in sets.items(): check(f"vt/recalc/{k}.xlsx", data, k, today)
    print("TOTAL CHECKS", CHECKS[0]); print("FAILURES", FAIL[0])

if __name__ == "__main__": main()
