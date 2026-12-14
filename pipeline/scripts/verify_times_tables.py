# Independent check of Multiplication Worksheets, Times Tables 1 to 10. Reads the manifest written by times_tables.py
# (every equation as shown, every object, dot, jump and grid number as drawn, plus the printed answer key) and works
# every answer out again without using the builder's own answer logic. Also reads the PDF text for banned characters,
# page counts, page sizes and embedded fonts. Must print FAILURES 0 before listing.
import json, subprocess, re, collections, itertools

OUT = '/home/claude/book/out/times/'
FILES = ['Multiplication_Worksheets_Times_Tables_1_to_10_US_Letter', 'Multiplication_Worksheets_Times_Tables_1_to_10_A4']
X = chr(0xD7)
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
    """Value of one side: numbers joined only by + or only by times."""
    ops = set(toks[1::2]); assert len(ops) <= 1 and ops <= {'+', 'x'}, toks
    v = toks[0]
    for o, n in zip(toks[1::2], toks[2::2]): v = v + n if o == '+' else v * n
    return v


def sides(toks):
    out = [[]]
    for t in toks:
        if t == '=': out.append([])
        else: out[-1].append(t)
    return out


def solve(toks):
    slots = [i for i, t in enumerate(toks) if t is None]; sols = []; assert len(slots) <= 2
    for combo in itertools.product(range(101), repeat=len(slots)):
        t = list(toks)
        for i, v in zip(slots, combo): t[i] = v
        if len(set(side(s) for s in sides(t))) == 1: sols.append((combo, t))
    return sols


def check_line(toks, tag):
    sols = solve(toks); ok(len(sols) == 1, tag + ' has %d solutions' % len(sols))
    if not sols: return None
    combo, full = sols[0]
    for s in sides(full):
        ok(0 <= side(s) <= 100, tag + ' out of range')
        if 'x' in s: ok(all(0 <= n <= 10 for n in s[0::2]), tag + ' factor above 10')
    return ', '.join(str(v) for v in combo)


def norm(s): return re.sub(r'\s+', ' ', s.strip())


pagecounts = []
for fn in FILES:
    d = json.load(open(OUT + fn + '.json')); key = d['key']; marks = d['marks']; pagecounts.append(d['pages'])
    objs = collections.defaultdict(list); dots = collections.defaultdict(set); ndots = collections.Counter(); hops = collections.defaultdict(list)
    for m in marks:
        k = (m['page'], str(m['item']))
        if m['type'] == 'obj': objs[k].append(m['kind'])
        elif m['type'] == 'dot': dots[k].add((m['r'], m['q'])); ndots[k] += 1
        elif m['type'] == 'hop': hops[k].append((m['a'], m['b']))
        else: ok(False, 'unknown mark ' + m['type'])
    seen_pages = set(); printed = []
    for e in key:
        p, title, data, note = e['page'], e['title'], e['data'], e['note']; t = note['t']
        tag0 = '%s p%s %s' % (fn[-6:], p, title); ok(p not in seen_pages, tag0 + ' two key entries for one page'); seen_pages.add(p)
        if e['kind'] == 'plain': printed += [(p, a) for a in data]
        elif t == 'learn': printed.append((p, ', '.join(data)))
        elif e['kind'] == 'text': printed += [(p, '%d. %s' % (i + 1, a)) for i, a in enumerate(data)]
        if 'items' in note and t != 'learn': ok(len(data) == len(note['items']) and len(data) > 0, tag0 + ' item count')
        if t == 'skip':
            for i, (it, a) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); sh = it['shown']; known = [(k, v) for k, v in enumerate(sh) if v is not None]
                steps = {(v2 - v1) / (k2 - k1) for (k1, v1), (k2, v2) in itertools.combinations(known, 2)}
                ok(len(steps) == 1 and steps == {it['step']}, tag + ' step'); st = it['step']
                full = [known[0][1] + st * (k - known[0][0]) for k in range(len(sh))]; miss = ', '.join(str(full[k]) for k, v in enumerate(sh) if v is None)
                ok(0 <= min(full) and max(full) <= 100 and miss, tag + ' range')
                ok(it['rule'] or any(sh[k] is not None and sh[k + 1] is not None for k in range(len(sh) - 1)), tag + ' two neighbours shown when the rule is hidden')
                ok(a == (miss if it['rule'] else 'by %d: %s' % (st, miss)), tag + ' key %s' % a)
        elif t == 'hundred':
            ok(note['shown'] == list(range(1, 101)), tag0 + ' chart numbers'); want = []
            for lab, step in note['tasks']:
                vals = [v for v in range(1, 101) if v % step == 0]
                for k in range(0, len(vals), 10): want.append((lab + ': ' if k == 0 else '') + ', '.join(map(str, vals[k:k + 10])) + (',' if k + 10 < len(vals) else ''))
            ok(data == want, tag0 + ' key')
        elif t == 'mpath':
            g = note['grid']; path = [tuple(q) for q in note['path']]; n = note['n']; rows = len(g); cols = len(g[0])
            T = {(x, y) for y in range(rows) for x in range(cols) if g[y][x] % n == 0}
            ok(all(1 <= g[y][x] <= 100 for y in range(rows) for x in range(cols)), tag0 + ' range')
            ok(T == set(path) and len(set(path)) == len(path), tag0 + ' table boxes are exactly the path')
            ok(all(g[y][x] <= 10 * n or note['ordered'] for (x, y) in path), tag0 + ' path numbers are in the table')
            if note['ordered']: ok([g[y][x] for x, y in path] == [n * (k + 1) for k in range(len(path))], tag0 + ' counts in order')
            ok(path[0][1] == 0 and path[-1][1] == rows - 1, tag0 + ' start and finish rows')
            mv = {(1, 0): 'right', (-1, 0): 'left', (0, 1): 'down', (0, -1): 'up'}; steps = []
            for a_, b_ in zip(path, path[1:]):
                dlt = (b_[0] - a_[0], b_[1] - a_[1]); ok(dlt in mv, tag0 + ' step'); steps.append(mv.get(dlt, '?'))
            for k, (x, y) in enumerate(path):
                nb_ = sum((x + dx, y + dy) in T for dx, dy in mv); ok(nb_ == (1 if k in (0, len(path) - 1) else 2), tag0 + ' one route only at %d,%d' % (x, y))
            ok(re.findall(r'right|left|down|up', ' '.join(data)) == steps, tag0 + ' key directions')
        elif t in ('groups', 'story'):
            for i, (it, a) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); grp = {k[1]: v for k, v in objs.items() if k[0] == p and k[1].startswith('%d:' % (i + 1))}
                g = len(grp); sizes = {len(v) for v in grp.values()}; kinds = {x for v in grp.values() for x in v}
                if t == 'groups':
                    ok(g >= 2 and len(sizes) == 1 and kinds == {it['kind']}, tag + ' equal groups of one kind'); n = sizes.pop() if sizes else 0
                    if note['write']: ok(it['shown'] == [[None, '~groups of', None], [None, 'x', None, '=', None]], tag + ' shown'); ok(a == '%d groups of %d,  %d %s %d = %d' % (g, n, g, X, n, g * n), tag + ' key')
                    else: ok(it['shown'] == [[g, '~groups of', n], [g, 'x', n, '=', None]], tag + ' numbers match the picture'); ok(a == str(g * n) and check_line(it['shown'][1], tag) == a, tag + ' key')
                    ok(2 <= n <= 10 and g <= 10, tag + ' range')
                else:
                    ns = [int(v) for v in re.findall(r'\d+', it['text'])]; ok(len(ns) == 2 and min(ns) >= 2 and max(ns) <= 10, tag + ' two numbers'); pl = PLURAL[it['kind']]
                    ok(a == '%d %s %d = %d %s' % (ns[0], X, ns[1], ns[0] * ns[1], pl), tag + ' key %s' % a)
                    ok(it['text'].count(pl) >= 2 and CONTS[it['cont']] in it['text'] and 'Each ' + it['cont'] + ' has' in it['text'] and 'in all?' in it['text'], tag + ' wording')
                    if it['pic']: ok(g == ns[0] and sizes == {ns[1]} and kinds == {it['kind']}, tag + ' picture')
                    else: ok(g == 0, tag + ' no picture')
        elif t == 'array':
            for i, (it, a) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); ds = dots[(p, str(i + 1))]; R = len({r for r, q in ds}); C = len({q for r, q in ds})
                ok(len(ds) == R * C == ndots[(p, str(i + 1))] and R >= 2 and C >= 2 and R <= 10 and C <= 10, tag + ' full grid of dots')
                line = it['shown'][-1]
                if note['write']: ok(it['shown'] == [[None, '~rows of', None], [None, 'x', None, '=', None]], tag + ' shown'); ok(a == '%d rows of %d,  %d %s %d = %d' % (R, C, R, X, C, R * C), tag + ' key')
                else:
                    ok(line == [R, 'x', C, '=', None], tag + ' numbers match the dots'); ok(a == str(R * C) and check_line(line, tag) == a, tag + ' key')
                    if not note['pair']: ok(it['shown'][0] == [R, '~rows of', C], tag + ' sentence')
                if note['pair'] and i % 2:
                    prev = note['items'][i - 1]['shown'][-1]; ok(prev[0] == line[2] and prev[2] == line[0] and prev[0] != prev[2], tag + ' is the pair turned around')
        elif t == 'drawarray':
            for i, (it, a) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); ok(2 <= it['rows'] <= it['grid'][0] and 2 <= it['each'] <= it['grid'][1], tag + ' fits the grid')
                ok(it['shown'] == [it['rows'], 'x', it['each'], '=', None] and check_line(it['shown'], tag) == a, tag + ' key')
        elif t == 'jump':
            for i, (it, a) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); t1, t2 = it['shown']; k, s = t1[0], t1[2]; hs = hops[(p, str(i + 1))]
                ok(t1 == [k, '~jumps of', s] and t2 == [k, 'x', s, '=', None] and check_line(t2, tag) == a, tag + ' key'); ok(k * s <= note['hi'], tag + ' on the line')
                if note['drawn']: ok(hs == [(s * j, s * j + s) for j in range(k)], tag + ' jumps as drawn')
                else: ok(not hs, tag + ' no jumps drawn')
        elif t == 'eq':
            flat = [json.dumps(it) for it in note['items']]; ok(len(set(flat)) == len(flat), tag0 + ' repeats a problem')
            for i, (lines, a) in enumerate(zip(note['items'], data)):
                got = [check_line(ln, '%s item %d' % (tag0, i + 1)) for ln in lines]
                ok(None not in got and ', '.join(got) == a, '%s item %d key %s' % (tag0, i + 1, a))
            m = re.match(r'^Practice the (\d+) times table$', title)
            if m:
                n = int(m.group(1)); ok(len(data) == 20, tag0 + ' twenty problems')
                for i, lines in enumerate(note['items']):
                    full = solve(lines[0])[0][1]; l = sides(full)[0]; ok(n in l[0::2] and 'x' in l, '%s item %d is in the table' % (tag0, i + 1))
        elif t == 'learn':
            n = note['n']; ok(note['items'] == [[n, 'x', k, '=', None] for k in range(1, 11)], tag0 + ' facts in order')
            ok(data == [str(n * k) for k in range(1, 11)], tag0 + ' key'); ok(note['strip'] == [n, 2 * n] + [None] * 8, tag0 + ' strip')
            ok(title == 'The %d times table' % n, tag0 + ' title')
        elif t == 'wheel':
            for i, (it, a) in enumerate(zip(note['items'], data)):
                ok(sorted(it['order']) == list(range(1, 11)) and a == ', '.join(str(it['n'] * k) for k in it['order']), '%s wheel %d' % (tag0, i + 1))
        elif t == 'machine':
            for i, (it, a) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); m = re.match(r'^Times (\d+)$', it['rule']); ok(bool(m), tag + ' rule'); k = int(m.group(1))
                ok(a == ', '.join(str(v * k) for v in it['in']), tag + ' key'); ok(all(1 <= v <= 10 for v in it['in']) and len(set(it['in'])) == len(it['in']) and 2 <= k <= 10, tag + ' inputs')
        elif t == 'mtable':
            ok(data == ['Row %d:  %s' % (h, ', '.join(str(h * g) for g in range(1, 11))) for h in range(1, 11)], tag0 + ' rows')
            ok(all(1 <= r <= 10 and 1 <= q <= 10 for r, q in note['given']), tag0 + ' given cells')
        elif t == 'color':
            cells = note['cells']; km = note['key']; pal = note['pal']
            ok(len(data) == len(cells) and all(len(r) == len(c_) for r, c_ in zip(data, cells)), tag0 + ' grid size'); ok(len(km) <= 7, tag0 + ' key chips fit')
            used = set()
            for r, (row, letters) in enumerate(zip(cells, data)):
                for q, (cell, L) in enumerate(zip(row, letters)):
                    a_, b_ = [int(x) for x in cell['e'].split('*')]; v = a_ * b_; used.add(str(v))
                    ok(str(v) in km and km[str(v)] == cell['col'] == pal[L], '%s cell %d,%d %s' % (tag0, r + 1, q + 1, cell['e']))
                    ok(2 <= a_ <= 10 and 2 <= b_ <= 10, '%s cell %d,%d range' % (tag0, r + 1, q + 1))
            ok(len(set(pal.values())) == len(pal), tag0 + ' one colour per letter'); ok(used == set(km), tag0 + ' every key answer is used')
        elif t == 'tf':
            for i, (toks, a) in enumerate(zip(note['items'], data)):
                l, r = sides(toks); ok(a == ('Yes' if side(l) == side(r) else 'No'), '%s item %d key' % (tag0, i + 1)); ok(all(1 <= n <= 10 for n in l[0::2]), tag0 + ' range')
            ok(3 <= data.count('Yes') <= len(data) - 3, tag0 + ' mix of yes and no')
        elif t == 'cmp':
            for i, ((l, r), a) in enumerate(zip(note['items'], data)):
                vl, vr = side(l), side(r); ok(vl != vr, '%s item %d tie' % (tag0, i + 1)); ok(a == '%s, %d' % ('left' if vl > vr else 'right', max(vl, vr)), '%s item %d key' % (tag0, i + 1))
        else: ok(False, tag0 + ' unknown type ' + t)
    # every worksheet page (4 to the page before the certificate) has a key entry
    first_key = max(seen_pages) + 2
    ok(seen_pages == set(range(4, first_key - 1)), fn + ' every worksheet page is in the key: missing %s' % sorted(set(range(4, first_key - 1)) - seen_pages))
    # the PDF itself
    txt = subprocess.run(['pdftotext', '-layout', OUT + fn + '.pdf', '-'], capture_output=True, text=True).stdout
    for ch, nm in [(chr(0x2014), 'em dash'), (chr(0x2013), 'en dash'), (chr(0xB7), 'middle dot'), (chr(0x2022), 'bullet'), (chr(0x2015), 'bar'), (chr(0x2012), 'figure dash'), (chr(0x2212), 'minus sign')]:
        ok(ch not in txt, fn + ' contains ' + nm)
    odd = sorted({ch for ch in txt if ord(ch) > 126 and ch != X}); ok(not odd, fn + ' other characters %s' % [hex(ord(ch)) for ch in odd])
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
