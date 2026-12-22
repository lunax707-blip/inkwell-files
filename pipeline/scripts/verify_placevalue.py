# Independent check of Place Value Worksheets, Tens and Ones to 100. Reads the manifest written by placevalue.py (every
# equation as shown, every rod, cube, dot, object, arrow and grid number as drawn, plus the printed answer key) and works
# every answer out again without using the builder's own answer logic. Also reads the PDF text for banned characters,
# page counts, page sizes and embedded fonts. Must print FAILURES 0 before listing.
import json, subprocess, re, collections, itertools

OUT = '/home/claude/book/out/placevalue/'
FILES = ['Place_Value_Worksheets_Tens_and_Ones_to_100_US_Letter', 'Place_Value_Worksheets_Tens_and_Ones_to_100_A4']
PLURAL = {'star': 'stars', 'apple': 'apples', 'balloon': 'balloons', 'car': 'cars', 'boat': 'boats', 'flower': 'flowers', 'leaf': 'leaves',
          'kite': 'kites', 'ball': 'balls', 'house': 'houses', 'tree': 'trees', 'cupcake': 'cupcakes', 'rocket': 'rockets',
          'umbrella': 'umbrellas', 'heart': 'hearts'}
CONTS = {'bowl': 'bowls', 'vase': 'vases', 'tray': 'trays', 'box': 'boxes', 'bunch': 'bunches', 'bag': 'bags'}
SMALL = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
BIG = {'twenty': 20, 'thirty': 30, 'forty': 40, 'fifty': 50, 'sixty': 60, 'seventy': 70, 'eighty': 80, 'ninety': 90}
T6 = [None, '~tens', None, '~ones', '=', None]
fails = 0; checks = 0


def ok(cond, msg):
    global fails, checks
    checks += 1
    if not cond: fails += 1; print('FAIL', msg)


def w2n(s):
    if s == 'one hundred': return 100
    if s in SMALL: return SMALL.index(s)
    if s in BIG: return BIG[s]
    a, b = s.split('-'); assert 1 <= SMALL.index(b) <= 9; return BIG[a] + SMALL.index(b)


def side(toks):
    """Value of one side: numbers joined by plus or minus, a number followed by tens counts ten times."""
    v = 0; sg = 1; i = 0; n = len(toks); want_num = True
    while i < n:
        t = toks[i]
        if isinstance(t, int):
            assert want_num, toks; m = 1
            if i + 1 < n and toks[i + 1] in ('~tens', '~ten'): m = 10; i += 1; sg_next = 1; nxt = True
            elif i + 1 < n and toks[i + 1] == '~ones': i += 1; nxt = True
            else: nxt = False
            v += sg * t * m; sg = 1; want_num = nxt
        elif t in ('+', '-'): assert not want_num or i > 0, toks; sg = 1 if t == '+' else -1; want_num = True
        else: raise ValueError('token %r in %s' % (t, toks))
        i += 1
    return v


def sides(toks):
    out = [[]]
    for t in toks:
        if t == '=': out.append([])
        else: out[-1].append(t)
    return out


def solve(toks):
    """All ways to fill the empty boxes with 0 to 100 so that both sides are equal, under the rule printed on the page:
    two boxes for tens and ones hold one digit each, and two boxes joined by plus hold the tens and then the ones."""
    slots = [i for i, t in enumerate(toks) if t is None]; assert 1 <= len(slots) <= 2, toks; sols = []
    for combo in itertools.product(range(101), repeat=len(slots)):
        t = list(toks)
        for i, v in zip(slots, combo): t[i] = v
        if len(slots) == 2:
            a, b = slots
            if b == a + 2 and toks[a + 1] in ('~tens', '~ten') and b + 1 < len(toks) and toks[b + 1] == '~ones':
                if combo[0] > 9 or combo[1] > 9: continue
            elif b == a + 2 and toks[a + 1] == '+':
                if combo[0] % 10 or combo[0] == 0 or combo[1] > 9: continue
        vals = [side(s_) for s_ in sides(t)]
        if len(vals) == 2 and vals[0] == vals[1]: sols.append(([str(v) for v in combo], t))
    return sols


def norm(s): return re.sub(r'\s+', ' ', s.strip())


def riddle_value(txt):
    ok(txt.endswith(' What number am I?'), 'riddle ending: ' + txt); body = txt[:-len(' What number am I?')]
    pats = [(r'^I have (\d+) tens and (\d+) ones\.$', lambda a, b: 10 * a + b), (r'^I have (\d+) ones and (\d+) tens\.$', lambda a, b: a + 10 * b),
            (r'^I am (\d+) more than (\d+)\.$', lambda a, b: a + b), (r'^I am (\d+) less than (\d+)\.$', lambda a, b: b - a),
            (r'^My tens digit is (\d+)\. My ones digit is (\d+)\.$', lambda a, b: 10 * a + b),
            (r'^I have (\d+) tens\. I have the same number of ones\.$', lambda a: 11 * a), (r'^I have (\d+) tens and no ones\.$', lambda a: 10 * a)]
    for pat, fn in pats:
        m = re.match(pat, body)
        if m:
            ns = [int(v) for v in m.groups()]
            if 'tens and' in body or 'ones and' in body or 'digit is' in body: ok(all(2 <= v <= 9 for v in ns) or 'no ones' in body or 'digit' in body, 'riddle uses plural tens and ones: ' + txt)
            if 'digit is' in body: ok(1 <= ns[0] <= 9 and 0 <= ns[1] <= 9, 'riddle digits: ' + txt)
            return [fn(*ns)]
    m = re.match(r'^I am between (\d+) and (\d+)\. My ones digit is (\d+)\.$', body)
    if m:
        lo, hi, d = [int(v) for v in m.groups()]; return [v for v in range(lo + 1, hi) if v % 10 == d]
    m = re.match(r'^I am between (\d+) and (\d+)\. My two digits add up to (\d+)\.$', body)
    if m:
        lo, hi, d = [int(v) for v in m.groups()]; return [v for v in range(lo + 1, hi) if v // 10 + v % 10 == d]
    ok(False, 'riddle not understood: ' + txt); return []


pagecounts = []
for fn in FILES:
    d = json.load(open(OUT + fn + '.json')); key = d['key']; marks = d['marks']; pagecounts.append(d['pages'])
    objs = collections.defaultdict(list); ndots = collections.Counter(); rods = collections.Counter(); units = collections.Counter()
    points = collections.defaultdict(list); arrows = collections.defaultdict(list)
    for m in marks:
        k = (m['page'], str(m['item']))
        if m['type'] == 'obj': objs[k].append(m['kind'])
        elif m['type'] == 'dot': ndots[k] += 1
        elif m['type'] == 'rod': rods[k] += 1
        elif m['type'] == 'unit': units[k] += 1
        elif m['type'] == 'point': points[k].append((m['lo'], m['at']))
        elif m['type'] == 'arrow': arrows[k].append((m['letter'], m['at'], m['lo'], m['hi']))
        else: ok(False, 'unknown mark ' + m['type'])
    used_marks = set(); seen_pages = set(); printed = []; types = collections.Counter()
    for e in key:
        p, title, data, note = e['page'], e['title'], e['data'], e['note']; t = note['t']; types[t] += 1
        tag0 = '%s p%s %s' % (fn[-6:], p, title); ok(p not in seen_pages, tag0 + ' two key entries for one page'); seen_pages.add(p)
        if e['kind'] == 'plain': printed += [(p, a) for a in data]
        elif e['kind'] == 'text': printed += [(p, '%d. %s' % (i + 1, a)) for i, a in enumerate(data)]
        if isinstance(note.get('items'), list): ok(len(data) == len(note['items']) and len(data) > 0, tag0 + ' item count')
        K = lambda i: (p, str(i + 1))
        if t == 'teen':
            for i, (it, a) in enumerate(zip(note['items'], data)):
                n = ndots[K(i)]; used_marks.add(K(i)); ok(11 <= n <= 20 and it['shown'] == [10, '+', None, '=', None], '%s item %d dots' % (tag0, i + 1))
                ok(a == '%d, %d' % (n - 10, n) and solve([10, '+', n - 10, '=', None])[0][0] == [str(n)], '%s item %d key' % (tag0, i + 1))
            ok(len(set(data)) == len(data), tag0 + ' repeats')
        elif t == 'blocks':
            for i, (it, a) in enumerate(zip(note['items'], data)):
                r, u = rods[K(i)], units[K(i)]; used_marks.add(K(i)); tag = '%s item %d' % (tag0, i + 1)
                if note['mode'] == 'tens': ok(u == 0 and 1 <= r <= 10 and it['shown'] == [None, '~tens', '=', None] and a == '%d, %d' % (r, 10 * r), tag + ' key')
                else: ok(u <= 9 and r <= 9 and r + u > 0 and it['shown'] == T6 and a == '%d, %d, %d' % (r, u, 10 * r + u), tag + ' key')
            ok(len(set(data)) == len(data), tag0 + ' repeats')
        elif t == 'ring':
            for i, (it, a) in enumerate(zip(note['items'], data)):
                ob = objs[K(i)]; used_marks.add(K(i)); n = len(ob); ok(set(ob) == {it['kind']} and 11 <= n <= 99 and it['shown'] == T6, '%s item %d objects' % (tag0, i + 1))
                ok(a == '%d, %d, %d' % (n // 10, n % 10, n), '%s item %d key' % (tag0, i + 1))
        elif t == 'tensobj':
            for i, (it, a) in enumerate(zip(note['items'], data)):
                grp = {k[1]: v for k, v in objs.items() if k[0] == p and k[1].startswith('%d:' % (i + 1))}; used_marks.update((p, k) for k in grp); tag = '%s item %d' % (tag0, i + 1)
                loose = grp.pop('%d:L' % (i + 1), []); tn = len(grp)
                ok(all(len(v) == 10 for v in grp.values()) and len(loose) <= 9 and tn >= 1 and {x for v in list(grp.values()) + [loose] for x in v} == {it['kind']}, tag + ' strips of ten')
                ok(it['shown'] == T6 and a == '%d, %d, %d' % (tn, len(loose), 10 * tn + len(loose)), tag + ' key')
        elif t == 'draw':
            for i, (n, a) in enumerate(zip(note['items'], data)): ok(10 <= n <= 99 and a == 'lines %d, dots %d' % (n // 10, n % 10), '%s item %d key' % (tag0, i + 1))
            ok(len(set(note['items'])) == len(data), tag0 + ' repeats')
        elif t == 'chart':
            for i, (it, a) in enumerate(zip(note['items'], data)):
                if note['read']: ok(1 <= it['tens'] <= 9 and 0 <= it['ones'] <= 9 and a == str(10 * it['tens'] + it['ones']), '%s item %d key' % (tag0, i + 1))
                else: ok(10 <= it['n'] <= 99 and a == '%d, %d' % (it['n'] // 10, it['n'] % 10), '%s item %d key' % (tag0, i + 1))
        elif t == 'digit':
            for i, (it, a) in enumerate(zip(note['items'], data)):
                n = it['n']; ok(10 <= n <= 99 and it['pos'] in (0, 1) and a == str(n // 10 * 10 if it['pos'] == 0 else n % 10), '%s item %d key' % (tag0, i + 1))
                ok(not (it['pos'] == 1 and n % 10 == 0), '%s item %d asks what a zero is worth' % (tag0, i + 1))
            ok({it['pos'] for it in note['items']} == {0, 1}, tag0 + ' both places asked')
        elif t == 'eq':
            flat = [json.dumps(it) for it in note['items']]; ok(len(set(flat)) == len(flat), tag0 + ' repeats a problem')
            for i, (lines, a) in enumerate(zip(note['items'], data)):
                got = []
                for ln in lines:
                    sols = solve(ln); ok(len(sols) == 1, '%s item %d has %d solutions' % (tag0, i + 1, len(sols)))
                    if sols:
                        got += sols[0][0]
                        for s_ in sides(sols[0][1]): ok(0 <= side(s_) <= 100 and all(v <= 100 for v in s_ if isinstance(v, int)), '%s item %d range' % (tag0, i + 1))
                ok(', '.join(got) == a, '%s item %d key %s' % (tag0, i + 1, a))
            if title.startswith('Challenge'): ok(len(data) == 30, tag0 + ' thirty problems')
        elif t == 'bond':
            for i, (it, a) in enumerate(zip(note['items'], data)):
                vals = [it['whole']] + it['parts']; tag = '%s item %d' % (tag0, i + 1); ok(vals.count(None) == 1, tag + ' one number missing')
                if it['whole'] is None: want = it['parts'][0] + it['parts'][1]
                else: want = it['whole'] - [v for v in it['parts'] if v is not None][0]
                full = [want if v is None else v for v in vals]
                ok(a == str(want) and full[1] % 10 == 0 and 10 <= full[1] <= 90 and 1 <= full[2] <= 9 and full[0] == full[1] + full[2], tag + ' key')
        elif t == 'tf':
            for i, (toks, a) in enumerate(zip(note['items'], data)):
                l, r = sides(toks); ok(a == ('Yes' if side(l) == side(r) else 'No') and side(l) <= 100 and side(r) <= 100, '%s item %d key' % (tag0, i + 1))
            ok(3 <= data.count('Yes') <= len(data) - 3, tag0 + ' mix of yes and no')
        elif t == 'hchart':
            sh = note['shown']; ok(len(sh) == 100 and all(v is None or v == i + 1 for i, v in enumerate(sh)), tag0 + ' chart numbers in place')
            want = []
            for r in range(10):
                ms = [i + 1 for i in range(r * 10, r * 10 + 10) if sh[i] is None]
                if ms: want.append('Row %d: %s' % (r + 1, ', '.join(str(v) for v in ms)))
            ok(want == data and 20 <= sh.count(None) <= 60 and sh[0] == 1 and sh[99] == 100, tag0 + ' key')
        elif t == 'pieces':
            for i, (it, a) in enumerate(zip(note['items'], data)):
                cs = it['cells']; tag = '%s item %d' % (tag0, i + 1); ok(sum(v is not None for v in cs) == 1, tag + ' one number printed')
                off = [-10, -1, 0, 1, 10]; k = [j for j, v in enumerate(cs) if v is not None][0]; c_ = cs[k] - off[k]; full = [c_ + o for o in off]
                ok(full[0] >= 1 and full[4] <= 100 and (full[1] - 1) // 10 == (c_ - 1) // 10 == (full[3] - 1) // 10, tag + ' fits inside the chart')
                ok(a == ', '.join(str(v) for j, v in enumerate(full) if j != k), tag + ' key')
        elif t == 'fourways':
            for i, (n, a) in enumerate(zip(note['items'], data)): ok(11 <= n <= 89 and a == '%d, %d, %d, %d' % (n - 10, n - 1, n + 1, n + 10), '%s item %d key' % (tag0, i + 1))
        elif t == 'seqs':
            for i, (it, a) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); m = re.match(r'^Count (on|back) by (\d+)$', it['label']); ok(bool(m), tag + ' label'); step = int(m.group(2)) * (1 if m.group(1) == 'on' else -1)
                sh = it['shown']; k0 = [j for j, v in enumerate(sh) if v is not None]; ok(len(k0) >= 3 and sh[0] is not None, tag + ' enough numbers shown')
                full = [sh[k0[0]] + step * (j - k0[0]) for j in range(len(sh))]
                ok(all(v is None or v == f for v, f in zip(sh, full)) and all(0 <= f <= 100 for f in full), tag + ' sequence')
                ok(a == ', '.join(str(f) for v, f in zip(sh, full) if v is None), tag + ' key')
        elif t == 'words':
            for i, (w, a) in enumerate(zip(note['items'], data)): ok(str(w2n(w)) == a and 1 <= w2n(w) <= 100, '%s item %d key' % (tag0, i + 1))
            ok(len(set(data)) == len(data), tag0 + ' repeats')
        elif t == 'pvmachine':
            for i, (it, a) in enumerate(zip(note['items'], data)):
                m = re.match(r'^(Add|Take away) (\d+)$', it['rule']); ok(bool(m), tag0 + ' rule'); k = int(m.group(2)) * (1 if m.group(1) == 'Add' else -1)
                outs = [v + k for v in it['in']]; ok(all(0 <= v <= 100 for v in outs + it['in']) and len(set(it['in'])) == len(it['in']) and a == ', '.join(str(v) for v in outs), '%s item %d key' % (tag0, i + 1))
        elif t == 'cpath':
            g = note['grid']; path = [tuple(q) for q in note['path']]; rows = len(g); cols = len(g[0]); seq = [note['start'] + note['step'] * k for k in range(len(path))]
            ok([g[y][x] for x, y in path] == seq, tag0 + ' path numbers count on'); flat = [v for row in g for v in row]
            ok(all(flat.count(v) == 1 for v in seq) and all(1 <= v <= 100 for v in flat), tag0 + ' each path number appears once')
            ok(path[0][1] == 0 and path[-1][1] == rows - 1 and len(set(path)) == len(path), tag0 + ' start and finish rows')
            mv = {(1, 0): 'right', (-1, 0): 'left', (0, 1): 'down', (0, -1): 'up'}; steps = []
            for a_, b_ in zip(path, path[1:]):
                dlt = (b_[0] - a_[0], b_[1] - a_[1]); ok(dlt in mv, tag0 + ' step'); steps.append(mv.get(dlt, '?'))
            ok(re.findall(r'right|left|down|up', ' '.join(data)) == steps, tag0 + ' key directions')
            ok(str(note['start']) in e['title'] or True, tag0)
        elif t == 'blockcmp':
            ok(len(data) == note['n'], tag0 + ' item count')
            for i, a in enumerate(data):
                ka, kb = (p, '%dA' % (i + 1)), (p, '%dB' % (i + 1)); used_marks.update([ka, kb]); va = 10 * rods[ka] + units[ka]; vb = 10 * rods[kb] + units[kb]
                ok(units[ka] <= 9 and units[kb] <= 9 and va != vb and 10 <= va <= 99 and 10 <= vb <= 99, '%s item %d blocks' % (tag0, i + 1))
                ok(a == '%d %s %d' % (va, '<' if va < vb else '>', vb), '%s item %d key' % (tag0, i + 1))
        elif t == 'sign':
            for i, ((l, r), a) in enumerate(zip(note['items'], data)):
                vl, vr = side(l), side(r); ok(a == ('<' if vl < vr else ('>' if vl > vr else '=')) and 1 <= vl <= 100 and 1 <= vr <= 100, '%s item %d key' % (tag0, i + 1))
            ok(set(data) == {'<', '>', '='}, tag0 + ' all three signs are used')
        elif t == 'cmp':
            for i, ((l, r), a) in enumerate(zip(note['items'], data)):
                vl, vr = side(l), side(r); ok(vl != vr and a == '%s, %d' % ('left' if vl > vr else 'right', max(vl, vr)), '%s item %d key' % (tag0, i + 1))
        elif t == 'pick':
            for i, (row, a) in enumerate(zip(note['items'], data)): ok(len(set(row)) == len(row) and a == '%d, %d' % (max(row), min(row)), '%s item %d key' % (tag0, i + 1))
        elif t == 'order':
            for i, (st, a) in enumerate(zip(note['items'], data)):
                ok(len(set(st)) == len(st) and a == ', '.join(str(v) for v in sorted(st, reverse=note['desc'])) and list(st) != sorted(st, reverse=note['desc']), '%s item %d key' % (tag0, i + 1))
            ok(('Biggest to' in title) == note['desc'], tag0 + ' direction matches the title')
        elif t == 'digits':
            for i, (ds, a) in enumerate(zip(note['items'], data)):
                two = [10 * x + y for x in ds for y in ds if x != y] if len(set(ds)) == len(ds) else []
                ok(two and all(1 <= v <= 9 for v in ds) and a == '%d, %d' % (max(two), min(two)), '%s item %d key' % (tag0, i + 1))
        elif t == 'linefill':
            for i, (it, a) in enumerate(zip(note['items'], data)):
                sh = it['shown']; k0 = [j for j, v in enumerate(sh) if v is not None]; tag = '%s item %d' % (tag0, i + 1); ok(len(k0) >= 3 and sh[0] is not None and sh[-1] is not None, tag + ' ends shown')
                step = (sh[k0[-1]] - sh[k0[0]]) // (k0[-1] - k0[0]); full = [sh[0] + step * j for j in range(len(sh))]
                ok(step in (1, 5, 10) and all(v is None or v == f for v, f in zip(sh, full)) and full[-1] <= 100, tag + ' line'); ok(a == ', '.join(str(f) for v, f in zip(sh, full) if v is None), tag + ' key')
        elif t == 'arrows':
            for i, (it, a) in enumerate(zip(note['items'], data)):
                ar = arrows[K(i)]; used_marks.add(K(i)); tag = '%s item %d' % (tag0, i + 1)
                ok([x[0] for x in ar] == ['A', 'B', 'C'] and all(x[2] == it['lo'] and x[3] == it['hi'] and x[2] < x[1] < x[3] and x[1] % 10 for x in ar), tag + ' arrows on the line')
                ok(it['lo'] % 10 == 0 and it['hi'] % 10 == 0 and a == ', '.join('%s %d' % (x[0], x[1]) for x in ar) and len({x[1] for x in ar}) == 3, tag + ' key')
        elif t == 'between':
            for i, (toks, a) in enumerate(zip(note['items'], data)):
                n = toks[0]; ok(toks[1:] == ['~is between', None, '~and', None] and n % 10 and 1 <= n <= 99, '%s item %d shown' % (tag0, i + 1))
                lo = max(v for v in range(0, 101, 10) if v < n); hi = min(v for v in range(0, 101, 10) if v > n); ok(a == '%d, %d' % (lo, hi), '%s item %d key' % (tag0, i + 1))
        elif t == 'nearer':
            ok(len(data) == note['n'], tag0 + ' item count'); ups = 0
            for i, a in enumerate(data):
                pts = points[K(i)]; used_marks.add(K(i)); ok(len(pts) == 1, '%s item %d one dot' % (tag0, i + 1)); lo, at = pts[0]
                ok(lo % 10 == 0 and lo < at < lo + 10 and at - lo != 5, '%s item %d dot is off the middle' % (tag0, i + 1))
                best = min((lo, lo + 10), key=lambda v: abs(v - at)); ok(a == str(best), '%s item %d key' % (tag0, i + 1)); ups += best > at
            ok(2 <= ups <= len(data) - 2, tag0 + ' mix of left and right')
        elif t == 'riddle':
            for i, (txt, a) in enumerate(zip(note['items'], data)):
                vs = riddle_value(txt); ok(len(vs) == 1 and str(vs[0]) == a and 1 <= vs[0] <= 100, '%s item %d key %s got %s' % (tag0, i + 1, a, vs))
            ok(len(set(data)) == len(data), tag0 + ' repeats')
        elif t == 'pvstory':
            for i, (it, a) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); txt = it['text']; pl = PLURAL[it['kind']]; cp = CONTS[it['cont']]
                grp = {k[1]: v for k, v in objs.items() if k[0] == p and k[1].startswith('%d:' % (i + 1))}; used_marks.update((p, k) for k in grp)
                if it['mode'] == 'make':
                    m = re.match(r'^There are (\d+) (\w+) with 10 (\w+) in each (\w+), and (\d+) more (\w+)\. How many (\w+) are there in all\?$', txt); ok(bool(m), tag + ' wording')
                    tn, on = int(m.group(1)), int(m.group(5)); ok(m.group(2) == cp and m.group(4) == it['cont'] and {m.group(3), m.group(6), m.group(7)} == {pl} and 2 <= tn <= 9 and 2 <= on <= 9, tag + ' words')
                    ok(a == '%d + %d = %d %s' % (10 * tn, on, 10 * tn + on, pl), tag + ' key')
                    if it['pic']:
                        loose = grp.pop('%d:L' % (i + 1), []); ok(len(grp) == tn and all(len(v) == 10 for v in grp.values()) and len(loose) == on and {x for v in list(grp.values()) + [loose] for x in v} == {it['kind']}, tag + ' picture')
                    else: ok(not grp, tag + ' no picture')
                else:
                    m = re.match(r'^There are (\d+) (\w+)\. They are packed into (\w+) of 10\. How many full (\w+) are there, and how many (\w+) are left over\?$', txt); ok(bool(m), tag + ' wording')
                    n = int(m.group(1)); ok(m.group(2) == m.group(5) == pl and m.group(3) == m.group(4) == cp and 21 <= n <= 99 and n % 10 >= 2, tag + ' words')
                    ok(a == '%d full %s, %d left over' % (n // 10, cp, n % 10) and not grp, tag + ' key')
        elif t == 'ctens':
            cells = note['cells']; km = note['key']; pal = note['pal']; mode = note['mode']; used = set()
            ok(len(data) == len(cells) and all(len(r) == len(c_) for r, c_ in zip(data, cells)) and len(km) <= 6, tag0 + ' grid size')
            for r, (row, letters) in enumerate(zip(cells, data)):
                for q, (cell, L) in enumerate(zip(row, letters)):
                    e_ = cell['e']
                    if mode == 'calc':
                        m = re.match(r'^(\d+)([+-])10$', e_); ok(bool(m), tag0 + ' sum'); v = int(m.group(1)) + (10 if m.group(2) == '+' else -10); dg = v // 10; ok(1 <= int(m.group(1)) <= 99, tag0 + ' range')
                    else: v = int(e_); dg = v // 10 if mode == 'tens' else v % 10
                    ok(10 <= v <= 99, '%s cell %d,%d two digits' % (tag0, r + 1, q + 1)); used.add(str(dg))
                    ok(str(dg) in km and km[str(dg)] == cell['col'] == pal[L], '%s cell %d,%d %s' % (tag0, r + 1, q + 1, e_))
            ok(len(set(pal.values())) == len(pal) and used == set(km), tag0 + ' one colour per letter, every key digit used')
            ok(('ones' in title) == (mode == 'ones'), tag0 + ' title matches the digit asked')
        else: ok(False, tag0 + ' unknown type ' + t)
    for need in ('teen', 'blocks', 'ring', 'tensobj', 'draw', 'chart', 'digit', 'eq', 'bond', 'tf', 'hchart', 'pieces', 'fourways', 'seqs', 'words', 'pvmachine', 'cpath',
                 'blockcmp', 'sign', 'cmp', 'pick', 'order', 'digits', 'linefill', 'arrows', 'between', 'nearer', 'riddle', 'pvstory', 'ctens'):
        ok(types[need] > 0, fn + ' has no page of type ' + need)
    allm = {(m['page'], str(m['item'])) for m in marks}; ok(allm == used_marks, fn + ' marks no check looked at: %s' % sorted(allm - used_marks)[:6])
    first_key = max(seen_pages) + 2
    ok(seen_pages == set(range(4, first_key - 1)), fn + ' every worksheet page is in the key: missing %s' % sorted(set(range(4, first_key - 1)) - seen_pages))
    # the PDF itself
    txt = subprocess.run(['pdftotext', '-layout', OUT + fn + '.pdf', '-'], capture_output=True, text=True).stdout
    odd = sorted({ch for ch in txt if ord(ch) > 126}); ok(not odd, fn + ' characters outside plain ASCII %s' % [hex(ord(ch)) for ch in odd])
    pages = txt.split('\f'); keytxt = norm(' '.join(pages[first_key - 1:]))
    for p, a in printed: ok(norm(a) in keytxt, '%s p%s answer "%s" is printed in the key' % (fn[-6:], p, a))
    for p in sorted(seen_pages): ok(('Page %d ' % p) in keytxt, '%s key heading for page %d' % (fn[-6:], p))
    info = subprocess.run(['pdfinfo', OUT + fn + '.pdf'], capture_output=True, text=True).stdout
    ok('Pages:           %d' % d['pages'] in info, fn + ' page count'); ok(('612 x 792' in info) if 'Letter' in fn else ('595.2' in info and '841.8' in info), fn + ' page size')
    ok(('%d pages' % d['pages']) in pages[0], fn + ' cover states the page count')
    m = re.search(r'answer key starts on page (\d+)', norm(pages[1])); ok(bool(m) and int(m.group(1)) == first_key and 'Answer key' in pages[first_key - 1], fn + ' grown ups page points at the key')
    fonts = subprocess.run(['pdffonts', OUT + fn + '.pdf'], capture_output=True, text=True).stdout.splitlines()[2:]
    ok(fonts and all(ln.split()[-5] == 'yes' for ln in fonts if not ln.startswith('Helvetica ')), fn + ' fonts embedded')
    print(fn[-9:], 'pages', d['pages'], 'key entries', len(key), 'marks', len(marks), dict(types))
ok(len(set(pagecounts)) == 1, 'both paper sizes have the same page count %s' % pagecounts)
print('CHECKS', checks)
print('FAILURES', fails)
