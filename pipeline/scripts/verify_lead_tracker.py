# Checks LibreOffice recalculated copies of the Freelance Client and Lead Tracker against plain Python arithmetic.
# Usage: python3 verify_lead_tracker.py     builds sample, blank and stress files in ./vt, recalculates, checks. Must print FAILURES 0.
# Every formula cell in the workbook must have an expected value in model(); a formula with none counts as a failure.
import sys, os, subprocess, datetime as dt
from decimal import Decimal, ROUND_HALF_UP
from openpyxl import load_workbook
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lead_tracker as lt
D = dt.date
FAIL = [0]; CHECKS = [0]
TODAY = dt.date.today()

def rnd(x, places=0):
    return Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)
def t0(x):
    s = "{:,}".format(rnd(x, 0))
    return "0" if s == "-0" else s
def pct(x): return "%d%%" % rnd(x * 100, 0)
def num(v): return isinstance(v, (int, float)) and not isinstance(v, bool)
def isdate(v): return isinstance(v, dt.date)
def same(a, b): return isinstance(a, str) and isinstance(b, str) and a.casefold() == b.casefold()
def filled(v): return v is not None and v != ""
def txt(v): return "" if v is None else (v if isinstance(v, str) else str(v))
def get(seq, i): return seq[i] if i < len(seq) else None

def model(data):
    S, o = data["settings"], {}
    now = S["report"] if isdate(S["report"]) else TODAY
    quiet = int(S["quiet"]) if (num(S["quiet"]) and S["quiet"] > 0) else 10
    check = int(S["check"]) if (num(S["check"]) and S["check"] > 0) else 90
    target = max(S["target"], 0) if num(S["target"]) else 0
    o[("Settings", "C13")] = now; o[("Settings", "C14")] = quiet; o[("Settings", "C15")] = check
    stages = [txt(get(S["stages"], i)) for i in range(4)] + ["Won", "Lost"]
    ch = [min(max(get(S["chances"], i), 0), 1) if num(get(S["chances"], i)) else 0 for i in range(4)] + [1, 0]
    sources = [txt(get(S["sources"], i)) for i in range(10)]
    # ---- leads
    rows = []
    for i in range(lt.P1 - lt.P0 + 1):
        r = lt.P0 + i; x = get(data["leads"], i) or (None,) * 12
        added, name, contact, link, src, stage, val, last, nxt, closed = x[0], x[1], x[2], x[3], x[5], x[6], x[7], x[8], x[9], x[10]
        if not filled(name): no = 0
        elif not filled(stage): no = 1
        else: no = next((k + 1 for k in range(6) if stages[k] != "" and same(stage, stages[k])), 7)
        is_open = no in (1, 2, 3, 4, 7)
        chance = ch[no - 1] if 1 <= no <= 5 else 0
        v = val if num(val) else 0
        openv = v if is_open else 0
        weighted = openv * chance
        if is_open: days = (now - last).days if isdate(last) else ((now - added).days if isdate(added) else "")
        else: days = ""
        if not is_open: status = ""
        elif isdate(nxt):
            left = (nxt - now).days
            status = ("Overdue, days late: %d" % -left if left < 0 else "Due today" if left == 0 else
                      "This week, days left: %d" % left if left <= 7 else "Planned, days left: %d" % left)
        elif days != "": status = "Gone quiet, days since contact: %d" % days if days > quiet else "No follow up set"
        else: status = "No dates yet"
        k1 = (nxt - now).days + r / 100000 if (is_open and isdate(nxt)) else ""
        k2 = (days if days != "" else -1) - r / 100000 if (is_open and not isdate(nxt)) else ""
        towin = (closed - added).days if (no == 5 and isdate(added) and isdate(closed)) else ""
        for col, w in zip("MNOPQRSTU", (no, chance, openv, weighted, days, status, k1, k2, towin)): o[("Leads", f"{col}{r}")] = w
        rows.append(dict(r=r, no=no, open=is_open, name=name, contact=contact, link=link, src=src, stage=stage, v=v, openv=openv, weighted=weighted, days=days,
                         status=status, k1=k1, k2=k2, towin=towin, nxt=nxt, closed=closed))
    named = [x for x in rows if x["no"] >= 1]
    opens = [x for x in rows if x["open"]]; won = [x for x in rows if x["no"] == 5]; lost = [x for x in rows if x["no"] == 6]
    # ---- clients
    crows = []
    for i in range(lt.C1 - lt.C0 + 1):
        r = lt.C0 + i; x = get(data["clients"], i) or (None,) * 7
        name, contact, link, last, keep = x[0], x[1], x[2], x[4], x[5]
        has = filled(name)
        mine = [y for y in named if same(txt(y["name"]), name)] if (has and isinstance(name, str)) else []
        nwon = sum(1 for y in mine if y["no"] == 5); vwon = sum(y["v"] for y in mine if y["no"] == 5); nopen = sum(1 for y in mine if y["open"])
        days = (now - last).days if (has and isdate(last)) else ""
        no_keep = same(keep, "No")
        if not has: status = ""
        elif no_keep: status = "Not keeping in touch"
        elif nopen > 0: status = "Open lead in the pipeline"
        elif days != "": status = "Check in, days since contact: %d" % days if days > check else "In touch"
        else: status = "Add a last contact date"
        key = days - r / 100000 if (has and not no_keep and nopen == 0 and days != "" and days > check) else ""
        for col, w in zip("HIJKLM", (nwon, vwon, nopen, days, status, key)): o[("Clients", f"{col}{r}")] = w
        crows.append(dict(name=name, contact=contact, link=link, nwon=nwon, vwon=vwon, nopen=nopen, days=days, status=status, key=key, has=has))
    ncl = sum(1 for c in crows if c["has"]); checkin = sum(1 for c in crows if c["key"] != "")
    repeat = sum(1 for c in crows if c["nwon"] >= 2)
    o[("Clients", "P6")] = ncl; o[("Clients", "P7")] = checkin; o[("Clients", "P8")] = sum(1 for c in crows if c["nopen"] > 0)
    o[("Clients", "P9")] = repeat; o[("Clients", "P10")] = sum(c["vwon"] for c in crows)
    # ---- review
    RV = "Review"; G0 = lt.G0; GT = G0 + 7
    for i in range(7):
        r = G0 + i; n = i + 1; mine = [x for x in rows if x["no"] == n]
        if i < 6: o[(RV, f"B{r}")] = stages[i]
        if i < 4: o[(RV, f"C{r}")] = ch[i]
        o[(RV, f"D{r}")] = len(mine); o[(RV, f"E{r}")] = sum(x["v"] for x in mine); o[(RV, f"F{r}")] = sum(x["weighted"] for x in mine)
    nopen = len(opens); openval = sum(x["openv"] for x in opens); wval = sum(x["weighted"] for x in opens)
    o[(RV, f"D{GT}")] = nopen; o[(RV, f"E{GT}")] = openval; o[(RV, f"F{GT}")] = wval
    R0 = lt.R0; RN, RT = R0 + 10, R0 + 11; acc = {c: 0 for c in "CDEFH"}; srows = []
    for i in range(10):
        r = R0 + i; s = sources[i]; mine = [x for x in named if same(txt(x["src"]) if x["src"] is not None else None, s)] if s != "" else []
        v = dict(C=len(mine), D=sum(1 for x in mine if x["open"]), E=sum(1 for x in mine if x["no"] == 5), F=sum(1 for x in mine if x["no"] == 6),
                 H=sum(x["v"] for x in mine if x["no"] == 5))
        o[(RV, f"B{r}")] = s
        for k in "CDEFH": o[(RV, f"{k}{r}")] = v[k]; acc[k] += v[k]
        srows.append((r, s, v))
    wonval = sum(x["v"] for x in won)
    tot = dict(C=len(named), D=nopen, E=len(won), F=len(lost), H=wonval)
    v = {k: tot[k] - acc[k] for k in "CDEFH"}
    for k in "CDEFH": o[(RV, f"{k}{RN}")] = v[k]; o[(RV, f"{k}{RT}")] = tot[k]
    srows.append((RN, lt.NOSRC, v))
    skeys = []
    for r, s, v in srows:
        o[(RV, f"G{r}")] = "" if v["E"] + v["F"] == 0 else v["E"] / (v["E"] + v["F"])
        o[(RV, f"I{r}")] = v["H"] - r * 0.0000001; skeys.append((v["H"] - r * 0.0000001, s, v))
    o[(RV, f"G{RT}")] = "" if len(won) + len(lost) == 0 else len(won) / (len(won) + len(lost))
    rate = 0 if len(won) + len(lost) == 0 else len(won) / (len(won) + len(lost))
    avgwon = 0 if not won else wonval / len(won)
    tw = [x["towin"] for x in won if x["towin"] != ""]; avgdays = 0 if not tw else sum(tw) / len(tw)
    recent = [x for x in won if isdate(x["closed"]) and 0 <= (now - x["closed"]).days <= 90]
    w90 = sum(x["v"] for x in recent); share = 0 if target <= 0 else wval / target
    for r, w in zip(range(6, 20), (len(named), nopen, openval, wval, len(won), len(lost), rate, wonval, avgwon, avgdays, w90, len(recent), target, share)): o[(RV, f"L{r}")] = w
    # ---- follow ups
    FU = "Follow Ups"
    dated = sorted([x for x in rows if x["k1"] != ""], key=lambda x: x["k1"])
    for k in range(lt.N1):
        r = lt.F1 + k; x = get(dated, k)
        vals = ("",) * 7 if x is None else (txt(x["name"]), txt(x["contact"]), txt(x["stage"]), x["nxt"], x["status"], x["openv"], txt(x["link"]))
        for col, w in zip("CDEFGHI", vals): o[(FU, f"{col}{r}")] = w
    undated = sorted([x for x in rows if x["k2"] != ""], key=lambda x: -x["k2"])
    for k in range(lt.N2):
        r = lt.F2 + k; x = get(undated, k)
        vals = ("",) * 7 if x is None else (txt(x["name"]), txt(x["contact"]), txt(x["stage"]), x["days"], x["status"], x["openv"], txt(x["link"]))
        for col, w in zip("CDEFGHI", vals): o[(FU, f"{col}{r}")] = w
    due = sorted([c for c in crows if c["key"] != ""], key=lambda c: -c["key"])
    for k in range(lt.N3):
        r = lt.F3 + k; c = get(due, k)
        vals = ("",) * 7 if c is None else (txt(c["name"]), txt(c["contact"]), c["nwon"], c["days"], c["status"], c["vwon"], txt(c["link"]))
        for col, w in zip("CDEFGHI", vals): o[(FU, f"{col}{r}")] = w
    left = [(x["nxt"] - now).days for x in dated]
    overdue = sum(1 for v_ in left if v_ < 0); today = sum(1 for v_ in left if v_ == 0); week = sum(1 for v_ in left if 1 <= v_ <= 7)
    nodate = len(undated); gone = sum(1 for x in undated if x["days"] != "" and x["days"] > quiet)
    for r, w in zip(range(6, 12), (overdue, today, week, nodate, gone, checkin)): o[(FU, f"L{r}")] = w
    # ---- dashboard
    DB = "Dashboard"; nm = S["name"] or ""
    o[(DB, "B3")] = ("" if nm == "" else nm + "   |   ") + "Amounts in " + (S["currency"] or "")
    o[(DB, "B6")] = openval; o[(DB, "B7")] = f"Open leads: {nopen}   |   Weighted: {t0(wval)}"
    o[(DB, "E6")] = overdue + today; o[(DB, "E7")] = f"Overdue: {overdue}   |   Next 7 days: {week}"
    o[(DB, "H6")] = rate; o[(DB, "H7")] = f"Won: {len(won)}   |   Lost: {len(lost)}"
    o[(DB, "K6")] = w90; o[(DB, "K7")] = f"Projects: {len(recent)}   |   Average: {t0(avgwon)}"
    for k in range(6):
        x = get(dated, k); o[(DB, f"I{11 + k}")] = "" if x is None else txt(x["name"]); o[(DB, f"K{11 + k}")] = "" if x is None else x["status"]
    best = sorted(skeys, key=lambda t: -t[0])
    for k in range(5):
        key, s, v = best[k]; r = 20 + k; show = v["H"] > 0
        o[(DB, f"I{r}")] = s if show else ""; o[(DB, f"L{r}")] = v["E"] if show else ""; o[(DB, f"M{r}")] = v["H"] if show else ""
    if not named: s = "Pipeline: no leads yet. Add your first one on the Leads tab."
    elif nopen == 0: s = "Pipeline: no open leads right now. Time to reach out."
    else: s = f"Pipeline: open leads: {nopen}, worth {t0(openval)}. Weighted by stage: {t0(wval)}."
    o[(DB, "B27")] = s
    if nopen == 0: s = "Follow ups: nothing due."
    elif overdue + today + week == 0: s = "Follow ups: nothing due in the next 7 days."
    else: s = f"Follow ups: overdue: {overdue}. Due today: {today}. In the next 7 days: {week}."
    o[(DB, "B28")] = s
    if nopen == 0: s = "No date: nothing to check."
    elif nodate == 0: s = "No date: every open lead has a next follow up date."
    else: s = f"No date: open leads without a next follow up: {nodate}. Of those, quiet for more than {quiet} days: {gone}. Set a date or mark them Lost."
    o[(DB, "B29")] = s
    closed = len(won) + len(lost)
    o[(DB, "B30")] = ("Results: no leads closed yet. Mark a lead Won or Lost to see your win rate." if closed == 0 else
                      f"Results: won {len(won)} of {closed} closed leads, win rate {pct(rate)}. Average won project: {t0(avgwon)}. Average days to win: {t0(avgdays)}.")
    o[(DB, "B31")] = ("Clients: none listed yet. Add past clients on the Clients tab to get check in reminders." if ncl == 0 else
                      f"Clients: listed: {ncl}. Time to check in with: {checkin}. With more than one won project: {repeat}.")
    o[(DB, "B32")] = ("Target: not set. Add one on the Settings tab to see how far your pipeline goes." if target <= 0 else
                      f"Target: your weighted pipeline covers {pct(share)} of your target of {t0(target)}.")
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

def stress_full(now=D(2027, 6, 15), fixed=True):
    g = LCG(11); s = lt.sample(); names = ["Company %03d" % i for i in range(90)]
    s["settings"].update(name="Stress Studio", currency="EUR", report=now if fixed else None, quiet=14, check=60, target=250000, chances=[0.05, 0.2, 0.45, 0.8])
    leads = []
    for i in range(300):
        added = now - dt.timedelta(days=g.n(400)); stage = lt.STAGES[g.n(6)] if g.n(12) else None
        last = added + dt.timedelta(days=g.n(40)) if g.n(5) else None
        nxt = now + dt.timedelta(days=g.n(60) - 20) if g.n(3) else None
        closed = added + dt.timedelta(days=g.n(120)) if g.n(4) else None
        leads.append((added if g.n(15) else None, names[g.n(90)], "Person %d" % i, "p%d@stress.example" % i, "Job %d" % i, lt.SOURCES[g.n(10)] if g.n(9) else None,
                      stage, g.n(900000) / 100 if g.n(10) else None, last, nxt, closed, None))
    s["leads"] = leads
    s["clients"] = [(names[i], "Contact %d" % i, "c%d@stress.example" % i, now - dt.timedelta(days=500), now - dt.timedelta(days=g.n(200)) if g.n(8) else None,
                     ["Yes", "No", None, "Yes"][g.n(4)], None) for i in range(60)]
    return s

def stress_odd():
    s = lt.sample(); NOW = s["settings"]["report"]; e = list(s["leads"]); day = dt.timedelta(days=1)
    e[0] = (None, "No dates at all", None, None, None, None, None, None, None, None, None, None)                 # empty stage counts as stage 1, no dates
    e[1] = (D(2026, 12, 1), None, "No name", "x@x.example", "Not counted", "Referral", "Won", 9999, None, None, D(2026, 12, 2), None)
    e[2] = (D(2026, 12, 1), "Unknown stage", None, None, None, "Referral", "Thinking", 700, None, None, None, None)
    e[3] = (D(2026, 12, 1), "Lower case stage", None, None, None, "referral", "proposal sent", 1000, D(2026, 12, 2), NOW + 7 * day, None, None)
    e[4] = (D(2026, 12, 1), "Eight days", None, None, None, "Somewhere else", "Contacted", "about 500", "last week", NOW + 8 * day, None, None)
    e[5] = (D(2026, 12, 2), "Quiet exactly at the limit", None, None, None, None, "In talks", 300, NOW - 10 * day, None, None, None)
    e[6] = (D(2026, 12, 2), "Quiet one day over", None, None, None, None, "In talks", 300, NOW - 11 * day, None, None, None)
    e[7] = (NOW - 3 * day, "Added date only", None, None, None, "Other", "New lead", -50, None, "soon", None, None)
    e[8] = (D(2026, 11, 1), "Won without closed date", None, None, None, "Other", "Won", 1234.56, None, NOW - day, None, None)   # follow up date ignored once won
    e[9] = (None, "Won without added date", None, None, None, "Marketplace", "WON", None, None, None, NOW, None)
    e[10] = (D(2026, 6, 1), "Won 90 days ago", None, None, None, "Marketplace", "Won", 100, None, None, NOW - 90 * day, None)
    e[11] = (D(2026, 6, 1), "Won 91 days ago", None, None, None, "Marketplace", "Won", 100, None, None, NOW - 91 * day, None)
    e[12] = (D(2026, 6, 1), "Won tomorrow", None, None, None, "Marketplace", "Won", 100, None, None, NOW + day, None)
    e[13] = (D(2026, 6, 1), "Lost with a follow up", None, None, None, "LinkedIn", "lost", 100, NOW, NOW, NOW, None)
    e[14] = (NOW + 5 * day, "Added in the future", None, None, None, "LinkedIn", "Contacted", 0, None, None, None, None)
    e[15] = (D(2026, 12, 1), "harbor and pine studio", None, None, None, "Past client", "Won", 55, None, None, D(2026, 12, 5), None)     # matches the client in another case
    s["leads"] = e
    st = s["settings"]
    st["stages"] = ["Enquiry", None, "In talks", "Proposal sent"]          # stage 1 renamed, stage 2 emptied: New lead and Contacted are now unlisted
    st["chances"] = [None, 0.3, 1.7, "high"]; st["sources"] = lt.SOURCES[:2] + [None, "Instagram", "Portfolio site", "Word of mouth"] + lt.SOURCES[6:]
    st["name"] = None; st["currency"] = None; st["quiet"] = None; st["check"] = 0; st["target"] = -5
    c = list(s["clients"])
    c[1] = (None, "No name", "n@n.example", None, D(2020, 1, 1), "Yes", None)
    c[2] = ("Tidewater Architects", None, None, None, D(2020, 1, 1), None, None)          # has an open lead, so no check in
    c[3] = ("Never contacted", None, None, None, None, "no", None)
    c[4] = ("Exactly at the limit", None, None, None, NOW - 90 * day, None, None)
    c[5] = ("One day over", None, None, None, NOW - 91 * day, "yes", None)
    c[6] = ("Date as text", None, None, None, "June", "Yes", None)
    s["clients"] = c
    return s

def main():
    os.makedirs("vt/recalc", exist_ok=True); sets = {}
    sets["sample"] = lt.sample(); sets["blank"] = lt.blank(); sets["full"] = stress_full(); sets["odd"] = stress_odd()
    s = lt.sample(); s["settings"]["report"] = None; sets["today"] = s                                   # dates follow today's date
    sets["fulltoday"] = stress_full(TODAY, fixed=False)
    s = lt.blank(); s["leads"] = [(TODAY, "Only lead", "Solo", None, "One job", "Referral", None, 800, None, None, None, None)]
    s["clients"] = [("Only lead", "Solo", None, None, TODAY - dt.timedelta(days=200), None, None)]; sets["tiny"] = s
    s = lt.sample(); s["leads"] = [x for x in s["leads"] if x[6] in ("Won", "Lost")]; s["settings"]["target"] = 5000; sets["closedonly"] = s   # nothing open
    s = lt.sample(); s["leads"] = [x for x in s["leads"] if x[6] not in ("Won", "Lost")]; s["clients"] = []; s["settings"]["target"] = None; sets["openonly"] = s
    paths = [lt.build(f"vt/{k}.xlsx", data=d) for k, d in sets.items()]
    subprocess.run(["soffice", "--headless", "--convert-to", "xlsx", "--outdir", "vt/recalc"] + paths, check=True, capture_output=True)
    for k, d in sets.items(): check(f"vt/recalc/{k}.xlsx", d, k)
    print("TOTAL CHECKS", CHECKS[0]); print("FAILURES", FAIL[0])

if __name__ == "__main__": main()
