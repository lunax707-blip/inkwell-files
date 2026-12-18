# Independent check of Division Worksheets, Divide by 1 to 10. Reads the manifest written by division.py (every equation
# as shown, every object, box, dot, jump and grid number as drawn, plus the printed answer key) and works every answer out
# again without using the builder's own answer logic. Also reads the PDF text for banned characters, page counts, page
# sizes and embedded fonts. Must print FAILURES 0 before listing.
import json, subprocess, re, collections, itertools
from fractions import Fraction

OUT = '/home/claude/book/out/division/'
FILES = ['Division_Worksheets_Divide_by_1_to_10_US_Letter', 'Division_Worksheets_Divide_by_1_to_10_A4']
X = chr(0xD7); D = chr(0xF7)
PLURAL = {'star': 'stars', 'apple': 'apples', 'balloon': 'balloons', 'car': 'cars', 'boat': 'boats', 'flower': 'flowers', 'leaf': 'leaves',
          'kite': 'kites', 'ball': 'balls', 'house': 'houses', 'tree': 'trees', 'cupcake': 'cupcakes', 'rocket': 'rockets',
          'umbrella': 'umbrellas', 'heart': 'hearts'}
CONTS = {'bowl': 'bowls', 'vase': 'vases', 'tray': 'trays', 'box': 'boxes', 'bunch': 'bunches', 'row': 'rows', 'page': 'pages', 'bag': 'bags'}
fails = 0; checks = 0


def ok(cond, msg):
    global fails, checks
    checks += 1
    if not cond: fails += 1; print('FAIL', msg)


def side(toks):
    """Value of one side, worked left to right with one kind of sign. None when a division does not come out whole."""
    ops = set(toks[1::2]); assert len(ops) <= 1 and ops <= {'+', '-', 'x', 'd'}, toks
    v = Fraction(toks[0])
    for o, n in zip(toks[1::2], toks[2::2]):
        if o == '+': v += n
        elif o == '-': v -= n
        elif o == 'x': v *= n
        else:
            if n == 0 or v % n: return None
            v /= n
    return v


def sides(toks):
    out = [[]]
    for t in toks:
        if t == '=': out.append([])
        else: out[-1].append(t)
    return out


def solve(toks):
    """All ways to fill the empty boxes (0 to 100) and sign circles (times or divide). Returns (answers as text, full line)."""
    if '~r' in toks:
        ok(len(toks) == 7 and toks[1] == 'd' and toks[3] == '=' and toks[4] is None and toks[5] == '~r' and toks[6] is None, 'remainder layout %s' % toks)
        a, b = toks[0], toks[2]; return [(['%d' % q, '%d' % r], toks) for q in range(101) for r in range(b) if b * q + r == a]
    if isinstance(toks[0], str) and toks[0] == '~Half of':
        ok(len(toks) == 4 and toks[2] == '~is' and toks[3] is None, 'half layout'); return [(['%d' % h], toks) for h in range(101) if h + h == toks[1]]
    ok(not any(isinstance(t, str) and t[0] == '~' for t in toks), 'word in an equation %s' % toks)
    slots = [i for i, t in enumerate(toks) if t is None or t == '?']; sols = []; assert len(slots) <= 2
    for combo in itertools.product(*[range(101) if toks[i] is None else ('x', 'd') for i in slots]):
        t = list(toks)
        for i, v in zip(slots, combo): t[i] = v
        vals = [side(s) for s in sides(t)]
        if None not in vals and len(set(vals)) == 1: sols.append(([{'x': 'times', 'd': 'divide'}.get(v, str(v)) for v in combo], t))
    return sols


def check_line(toks, tag, half=False):
    sols = solve(toks); ok(len(sols) == 1, tag + ' has %d solutions' % len(sols))
    if not sols: return None
    ans, full = sols[0]
    if '~r' in toks: ok(int(ans[1]) > 0 and 2 <= toks[2] <= 10 and int(ans[0]) <= 10, tag + ' remainder range'); return ans
    if toks[0] == '~Half of': return ans
    for s in sides(full):
        v = side(s); ok(0 <= v <= 100, tag + ' out of range')
        if 'x' in s: ok(all(0 <= n <= 10 for n in s[0::2]), tag + ' factor above 10')
        if 'd' in s: ok(len(s) == 3 and 1 <= s[2] <= 10 and (v <= 10 or (half and s[2] == 2 and v <= 20)) and s[0] <= 100, tag + ' division outside the tables')
    return ans


def norm(s): return re.sub(r'\s+', ' ', s.strip())


def route(g_ok, path, rows, tag0, data):
    mv = {(1, 0): 'right', (-1, 0): 'left', (0, 1): 'down', (0, -1): 'up'}; steps = []
    ok(g_ok == set(path) and len(set(path)) == len(path), tag0 + ' allowed boxes are exactly the path')
    ok(path[0][1] == 0 and path[-1][1] == rows - 1, tag0 + ' start and finish rows')
    for a_, b_ in zip(path, path[1:]):
        dlt = (b_[0] - a_[0], b_[1] - a_[1]); ok(dlt in mv, tag0 + ' step'); steps.append(mv.get(dlt, '?'))
    for k, (x, y) in enumerate(path):
        nb_ = sum((x + dx, y + dy) in g_ok for dx, dy in mv); ok(nb_ == (1 if k in (0, len(path) - 1) else 2), tag0 + ' one route only at %d,%d' % (x, y))
    ok(re.findall(r'right|left|down|up', ' '.join(data)) == steps, tag0 + ' key directions')


pagecounts = []
for fn in FILES:
    d = json.load(open(OUT + fn + '.json')); key = d['key']; marks = d['marks']; pagecounts.append(d['pages'])
    objs = collections.defaultdict(list); dots = collections.defaultdict(set); ndots = collections.Counter(); hops = collections.defaultdict(list)
    boxes = collections.Counter(); starts = collections.defaultdict(list)
    for m in marks:
        k = (m['page'], str(m['item']))
        if m['type'] == 'obj': objs[k].append(m['kind'])
        elif m['type'] == 'dot': dots[k].add((m['r'], m['q'])); ndots[k] += 1
        elif m['type'] == 'hop': hops[k].append((m['a'], m['b']))
        elif m['type'] == 'box': boxes[k] += 1
        elif m['type'] == 'start': starts[k].append(m['at'])
        else: ok(False, 'unknown mark ' + m['type'])
    seen_pages = set(); printed = []; types = collections.Counter()
    for e in key:
        p, title, data, note = e['page'], e['title'], e['data'], e['note']; t = note['t']; types[t] += 1
        tag0 = '%s p%s %s' % (fn[-6:], p, title); ok(p not in seen_pages, tag0 + ' two key entries for one page'); seen_pages.add(p)
        if e['kind'] == 'plain': printed += [(p, a) for a in data]
        elif t == 'dlearn': printed.append((p, ', '.join(data)))
        elif e['kind'] == 'text': printed += [(p, '%d. %s' % (i + 1, a)) for i, a in enumerate(data)]
        if 'items' in note and t != 'dlearn': ok(len(data) == len(note['items']) and len(data) > 0, tag0 + ' item count')
        if t in ('share', 'circle'):
            for i, (it, a) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); ob = objs[(p, str(i + 1))]; n = len(ob); t1, t2 = it['shown']
                ok(n >= 2 and set(ob) == {it['kind']}, tag + ' objects of one kind')
                if t == 'share':
                    g = boxes[(p, str(i + 1))]; ok(g >= 2 and n % g == 0 and n // g <= 10, tag + ' shares out evenly')
                    ok(t1 == [n, '~shared between', g] and t2 == [n, 'd', g, '=', None], tag + ' numbers match the picture'); ok(a == str(n // g) and check_line(t2, tag) == [a], tag + ' key')
                elif note['rem']:
                    s_ = t2[2]; q, r = divmod(n, s_)
                    ok(t1 == [None, '~groups and', None, '~left over'] and t2 == [n, 'd', s_, '=', None, '~r', None], tag + ' shown'); ok(r > 0 and q >= 1, tag + ' has a remainder')
                    ok(a == '%d r %d' % (q, r) and check_line(t2, tag) == [str(q), str(r)], tag + ' key')
                else:
                    s_ = t1[2]; ok(t1 == [None, '~groups of', s_] and t2 == [n, 'd', s_, '=', None] and n % s_ == 0, tag + ' numbers match the picture')
                    ok(a == str(n // s_) and check_line(t2, tag) == [a], tag + ' key')
        elif t == 'jumpback':
            for i, (it, a) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); t1, t2 = it['shown']; st, s = t1[0], t1[2]; hs = hops[(p, str(i + 1))]
                ok(t1 == [st, '~in jumps of', s] and t2 == [st, 'd', s, '=', None] and st % s == 0 and check_line(t2, tag) == [a], tag + ' key')
                ok(st <= note['hi'] and starts[(p, str(i + 1))] == [st], tag + ' start dot on the line')
                if note['drawn']: ok(hs == [(st - s * j, st - s * j - s) for j in range(st // s)] and hs[-1][1] == 0 and len(hs) == int(a), tag + ' jumps as drawn')
                else: ok(not hs, tag + ' no jumps drawn')
        elif t == 'darray':
            for i, (it, a) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); ds = dots[(p, str(i + 1))]; R = len({r for r, q in ds}); C = len({q for r, q in ds}); t1, t2 = it['shown']
                ok(len(ds) == R * C == ndots[(p, str(i + 1))] and R >= 2 and C >= 2 and R <= 10 and C <= 10, tag + ' full grid of dots')
                if note['two']:
                    ok(R != C and t1 == [R * C, 'd', R, '=', None] and t2 == [R * C, 'd', C, '=', None], tag + ' numbers match the dots')
                    ok(a == '%d, %d' % (C, R) and check_line(t1, tag) == [str(C)] and check_line(t2, tag) == [str(R)], tag + ' key')
                else:
                    ok(t1 == [R * C, '~dots in', R, '~rows'] and t2 == [R * C, 'd', R, '=', None], tag + ' numbers match the dots'); ok(a == str(C) and check_line(t2, tag) == [a], tag + ' key')
        elif t == 'eq':
            flat = [json.dumps(it) for it in note['items']]; ok(len(set(flat)) == len(flat), tag0 + ' repeats a problem'); fulls = []
            for i, (lines, a) in enumerate(zip(note['items'], data)):
                got = [check_line(ln, '%s item %d' % (tag0, i + 1), half=title == 'Halve, then halve again') for ln in lines]      # that page halves numbers up to 40
                if None in got: ok(False, '%s item %d unsolved' % (tag0, i + 1)); continue
                want = ' r '.join(got[0]) if len(lines) == 1 and '~r' in lines[0] else ', '.join(v for g in got for v in g)
                ok(want == a, '%s item %d key %s' % (tag0, i + 1, a)); fulls.append([solve(ln)[0][1] for ln in lines])
            m = re.match(r'^Practice dividing by (\d+)$', title)
            if m:
                n = int(m.group(1)); ok(len(data) == 20, tag0 + ' twenty problems')
                for i, fl in enumerate(fulls):
                    l = sides(fl[0])[0]; ok(l[1] == 'd' and (l[2] == n or l[0] // l[2] == n), '%s item %d uses %d' % (tag0, i + 1, n))
            m = re.match(r'^(Mixed practice|Challenge): divide by ([\d, and]+)$', title)
            if m:
                ns = {int(v) for v in re.findall(r'\d+', m.group(2))}
                for i, fl in enumerate(fulls): l = sides(fl[0])[0]; ok(l[1] == 'd' and l[2] in ns, '%s item %d divides by one of %s' % (tag0, i + 1, sorted(ns)))
            if title.startswith('Challenge'): ok(len(data) == 30, tag0 + ' thirty problems')
        elif t == 'dfamily':
            for i, ((wh, p1, p2), a) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); ok(p1 * p2 == wh and p1 != p2 and 2 <= p1 <= 10 and 2 <= p2 <= 10, tag + ' is a family')
                ok(a == ',  '.join(['%d %s %d = %d' % (p1, X, p2, p1 * p2), '%d %s %d = %d' % (p2, X, p1, p1 * p2), '%d %s %d = %d' % (wh, D, p1, wh // p1), '%d %s %d = %d' % (wh, D, p2, wh // p2)]), tag + ' key')
        elif t == 'tri':
            for i, (it, a) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); vals = [it['top']] + it['bottom']; ok(vals.count(None) == 1, tag + ' one number missing')
                if it['top'] is None: want = it['bottom'][0] * it['bottom'][1]
                else:
                    known = [v for v in it['bottom'] if v is not None][0]; ok(it['top'] % known == 0, tag + ' divides evenly'); want = it['top'] // known
                ok(a == str(want) and 2 <= want <= 100, tag + ' key')
                full = [want if v is None else v for v in vals]; ok(full[1] <= 10 and full[2] <= 10 and full[0] == full[1] * full[2], tag + ' in the tables')
        elif t == 'dlearn':
            n = note['n']; ok(note['items'] == [[n * k, 'd', n, '=', None] for k in range(1, 11)], tag0 + ' facts in order')
            ok(data == [str(k) for k in range(1, 11)] and all(check_line(it, tag0) == [a] for it, a in zip(note['items'], data)), tag0 + ' key')
            ok(note['strip'] == [n, 2 * n] + [None] * 8, tag0 + ' strip'); ok(title == 'Divide by %d' % n, tag0 + ' title')
        elif t == 'dwheel':
            for i, (it, a) in enumerate(zip(note['items'], data)):
                n = it['n']; ok(sorted(it['inner']) == [n * k for k in range(1, 11)] and a == ', '.join(str(v // n) for v in it['inner']), '%s wheel %d' % (tag0, i + 1))
        elif t == 'dmachine':
            for i, (it, a) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); m = re.match(r'^Divide by (\d+)$', it['rule']); ok(bool(m), tag + ' rule'); k = int(m.group(1))
                ok(all(v % k == 0 and 1 <= v // k <= 10 for v in it['in']) and len(set(it['in'])) == len(it['in']) and 2 <= k <= 10, tag + ' inputs')
                ok(a == ', '.join(str(v // k) for v in it['in']), tag + ' key')
        elif t == 'mpath':
            g = note['grid']; path = [tuple(q) for q in note['path']]; n = note['n']; rows = len(g); cols = len(g[0])
            ok(all(1 <= g[y][x] <= 100 for y in range(rows) for x in range(cols)), tag0 + ' range')
            ok(all(g[y][x] <= 10 * n for (x, y) in path), tag0 + ' path numbers are in the table')
            route({(x, y) for y in range(rows) for x in range(cols) if g[y][x] % n == 0}, path, rows, tag0, data)
        elif t == 'path':
            g = note['grid']; path = [tuple(q) for q in note['path']]; rows = len(g); cols = len(g[0]); val = {}
            for y in range(rows):
                for x in range(cols):
                    a_, b_ = [int(v) for v in g[y][x].split('/')]; ok(a_ % b_ == 0 and 2 <= b_ <= 10 and 1 <= a_ // b_ <= 10, '%s box %d,%d' % (tag0, x, y)); val[(x, y)] = a_ // b_
            ok(len({g[y][x] for x, y in path}) == len(path), tag0 + ' no fact twice on the path')
            route({q for q, v in val.items() if v == note['target']}, path, rows, tag0, data)
        elif t == 'color':
            cells = note['cells']; km = note['key']; pal = note['pal']
            ok(len(data) == len(cells) and all(len(r) == len(c_) for r, c_ in zip(data, cells)), tag0 + ' grid size'); ok(len(km) <= 8, tag0 + ' key chips fit')
            used = set()
            for r, (row, letters) in enumerate(zip(cells, data)):
                for q, (cell, L) in enumerate(zip(row, letters)):
                    a_, b_ = [int(x) for x in cell['e'].split('/')]; ok(a_ % b_ == 0, '%s cell %d,%d whole' % (tag0, r + 1, q + 1)); v = a_ // b_; used.add(str(v))
                    ok(str(v) in km and km[str(v)] == cell['col'] == pal[L], '%s cell %d,%d %s' % (tag0, r + 1, q + 1, cell['e']))
                    ok(2 <= b_ <= 10 and 1 <= v <= 10, '%s cell %d,%d range' % (tag0, r + 1, q + 1))
            ok(len(set(pal.values())) == len(pal), tag0 + ' one colour per letter'); ok(used == set(km), tag0 + ' every key answer is used')
        elif t == 'tf':
            for i, (toks, a) in enumerate(zip(note['items'], data)):
                l, r = sides(toks); vl = side(l); ok(vl is not None and l[1] == 'd' and 2 <= l[2] <= 10 and vl <= 10, tag0 + ' range')
                ok(a == ('Yes' if vl == side(r) else 'No'), '%s item %d key' % (tag0, i + 1))
            ok(3 <= data.count('Yes') <= len(data) - 3, tag0 + ' mix of yes and no')
        elif t == 'cmp':
            for i, ((l, r), a) in enumerate(zip(note['items'], data)):
                vl, vr = side(l), side(r); ok(vl is not None and vr is not None and vl != vr, '%s item %d whole and no tie' % (tag0, i + 1))
                ok(a == '%s, %d' % ('left' if vl > vr else 'right', max(vl, vr)), '%s item %d key' % (tag0, i + 1))
        elif t == 'dstory':
            for i, (it, a) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); grp = {k[1]: v for k, v in objs.items() if k[0] == p and k[1].startswith('%d:' % (i + 1))}
                ns = [int(v) for v in re.findall(r'\d+', it['text'])]; ok(len(ns) == 2 and ns[0] % ns[1] == 0 and 2 <= ns[1] <= 10 and 2 <= ns[0] // ns[1] <= 10, tag + ' two numbers')
                pl = PLURAL[it['kind']]; cp = CONTS[it['cont']]; q = ns[0] // ns[1]; txt = it['text']
                ok(txt.startswith('There are %d %s' % (ns[0], pl)), tag + ' opens with the total')
                if it['mode'] == 'share':
                    ok(('in %d %s.' % (ns[1], cp)) in txt and 'has the same number' in txt and txt.endswith('How many %s are in each %s?' % (pl, it['cont'])), tag + ' wording')
                    ok(a == '%d %s %d = %d %s' % (ns[0], D, ns[1], q, pl), tag + ' key %s' % a); g, k_ = ns[1], q
                else:
                    ok(('Each %s has %d %s.' % (it['cont'], ns[1], pl)) in txt and txt.endswith('How many %s are there?' % cp), tag + ' wording')
                    ok(a == '%d %s %d = %d %s' % (ns[0], D, ns[1], q, cp), tag + ' key %s' % a); g, k_ = q, ns[1]
                if it['pic']: ok(len(grp) == g and {len(v) for v in grp.values()} == {k_} and {x for v in grp.values() for x in v} == {it['kind']}, tag + ' picture')
                else: ok(len(grp) == 0, tag + ' no picture')
        else: ok(False, tag0 + ' unknown type ' + t)
    for need in ('share', 'circle', 'jumpback', 'darray', 'eq', 'dfamily', 'tri', 'dlearn', 'dwheel', 'dmachine', 'mpath', 'path', 'color', 'tf', 'cmp', 'dstory'):
        ok(types[need] > 0, fn + ' has no page of type ' + need)
    ok(types['dlearn'] == 9, fn + ' nine learn pages')
    # every worksheet page (4 to the page before the certificate) has a key entry
    first_key = max(seen_pages) + 2
    ok(seen_pages == set(range(4, first_key - 1)), fn + ' every worksheet page is in the key: missing %s' % sorted(set(range(4, first_key - 1)) - seen_pages))
    # the PDF itself
    txt = subprocess.run(['pdftotext', '-layout', OUT + fn + '.pdf', '-'], capture_output=True, text=True).stdout
    for ch, nm in [(chr(0x2014), 'em dash'), (chr(0x2013), 'en dash'), (chr(0xB7), 'middle dot'), (chr(0x2022), 'bullet'), (chr(0x2015), 'bar'), (chr(0x2012), 'figure dash'), (chr(0x2212), 'minus sign')]:
        ok(ch not in txt, fn + ' contains ' + nm)
    odd = sorted({ch for ch in txt if ord(ch) > 126 and ch not in (X, D)}); ok(not odd, fn + ' other characters %s' % [hex(ord(ch)) for ch in odd])
    pages = txt.split('\f'); keytxt = norm(' '.join(pages[first_key - 1:]))
    for p, a in printed:
        for part in a.split(',  '): ok(norm(part) in keytxt, '%s p%s answer "%s" is printed in the key' % (fn[-6:], p, part))
    for p in sorted(seen_pages): ok(('Page %d ' % p) in keytxt, '%s key heading for page %d' % (fn[-6:], p))
    info = subprocess.run(['pdfinfo', OUT + fn + '.pdf'], capture_output=True, text=True).stdout
    ok('Pages:           %d' % d['pages'] in info, fn + ' page count'); ok(('612 x 792' in info) if 'Letter' in fn else ('595.2' in info and '841.8' in info), fn + ' page size')
    ok(('%d pages' % d['pages']) in pages[0], fn + ' cover states the page count')
    fonts = subprocess.run(['pdffonts', OUT + fn + '.pdf'], capture_output=True, text=True).stdout.splitlines()[2:]
    ok(fonts and all(ln.split()[-5] == 'yes' for ln in fonts if not ln.startswith('Helvetica ')), fn + ' fonts embedded')
    print(fn[-9:], 'pages', d['pages'], 'key entries', len(key), 'marks', len(marks))
ok(len(set(pagecounts)) == 1, 'both paper sizes have the same page count %s' % pagecounts)
print('CHECKS', checks)
print('FAILURES', fails)
