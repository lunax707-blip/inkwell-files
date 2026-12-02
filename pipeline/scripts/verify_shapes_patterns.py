# Independent check of Shapes and Patterns Worksheets. Reads the manifest written by shapes_patterns.py
# (every shape, solid and object as drawn, every pattern row as shown, the printed answer key) and works
# every answer out again with its own logic. Also reads the PDF text for banned characters and page counts.
# Must print FAILURES 0 before listing.
import json, subprocess, collections, re

OUT = '/home/claude/book/out/shapes/'
ORD = ['1st', '2nd', '3rd', '4th', '5th', '6th', '7th', '8th', '9th', '10th']
CORNERS = {'triangle': 3, 'square': 4, 'rectangle': 4, 'diamond': 4, 'pentagon': 5, 'hexagon': 6, 'octagon': 8, 'trapezoid': 4, 'circle': 0, 'oval': 0}
LOOKS = {'ball': 'circle', 'window': 'square', 'pizza': 'triangle', 'door': 'rectangle', 'mirror': 'oval', 'kite': 'diamond', 'clock': 'circle',
         'envelope': 'rectangle', 'gift': 'square', 'hat': 'triangle', 'nut': 'hexagon', 'sign': 'diamond'}
FACES = {'cube': {'square'}, 'cylinder': {'circle'}, 'pyramid': {'triangle', 'square'}, 'prism': {'rectangle', 'square'}, 'cone': {'circle'}, 'can': {'circle'}}
SOLIDOBJ = {'sphere': 'ball', 'cube': 'dice', 'cone': 'partyhat', 'cylinder': 'can', 'pyramid': 'tent', 'prism': 'parcel'}
ROLLS = {'sphere': True, 'cube': False, 'cylinder': True, 'prism': False, 'cone': True, 'pyramid': False, 'can': True, 'dice': False, 'ball': True}
PL = lambda k, n: k if n == 1 else k + 's'
fails = 0; checks = 0


def ok(cond, msg):
    global fails, checks
    checks += 1
    if not cond: fails += 1; print('FAIL', msg)


def period(seq):
    """Smallest repeat length that explains every shown piece (None marks a hole)."""
    for p in range(1, len(seq)):
        if all(seq[i] is None or seq[i - p] is None or seq[i] == seq[i - p] for i in range(p, len(seq))):
            base = [None] * p
            for i, v in enumerate(seq):
                if v is not None: base[i % p] = v
            if all(b is not None for b in base) and all(v is None or v == base[i % p] for i, v in enumerate(seq)): return p, base
    return None, None


for fn in ['Shapes_and_Patterns_Worksheets_US_Letter', 'Shapes_and_Patterns_Worksheets_A4']:
    d = json.load(open(OUT + fn + '.json')); key = d['key']; marks = d['marks']
    by = collections.defaultdict(list)
    for m in marks: by[(m['page'], str(m['item']))].append(m)
    kinds = lambda p, it: [m['kind'] for m in by[(p, str(it))]]
    seen_types = set()
    for e in key:
        p, t, data, note = e['page'], e['title'], e['data'], e['note']
        tag = '%s p%s %s' % (fn[-6:], p, t)
        if e['kind'] == 'shown':
            ok(kinds(p, 'chart') == data and len(set(data)) == 10, tag + ' chart'); seen_types.add('chart'); continue
        if not isinstance(note, dict): ok(False, tag + ' no note'); continue
        seen_types.update(note.keys())
        if 'finds' in note:
            ok(len(note['finds']) == 10, tag + ' ten shape pages')
            for f, a in zip(note['finds'], data):
                row = kinds(f['page'], 'color')
                ok(len(row) == 9 and row == f['row'], tag + ' row drawn ' + f['kind'])
                ok(a == '%s: color %d' % (f['kind'], row.count(f['kind'])) and 3 <= row.count(f['kind']) <= 5, tag + ' count ' + f['kind'])
                ok(kinds(f['page'], 'hero') == [f['kind']], tag + ' hero ' + f['kind'])
        elif 'names' in note:
            for bi in (0, 1):
                rows = [r for r in note['names'] if r[2] == bi]; drawn = kinds(p, 'b%d' % bi)
                ok(drawn == [r[0] for r in rows], tag + ' shapes drawn'); ok(sorted(r[1] for r in rows) == sorted(drawn), tag + ' words are the same set')
                ok(all(r[0] != r[1] for r in rows), tag + ' not straight across'); ok(', '.join(drawn) + '.' in data[bi], tag + ' key lists shapes')
        elif 'colorby' in note:
            cnt = collections.Counter(kinds(p, 'field')); keyk = [k for k, _ in note['colorby']]
            for a, (k, cn) in zip(data, note['colorby']): ok(a == '%d %s %s' % (cnt[k], PL(k, cnt[k]), cn), tag + ' ' + k)
            ok(data[-1] == '%d shapes stay white' % sum(v for k, v in cnt.items() if k not in keyk), tag + ' white')
        elif 'spy' in note:
            cnt = collections.Counter(kinds(p, 'field'))
            ok(sum(cnt.values()) == sum(c for c, _ in note['spy']) and set(cnt) == {k for _, k in note['spy']}, tag + ' total')
            for a, (c_, k) in zip(data, note['spy']): ok(a == '%d %s' % (cnt[k], PL(k, cnt[k])), tag + ' ' + k)
        elif 'sides' in note:
            for i, a in enumerate(data):
                m = by[(p, str(i + 1))]; ok(len(m) == 1, tag + ' one shape'); k = m[0]['kind']; n = CORNERS[k]
                ok(m[0]['nv'] == n, tag + ' drawn corners %d' % (i + 1))
                nums = [int(x) for x in re.findall(r'\d+', a)]; ok(nums == [n, n], tag + ' item %d' % (i + 1))
        elif 'odd' in note:
            for i, a in enumerate(data):
                row = kinds(p, i + 1); c_ = collections.Counter(row); ok(len(row) == 5 and sorted(c_.values()) == [1, 4], tag + ' row %d' % (i + 1))
                oddk = [k for k, v in c_.items() if v == 1][0]; ok(a == '%s shape (%s)' % (ORD[row.index(oddk)], oddk), tag + ' answer %d' % (i + 1))
                ok(len({m['col'] for m in by[(p, str(i + 1))]}) == 1, tag + ' one color %d' % (i + 1))
        elif 'same' in note:
            for i, a in enumerate(data):
                tk = kinds(p, 't%d' % (i + 1)); row = kinds(p, i + 1); ok(len(tk) == 1 and len(row) == 6, tag + ' row %d' % (i + 1))
                hit = [ORD[j] for j, k in enumerate(row) if k == tk[0]]; ok(len(hit) >= 2 and a == ', '.join(hit[:-1]) + ' and ' + hit[-1], tag + ' answer %d' % (i + 1))
        elif 'sizes' in note:
            for i, a in enumerate(data):
                m = by[(p, str(i + 1))]; sz = [x['size'] for x in m]; ok(len(sz) == 3 and len({x['kind'] for x in m}) == 1, tag + ' box %d' % (i + 1))
                ok(a == 'biggest %s, smallest %s' % (ORD[sz.index(max(sz))], ORD[sz.index(min(sz))]), tag + ' answer %d' % (i + 1))
                s_ = sorted(sz); ok(s_[1] / s_[0] > 1.3 and s_[2] / s_[1] > 1.3, tag + ' clear size steps %d' % (i + 1))
        elif 'objmatch' in note:
            n = len(data); letters = 'ABCDEFGH'
            for i, a in enumerate(data):
                L = a.split(' ')[0]; r = letters.index(L); left = kinds(p, 'l%d' % i)[0]; right = kinds(p, 'r%d' % r)[0]
                want = SOLIDOBJ[left] if note['solid'] else LOOKS[left]
                ok(right == want, tag + ' line %d' % (i + 1)); ok(r != i, tag + ' not straight across %d' % (i + 1))
            ok(len({a.split(' ')[0] for a in data}) == n, tag + ' every letter once')
        elif 'chooseshape' in note:
            for i, a in enumerate(data):
                ob = kinds(p, i + 1)[0]; opts = kinds(p, 'o%d' % (i + 1)); valid = FACES[ob] if ob in FACES else {LOOKS[ob]}
                ok(len(opts) == 3 and len(set(opts)) == 3, tag + ' options %d' % (i + 1)); ok([o for o in opts if o in valid] == [a], tag + ' one right answer %d' % (i + 1))
        elif 'scenes' in note:
            for i, (a, (nm, ks)) in enumerate(zip(data, note['scenes'])):
                cnt = collections.Counter(kinds(p, 's%d' % (i + 1)))
                ok(a == nm + ': ' + ', '.join('%d %s' % (cnt[k], PL(k, cnt[k])) for k in ks), tag + ' ' + nm)
                ok(set(cnt) <= set(ks), tag + ' ' + nm + ' has only the shapes asked for'); ok(all(cnt[k] > 0 for k in ks), tag + ' ' + nm + ' no zero answers')
        elif 'halves' in note:
            for a, (nm, pts) in zip(data, note['halves']):
                ok(a == nm and pts[0][0] == 3 and pts[-1][0] == 3 and all(x <= 3 for x, y in pts), tag + ' half ' + nm)
        elif 'pattern' in note:
            mode = note['pattern']
            for i, (a, r) in enumerate(zip(data, note['rows'])):
                sh = r['shown']; it = tag + ' row %d' % (i + 1)
                if mode in ('draw', 'color', 'choose'):
                    pr, base = period(sh); ok(pr is not None and len(sh) >= 2 * pr - (1 if pr >= 3 else 0) and len(sh) > pr + 1, it + ' enough shown')
                    if pr is None: continue
                    nxt = [base[(len(sh) + j) % pr] for j in range(2)]
                    if mode == 'draw': ok(a == ', '.join(nxt), it + ' next two')
                    elif mode == 'color': ok(a == ', '.join(x.split(' ')[0] for x in nxt), it + ' next two colors')
                    else: ok(a == nxt[0] and r['opts'].count(a) == 1 and len(set(r['opts'])) == 3, it + ' next one in options')
                elif mode == 'missing':
                    pr, base = period(sh); ok(pr is not None and pr <= len(sh) // 2, it + ' period found')
                    if pr is not None: ok(a == ', '.join(base[j % pr] for j, v in enumerate(sh) if v is None), it + ' missing piece')
                elif mode == 'mistake':
                    fixes = []
                    for j in range(len(sh)):
                        for pr in range(1, len(sh) // 2 + 1):
                            base = [sh[(q if q != j else (q + pr if q + pr < len(sh) else q - pr))] for q in range(pr)]
                            cand = [base[q % pr] for q in range(len(sh))]
                            if sum(1 for q in range(len(sh)) if cand[q] != sh[q]) == 1 and cand[j] != sh[j]: fixes.append((j, cand[j])); break
                    ok(len(fixes) == 1, it + ' exactly one way to fix: %s' % fixes)
                    if len(fixes) == 1: ok(a == '%s shape should be a %s' % (ORD[fixes[0][0]], fixes[0][1]), it + ' answer')
                elif mode == 'core':
                    pr, base = period(sh); ok(pr is not None and len(sh) >= 2 * pr, it + ' period')
                    if pr is not None: ok(a == 'the first %d shapes (%s)' % (pr, ', '.join(base)), it + ' answer')
        elif 'grow' in note:
            for i, (a, cn) in enumerate(zip(data, note['grow'])):
                drawn = [len(by[(p, 'r%dg%d' % (i + 1, k))]) for k in range(len(cn))]; dif = {b_ - a_ for a_, b_ in zip(drawn, drawn[1:])}
                ok(drawn == cn and len(dif) == 1, tag + ' steady step %d' % (i + 1)); nxt = drawn[-1] + list(dif)[0]
                k = by[(p, 'r%dg0' % (i + 1))][0]['kind']; ok(nxt >= 1 and a == '%d %s' % (nxt, PL(k, nxt)), tag + ' next %d' % (i + 1))
        elif 'gridpat' in note:
            for i, (a, g) in enumerate(zip(data, note['gridpat'])):
                cells = g['cells']; sh = g['shown']; rows = [' '.join(c[0].upper() for c in r) for r in cells]
                pr = next(q for q in range(1, sh) if all(rows[r] == rows[r - q] for r in range(q, sh)))
                ok(pr < sh, tag + ' grid %d shows a full row pattern and its first repeat' % (i + 1))
                want = ';  '.join('row %d: %s' % (r + 1, rows[r - pr] if r - pr < sh else rows[r - 2 * pr]) for r in range(sh, 6))
                ok(a == want, tag + ' grid %d rows' % (i + 1)); ok(len({c[0] for r in cells for c in r}) == len({c for r in cells for c in r}), tag + ' grid %d letters differ' % (i + 1))
        elif 'flatsolid' in note:
            for i, a in enumerate(data):
                m = by[(p, str(i + 1))]; hit = [ORD[j] for j, x in enumerate(m) if x['type'] == 'solid']
                ok(len(m) == 5 and 1 <= len(hit) <= 3, tag + ' row %d' % (i + 1)); ok(a == (' and '.join([', '.join(hit[:-1]), hit[-1]]) if len(hit) > 1 else hit[0]), tag + ' answer %d' % (i + 1))
        elif 'roll' in note:
            for i, a in enumerate(data): ok(a == ('yes' if ROLLS[kinds(p, i + 1)[0]] else 'no'), tag + ' item %d' % (i + 1))
        elif 'pathgrid' in note:
            g = note['pathgrid']; drawn = kinds(p, 'path'); rows = len(g); cols = len(g[0]); k = note['kind']
            ok(drawn == [x for r in g for x in r], tag + ' grid as drawn')
            cells = {(x, y) for y in range(rows) for x in range(cols) if g[y][x] == k}; path = [tuple(q) for q in note['path']]
            nbr = lambda c: [(c[0] + dx, c[1] + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if (c[0] + dx, c[1] + dy) in cells]
            ok(set(path) == cells and len(path) == len(cells), tag + ' every star is on the path')
            ok(all(len(nbr(c)) == (1 if c in (path[0], path[-1]) else 2) for c in cells), tag + ' one route only')
            ok(path[0][1] == 0 and path[-1][1] == rows - 1, tag + ' top to bottom')
            mv = {(1, 0): 'right', (-1, 0): 'left', (0, 1): 'down', (0, -1): 'up'}; steps = [mv[(b_[0] - a_[0], b_[1] - a_[1])] for a_, b_ in zip(path, path[1:])]
            txt = ' '.join(data); ok(re.findall(r'right|left|down|up', txt) == steps, tag + ' directions'); ok('%d stars in all' % len(cells) in txt, tag + ' star count')
        else: ok(False, tag + ' unchecked entry')
    need = {'chart', 'finds', 'names', 'colorby', 'spy', 'sides', 'odd', 'same', 'sizes', 'objmatch', 'chooseshape', 'scenes', 'halves', 'pattern', 'grow', 'gridpat', 'flatsolid', 'roll', 'pathgrid'}
    ok(need <= seen_types, fn + ' every answer type present, missing %s' % (need - seen_types))
    # no living things: every drawn kind is on the allowed list
    allowed = set(CORNERS) | {'star', 'heart', 'semicircle', 'crescent', 'arrow', 'sphere', 'cube', 'cone', 'cylinder', 'pyramid', 'prism'} | set(LOOKS) | set(SOLIDOBJ.values()) | {'can', 'dice'}
    ok({m['kind'] for m in marks} <= allowed, fn + ' only shapes and objects: %s' % ({m['kind'] for m in marks} - allowed))
    # the PDF itself
    txt = subprocess.run(['pdftotext', '-layout', OUT + fn + '.pdf', '-'], capture_output=True, text=True).stdout
    info = subprocess.run(['pdfinfo', OUT + fn + '.pdf'], capture_output=True, text=True).stdout
    ok('Pages:           %d' % d['pages'] in info and d['pages'] >= 50, fn + ' page count'); ok(('612 x 792' in info) if 'Letter' in fn else ('595.2' in info and '841.8' in info), fn + ' page size')
    for bad, nm in [(chr(0x2014), 'em dash'), (chr(0x2013), 'en dash'), (chr(0xB7), 'middle dot'), (chr(0x2022), 'bullet')]: ok(bad not in txt, fn + ' has ' + nm)
    pages = txt.split('\f'); ok(all(('Page %s ' % e['page']) in txt for e in key if isinstance(e['page'], int) and e['kind'] != 'shown'), fn + ' key pages printed')
    for e in key:
        if isinstance(e['page'], int) and e['kind'] != 'shown': ok(e['title'] in pages[e['page'] - 1], fn + ' key title is on page %d' % e['page'])
print('CHECKS', checks)
print('FAILURES', fails)
