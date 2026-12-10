# Independent check of Addition and Subtraction to 20 Worksheets. Reads the manifest written by addsub.py
# (every equation as shown, every object, dot, cross and number line hop as drawn, plus the printed answer key)
# and works every answer out again without using the builder's own answer logic. Also reads the PDF text for
# banned characters, page counts, page sizes and embedded fonts. Must print FAILURES 0 before listing.
import json, subprocess, re, collections, itertools

OUT = '/home/claude/book/out/addsub/'
FILES = ['Addition_and_Subtraction_to_20_Worksheets_US_Letter', 'Addition_and_Subtraction_to_20_Worksheets_A4']
MIN = chr(0x2212)
PLURAL = {'star': 'stars', 'apple': 'apples', 'balloon': 'balloons', 'car': 'cars', 'boat': 'boats', 'flower': 'flowers', 'leaf': 'leaves',
          'kite': 'kites', 'ball': 'balls', 'house': 'houses', 'tree': 'trees', 'cupcake': 'cupcakes', 'rocket': 'rockets',
          'umbrella': 'umbrellas', 'heart': 'hearts'}
fails = 0; checks = 0


def ok(cond, msg):
    global fails, checks
    checks += 1
    if not cond: fails += 1; print('FAIL', msg)


def side(toks):
    """Value of a run of numbers joined by + and -, worked left to right."""
    v = toks[0]
    for o, n in zip(toks[1::2], toks[2::2]): v = v + n if o == '+' else v - n
    return v


def sides(toks):
    out = [[]]
    for t in toks:
        if t == '=': out.append([])
        else: out[-1].append(t)
    return out


def solve(toks):
    """All ways to fill the empty boxes (0 to 20) and sign circles so that every side has the same value."""
    slots = [i for i, t in enumerate(toks) if t is None or t == '?']; sols = []
    for combo in itertools.product(*[(range(21) if toks[i] is None else '+-') for i in slots]):
        t = list(toks)
        for i, v in zip(slots, combo): t[i] = v
        vals = [side(s) for s in sides(t)]
        if len(set(vals)) == 1: sols.append((combo, t))
    return sols


def nums(toks): return [t for t in toks if isinstance(t, int)]


def word(v): return {'+': 'plus', '-': 'minus'}.get(v, str(v))


def check_line(toks, mx, tag):
    """Returns the answer text for one shown line, after checking that it has exactly one solution inside the range."""
    sols = solve(toks); ok(len(sols) == 1, tag + ' has %d solutions' % len(sols))
    if not sols: return None
    combo, full = sols[0]
    ok(all(0 <= n <= mx for n in nums(full)), tag + ' number out of range')
    for s in sides(full):
        v = s[0]; ok(0 <= v <= mx, tag + ' side out of range')
        for o, n in zip(s[1::2], s[2::2]):
            v = v + n if o == '+' else v - n; ok(0 <= v <= mx, tag + ' running total out of range')
    return ', '.join(word(v) for v in combo)


pagecounts = []
for fn in FILES:
    d = json.load(open(OUT + fn + '.json')); key = d['key']; marks = d['marks']; pagecounts.append(d['pages'])
    cnt = collections.Counter((m['page'], str(m['item']), m['type']) for m in marks)
    kinds = collections.defaultdict(set); hops = collections.defaultdict(list)
    for m in marks:
        if m['type'] == 'obj': kinds[(m['page'], str(m['item']))].add(m['kind'])
        if m['type'] == 'hop': hops[(m['page'], str(m['item']))].append((m['a'], m['b']))
    seen_pages = set()
    for e in key:
        p, title, data, note = e['page'], e['title'], e['data'], e['note']; t = note['t']; mx = note.get('max', 20)
        tag0 = '%s p%s %s' % (fn[-6:], p, title); seen_pages.add(p)
        ok(mx in (5, 10, 20), tag0 + ' range')
        if t == 'eq':
            ok(len(data) == len(note['items']), tag0 + ' item count')
            flat = [json.dumps(it) for it in note['items']]; ok(len(set(flat)) == len(flat), tag0 + ' repeats a problem')
            for i, (lines, a) in enumerate(zip(note['items'], data)):
                got = [check_line(ln, mx, '%s item %d' % (tag0, i + 1)) for ln in lines]
                ok(None not in got and ', '.join(got) == a, '%s item %d key %s' % (tag0, i + 1, a))
        elif t in ('picadd', 'dots'):
            typ = 'obj' if t == 'picadd' else 'dot'
            for i, (it, a) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); na = cnt[(p, '%d:a' % (i + 1), typ)]; nb_ = cnt[(p, '%d:b' % (i + 1), typ)]
                sh = it['shown']
                if note.get('write'):
                    ok(sh == [None, '+', None, '=', None], tag + ' shown'); ok(a == '%d + %d = %d' % (na, nb_, na + nb_), tag + ' key')
                else:
                    ok(sh == [na, '+', nb_, '=', None], tag + ' numbers match the picture'); ok(a == str(na + nb_), tag + ' key')
                    ok(check_line(sh, mx, tag) == a, tag + ' solved')
                ok(na + nb_ <= mx, tag + ' range')
                if t == 'picadd': ok(len(kinds[(p, '%d:a' % (i + 1))] | kinds[(p, '%d:b' % (i + 1))]) <= 1, tag + ' one kind')
            ok(len(data) == len(note['items']), tag0 + ' item count')
        elif t == 'picsub':
            for i, (it, a) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); n = cnt[(p, '%d:a' % (i + 1), 'obj')]; x = cnt[(p, '%d:x' % (i + 1), 'cross')]; sh = it['shown']
                ok(sh[0] == n and sh[1] == '-' and sh[3:] == ['=', None], tag + ' numbers match the picture')
                ok(x == (sh[2] if note['cross'] else 0), tag + ' crosses'); ok(a == str(n - sh[2]) and 0 <= n - sh[2], tag + ' key')
                ok(check_line(sh, mx, tag) == a, tag + ' solved'); ok(len(kinds[(p, '%d:a' % (i + 1))]) == 1, tag + ' one kind')
        elif t == 'frame':
            mode = note['mode']
            for i, (it, a) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); na = cnt[(p, '%d:a' % (i + 1), 'dot')]; nb_ = cnt[(p, '%d:b' % (i + 1), 'dot')]
                x = cnt[(p, '%d:x' % (i + 1), 'cross')]; sh = it['shown']
                if mode == 'add': ok(sh == [na, '+', nb_, '=', None] and x == 0, tag + ' dots')
                elif mode == 'sub': ok(sh == [na, '-', x, '=', None] and nb_ == 0, tag + ' dots and crosses')
                elif mode == 'make': ok(sh == [na, '+', None, '=', 10] and nb_ == 0 and x == 0, tag + ' dots')
                else: ok(sh == [na, '+', nb_, '=', 10, '+', None, '=', None] and x == 0 and na < 10 < na + nb_, tag + ' dots')
                ok(check_line(sh, mx, tag) == a, tag + ' key %s' % a); ok(na + nb_ <= mx, tag + ' range')
        elif t == 'line':
            hi = note['hi']
            for i, (it, a) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); sh = it['shown']; hs = hops[(p, str(i + 1))]
                ok(check_line(sh, mx, tag) == a, tag + ' key'); ok(0 <= int(a) <= hi and sh[0] <= hi, tag + ' on the line')
                if note['drawn']:
                    step = 1 if sh[1] == '+' else -1
                    ok(len(hs) == sh[2] and hs and hs[0][0] == sh[0] and hs[-1][1] == int(a), tag + ' hops')
                    ok(all(b_ - a_ == step for a_, b_ in hs) and all(h1[1] == h2[0] for h1, h2 in zip(hs, hs[1:])), tag + ' hop chain')
                else: ok(not hs, tag + ' no hops drawn')
        elif t == 'bond':
            for i, (it, a) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); toks = [it['whole'], '=', it['parts'][0], '+', it['parts'][1]]
                ok(toks.count(None) == 1 and check_line(toks, mx, tag) == a, tag + ' key')
            flat = [json.dumps(it) for it in note['items']]; ok(len(set(flat)) == len(flat), tag0 + ' repeats a problem')
        elif t == 'family':
            for i, ((wh, p1, p2), a) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); ok(p1 + p2 == wh and p1 != p2 and wh <= mx and min(p1, p2) > 0, tag + ' numbers')
                want = {'%d + %d = %d' % (x, y, x + y) for x, y in ((p1, p2), (p2, p1))} | {'%d %s %d = %d' % (wh, MIN, x, wh - x) for x in (p1, p2)}
                got = [s.strip() for s in a.split(',')]; ok(set(got) == want and len(got) == 4, tag + ' facts')
        elif t == 'tf':
            for i, (toks, a) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); l, r = sides(toks); ok(a == ('Yes' if side(l) == side(r) else 'No'), tag + ' key')
                ok(all(0 <= n <= mx for n in nums(toks)) and 0 <= side(l) <= mx, tag + ' range')
            ok(3 <= data.count('Yes') <= len(data) - 3, tag0 + ' mix of yes and no')
        elif t == 'cmp':
            for i, ((l, r), a) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); vl, vr = side(l), side(r); ok(vl != vr, tag + ' tie')
                ok(a == '%s, %d' % ('left' if vl > vr else 'right', max(vl, vr)), tag + ' key'); ok(0 <= min(vl, vr) and max(vl, vr) <= mx, tag + ' range')
        elif t == 'story':
            for i, (it, a) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); ns = [int(v) for v in re.findall(r'\d+', it['text'])]; typ = it['type']; k1 = it['kinds'][0]
                ok(len(ns) == 2 and min(ns) >= 2, tag + ' two numbers')
                res = ns[0] + ns[1] if typ == 'join' else ns[0] - ns[1]
                ok(a == '%d %s %d = %d %s' % (ns[0], '+' if typ == 'join' else MIN, ns[1], res, PLURAL[k1]), tag + ' key %s' % a)
                ok(2 <= res <= mx and max(ns) <= mx, tag + ' range'); ok(PLURAL[k1] in it['text'], tag + ' names the objects')
                na = cnt[(p, '%d:a' % (i + 1), 'obj')]; nb_ = cnt[(p, '%d:b' % (i + 1), 'obj')]
                if typ in ('join', 'cmp'): ok((na, nb_) == (ns[0], ns[1]), tag + ' picture')
                elif typ == 'take': ok((na, nb_) == (ns[0], 0), tag + ' picture')
                else: ok((na, nb_) == (ns[1], ns[0] - ns[1]), tag + ' picture')
                ks = kinds[(p, '%d:a' % (i + 1))] | kinds[(p, '%d:b' % (i + 1))]; ok(ks == set(it['kinds']), tag + ' picture kinds')
                ok({'join': 'now?', 'take': 'left?', 'part': 'are blue?', 'cmp': 'How many more'}[typ] in it['text'], tag + ' question')
        elif t == 'machine':
            for i, (it, a) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); m = re.match(r'^(Add|Take away) (\d+)$', it['rule']); ok(bool(m), tag + ' rule')
                k = int(m.group(2)); outs = [v + k if m.group(1) == 'Add' else v - k for v in it['in']]
                ok(a == ', '.join(str(v) for v in outs), tag + ' key'); ok(all(0 <= v <= mx for v in outs + it['in']), tag + ' range')
                ok(len(set(it['in'])) == len(it['in']), tag + ' repeated input')
        elif t == 'table':
            hs = note['heads']; ok(data == ['Row %d: %s' % (h, ', '.join(str(h + g) for g in hs)) for h in hs], tag0 + ' rows')
        elif t == 'color':
            cells = note['cells']; km = note['key']; pal = note['pal']
            ok(len(data) == len(cells) and all(len(r) == len(c_) for r, c_ in zip(data, cells)), tag0 + ' grid size')
            for r, (row, letters) in enumerate(zip(cells, data)):
                for q, (cell, L) in enumerate(zip(row, letters)):
                    toks = [int(x) if x.isdigit() else x for x in re.findall(r'\d+|[+\-]', cell['e'])]; v = side(toks)
                    ok(str(v) in km and km[str(v)] == cell['col'] == pal[L], '%s cell %d,%d %s' % (tag0, r + 1, q + 1, cell['e']))
                    ok(all(0 <= n <= mx for n in nums(toks)), '%s cell %d,%d range' % (tag0, r + 1, q + 1))
            ok(len(set(pal.values())) == len(pal), tag0 + ' one colour per letter')
        elif t == 'path':
            g = note['grid']; path = [tuple(q) for q in note['path']]; tg = note['target']; rows = len(g); cols = len(g[0]); T = set()
            for y in range(rows):
                for x in range(cols):
                    toks = [int(v) if v.isdigit() else v for v in re.findall(r'\d+|[+\-]', g[y][x])]
                    ok(all(0 <= n <= mx for n in nums(toks)) and 0 <= side(toks) <= mx, tag0 + ' cell range')
                    if side(toks) == tg: T.add((x, y))
            ok(T == set(path) and len(set(path)) == len(path), tag0 + ' target boxes are exactly the path')
            ok(path[0][1] == 0 and path[-1][1] == rows - 1, tag0 + ' start and finish rows')
            mv = {(1, 0): 'right', (-1, 0): 'left', (0, 1): 'down', (0, -1): 'up'}; steps = []
            for a_, b_ in zip(path, path[1:]):
                dlt = (b_[0] - a_[0], b_[1] - a_[1]); ok(dlt in mv, tag0 + ' step'); steps.append(mv.get(dlt, '?'))
            for k, (x, y) in enumerate(path):
                nb_ = sum((x + dx, y + dy) in T for dx, dy in mv); ok(nb_ == (1 if k in (0, len(path) - 1) else 2), tag0 + ' one route only at %d,%d' % (x, y))
            said = re.findall(r'right|left|down|up', ' '.join(data)); ok(said == steps, tag0 + ' key directions')
        else: ok(False, tag0 + ' unknown type ' + t)
    # every worksheet page has a key entry
    first_key = max(seen_pages) + 2                       # the certificate sits between the last worksheet and the key
    ok(seen_pages == set(range(3, first_key - 1)), fn + ' every worksheet page is in the key: missing %s' % sorted(set(range(3, first_key - 1)) - seen_pages))
    # the PDF itself
    txt = subprocess.run(['pdftotext', '-layout', OUT + fn + '.pdf', '-'], capture_output=True, text=True).stdout
    for ch, nm in [(chr(0x2014), 'em dash'), (chr(0x2013), 'en dash'), (chr(0xB7), 'middle dot'), (chr(0x2022), 'bullet'), (chr(0x2015), 'bar'), (chr(0x2012), 'figure dash')]:
        ok(ch not in txt, fn + ' contains ' + nm)
    pages = txt.split('\f'); keytxt = re.sub(r'\s+', ' ', ' '.join(pages[first_key - 1:]))
    for e in key:
        if e['kind'] == 'grid': continue
        for i, a in enumerate(e['data']):
            for part in a.split(',  '):
                ok(re.sub(r'\s+', ' ', part.strip()) in keytxt, '%s p%s answer "%s" is printed in the key' % (fn[-6:], e['page'], part))
    info = subprocess.run(['pdfinfo', OUT + fn + '.pdf'], capture_output=True, text=True).stdout
    ok('Pages:           %d' % d['pages'] in info, fn + ' page count'); ok(('612 x 792' in info) if 'Letter' in fn else ('595.2' in info and '841.8' in info), fn + ' page size')
    fonts = subprocess.run(['pdffonts', OUT + fn + '.pdf'], capture_output=True, text=True).stdout.splitlines()[2:]
    ok(fonts and all(ln.split()[-5] == 'yes' for ln in fonts if not ln.startswith('Helvetica ')), fn + ' fonts embedded')   # reportlab lists its unused default Helvetica
    print(fn[-9:], 'pages', d['pages'], 'key entries', len(key), 'marks', len(marks))
ok(len(set(pagecounts)) == 1, 'both paper sizes have the same page count %s' % pagecounts)
print('CHECKS', checks)
print('FAILURES', fails)
