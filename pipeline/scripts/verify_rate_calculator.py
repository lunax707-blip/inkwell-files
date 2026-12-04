# Checks LibreOffice recalculated copies of the Rate Calculator and Quote Builder against plain Python arithmetic.
# Usage: python3 verify_rate_calculator.py     builds sample, blank and stress files in ./vt, recalculates, checks. Must print FAILURES 0.
# Every formula cell in the workbook must have an expected value in model(); a formula with none counts as a failure.
import sys, os, subprocess, math, datetime as dt
from decimal import Decimal, ROUND_HALF_UP
from openpyxl import load_workbook
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rate_calculator as rcm
D = dt.date
FAIL = [0]; CHECKS = [0]

def rnd(x, places=0):
    return Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)
def t0(x): return "{:,}".format(rnd(x, 0))
def t1(x): return "{:,.1f}".format(rnd(x, 1))
def t2(x): return "{:,.2f}".format(rnd(x, 2))
def pct(x): return "{}%".format(rnd(x * 100, 0))
def num(v): return isinstance(v, (int, float)) and not isinstance(v, bool)
def n(v): return v if num(v) else 0
def raw(v): return 0 if v is None else v          # what a plain reference to the cell shows
def roundup(x): return math.ceil(x) if x >= 0 else -math.ceil(-x)
def same(a, b): return isinstance(a, str) and isinstance(b, str) and a.casefold() == b.casefold()

def need(th, sv, tax, wo, hol, sick, days, hours, share, marg, costs, step):
    rev = ((th + sv) * 12 / (1 - tax) + costs) * (1 + marg)
    wd = max(0, (52 - wo) * days - hol - sick); bill = wd * hours * share
    mn = 0 if bill <= 0 else rev / bill
    rd = roundup(float(rnd(mn / step, 6))) * step
    return rev, wd, bill, days * hours * share, mn, rd
def home(rev, marg, costs, tax, sv):
    p = rev / (1 + marg) - costs
    return (p * (1 - tax) if p > 0 else p) / 12 - sv

def model(data):
    S, C, o = data["settings"], data["calc"], {}
    step = 1 if n(S["step"]) <= 0 else S["step"]
    tax = min(max(n(C["tax"]), 0), 0.9); share = min(max(n(C["share"]), 0), 1); marg = max(n(C["margin"]), 0)
    for r, v in zip((10, 11, 12, 13), (tax, share, marg, step)): o[("Settings", f"C{r}")] = v
    # costs
    mult = {"Weekly": 52, "Monthly": 12, "Quarterly": 4}
    E = []
    for i in range(rcm.K1 - rcm.K0 + 1):
        row = data["costs"][i] if i < len(data["costs"]) else (None,) * 5
        e = row[2] * next((m for k, m in mult.items() if same(row[3], k)), 1) if num(row[2]) else 0
        E.append((e, row[1])); r = rcm.K0 + i
        o[("Costs", f"E{r}")] = e; o[("Costs", f"F{r}")] = e / 12
    tot = sum(e for e, _ in E)
    o[("Costs", f"E{rcm.KT}")] = tot; o[("Costs", f"F{rcm.KT}")] = sum(e / 12 for e, _ in E)
    cats = [(S["cats"][i] if i < len(S["cats"]) else None) or "" for i in range(8)]
    J = [0 if c == "" else sum(e for e, cat in E if same(cat, c)) for c in cats]
    labels = cats + ["No category, or one not on the list"]; J.append(tot - sum(J))
    for i in range(9):
        r = rcm.G0 + i
        if i < 8: o[("Costs", f"I{r}")] = cats[i]
        o[("Costs", f"J{r}")] = J[i]; o[("Costs", f"K{r}")] = 0 if tot <= 0 else J[i] / tot
    o[("Costs", f"J{rcm.G0 + 9}")] = tot; o[("Costs", f"K{rcm.G0 + 9}")] = 0 if tot <= 0 else 1
    # rate calculator
    th, sv, wo, hol, sick, days, hours = [n(C[k]) for k in ("takehome", "savings", "weeksoff", "holidays", "sick", "days", "hours")]
    G = {}
    G[6] = (th + sv) * 12; G[7] = G[6] * tax / (1 - tax); G[8] = tot; G[9] = (G[6] + G[7] + G[8]) * marg; G[10] = G[6] + G[7] + G[8] + G[9]; G[11] = G[10] / 12
    G[13] = max(0, (52 - wo) * days - hol - sick); G[14] = G[13] * hours; G[15] = G[14] * share; G[16] = days * hours * share
    G[18] = 0 if G[15] <= 0 else G[10] / G[15]; G[19] = roundup(float(rnd(G[18] / step, 6))) * step
    G[20] = C["chosen"] if n(C["chosen"]) > 0 else G[19]; G[21] = G[20] * hours; G[22] = G[21] * days; G[23] = G[20] * G[15]
    G[24] = home(G[23], marg, G[8], tax, sv)
    cur = C["current"]
    if n(cur) <= 0: G[26] = G[27] = G[28] = ""
    else: G[26] = cur * G[15]; G[27] = home(G[26], marg, G[8], tax, sv); G[28] = cur - G[18]
    for r, v in G.items(): o[("Rate Calculator", f"G{r}")] = v
    o[("Rate Calculator", "B22")] = ("Fill in the cream cells above. Your minimum rate appears as soon as your time is in." if G[15] <= 0 else
        f"To take home {t0(th)} a month and put away {t0(sv)}, you need to invoice {t0(G[10])} a year. With {t0(G[15])} billable hours, that means at least {t0(G[19])} an hour or {t0(G[19] * hours)} a day.")
    MINR, RATE = G[18], G[20]
    # scenarios
    plan = {6: C["takehome"], 7: C["savings"], 8: C["tax"], 9: C["weeksoff"], 10: C["holidays"], 11: C["sick"], 12: C["days"], 13: C["hours"], 14: C["share"], 15: C["margin"], 16: tot}
    names = ["Your plan"] + [x for x in data["scen"]["names"]]
    sres = []
    for k in range(4):
        u = {}
        for r in range(6, 17):
            v = plan[r] if k == 0 else data["scen"]["vals"][k - 1].get(r)
            if k and (v is None or v == ""): v = raw(plan[r])
            v = n(v)
            if r == 8: v = min(max(v, 0), 0.9)
            if r == 14: v = min(max(v, 0), 1)
            if r == 15: v = max(v, 0)
            u[r] = v; o[("Scenarios", f"{'IJKL'[k]}{r}")] = v
            if k == 0: o[("Scenarios", f"C{r}")] = raw(plan[r])
        rev, wd, bill, wk, mn, rd = need(u[6], u[7], u[8], u[9], u[10], u[11], u[12], u[13], u[14], u[15], u[16], step)
        sres.append(dict(rd=rd, day=rd * u[13], wk=wk))
        vals = {19: rev, 20: wd, 21: bill, 22: wk, 23: mn, 24: rd, 25: rd * u[13], 26: rd - sres[0]["rd"], 27: home(RATE * bill, u[15], u[16], u[8], u[7])}
        for r, v in vals.items(): o[("Scenarios", f"{'CDEF'[k]}{r}")] = v
    # quote builder
    Qd = data["quote"]
    o[("Quote Builder", "C9")] = Qd["date"] + dt.timedelta(days=Qd["valid"]) if (isinstance(Qd["date"], dt.date) and num(Qd["valid"])) else ""
    work = 0; H = 0
    for i in range(rcm.Q1 - rcm.Q0 + 1):
        ln = Qd["lines"][i] if i < len(Qd["lines"]) else (None,) * 4; r = rcm.Q0 + i
        f = ln[3] if num(ln[3]) else (ln[1] * (ln[2] if num(ln[2]) else RATE) if num(ln[1]) else 0)
        g = ln[1] if num(ln[1]) else 0
        o[("Quote Builder", f"F{r}")] = f; o[("Quote Builder", f"G{r}")] = g; work += f; H += g
    F = {30: work}; F[31] = work * n(Qd["buffer"]); F[32] = (F[30] + F[31]) * n(Qd["rush"]); F[33] = -(F[30] + F[31] + F[32]) * n(Qd["discount"])
    ex = n(Qd["expenses"]); F[35] = F[30] + F[31] + F[32] + F[33] + ex; F[36] = F[35] * n(Qd["vat"]); F[37] = F[35] + F[36]; F[38] = F[37] * n(Qd["deposit"]); F[39] = F[37] - F[38]
    F[42] = H; F[43] = F[35] - ex; F[44] = "" if H <= 0 else F[43] / H; F[45] = MINR * H + ex; F[46] = "" if MINR <= 0 else F[43] / MINR
    for r, v in F.items(): o[("Quote Builder", f"F{r}")] = v
    if H <= 0: o[("Quote Builder", "B47")] = "Add hours to the lines above to check this quote against your minimum rate."
    elif MINR <= 0: o[("Quote Builder", "B47")] = "Fill in the Rate Calculator tab to check this quote against your minimum rate."
    else:
        ok = F[44] >= MINR
        o[("Quote Builder", "B47")] = f"This quote pays {t2(F[44])} an hour if the estimate holds. That is {'at or above' if ok else 'below'} your minimum of {t2(MINR)}." + ("" if ok else " Raise the price or cut the scope.")
    for i in range(5):
        r = 51 + i; p = n(Qd["sens"][i]); hh = H * (1 + p); e = "" if hh <= 0 else F[43] / hh
        o[("Quote Builder", f"B{r}")] = "Exactly as estimated" if p == 0 else f"Takes {pct(p)} longer"
        o[("Quote Builder", f"D{r}")] = hh; o[("Quote Builder", f"E{r}")] = e; o[("Quote Builder", f"F{r}")] = "" if (e == "" or MINR <= 0) else e - MINR
    # raise planner
    sg = sh = sl = sleave = 0; below = 0; anyname = False
    for i in range(rcm.R1 - rcm.R0 + 1):
        row = data["rp"][i] if i < len(data["rp"]) else (None,) * 6; r = rcm.R0 + i
        a, b, c, d = row[0], row[1], row[2], row[3]; has = a not in (None, "")
        anyname = anyname or has
        new = d if num(d) else RATE
        g = n(b) * n(c) if has else 0; h = new * n(c) if has else 0
        i_ = "" if (not has or n(b) <= 0) else new / b - 1
        if not has: k = ""
        elif n(b) <= 0: k = "Add the rate now"
        elif b < MINR: k = "Below your minimum"
        elif b < RATE: k = "Below your rate"
        else: k = "At or above your rate"
        l = n(c) if has else 0
        for col, v in zip("GHIJKL", (g, h, i_, (h - g) * 12, k, l)): o[("Raise Planner", f"{col}{r}")] = v
        sg += g; sh += h; sl += l; below += k == "Below your minimum"
        if same(row[5], "Yes"): sleave += h
    P = {28: sg, 29: sh, 30: (sh - sg) * 12, 31: "" if sl <= 0 else sg / sl, 32: "" if sl <= 0 else sh / sl, 33: sh - sleave, 34: sh - sleave - sg,
         35: "" if (sl <= 0 or sh <= sg) else (sh - sg) / (sh / sl), 36: below}
    for r, v in P.items(): o[("Raise Planner", f"G{r}")] = v
    # dashboard
    nm = S["name"] or ""
    o[("Dashboard", "B3")] = ("" if nm == "" else nm + "   |   ") + "Amounts in " + (S["currency"] or "") + "   |   Rate in use " + t0(RATE) + " an hour"
    o[("Dashboard", "B6")] = G[19]; o[("Dashboard", "B7")] = f"Exact: {t2(MINR)} before rounding"
    o[("Dashboard", "E6")] = G[21]; o[("Dashboard", "E7")] = f"{t1(hours)} hours at {t0(RATE)} an hour"
    o[("Dashboard", "H6")] = G[10]; o[("Dashboard", "H7")] = f"{t0(G[11])} a month, every month"
    o[("Dashboard", "K6")] = G[16]; o[("Dashboard", "K7")] = f"{t0(G[15])} a year over {t0(G[13])} working days"
    parts = [th * 12, sv * 12, G[7], G[8], G[9]]
    for i, v in enumerate(parts):
        r = 11 + i; o[("Dashboard", f"E{r}")] = v; o[("Dashboard", f"F{r}")] = v / 12; o[("Dashboard", f"G{r}")] = 0 if G[10] <= 0 else v / G[10]
    o[("Dashboard", "E16")] = sum(parts); o[("Dashboard", "F16")] = sum(parts) / 12; o[("Dashboard", "G16")] = sum(0 if G[10] <= 0 else v / G[10] for v in parts)
    ww = max(0, 52 - wo)
    for i, v in enumerate((RATE, G[21] / 2, G[21], G[22], G[21] * ww / 12, G[21] * 2 * ww / 12, G[21] * 3 * ww / 12)): o[("Dashboard", f"F{20 + i}")] = v
    for k in range(4):
        r = 20 + k; name = names[k] or ""
        o[("Dashboard", f"I{r}")] = name
        for col, key in zip("KLM", ("rd", "day", "wk")): o[("Dashboard", f"{col}{r}")] = sres[k][key] if (k == 0 or name != "") else ""
    o[("Dashboard", "B29")] = ("Rate: fill in the cream cells on the Rate Calculator tab to see your minimum rate." if G[15] <= 0 else
        f"Rate: to take home {t0(th)} a month you need at least {t2(G[18])} an hour. Rounded up that is {t0(G[19])} an hour or {t0(G[19] * hours)} a day.")
    if G[15] <= 0: s = "Now: waiting for your time on the Rate Calculator tab."
    elif n(cur) <= 0: s = "Now: type the rate you charge now on the Rate Calculator tab to see how it compares."
    elif cur >= G[18]: s = f"Now: your current rate of {t0(cur)} an hour covers this plan."
    else: s = f"Now: your current rate of {t0(cur)} an hour is {t2(G[18] - cur)} below your minimum. With the same hours it leaves about {t0(G[27])} a month to take home."
    o[("Dashboard", "B30")] = s
    o[("Dashboard", "B31")] = (f"Time: {t0(G[13])} working days and {t0(G[15])} billable hours a year, about {t1(G[16])} billable hours in a working week."
                              + (" Billing more than 80% of your working time is rare when you work alone. Check that share." if share > 0.8 else ""))
    if G[8] <= 0 or G[10] <= 0: s = "Costs: no business costs yet. Add them on the Costs tab, or your rate will come out too low."
    else: s = f"Costs: {t0(G[8])} a year, {pct(G[8] / G[10])} of the revenue you need. Biggest group: {labels[J.index(max(J))]}."
    o[("Dashboard", "B32")] = s
    o[("Dashboard", "B33")] = ("Clients: add the clients you bill by the hour on the Raise Planner tab to plan your next raise." if not anyname else
        f"Clients: paying below your minimum rate: {below}. Moving everyone to the new rates changes your income by {t0(P[30])} a year.")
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

def stress_full():
    g = LCG(11); s = rcm.sample()
    s["costs"] = [("Cost %02d" % i, rcm.CATS[g.n(8)], 5 + g.n(90000) / 100, rcm.FREQS[g.n(4)], "") for i in range(40)]
    s["quote"]["lines"] = [("Line %d" % i, 0.5 + g.n(80) / 2, (40 + g.n(120)) if g.n(3) == 0 else None, (100 + g.n(3000)) if g.n(4) == 0 else None) for i in range(15)]
    s["quote"].update(buffer=0.2, rush=0.25, discount=0.1, expenses=345.5, vat=0.15, deposit=0.5, sens=[0, 0.15, 0.3, 0.75, 2])
    s["rp"] = [("Client %02d" % i, 30 + g.n(150), 1 + g.n(60) / 2, (60 + g.n(120)) if g.n(2) else None, D(2027, 1, 1) if g.n(2) else None, ["Yes", "No", None][g.n(3)]) for i in range(20)]
    s["scen"] = dict(names=["A", "B", "C"], vals=[{6: 6000, 7: 0, 8: 0.4, 9: 8, 10: 12, 11: 10, 12: 4, 13: 6.5, 14: 0.5, 15: 0.2, 16: 20000},
                                                  {9: 0, 10: 0, 11: 0, 14: 1, 15: 0}, {12: 3, 13: 5, 16: 0}])
    s["calc"].update(takehome=5250, savings=650, tax=0.32, weeksoff=6.5, holidays=11, sick=7, days=4.5, hours=7.5, share=0.55, margin=0.15, current=120, chosen=137.5)
    s["settings"].update(name="Stress Studio", currency="EUR", step=10)
    return s

def stress_odd():
    s = rcm.sample(); c = list(s["costs"])
    c[0] = (None, "Equipment", 99, "Monthly", "")                  # amount with no name still counts
    c[1] = ("No frequency", "Insurance", 240, None, "")            # counts once a year
    c[2] = ("Unknown category", "Not on the list", 30, "Monthly", "")
    c[3] = ("No category", None, 18.5, "Weekly", "")
    c[4] = ("Amount typed as text", "Marketing", "about 50", "Monthly", "")
    c[5] = ("A refund", "Other", -75, "Yearly", "")
    c[6] = ("Lower case category", "equipment", 10, "Quarterly", "")
    s["costs"] = c
    s["settings"]["cats"] = rcm.CATS[:3] + [None, "Taxes and fees"] + rcm.CATS[5:]
    s["settings"]["step"] = None
    s["calc"].update(tax=0.95, share=1.2, margin=-0.1, current="sixty", chosen=0, sick=None)
    s["scen"] = dict(names=["Only one named", None, "Third"], vals=[{8: 0.9, 14: 0.85}, {12: 3}, {6: 0, 7: 0, 16: 0}])
    q = s["quote"]; l = list(q["lines"])
    l[0] = ("Fixed with no hours", None, None, 300); l[1] = ("Own rate", 4, 150, None); l[2] = ("Hours typed as text", "three", None, None); l[3] = (None, 2, None, None)
    q["lines"] = l; q.update(date=None, valid=30, buffer=None, rush=0.5, discount=1, expenses="none", vat=0.2, deposit=None, sens=[None, 0.1, "a lot", 0.5, 1])
    s["rp"] = [("No rate yet", None, 10, None, None, "No"), ("Zero hours", 80, None, None, None, "yes"), (None, 90, 12, 100, None, "Yes"),
               ("New rate lower", 120, 5, 100, None, "Yes"), ("Rate as text", "eighty", 4, None, None, None), ("At the rate", 0.01, 3, None, None, "No")]
    return s

def main():
    os.makedirs("vt/recalc", exist_ok=True); sets = {}
    sets["sample"] = rcm.sample(); sets["blank"] = rcm.blank(); sets["full"] = stress_full(); sets["odd"] = stress_odd()
    s = rcm.sample(); s["calc"].update(days=0); sets["notime"] = s                                   # no working days: no billable hours
    s = rcm.sample(); s["calc"].update(takehome=3000, savings=0, tax=0.25, weeksoff=2, holidays=0, sick=0, days=5, hours=8, share=0.5, margin=0, current=48, chosen=None)
    s["costs"] = [("One cost", "Other", 0, "Yearly", "")]; s["settings"]["step"] = 1; sets["exact"] = s  # 48,000 over 1,000 hours: exactly 48, must not round to 49
    s = rcm.sample(); s["settings"]["step"] = 25; s["calc"]["chosen"] = 110; s["calc"]["current"] = 140; sets["chosen"] = s
    s = rcm.blank(); s["calc"].update(takehome=2000, days=5, hours=6, share=0.5); s["rp"] = [("Only client", 40, 20, None, None, None)]
    s["quote"]["lines"] = [("One line", 10, None, None)]; sets["tiny"] = s
    s = rcm.sample(); s["calc"]["tax"] = 0; s["calc"]["margin"] = 5; s["calc"]["weeksoff"] = 60; sets["extreme"] = s
    paths = [rcm.build(f"vt/{k}.xlsx", data=d) for k, d in sets.items()]
    subprocess.run(["soffice", "--headless", "--convert-to", "xlsx", "--outdir", "vt/recalc"] + paths, check=True, capture_output=True)
    for k, d in sets.items(): check(f"vt/recalc/{k}.xlsx", d, k)
    print("TOTAL CHECKS", CHECKS[0]); print("FAILURES", FAIL[0])

if __name__ == "__main__": main()
