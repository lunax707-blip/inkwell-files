# Checks Fractions Worksheets for Beginners. Reads the manifest JSON of both paper sizes and works every answer out again
# from what was drawn (the corner points of every part of every shape, the colour of every object, the ticks and dots of every
# number line, the fractions printed in the colour grids), without using fraction_sheets.py. Fails on any mark that no check
# looked at, on any key entry it does not know, and on any non ASCII character in the PDFs. Must print FAILURES 0.
import json, re, subprocess, sys
from fractions import Fraction as Fr

OUT = '/home/claude/book/out/fractions/' if len(sys.argv) < 2 else sys.argv[1]
FILES = ['Fractions_Worksheets_for_Beginners_US_Letter', 'Fractions_Worksheets_for_Beginners_A4']
NUM = {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'seven': 7, 'eight': 8}
DEN = {'half': 2, 'halves': 2, 'third': 3, 'thirds': 3, 'fourth': 4, 'fourths': 4, 'sixth': 6, 'sixths': 6, 'eighth': 8, 'eighths': 8}
PARTNAME = {2: 'halves', 3: 'thirds', 4: 'fourths', 6: 'sixths', 8: 'eighths'}
ORD = {1: '1st', 2: '2nd', 3: '3rd', 4: '4th', 5: '5th', 6: '6th', 7: '7th'}
fails = []; checks = 0


def ok(cond, msg):
    global checks
    checks += 1
    if not cond: fails.append(msg)


def area(P): return abs(sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P)))) / 2.0


def words_to_frac(s):
    m = re.search(r'\b(one|two|three|four|five|six|seven|eight) (half|halves|thirds?|fourths?|sixths?|eighths?)\b', s.lower())
    return (NUM[m.group(1)], DEN[m.group(2)]) if m else None


def fstr(a, b): return '%d/%d' % (a, b)


class Shape:
    def __init__(self, mk, where):
        self.ar = [area(p) for p in mk['parts']]; self.tot = sum(self.ar); self.sh = mk['sh']; self.n = len(self.ar); self.k = sum(self.sh)
        ok(abs(self.tot - area(mk['whole'])) < 0.005 * self.tot, '%s: the parts do not add up to the whole shape' % where)
        spread = (max(self.ar) - min(self.ar)) / self.tot
        self.equal = spread < 0.005; self.clear = spread < 0.005 or spread > 0.06       # clearly equal or clearly not
        self.frac = sum(a for a, s in zip(self.ar, self.sh) if s) / self.tot


def run(name):
    d = json.load(open(OUT + name + '.json')); marks = d['marks']; used = set()
    by = {}
    for idx, mk in enumerate(marks): by.setdefault((mk['page'], mk['item']), []).append(idx)

    def get(page, item, typ=None):
        ids = by.get((page, item), []); used.update(ids)
        return [marks[i] for i in ids if typ is None or marks[i]['type'] == typ]

    def one(page, item, w):
        ms = get(page, item, 'shape'); ok(len(ms) == 1, '%s: expected one shape, found %d' % (w, len(ms)))
        return Shape(ms[0], w) if ms else None

    for e in d['key']:
        pg = e['page']; note = e['note']; t = note['t']; data = e['data']; W = '%s p%s %s' % (name[-9:], pg, e['title'])
        if t == 'shape':
            mode = note['mode']
            for i, ans in enumerate(data):
                s = one(pg, str(i + 1), W + ' #%d' % (i + 1))
                if not s: continue
                w = W + ' #%d' % (i + 1); ok(s.clear, w + ': parts are neither clearly equal nor clearly unequal')
                if mode == 'equal': ok(s.k == 0 and ans == ('equal' if s.equal else 'not equal'), w + ': equal or not')
                elif mode == 'half':
                    tg = Fr(*note['target']); isit = abs(s.frac - float(tg)) < 0.005
                    ok(isit or abs(s.frac - float(tg)) > 0.06, w + ': too close to the target to judge'); ok(ans == ('yes' if isit else 'no'), w + ': yes or no')
                    ok(s.k >= 1, w + ': nothing is shaded')
                elif mode == 'parts': ok(s.equal and s.k == 0 and ans == str(s.n), w + ': number of parts')
                elif mode == 'word': ok(s.equal and s.k == 0 and s.n in (2, 3, 4) and ans == PARTNAME[s.n], w + ': name of the parts')
                elif mode == 'color':
                    k, n = note['fr'][i]; ok(s.equal and s.k == 0 and s.n == n and 1 <= k <= n and ans == 'color %d %s' % (k, 'part' if k == 1 else 'parts'), w + ': color the fraction')
                elif mode == 'name': ok(s.equal and s.k >= 1 and ans == fstr(s.k, s.n) and note['fr'][i] == [s.k, s.n], w + ': fraction shaded')
                elif mode == 'rest': ok(s.equal and 1 <= s.k < s.n and ans == fstr(s.n - s.k, s.n), w + ': fraction not shaded')
                elif mode == 'both': ok(s.equal and 1 <= s.k < s.n and ans == '%s and %s' % (fstr(s.k, s.n), fstr(s.n - s.k, s.n)), w + ': both fractions')
                elif mode == 'table': ok(s.equal and s.k >= 1 and ans == '%d, %d, %s' % (s.k, s.n, fstr(s.k, s.n)), w + ': table')
                elif mode == 'choose':
                    o = note['opts'][i]; right = [q for q in o if Fr(q[0], q[1]) == Fr(s.k, s.n)]
                    ok(s.equal and len(o) == 3 and len(right) == 1 and right[0] == [s.k, s.n] and ans == fstr(s.k, s.n), w + ': choice of three')
                    ok(len(set(Fr(q[0], q[1]) for q in o)) == 3 and all(0 < q[0] <= q[1] for q in o), w + ': options repeat or are not fractions up to one')
                else: ok(False, w + ': unknown mode ' + mode)
        elif t in ('draw', 'plain'):
            i = 0
            while by.get((pg, str(i + 1))):
                s = one(pg, str(i + 1), W + ' #%d' % (i + 1)); i += 1
                if t == 'draw': ok(s.n == 1 and s.k == 0, W + ': shape should be whole and empty')
                else: ok(s.equal and s.n == note['n'] and s.k == 0 and note['k'] <= s.n, W + ': shape should have %d equal empty parts' % note['n'])
            ok(i >= 6, W + ': too few shapes'); ok(str(note['n']) in data[0], W + ': key text')
        elif t == 'learn':
            de = note['de']; h = one(pg, 'hero', W + ' hero'); ok(h.equal and h.n == de and h.k == 1, W + ': hero picture')
            sh = [Shape(m, W) for m in get(pg, 'show', 'shape')]; ok(len(sh) == 6 and all(s.equal and s.n == de and s.k == 1 for s in sh), W + ': row of examples')
            co = [Shape(m, W) for m in get(pg, 'color', 'shape')]; ok(len(co) == 6 and all(s.equal and s.n == de and s.k == 0 for s in co), W + ': coloring row')
            good = []
            for j in range(7):
                s = one(pg, 'pick%d' % (j + 1), W + ' pick'); ok(s.clear, W + ': pick row unclear')
                if s.equal and s.n == de: good.append('ABCDEFG'[j])
            ok(2 <= len(good) <= 5 and data[1].endswith(': ' + ', '.join(good)) and ('%d parts' % de) in data[0], W + ': shapes to circle')
        elif t == 'match':
            right = note['right']; ok(len(set(Fr(a, b) for a, b in right)) == len(right), W + ': two fractions on the right are worth the same')
            for i, L in enumerate(data):
                s = one(pg, str(i + 1), W); ok(s.equal and right['ABCDEFGH'.index(L)] == [s.k, s.n], W + ' #%d: match' % (i + 1))
        elif t == 'words':
            for i, (ans, wd) in enumerate(zip(data, note['words'])): ok(words_to_frac(wd) is not None and ans == fstr(*words_to_frac(wd)), W + ' #%d: words' % (i + 1))
        elif t == 'set':
            for i, ans in enumerate(data):
                ob = get(pg, str(i + 1), 'sobj'); w = W + ' #%d' % (i + 1); ok(len(set(o['kind'] for o in ob)) == 1, w + ': mixed objects')
                if note['mode'] == 'name':
                    r = sum(o['col'] == 'red' for o in ob); bl = sum(o['col'] == 'blue' for o in ob); tot = len(ob); f = Fr(r, tot)
                    exp = fstr(r, tot) + (' (the same as %s)' % fstr(f.numerator, f.denominator) if f.denominator != tot else '')
                    ok(r + bl == tot and 1 <= r <= tot and ans == exp and note['fr'][i] == [r, tot], w + ': fraction of the group')
                else:
                    nu, de, tot = note['fr'][i]; ok(len(ob) == tot and all(o['col'] == 'white' for o in ob) and tot % de == 0, w + ': group to color')
                    ok(re.match(r'%d of the %d \w+$' % (nu * tot // de, tot), ans) is not None, w + ': how many to color')
        elif t == 'fracof':
            for i, (ans, (nu, de, N)) in enumerate(zip(data, note['items'])):
                dots = get(pg, str(i + 1), 'dot'); ok(len(dots) == N and N % de == 0 and 0 < nu <= de and ans == str(Fr(nu, de) * N), W + ' #%d: fraction of a number' % (i + 1))
        elif t == 'line':
            for i, (ans, (de, k)) in enumerate(zip(data, note['items'])):
                ln = get(pg, str(i + 1), 'line'); w = W + ' #%d' % (i + 1); ok(len(ln) == 1, w + ': one line'); xs = ln[0]['xs']; st = (xs[-1] - xs[0]) / (len(xs) - 1)
                ok(len(xs) == de + 1 and all(abs(xs[j] - xs[0] - j * st) < 0.05 for j in range(len(xs))), w + ': steps are not equal')
                if note['mode'] == 'name':
                    pos = Fr(round((ln[0]['dot'] - xs[0]) / st), de); ok(abs((ln[0]['dot'] - xs[0]) / st - round((ln[0]['dot'] - xs[0]) / st)) < 0.01 and ans == fstr(pos.numerator * (de // pos.denominator), de) and 0 < pos < 1, w + ': dot')
                elif note['mode'] == 'fill': ok(ln[0]['dot'] is None and ln[0]['miss'] == k and all(0 < q < de for q in k) and ans == ', '.join(fstr(q, de) for q in k), w + ': missing labels')
                else: ok(ln[0]['dot'] is None and 0 < k < de and ans == 'the %s mark after 0' % ORD[k], w + ': where the dot goes')
        elif t == 'cmp':
            for i, (ans, (p, q)) in enumerate(zip(data, note['pairs'])):
                w = W + ' #%d' % (i + 1); a = Fr(*p); b = Fr(*q); exp = '<' if a < b else '>' if a > b else '='; ok(ans == exp, w + ': sign')
                if note['pics']:
                    sa = one(pg, '%d:a' % (i + 1), w); sb = one(pg, '%d:b' % (i + 1), w)
                    ok(sa.equal and sb.equal and [sa.k, sa.n] == p and [sb.k, sb.n] == q, w + ': picture does not match the fraction')
                    ok(abs(sa.tot - sb.tot) < 1e-6, w + ': the two wholes are not the same size')
                    ok((sa.frac - sb.frac > 0.02) == (exp == '>') and (sb.frac - sa.frac > 0.02) == (exp == '<'), w + ': pictures disagree with the sign')
        elif t == 'order':
            for i, (ans, st) in enumerate(zip(data, note['sets'])):
                w = W + ' #%d' % (i + 1); vals = [Fr(a, b) for a, b in st]; ok(len(set(vals)) == 3, w + ': tie')
                for j, (a, b) in enumerate(st):
                    s = one(pg, '%d:%d' % (i + 1, j + 1), w); ok(s.equal and [s.k, s.n] == [a, b], w + ': bar does not match')
                ok(ans == ', '.join(fstr(a, b) for a, b in sorted(st, key=lambda q: Fr(q[0], q[1]))), w + ': order')
        elif t == 'equiv':
            for i, (ans, (p, q)) in enumerate(zip(data, note['items'])):
                w = W + ' #%d' % (i + 1); sa = one(pg, '%d:a' % (i + 1), w); sb = one(pg, '%d:b' % (i + 1), w)
                ok(Fr(*p) == Fr(*q) and p != q and sa.equal and sb.equal and [sa.k, sa.n] == p and sb.n == q[1] and abs(sa.tot - sb.tot) < 1e-6, w + ': bars')
                if note['mode'] == 'name': ok(sb.k == q[0] and abs(sa.frac - sb.frac) < 0.005 and ans == '%s = %s' % (fstr(*p), fstr(*q)), w + ': equal fractions')
                else: ok(sb.k == 0 and ans == 'color %d parts, %s = %s' % (Fr(*p) * q[1], fstr(*p), fstr(*q)), w + ': color the same amount')
        elif t == 'wall':
            rows = get(pg, 'wall', 'wallrow'); ok([r['pieces'] for r in rows] == [1, 2, 3, 4, 6, 8] and all(r['pieces'] == r['de'] for r in rows), W + ': wall rows')
            ok(data[0] == 'Make one whole: 2 halves, 3 thirds, 4 fourths, 6 sixths, 8 eighths', W + ': wholes')
            exp = 'Same amount: ' + ', '.join('%s = %s' % (fstr(*p), fstr(int(Fr(*p) * dd), dd)) for p, dd in note['eqs'])
            ok(all((Fr(*p) * dd).denominator == 1 for p, dd in note['eqs']) and data[1] == exp, W + ': same amount')
        elif t == 'fstory':
            for i, (ans, it) in enumerate(zip(data, note['items'])):
                w = W + ' #%d' % (i + 1); nums = [int(v) for v in re.findall(r'\d+', it['text'])]
                if it['type'] == 'part':
                    s = one(pg, str(i + 1), w); n, k = nums[0], nums[1]; ok(len(nums) == 2 and s.equal and s.n == n and s.k == 0 and 0 < k < n, w + ': picture or numbers')
                    left = 'left' in it['text'].split('What fraction')[1]
                    ok((it['ask'] == 'rest') == left and ans == fstr(n - k if left else k, n), w + ': story answer')
                elif it['type'] == 'set':
                    ob = get(pg, str(i + 1), 'sobj'); tot, k = nums[0], nums[1]; r = sum(o['col'] == 'red' for o in ob)
                    ok(len(nums) == 2 and len(ob) == tot and r == k and 'red' in it['text'].split('What fraction')[1] and it['ask'] == 'k' and ans == fstr(k, tot), w + ': group story')
                else:
                    ob = get(pg, str(i + 1), 'sobj'); tot = nums[0]; f = words_to_frac(it['text'])
                    ok(len(nums) == 1 and f is not None and list(f) == it['fr'] and len(ob) == tot and all(o['col'] == 'white' for o in ob) and tot % f[1] == 0, w + ': how many story')
                    ok(f is not None and re.match(r'%d \w+$' % (Fr(*f) * tot), ans) is not None, w + ': how many answer')
        elif t == 'cfrac':
            key = {nm: Fr(*f) for nm, f in note['key'].items()}; ok(len(set(key.values())) == len(key), W + ': two key colors are worth the same')
            inv = {v: k for k, v in key.items()}; seen = set()
            for r, (row, letters) in enumerate(zip(note['cells'], data)):
                ok(len(row) == len(letters), W + ': row length')
                for cell, L in zip(row, letters):
                    v = Fr(*cell['f']); ok(inv.get(v) == cell['col'] == note['pal'][L], W + ' row %d: square %s' % (r + 1, cell['f']))
                    ok(note['equal'] or note['key'][cell['col']] == cell['f'], W + ': square is not written like the key'); seen.add(cell['col'])
            ok(seen == set(key), W + ': a key color is never used'); ok(len(note['cells']) == len(data), W + ': rows')
        elif t == 'hpath':
            path = [tuple(p) for p in note['path']]; cols, rows = note['cols'], note['rows']; half = set()
            for q in range(cols):
                for r in range(rows):
                    s = one(pg, 'c%d_%d' % (q, r), W); ok(s.equal and s.k >= 1, W + ': cell %d,%d' % (q, r))
                    ok(abs(s.frac - 0.5) < 0.005 or abs(s.frac - 0.5) > 0.06, W + ': cell too close to a half')
                    if abs(s.frac - 0.5) < 0.005: half.add((q, r))
            ok(half == set(path) and len(set(path)) == len(path), W + ': half cells are not exactly the path')
            ok(path[0] == (0, 0) and path[-1] == (cols - 1, rows - 1) and all(abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1 for a, b in zip(path, path[1:])), W + ': path is broken')
            for j, p in enumerate(path):
                nb = sum((p[0] + dx, p[1] + dy) in half for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))); ok(nb == (1 if j in (0, len(path) - 1) else 2), W + ': path has a side branch')
            dirs = {(1, 0): 'right', (-1, 0): 'left', (0, 1): 'down', (0, -1): 'up'}
            ok(data[0] == 'From Start: ' + ', '.join(dirs[(b[0] - a[0], b[1] - a[1])] for a, b in zip(path, path[1:])), W + ': directions')
        elif t == 'design':
            for i, (ans, (n, cl)) in enumerate(zip(data, note['items'])):
                w = W + ' #%d' % (i + 1); s = one(pg, str(i + 1), w)
                ok(s.equal and s.n == n and s.k == 0 and sum(Fr(nu, de) for _, nu, de in cl) == 1 and all((Fr(nu, de) * n).denominator == 1 for _, nu, de in cl), w + ': design')
                ok(len(set(nm for nm, _, _ in cl)) == len(cl) and ans == ', '.join('%d %s' % (Fr(nu, de) * n, nm) for nm, nu, de in cl), w + ': design answer')
        else: ok(False, W + ': no check for key entry of type ' + t)
    left = [marks[i] for i in range(len(marks)) if i not in used]
    ok(not left, '%s: %d marks were not looked at, first: %s' % (name, len(left), {k: v for k, v in (left[0].items() if left else []) if k not in ('parts', 'whole')}))
    txt = subprocess.run(['pdftotext', '-layout', OUT + name + '.pdf', '-'], capture_output=True, text=True).stdout
    bad = sorted(set(ch for ch in txt if ord(ch) > 126 or (ord(ch) < 32 and ch not in '\n\f\r\t')))
    ok(not bad, '%s: non ASCII characters in the PDF text: %r' % (name, bad)); ok(len(txt) > 20000, name + ': PDF text is missing')
    return d['pages'], len(d['key']), [(e['page'], e['title'], e['data']) for e in d['key']]


res = [run(n) for n in FILES]
ok(res[0][0] == res[1][0], 'page counts differ: %s' % [r[0] for r in res])
ok(res[0][2] == res[1][2], 'the two paper sizes do not have the same answers')
for f in fails[:60]: print('FAIL', f)
print('pages', res[0][0], 'key entries', res[0][1], 'checks', checks)
print('FAILURES', len(fails))
