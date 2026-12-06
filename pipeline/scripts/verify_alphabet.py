# Independent check of Alphabet Worksheets A to Z. Reads the manifest JSON written by alphabet.py (every picture as drawn,
# every row of letters as shown, every printed answer) and works each answer out again with its own tables.
# Usage: python3 verify_alphabet.py file.json [file2.json ...]   Must print FAILURES 0.
import json, sys
ABC = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
# picture key -> the word a child says (typed here by hand, not imported from the builder)
SAY = {'apple': 'apple', 'ball': 'ball', 'balloon': 'balloon', 'bell': 'bell', 'boat': 'boat', 'box': 'box', 'bus': 'bus', 'car': 'car', 'cup': 'cup',
       'cupcake': 'cupcake', 'drum': 'drum', 'envelope': 'envelope', 'flower': 'flower', 'grapes': 'grapes', 'hat': 'hat', 'heart': 'heart',
       'house': 'house', 'igloo': 'igloo', 'jar': 'jar', 'key': 'key', 'kite': 'kite', 'lamp': 'lamp', 'leaf': 'leaf', 'moon': 'moon',
       'necklace': 'necklace', 'orange': 'orange', 'pear': 'pear', 'pencil': 'pencil', 'quilt': 'quilt', 'rocket': 'rocket', 'sock': 'sock',
       'star': 'star', 'sun': 'sun', 'tree': 'tree', 'umbrella': 'umbrella', 'volcano': 'volcano', 'watermelon': 'watermelon',
       'xylophone': 'xylophone', 'yoyo': 'yo-yo', 'zipper': 'zipper'}
CHART = dict(zip(ABC, ['apple', 'ball', 'car', 'drum', 'envelope', 'flower', 'grapes', 'house', 'igloo', 'jar', 'kite', 'leaf', 'moon', 'necklace', 'orange',
                       'pencil', 'quilt', 'rocket', 'sun', 'tree', 'umbrella', 'volcano', 'watermelon', 'xylophone', 'yoyo', 'zipper']))
fails = 0; checks = 0


def ck(ok, msg):
    global fails, checks
    checks += 1
    if not ok: fails += 1; print('FAIL', msg)


def drawn(marks, page):
    d = {}
    for mk in marks:
        if mk['page'] == page and mk['type'] == 'obj': d.setdefault(str(mk['item']), []).append(mk['kind'])
    return d


for fn in sys.argv[1:]:
    J = json.load(open(fn)); key = J['key']; marks = J['marks']; seen = set()
    for kind in set(mk['kind'] for mk in marks): ck(kind in SAY, '%s: picture %s has no name' % (fn, kind))
    # chart, hero pictures and cards start with their letter
    for mk in marks:
        it = str(mk['item'])
        if it.startswith('chart') or it.startswith('card'): ck(SAY[mk['kind']][0].upper() == it[-1] and CHART[it[-1]] == mk['kind'], 'p%d %s %s' % (mk['page'], it, mk['kind']))
    for e in key:
        n = e['note']; pg = e['page']; D = e['data']; tag = '%s p%s %s' % (fn.split('/')[-1], pg, e['title'])
        if not isinstance(n, dict): ck(False, tag + ' no note'); continue
        t = [k for k in n if k not in ('blocks', 'to', 'path')][0]; seen.add(t)
        dr = drawn(marks, pg) if isinstance(pg, int) else {}
        if t == 'lfinds':
            for f, a in zip(n['lfinds'], D):
                L = f['L']; cnt = sum(1 for v in f['row'] if v.upper() == L)
                ck(len(f['row']) == 10 and cnt == f['count'] and a == '%s: circle %d' % (L, cnt), tag + ' ' + L)
                ck(L in f['row'] and L.lower() in f['row'], tag + ' both forms ' + L)
                hero = drawn(marks, f['page']).get('hero', [])
                ck(hero == [CHART[L]], tag + ' hero ' + L)
        elif t == 'case':
            for blk in n['blocks']:
                rows = [r for r in n['case'] if r[0] in blk]
                ck(sorted(r[1] for r in rows) == sorted(x.lower() for x in blk), tag + ' partners present')
                ck(all(r[0].lower() != r[1] for r in rows), tag + ' no partner straight across')
        elif t == 'partner':
            for (q, opts), a in zip(n['partner'], D):
                want = q.lower() if n['to'] == 'lower' else q.upper()
                ck(a == want and opts.count(want) == 1 and len(set(opts)) == 3 and all((o.islower() if n['to'] == 'lower' else o.isupper()) for o in opts), tag + ' ' + q)
        elif t == 'sort':
            up = sum(1 for v in n['sort'] if v.isupper())
            ck(D == ['%d uppercase' % up, '%d lowercase' % (len(n['sort']) - up)], tag)
        elif t == 'pwrite':
            ck(D == [v.swapcase() for v in n['pwrite']], tag)
        elif t == 'lmissing':
            for (seq, hid), a in zip(n['lmissing'], D):
                s = ''.join(seq); ck(s.upper() in ABC and (s.isupper() or s.islower()), tag + ' in order ' + s)
                ck(a == ', '.join(seq[k] for k in hid) and 0 < len(hid) < len(seq), tag + ' ' + s)
        elif t == 'lneighbors':
            for (L, md), a in zip(n['lneighbors'], D):
                i = ABC.index(L); want = {'after': ABC[i + 1], 'before': ABC[i - 1], 'both': ABC[i - 1] + ' and ' + ABC[i + 1]}
                if md == 'between': ck(a == L, tag + ' ' + L)      # the middle letter is hidden, its neighbours are shown
                else: ck(a == want[md], tag + ' ' + L)
        elif t == 'ldots':
            ck(n['ldots'] == 26, tag)
        elif t == 'lmaze':
            g = n['lmaze']; rows = len(g); cols = len(g[0]); path = [tuple(p) for p in n['path']]
            ck(len(path) == 26 and ''.join(g[y][x] for x, y in path) == ABC, tag + ' path spells the alphabet')
            ck(all(abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1 for a, b in zip(path, path[1:])), tag + ' steps')
            routes = [0]
            def walk(x, y, i, used):
                if i == 25: routes[0] += 1; return
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    q = (x + dx, y + dy)
                    if 0 <= q[0] < cols and 0 <= q[1] < rows and q not in used and g[q[1]][q[0]] == ABC[i + 1]: walk(q[0], q[1], i + 1, used | {q})
            walk(path[0][0], path[0][1], 0, {path[0]})
            ck(routes[0] == 1, tag + ' routes %d' % routes[0])
            ck(sum(r.count('A') for r in g) == 1 and sum(r.count('Z') for r in g) == 1, tag + ' one A and one Z')
            mv = {(1, 0): 'right', (-1, 0): 'left', (0, 1): 'down', (0, -1): 'up'}
            steps = [mv[(b[0] - a[0], b[1] - a[1])] for a, b in zip(path, path[1:])]
            txt = ' '.join(D).replace('From A go ', '').replace(' to Z.', '').replace(',', ' ').split()
            ck(txt == steps, tag + ' printed steps')
        elif t == 'schoose':
            for i, ((kind, opts, a), d) in enumerate(zip(n['schoose'], D)):
                w = SAY[kind]; ck(dr.get(str(i + 1)) == [kind], tag + ' drawn %d' % (i + 1))
                ck(a.upper() == w[0].upper() and d == '%s (%s)' % (a, w) and [o.upper() for o in opts].count(w[0].upper()) == 1 and len(set(opts)) == 3, tag + ' ' + kind)
        elif t == 'smatch':
            kinds, shown = n['smatch']
            for i, k in enumerate(kinds): ck(dr.get(str(i + 1)) == [k] and D[i] == '%s (%s)' % (SAY[k][0].upper(), SAY[k]), tag + ' ' + k)
            ck(sorted(shown) == sorted(SAY[k][0].upper() for k in kinds) and len(set(shown)) == len(shown), tag + ' letters shown')
            ck(all(shown[i] != SAY[k][0].upper() for i, k in enumerate(kinds)), tag + ' no answer straight across')
        elif t == 'scircle':
            for i, ((L, ks), a) in enumerate(zip(n['scircle'], D)):
                ck([dr.get('%d.%d' % (i + 1, k + 1), [None])[0] for k in range(4)] == ks, tag + ' drawn row %d' % (i + 1))
                hit = [SAY[k] for k in ks if SAY[k][0].upper() == L]
                ck(len(hit) == 2 and a == ' and '.join(hit) and len(set(ks)) == 4, tag + ' row ' + L)
        elif t in ('first', 'rwrite'):
            for i, (k, a) in enumerate(zip(n[t], D)):
                ck(dr.get(str(i + 1)) == [k] and a == '%s (%s)' % (SAY[k][0], SAY[k]), tag + ' ' + k)
        elif t == 'hunt':
            for (L, ls), a in zip(n['hunt'], D): ck(len(ls) == 24 and a == str(ls.count(L)) and ls.count(L) > 0, tag + ' ' + L)
        elif t == 'vowels':
            for row, a in zip(n['vowels'], D):
                v = [x for x in row if x.lower() in 'aeiou']; ck(a == ' '.join(v) and len(v) >= 2 and len(set(row)) == len(row), tag + ' ' + ''.join(row))
        elif t == 'wtrace':
            for i, k in enumerate(n['wtrace']): ck(dr.get(str(i + 1)) == [k] and D[i] == SAY[k], tag + ' ' + k)
        elif t == 'wmatch':
            kinds, shown = n['wmatch']
            for i, k in enumerate(kinds): ck(dr.get(str(i + 1)) == [k] and D[i] == SAY[k], tag + ' ' + k)
            ck(sorted(shown) == sorted(SAY[k] for k in kinds) and all(shown[i] != SAY[k] for i, k in enumerate(kinds)), tag + ' words shown')
            ck(len(set(w[0] for w in shown)) == len(shown), tag + ' first letters differ')
        elif t == 'abc':
            ck(D == [' '.join(L for L in ABC if L not in n['abc'])], tag)
        else: ck(False, tag + ' unknown task ' + t)
    need = {'lfinds', 'case', 'partner', 'sort', 'pwrite', 'lmissing', 'lneighbors', 'ldots', 'lmaze', 'schoose', 'smatch', 'scircle', 'first', 'rwrite', 'hunt', 'vowels', 'wtrace', 'wmatch', 'abc'}
    ck(need <= seen, fn + ' task types missing: %s' % sorted(need - seen))
    print(fn.split('/')[-1], 'pages', J['pages'], 'key entries', len(key))
print('CHECKS', checks)
print('FAILURES', fails)
