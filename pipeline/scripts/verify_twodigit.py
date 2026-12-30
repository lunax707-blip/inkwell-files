# Independent check of Two Digit Addition and Subtraction Worksheets. Reads the manifest written by twodigit.py (every sum
# as shown, every rod, cube, crossed piece and number line hop as drawn, plus the printed answer key) and works every answer
# out again without using the builder's own answer logic. Also reads the PDF text for characters outside plain ASCII, page
# counts, page sizes and embedded fonts. Must print FAILURES 0 before listing.
# With the argument "mutate" it changes the manifest on purpose, one change at a time, and expects each change to be noticed;
# it must then print MUTATIONS NOT NOTICED 0.
import json, subprocess, re, collections, itertools, copy, sys

OUT = '/home/claude/book/out/twodigit/'
FILES = ['Two_Digit_Addition_and_Subtraction_Worksheets_US_Letter', 'Two_Digit_Addition_and_Subtraction_Worksheets_A4']
ADDQ = ('in all?', 'altogether?', 'on the shelf now?')
SUBQ = ('are left?', 'are free?', 'still in the harbor?', 'more blocks does', 'fewer marbles does', 'still missing?', 'are empty?', 'longer is', 'left in the box?')
UNITS = {'apples', 'cars', 'cupcakes', 'pages', 'flowers', 'books', 'balloons', 'seats', 'leaves', 'boats', 'blocks', 'marbles', 'pieces', 'spaces', 'stars', 'kites',
         'centimeters', 'crayons'}
fails = 0; checks = 0; quiet = False


def ok(cond, msg):
    global fails, checks
    checks += 1
    if not cond:
        fails += 1
        if not quiet: print('FAIL', msg)


def side(toks):
    """Value of one side: numbers joined by plus or minus. A number followed by the word tens counts ten times."""
    v = 0; sg = 1; i = 0; n = len(toks); first = True
    while i < n:
        t = toks[i]
        if isinstance(t, int):
            m = 1; word = False
            if i + 1 < n and toks[i + 1] in ('~tens', '~ten'): m = 10; i += 1; word = True
            elif i + 1 < n and toks[i + 1] == '~ones': i += 1; word = True
            v += sg * t * m; sg = 1 if word else None; first = False
        elif t in ('+', '-'):
            sg = 1 if t == '+' else -1
        else: raise ValueError('token %r in %s' % (t, toks))
        if sg is None and i + 1 < n and toks[i + 1] not in ('+', '-'): raise ValueError('two numbers in a row in %s' % toks)
        if sg is None: sg = 1
        i += 1
    return v


def sides(toks):
    out = [[]]
    for t in toks:
        if t == '=': out.append([])
        else: out[-1].append(t)
    return out


def solve(toks):
    """Every way to fill the empty boxes (0 to 100) and the empty sign circles so that both sides are equal."""
    slots = [i for i, t in enumerate(toks) if t is None or t == '?']; sols = []
    if not 1 <= len(slots) <= 2: return sols
    for combo in itertools.product(*[range(101) if toks[i] is None else ('+', '-') for i in slots]):
        t = list(toks)
        for i, v in zip(slots, combo): t[i] = v
        try: vals = [side(s_) for s_ in sides(t)]
        except ValueError: return []
        if len(vals) == 2 and vals[0] == vals[1]: sols.append([{'+': 'plus', '-': 'minus'}.get(v, str(v)) for v in combo])
    return sols


def regroup(a, o, b):
    da, db = a % 10, b % 10
    return da + db > 9 if o == '+' else da < db


def calc(a, o, b):
    assert o in ('+', '-'); return a + b if o == '+' else a - b


def expr(e):
    m = re.match(r'^(\d+)([+-])(\d+)$', e); assert m, e
    return int(m.group(1)), m.group(2), int(m.group(3))


def norm(s): return re.sub(r'\s+', ' ', s.strip())


def check(d, fn, pdf=True):
    key = d['key']; marks = d['marks']
    by = collections.defaultdict(list)
    for m in marks: by[(m['page'], str(m['item']))].append(m)
    used_marks = set(); seen_pages = set(); printed = []; types = collections.Counter()

    def cnt(k, typ): return sum(1 for m in by[k] if m['type'] == typ)
    for e in key:
        p, title, data, note = e['page'], e['title'], e['data'], e['note']; t = note['t']; types[t] += 1
        tag0 = '%s p%s %s' % (fn[-6:], p, title); ok(p not in seen_pages, tag0 + ' two key entries for one page'); seen_pages.add(p)
        if e['kind'] == 'plain': printed += [(p, a) for a in data]
        elif e['kind'] == 'text': printed += [(p, '%d. %s' % (i + 1, a)) for i, a in enumerate(data)]
        if isinstance(note.get('items'), list): ok(len(data) == len(note['items']) and len(data) > 0, tag0 + ' item count')
        K = lambda i: (p, str(i + 1))
        if t == 'eq':
            seen = set()
            for i, (lines, a) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); ok(len(lines) == 1, tag + ' one line'); toks = lines[0]
                sols = solve(toks); ok(len(sols) == 1 and ', '.join(sols[0]) == a, '%s key %s, solutions %s' % (tag, a, sols[:3]))
                nums = [v for v in toks if isinstance(v, int)] + [int(v) for v in (sols[0] if sols else []) if v.isdigit()]
                ok(all(0 <= v <= 100 for v in nums), tag + ' numbers up to 100'); ok(str(toks) not in seen, tag + ' repeated'); seen.add(str(toks))
        elif t == 'vert':
            mode = note['mode']; rgs = []; seen = set()
            for i, ((a, o, b), ans) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); r = calc(a, o, b); rgs.append(regroup(a, o, b))
                ok(ans == str(r) and 1 <= r <= 99 and 10 <= a <= 99 and 10 <= b <= 99, '%s %d %s %d key %s' % (tag, a, o, b, ans)); ok((a, o, b) not in seen, tag + ' repeated'); seen.add((a, o, b))
            if mode == 'none': ok(not any(rgs), tag0 + ' no sum on this page needs regrouping')
            elif mode == 're': ok(all(rgs), tag0 + ' every sum on this page needs regrouping')
            elif mode == 'mix': ok(3 * sum(rgs) >= len(rgs) and 3 * (len(rgs) - sum(rgs)) >= len(rgs), tag0 + ' a real mix of both kinds')
            else: ok(False, tag0 + ' unknown mode')
            words = (title + ' ' + ' '.join(str(x) for x in [mode])).lower()
            if 'swap' in title.lower() or 'new ten' in title.lower() or 'regroup' in title.lower() or 'from tens' in title.lower(): ok(mode == 're', tag0 + ' title promises regrouping')
        elif t == 'blockadd':
            for i, (it, ans) in enumerate(zip(note['items'], data)):
                ka, kb = (p, '%dA' % (i + 1)), (p, '%dB' % (i + 1)); used_marks.update([ka, kb])
                a = 10 * cnt(ka, 'rod') + cnt(ka, 'unit'); b = 10 * cnt(kb, 'rod') + cnt(kb, 'unit')
                ok(len(by[ka]) == cnt(ka, 'rod') + cnt(ka, 'unit') and len(by[kb]) == cnt(kb, 'rod') + cnt(kb, 'unit'), '%s item %d only rods and cubes' % (tag0, i + 1))
                ok(cnt(ka, 'unit') <= 9 and cnt(kb, 'unit') <= 9 and a > 0 and b > 0, '%s item %d at most nine cubes in a group' % (tag0, i + 1))
                ok(it['shown'] == [None, '+', None, '=', None] and ans == '%d + %d = %d' % (a, b, a + b) and a + b <= 99, '%s item %d key %s, drawn %d and %d' % (tag0, i + 1, ans, a, b))
            ok(len(set(data)) == len(data), tag0 + ' repeats')
        elif t == 'blocksub':
            for i, (it, ans) in enumerate(zip(note['items'], data)):
                k = K(i); used_marks.add(k); xr, xu, r_, u_ = cnt(k, 'xrod'), cnt(k, 'xunit'), cnt(k, 'rod'), cnt(k, 'unit')
                ok(len(by[k]) == xr + xu + r_ + u_ and xu + u_ <= 9, '%s item %d pieces' % (tag0, i + 1)); a = 10 * (xr + r_) + xu + u_; b = 10 * xr + xu
                ok(it['shown'] == [None, '-', None, '=', None] and ans == '%d - %d = %d' % (a, b, a - b) and 0 < b < a, '%s item %d key %s, drawn %d with %d crossed' % (tag0, i + 1, ans, a, b))
            ok(len(set(data)) == len(data), tag0 + ' repeats')
        elif t == 'pvmachine':
            for i, (it, ans) in enumerate(zip(note['items'], data)):
                m = re.match(r'^(Add|Take away) (\d+)$', it['rule']); ok(bool(m), '%s machine %d rule' % (tag0, i + 1)); k = int(m.group(2)) * (1 if m.group(1) == 'Add' else -1)
                outs = [v + k for v in it['in']]; ok(ans == ', '.join(str(v) for v in outs) and all(0 <= v <= 100 for v in outs) and len(set(it['in'])) == len(it['in']), '%s machine %d key' % (tag0, i + 1))
        elif t == 'steps':
            mode = note['mode']
            for i, (it, ans) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); a, o, b = it['head']; r = calc(a, o, b); L = it['lines']
                if mode == 'split':
                    ta, tb, oa, ob = a // 10 * 10, b // 10 * 10, a % 10, b % 10; T = calc(ta, o, tb); O = calc(oa, o, ob)
                    ok(L == [[ta, o, tb, '=', None], [oa, o, ob, '=', None], [None, '+', None, '=', None]], tag + ' lines')
                    ok(O >= 0 and T >= 0 and T + O == r and ans == '%d, %d, %d, %d, %d' % (T, O, T, O, r), tag + ' key')
                elif mode == 'bridge':
                    ok(1 <= b <= 9 and regroup(a, o, b) and a % 10 != 0, tag + ' goes past a ten'); ten = (a // 10 + 1) * 10 if o == '+' else a // 10 * 10; k = abs(ten - a)
                    ok(L == [[a, o, None, '=', ten], [ten, o, None, '=', None]], tag + ' lines'); ok(0 < k < b and ans == '%d, %d, %d' % (k, b - k, r), tag + ' key')
                    for ln, vals in zip(L, ([k], [b - k, r])): ok(solve(ln) == [[str(v) for v in vals]] if len(vals) == 1 else [str(v) for v in vals] in solve(ln), tag + ' line solves')
                elif mode == 'check':
                    ok(o == '-' and L == [[a, '-', b, '=', None], [None, '+', b, '=', None]], tag + ' lines'); ok(r > 0 and r + b == a and ans == '%d, %d, %d' % (r, r, a), tag + ' key')
                else: ok(False, tag + ' unknown mode')
                ok(10 <= a <= 99 and 1 <= r <= 99, tag + ' range')
        elif t == 'jump':
            back = note['back']
            for i, (it, ans) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); k = K(i); used_marks.add(k); a, o, b = it['shown'][:3]
                ok(it['shown'][3:] == ['=', None] and o == ('-' if back else '+'), tag + ' sum shown')
                st = [m['at'] for m in by[k] if m['type'] == 'start']; hops = [m['size'] for m in by[k] if m['type'] == 'hop']
                ok(st == [a] and len(st) + len(hops) == len(by[k]), tag + ' starts at the first number')
                sg = -1 if back else 1; tens = [h for h in hops if abs(h) == 10]; ones = [h for h in hops if abs(h) != 10]
                ok(all(h * sg > 0 for h in hops) and hops == tens + ones and len(ones) <= 1 and all(1 <= abs(h) <= 9 for h in ones), tag + ' tens hops, then one hop for the ones')
                ok(sum(abs(h) for h in hops) == b, tag + ' hops add up to the second number')
                v = a; land = []
                for h in hops: v += h; land.append(str(v))
                ok(ans == ', '.join(land) and land and int(land[-1]) == calc(a, o, b) and 1 <= int(land[-1]) <= 99, tag + ' key')
        elif t == 'regq':
            for i, ((a, o, b), ans) in enumerate(zip(note['items'], data)): ok(ans == ('Yes' if regroup(a, o, b) else 'No') and 1 <= calc(a, o, b) <= 99, '%s item %d key' % (tag0, i + 1))
            ok(3 <= data.count('Yes') <= len(data) - 3, tag0 + ' mix of yes and no')
        elif t == 'bond':
            for i, (it, ans) in enumerate(zip(note['items'], data)):
                wh, (p1, p2) = it['whole'], it['parts']; ok([wh, p1, p2].count(None) == 1, '%s item %d one empty circle' % (tag0, i + 1))
                v = p1 + p2 if wh is None else (wh - p2 if p1 is None else wh - p1); ok(ans == str(v) and 0 < v <= 100, '%s item %d key' % (tag0, i + 1))
        elif t == 'family':
            for i, ((wh, p1, p2), ans) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); ok(p1 + p2 == wh and p1 != p2 and wh <= 100, tag + ' numbers')
                sums = re.findall(r'(\d+) ([+-]) (\d+) = (\d+)', ans); ok(len(sums) == 4 and len(set(sums)) == 4, tag + ' four different sums')
                ok(all(calc(int(x), o, int(y)) == int(z) and {int(x), int(y), int(z)} == {wh, p1, p2} for x, o, y, z in sums), tag + ' sums are true')
                ok([o for _, o, _, _ in sums] == ['+', '+', '-', '-'], tag + ' two of each')
        elif t == 'vdig':
            for i, (it, ans) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); s = it['a'] + '|' + it['b'] + '|' + it['r']; n = s.count('_'); sols = []
                ok(1 <= n <= 2, tag + ' one or two empty boxes')
                for combo in itertools.product('0123456789', repeat=n):
                    it_ = iter(combo); x, y, z = ''.join(next(it_) if ch == '_' else ch for ch in s).split('|')
                    if x[0] == '0' or y[0] == '0' or z[0] == '0': continue
                    if calc(int(x), it['o'], int(y)) == int(z): sols.append(', '.join(combo))
                ok(sols == [ans], '%s key %s, solutions %s' % (tag, ans, sols))
        elif t == 'fix':
            rights = 0
            for i, ((a, o, b, shown), ans) in enumerate(zip(note['items'], data)):
                r = calc(a, o, b); rights += r == shown; ok(ans == ('right' if r == shown else 'wrong, it is %d' % r) and 1 <= r <= 99, '%s item %d key' % (tag0, i + 1))
            ok(3 <= rights <= len(data) - 3, tag0 + ' mix of right and wrong')
        elif t == 'tf':
            for i, (toks, ans) in enumerate(zip(note['items'], data)):
                l, r = sides(toks); ok(ans == ('Yes' if side(l) == side(r) else 'No'), '%s item %d key' % (tag0, i + 1))
            ok(3 <= data.count('Yes') <= len(data) - 3, tag0 + ' mix of yes and no')
        elif t == 'sign':
            for i, ((tl, tr), ans) in enumerate(zip(note['items'], data)):
                a, b = side(tl), side(tr); ok(ans == ('<' if a < b else ('>' if a > b else '=')), '%s item %d key' % (tag0, i + 1))
            ok(len(set(data)) == 3, tag0 + ' all three signs are used')
        elif t == 'cmp':
            for i, ((tl, tr), ans) in enumerate(zip(note['items'], data)):
                a, b = side(tl), side(tr); ok(a != b and ans == '%s, %d' % ('left' if a > b else 'right', max(a, b)), '%s item %d key' % (tag0, i + 1))
            ok(len({a.split(',')[0] for a in data}) == 2, tag0 + ' both sides win sometimes')
        elif t == 'pyr':
            for i, (it, ans) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); sols = []
                rngs = [[it[k]] if it[k] is not None else range(0, 101) for k in ('b0', 'b1', 'b2')]
                for b0 in rngs[0]:
                    for b1 in rngs[1]:
                        m0 = b0 + b1
                        if it['m0'] is not None and it['m0'] != m0: continue
                        for b2 in rngs[2]:
                            m1 = b1 + b2
                            if it['m1'] is not None and it['m1'] != m1: continue
                            if it['t'] is not None and it['t'] != m0 + m1: continue
                            sols.append({'b0': b0, 'b1': b1, 'b2': b2, 'm0': m0, 'm1': m1, 't': m0 + m1})
                ok(len(sols) == 1, tag + ' has one solution, found %d' % len(sols))
                if len(sols) == 1:
                    s = sols[0]; parts = []
                    for lab, ks in (('top', ['t']), ('middle', ['m0', 'm1']), ('bottom', ['b0', 'b1', 'b2'])):
                        ms = [str(s[k]) for k in ks if it[k] is None]
                        if ms: parts.append(lab + ' ' + ', '.join(ms))
                    ok(ans == '; '.join(parts) and s['t'] <= 100 and min(s.values()) >= 1, '%s key %s, worked out %s' % (tag, ans, '; '.join(parts)))
        elif t == 'story2':
            for i, (it, ans) in enumerate(zip(note['items'], data)):
                tag = '%s item %d' % (tag0, i + 1); txt = it['text']; nums = [int(v) for v in re.findall(r'\d+', txt)]; q = txt.split('. ')[-1]
                isadd = any(k in q for k in ADDQ); issub = any(k in q for k in SUBQ)
                ok(len(nums) == 2 and isadd != issub and q.endswith('?') and q.startswith('How many'), tag + ' wording: ' + txt)
                if len(nums) == 2 and isadd != issub:
                    a, b = nums; o = '+' if isadd else '-'; r = calc(a, o, b)
                    ok(it['unit'] in UNITS and it['unit'] in q and ans == '%d %s %d = %d %s' % (a, o, b, r, it['unit']) and 1 <= r <= 99 and 10 <= a <= 99 and 10 <= b <= 99, tag + ' key ' + ans)
            ok(len(set(data)) == len(data), tag0 + ' repeats')
        elif t == 'color':
            cells = note['cells']; km = note['key']; pal = note['pal']; used = set()
            ok(len(data) == len(cells) and all(len(r) == len(c_) for r, c_ in zip(data, cells)) and len(km) <= 7, tag0 + ' grid size')
            for r, (row, letters) in enumerate(zip(cells, data)):
                for q, (cell, L) in enumerate(zip(row, letters)):
                    a, o, b = expr(cell['e']); v = calc(a, o, b); used.add(str(v))
                    ok(10 <= a <= 99 and 10 <= b <= 99, '%s cell %d,%d two digit numbers' % (tag0, r + 1, q + 1))
                    ok(str(v) in km and km[str(v)] == cell['col'] == pal[L], '%s cell %d,%d %s' % (tag0, r + 1, q + 1, cell['e']))
            ok(len(set(pal.values())) == len(pal) and used == set(km), tag0 + ' one colour per letter, every key number used')
            ops = {expr(c_['e'])[1] for row in cells for c_ in row}; ok(ops == ({'+'} if 'sum' in title else {'-'}), tag0 + ' title matches the sign')
        elif t == 'path':
            grid = note['grid']; path = [tuple(q) for q in note['path']]; tg = note['target']; rows = len(grid); cols = len(grid[0])
            hit = {(x, y) for y in range(rows) for x in range(cols) if calc(*expr(grid[y][x])) == tg}
            ok(hit == set(path) and len(set(path)) == len(path), tag0 + ' only the path makes %d' % tg)
            ok(path[0][1] == 0 and path[-1][1] == rows - 1 and all(abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1 for a, b in zip(path, path[1:])), tag0 + ' path runs from top to bottom')
            ok(all(sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1 for b in path) <= 2 for a in path), tag0 + ' path never touches itself')
            mv = {(1, 0): 'right', (-1, 0): 'left', (0, 1): 'down', (0, -1): 'up'}; steps = [mv[(b[0] - a[0], b[1] - a[1])] for a, b in zip(path, path[1:])]
            said = re.findall(r'right|left|down|up', ' '.join(data)); ok(said == steps and str(tg) in title, tag0 + ' key route')
            ok(len({grid[y][x] for (x, y) in path}) == len(path), tag0 + ' no sum twice on the path')
        else: ok(False, tag0 + ' unknown type ' + t)
    for need in ('eq', 'vert', 'blockadd', 'blocksub', 'pvmachine', 'steps', 'jump', 'regq', 'bond', 'family', 'vdig', 'fix', 'tf', 'sign', 'cmp', 'pyr', 'story2', 'color', 'path'):
        ok(types[need] > 0, fn + ' has no page of type ' + need)
    allm = {k for k, v in by.items() if not all(m['item'] is None for m in v)}
    ok(allm == used_marks, fn + ' marks no check looked at: %s' % sorted(allm - used_marks)[:6])
    first_key = max(seen_pages) + 2
    ok(seen_pages == set(range(4, first_key - 1)), fn + ' every worksheet page is in the key: missing %s' % sorted(set(range(4, first_key - 1)) - seen_pages))
    if pdf:
        txt = subprocess.run(['pdftotext', '-layout', OUT + fn + '.pdf', '-'], capture_output=True, text=True).stdout
        odd = sorted({ch for ch in txt if ord(ch) > 126}); ok(not odd, fn + ' characters outside plain ASCII %s' % [hex(ord(ch)) for ch in odd])
        pages = txt.split('\f'); keytxt = norm(' '.join(pages[first_key - 1:]))
        for p, a in printed: ok(norm(a) in keytxt, '%s p%s answer "%s" is printed in the key' % (fn[-6:], p, a))
        for p in sorted(seen_pages): ok(('Page %d ' % p) in keytxt, '%s key heading for page %d' % (fn[-6:], p))
        info = subprocess.run(['pdfinfo', OUT + fn + '.pdf'], capture_output=True, text=True).stdout
        ok('Pages:           %d' % d['pages'] in info, fn + ' page count'); ok(('612 x 792' in info) if 'Letter' in fn else ('595.2' in info and '841.8' in info), fn + ' page size')
        ok(('%d pages' % d['pages']) in pages[0], fn + ' cover states the page count')
        m = re.search(r'answer key starts on page (\d+)', norm(pages[1])); ok(bool(m) and int(m.group(1)) == first_key and 'Answer key' in pages[first_key - 1], fn + ' grown ups page points at the key')
        toc = re.findall(r'([A-Z][A-Za-z ]+?)\s+(\d+)\s*$', pages[1], re.M)
        for name, pg in toc:
            name = name.strip()
            if name in ('Start here',) or int(pg) > len(pages): continue
            if name.upper() in norm(pages[int(pg) - 1]).upper()[:200] or name == 'Answer key': ok(name.upper() in pages[int(pg) - 1].upper(), '%s contents entry %s on page %s' % (fn[-6:], name, pg))
        fonts = subprocess.run(['pdffonts', OUT + fn + '.pdf'], capture_output=True, text=True).stdout.splitlines()[2:]
        ok(fonts and all(ln.split()[-5] == 'yes' for ln in fonts if not ln.startswith('Helvetica ')), fn + ' fonts embedded')
        print(fn[-9:], 'pages', d['pages'], 'key entries', len(key), 'marks', len(marks), dict(types))
    return d['pages']


def find(d, t, n=0):
    return [e for e in d['key'] if e['note']['t'] == t][n]


def mutations():
    """Each one changes the manifest in a way a wrong worksheet or a wrong key would look like."""
    def m1(d): e = find(d, 'eq'); e['data'][2] = str(int(e['data'][2]) + 1)
    def m2(d): e = find(d, 'eq', 3); e['note']['items'][0][0][0] += 10
    def m3(d): e = find(d, 'vert'); e['data'][5] = str(int(e['data'][5]) - 10)
    def m4(d): e = find(d, 'vert', 1); e['note']['items'][3][2] += 1
    def m5(d): e = find(d, 'vert', 4); e['note']['mode'] = 'none'
    def m6(d):
        e = find(d, 'blockadd'); k = [m for m in d['marks'] if m['page'] == e['page'] and m['item'] == '1A' and m['type'] == 'unit'][0]; d['marks'].remove(k)
    def m7(d):
        e = find(d, 'blocksub'); k = [m for m in d['marks'] if m['page'] == e['page'] and m['item'] == 2 and m['type'] == 'xunit'][0]; k['type'] = 'unit'
    def m8(d): e = find(d, 'pvmachine'); e['note']['items'][1]['in'][0] += 1
    def m9(d): e = find(d, 'steps'); e['note']['items'][0]['head'][2] += 1
    def m10(d): e = find(d, 'steps', 1); e['data'][1] = e['data'][1].replace(', ', ', 1', 1)
    def m11(d):
        e = find(d, 'jump'); k = [m for m in d['marks'] if m['page'] == e['page'] and m['item'] == 1 and m['type'] == 'hop'][0]; d['marks'].remove(k)
    def m12(d): e = find(d, 'jump', 1); e['data'][0] = e['data'][0][:-1] + str((int(e['data'][0][-1]) + 1) % 10)
    def m13(d): e = find(d, 'regq'); e['data'][0] = 'Yes' if e['data'][0] == 'No' else 'No'
    def m14(d): e = find(d, 'bond'); e['note']['items'][0]['parts'] = [v + 5 if v else v for v in e['note']['items'][0]['parts']]
    def m15(d): e = find(d, 'family'); e['note']['items'][0][1] += 1
    def m16(d): e = find(d, 'vdig'); e['data'][0] = str((int(e['data'][0]) + 1) % 10)
    def m17(d): e = find(d, 'vdig'); e['note']['items'][4]['r'] = '__'
    def m18(d): e = find(d, 'fix'); e['note']['items'][0][3] += 10
    def m19(d): e = find(d, 'tf'); e['note']['items'][0][-1] += 1
    def m20(d): e = find(d, 'sign'); e['data'][0] = '='
    def m21(d): e = find(d, 'cmp'); e['data'][0] = e['data'][0].replace('left', 'x').replace('right', 'left').replace('x', 'right')
    def m22(d): e = find(d, 'pyr'); e['note']['items'][3]['b0'] += 1
    def m23(d): e = find(d, 'pyr'); e['note']['items'][5]['t'] = None
    def m24(d): e = find(d, 'story2'); e['note']['items'][0]['text'] = e['note']['items'][0]['text'].replace('in all', 'left')
    def m25(d): e = find(d, 'story2', 1); e['data'][1] = re.sub(r'= \d+', '= 1', e['data'][1])
    def m26(d): e = find(d, 'color'); c = e['note']['cells'][3][3]; a, o, b = expr(c['e']); c['e'] = '%d%s%d' % (a + 1, o, b)
    def m27(d): e = find(d, 'color', 1); c = e['note']['cells'][0][0]; c['col'] = 'red' if c['col'] != 'red' else 'blue'
    def m28(d): e = find(d, 'path'); x, y = e['note']['path'][3]; a, o, b = expr(e['note']['grid'][y][x]); e['note']['grid'][y][x] = '%d%s%d' % (a, o, b + 1)
    def m29(d):
        e = find(d, 'path'); g = e['note']['grid']; pth = {tuple(q) for q in e['note']['path']}
        x, y = [(x, y) for y in range(len(g)) for x in range(len(g[0])) if (x, y) not in pth][0]; g[y][x] = '25+25'
    def m30(d): d['key'].remove(find(d, 'tf'))
    def m31(d): e = find(d, 'steps', 2); e['note']['items'][1]['lines'][0][0] += 10
    def m32(d): e = find(d, 'steps', 5); e['data'][0] = e['data'][0].replace(', ', ', 9', 1)
    return [v for k, v in sorted(locals().items(), key=lambda kv: int(kv[0][1:]))]


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'mutate':
        quiet = True; missed = 0; d0 = json.load(open(OUT + FILES[0] + '.json')); muts = mutations()
        fails = 0; check(copy.deepcopy(d0), FILES[0], pdf=False); base = fails
        for i, mu in enumerate(muts):
            d = copy.deepcopy(d0); mu(d); fails = 0; check(d, FILES[0], pdf=False)
            if fails <= base: missed += 1; print('NOT NOTICED: mutation', i + 1)
        print('MUTATIONS', len(muts), 'base failures', base)
        print('MUTATIONS NOT NOTICED', missed)
    else:
        pagecounts = [check(json.load(open(OUT + fn + '.json')), fn) for fn in FILES]
        ok(len(set(pagecounts)) == 1, 'both paper sizes have the same page count %s' % pagecounts)
        print('CHECKS', checks)
        print('FAILURES', fails)
