# Fractions Worksheets for Beginners: kids worksheet bundle (rotation C).
# Builds US Letter and A4 PDFs into /home/claude/book/out/fractions/ and a manifest JSON (every shape as drawn with the corner
# points of each part and whether it is shaded, every object with its colour, every number line tick and dot, every printed
# fraction that carries an answer) that verify_fraction_sheets.py checks. Must print WARNINGS 0.
# Subclasses PBook from placevalue.py (which uses division.py, times_tables.py, addsub.py and numbers_1_20.py), so keep all six files.
# The file is not called fractions.py on purpose: that name would hide Python's own fractions module.
import sys
sys.dont_write_bytecode = True
from fractions import Fraction as Fr
import numbers_1_20 as nb
import addsub as ad
import times_tables as tt
import division as dv
import placevalue as pv
from placevalue import *

NAME = nb.NAME = ad.NAME = tt.NAME = dv.NAME = pv.NAME = 'Fractions Worksheets for Beginners'
OUT = '/home/claude/book/out/fractions/'
FW = {2: ('half', 'halves'), 3: ('third', 'thirds'), 4: ('fourth', 'fourths'), 6: ('sixth', 'sixths'), 8: ('eighth', 'eighths')}
ORD = ['', '1st', '2nd', '3rd', '4th', '5th', '6th', '7th', '8th']


def fword(k, n):
    return '%s %s' % (WORDS[k], FW[n][0] if k == 1 else FW[n][1])


def fs(k, n): return '%d/%d' % (k, n)


# ------------------------------------------------------------------ geometry: every shape is a list of part polygons in a box of about -1 to 1
def _reg(m, rot, r=1.0): return [(r * math.cos(math.radians(rot + 360.0 * i / m)), r * math.sin(math.radians(rot + 360.0 * i / m))) for i in range(m)]


BASE = {'circle': _reg(96, 90), 'square': [(-0.92, -0.92), (0.92, -0.92), (0.92, 0.92), (-0.92, 0.92)],
        'rect': [(-1, -0.66), (1, -0.66), (1, 0.66), (-1, 0.66)], 'bar': [(-1, -0.3), (1, -0.3), (1, 0.3), (-1, 0.3)],
        'hex': _reg(6, 0), 'oct': _reg(8, 22.5, 1.03), 'tri': [(-0.9, -0.52), (0.9, -0.52), (0, 1.04)]}
HFAC = {'bar': 0.30, 'rect': 0.66, 'hex': 0.87, 'tri': 0.80}


def hfac(kind): return HFAC.get(kind, 1.0)


def clip(P, a, b, c):
    """The part of polygon P where a*x + b*y <= c."""
    out = []
    for i in range(len(P)):
        p, q = P[i], P[(i + 1) % len(P)]; fp = a * p[0] + b * p[1] - c; fq = a * q[0] + b * q[1] - c
        if fp <= 1e-9: out.append(p)
        if (fp < -1e-9 and fq > 1e-9) or (fp > 1e-9 and fq < -1e-9):
            t = fp / (fp - fq); out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def strips(B, cuts, axis=0):
    xs = [-9] + list(cuts) + [9]; a = (1, 0) if axis == 0 else (0, 1); res = []
    for lo, hi in zip(xs, xs[1:]): res.append(clip(clip(B, a[0], a[1], hi), -a[0], -a[1], -lo))
    return res if axis == 0 else res[::-1]                      # left to right, or top to bottom


def wedge(B, t0, t1):
    a0, a1 = math.radians(t0), math.radians(t1)
    return clip(clip(B, math.sin(a0), -math.cos(a0), 0), -math.sin(a1), math.cos(a1), 0)


def sect(B, bounds):
    """Wedges round the centre, clockwise. bounds are the cut angles in degrees, falling."""
    bs = list(bounds) + [bounds[0] - 360]
    return [wedge(B, bs[i + 1], bs[i]) for i in range(len(bounds))]


def grid_(B, nx, ny, xc=None, yc=None):
    x0 = min(p[0] for p in B); x1 = max(p[0] for p in B); y0 = min(p[1] for p in B); y1 = max(p[1] for p in B)
    xc = xc or [x0 + (x1 - x0) * i / nx for i in range(1, nx)]; yc = yc or [y0 + (y1 - y0) * i / ny for i in range(1, ny)]
    return [q for row in strips(B, yc, 1) for q in strips(row, xc, 0)]


def parts(kind, n, var=None):
    B = BASE[kind]; x1 = max(p[0] for p in B); y1 = max(p[1] for p in B); y0 = min(p[1] for p in B)
    ev = lambda lo, hi, k: [lo + (hi - lo) * i / k for i in range(1, k)]
    if n == 1: return [list(B)]
    if var is None or var == 'r':
        if kind in ('circle', 'hex', 'oct'):
            st = {'circle': 90, 'hex': 90 if n == 2 else 60, 'oct': 67.5 if n == 8 else 90}[kind] + ({'circle': 45, 'hex': 60, 'oct': 45}[kind] if var == 'r' else 0)
            return sect(B, [st - 360.0 * i / n for i in range(n)])
        if kind == 'tri':
            if n == 2: return strips(B, [0])
            if n == 3: return sect(B, [90, -30, -150])
            if n == 4:
                a, b_, c_ = B; ab = (0, -0.52); bc = (0.45, 0.26); ca = (-0.45, 0.26)
                return [[c_, ca, bc], [a, ab, ca], [ab, bc, ca], [ab, b_, bc]]
        if kind == 'bar' or n in (2, 3): return strips(B, ev(-x1, x1, n))
        return grid_(B, n // 2, 2)
    if var == 'h': return strips(B, ev(y0, y1, n), 1)
    if var == 'v': return strips(B, ev(-x1, x1, n))
    if var == 'd': return [clip(B, y1, -x1, 0), clip(B, -y1, x1, 0)]
    if var == 'x': return sect(B, [135, 45, -45, -135])
    # parts that are NOT equal
    if kind == 'circle':
        if n == 2: return strips(B, [0.36])
        if n == 3: return sect(B, [90, -90, -180]) if var == 'u' else strips(B, [-0.1, 0.55])
        if n == 4: return strips(B, [-0.5, 0, 0.5]) if var == 'u' else sect(B, [90, 40, -90, -140])
    if kind in ('square', 'rect', 'bar'):
        if n == 2: return strips(B, [0.3 * x1]) if var == 'u' else strips(B, [-0.36 * y1], 1)
        if n == 3: return strips(B, [-0.6 * x1, 0.0]) if var == 'u' else strips(B, [-0.5 * y1, 0.62 * y1], 1)
        if n == 4: return strips(B, [-0.65 * x1, -0.15 * x1, 0.5 * x1]) if var == 'u' else grid_(B, 2, 2, [0.3 * x1], [-0.32 * y1])
    if kind == 'tri':
        if n == 2: return strips(B, [0.22], 1) if var == 'u' else strips(B, [0.3])
        if n == 3: return strips(B, [-0.05, 0.45], 1)
        if n == 4: return strips(B, [-0.45, 0, 0.45])
    if kind == 'hex':
        if n == 2: return strips(B, [0.36])
        if n == 3: return sect(B, [60, 0, -120])
    if kind == 'oct':
        if n == 2: return strips(B, [0.4])
        if n == 4: return strips(B, [-0.55, 0, 0.55])
    raise ValueError('no partition %s %s %s' % (kind, n, var))


def area(P):
    return abs(sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P)))) / 2.0


def shd(n, k, off=0): return set((off + i) % n for i in range(k))


def mkpath(rng, cols, rows, length):
    """A path from the top left to the bottom right cell that never runs beside itself."""
    tg = (cols - 1, rows - 1)

    def go(path):
        if len(path) == length: return path if path[-1] == tg else None
        x, y = path[-1]; nbs = [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]; rng.shuffle(nbs)
        for q in nbs:
            if not (0 <= q[0] < cols and 0 <= q[1] < rows) or q in path: continue
            if any(abs(p[0] - q[0]) + abs(p[1] - q[1]) == 1 for p in path[:-1]): continue
            if abs(tg[0] - q[0]) + abs(tg[1] - q[1]) > length - len(path) - 1: continue
            r = go(path + [q])
            if r: return r
        return None
    return go([(0, 0)])


EQV = {(1, 2): [(1, 2), (2, 4), (3, 6), (4, 8)], (1, 3): [(1, 3), (2, 6)], (1, 4): [(1, 4), (2, 8)], (3, 4): [(3, 4), (6, 8)],
       (2, 3): [(2, 3), (4, 6)], (1, 1): [(2, 2), (3, 3), (4, 4), (6, 6), (8, 8)]}
HALF = [('circle', 2, None, 1), ('square', 2, None, 1), ('square', 2, 'd', 1), ('rect', 2, 'h', 1), ('hex', 2, None, 1), ('circle', 4, None, 2),
        ('square', 4, None, 2), ('hex', 6, None, 3), ('circle', 8, None, 4), ('oct', 2, None, 1), ('square', 4, 'x', 2), ('circle', 6, None, 3), ('oct', 4, None, 2)]
NOTHALF = [('circle', 3, None, 1), ('circle', 4, None, 1), ('circle', 4, None, 3), ('square', 4, None, 1), ('square', 3, None, 1), ('circle', 3, None, 2),
           ('hex', 6, None, 2), ('hex', 3, None, 1), ('square', 4, None, 3), ('circle', 8, None, 3), ('circle', 6, None, 2), ('oct', 4, None, 1),
           ('square', 3, None, 2), ('hex', 6, None, 4), ('oct', 8, None, 5), ('circle', 8, None, 6), ('hex', 3, None, 2), ('oct', 4, None, 3)]


class FBook(PBook):
    def __init__(self, path, size, tag, toc=None):
        PBook.__init__(self, path, size, tag, toc)
        self.c.setSubject('Printable fractions worksheets for kids. For personal use.')
        self.rng = random.Random(2612)

    # ---------------------------------------------------------------- shapes and fractions
    def shape(self, cx, cy, s, kind, n, var=None, shaded=(), col=None, rec=None, lw=None):
        """A shape cut into n parts, s wide, centred on (cx, cy). shaded: the parts to fill. Records every part as drawn."""
        c = self.c; u = s / 2.0; P = parts(kind, n, var); lw = lw or max(1.0, min(1.7, s * 0.016)); cyo = cy - u * (max(p[1] for p in BASE[kind]) + min(p[1] for p in BASE[kind])) / 2
        c.setLineJoin(1); c.setStrokeColor(INK); c.setLineWidth(lw); fillc = col or self.ac
        if fillc == NAVY: fillc = BLUE                             # navy would hide the dark cut lines
        for i, poly in enumerate(P):
            p = c.beginPath(); p.moveTo(cx + poly[0][0] * u, cyo + poly[0][1] * u)
            for x, y in poly[1:]: p.lineTo(cx + x * u, cyo + y * u)
            p.close(); c.setFillColor(fillc if i in shaded else WHITE); c.drawPath(p, stroke=1, fill=1)
        B = BASE[kind]; p = c.beginPath(); p.moveTo(cx + B[0][0] * u, cyo + B[0][1] * u)
        for x, y in B[1:]: p.lineTo(cx + x * u, cyo + y * u)
        p.close(); c.setLineWidth(lw * 1.35); c.drawPath(p, stroke=1, fill=0); c.setLineJoin(0)
        if rec is not None:
            self.mark(rec, 'shape', kind=kind, parts=[[[round(x, 4), round(y, 4)] for x, y in poly] for poly in P], sh=[1 if i in shaded else 0 for i in range(len(P))],
                      whole=[[round(x, 4), round(y, 4)] for x, y in B])
        return P

    def frac(self, cx, cy, nu, de, size, col=INK):
        """A stacked fraction centred on (cx, cy). None gives an empty box to write in."""
        c = self.c; bw = size * 1.12; bh = size * 0.98
        w = max([sw(str(v), 'InB', size) if v is not None else bw for v in (nu, de)]) + size * 0.34
        c.setStrokeColor(col); c.setLineWidth(max(0.9, size * 0.085)); c.setLineCap(1); c.line(cx - w / 2, cy, cx + w / 2, cy); c.setLineCap(0)
        for v, up in ((nu, True), (de, False)):
            if v is None:
                self.rbox(cx - bw / 2, cy + size * 0.19 if up else cy - size * 0.19 - bh, bw, bh, r=size * 0.2, col=INK, lw=max(0.8, size * 0.045), fill=WHITE)
            else: self.text(cx, cy + size * 0.21 if up else cy - size * 0.21 - size * 0.715, str(v), 'InB', size, col, 'c')
        return w

    def sign(self, cx, cy, r=15):
        c = self.c; c.setStrokeColor(INK); c.setLineWidth(1.1); c.setFillColor(WHITE); c.circle(cx, cy, r, stroke=1, fill=1)

    def spotsr(self, cx, cy, n, per, s, pitch=1.16):
        rows = [per] * (n // per) + ([n % per] if n % per else []); out = []; y0 = cy + (len(rows) - 1) * s * pitch / 2
        for ri, k in enumerate(rows):
            x0 = cx - (per - 1) * s * pitch / 2
            for j in range(k): out.append((x0 + j * s * pitch, y0 - ri * s * pitch))
        return out

    def opts(self, n, k):
        cand = []
        for a, b_ in [(n - k, n), (k, {2: 3, 3: 4, 4: 3, 6: 8, 8: 6}[n]), (1, k), (k + 1, n), (1, n), (k - 1, n), (k, n + 2), (1, 2), (1, 3), (3, 4), (2, 3)]:
            if b_ in FW and 0 < a <= b_ and Fr(a, b_) != Fr(k, n) and all(Fr(a, b_) != Fr(*q) for q in cand): cand.append((a, b_))
        o = [(k, n)] + cand[:2]; self.rng.shuffle(o); return o

    # ---------------------------------------------------------------- pages built from shapes
    def shape_page(self, title, instr, items, cols, rows, mode, target=None, tint=None):
        """items: (kind, n, variant, k) with k parts shaded (a number or a set of part numbers). mode says what the child does."""
        top = self.head(title, instr); top, bot = self.area(top); data = []; ops = []
        for i, ((x, yt, cw, ch), it) in enumerate(zip(self.grid(top, bot, cols, rows), items)):
            kind, n, var, k = it; rec = str(i + 1); col = tint or RINGS[(i + self.n) % 5]
            sh = set(k) if isinstance(k, (set, list, tuple)) else shd(n, k, self.rng.randrange(n) if 0 < k < n else 0); k = len(sh)
            white = mode in ('equal', 'parts', 'word', 'draw', 'plain', 'color')
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5)
            if mode in ('equal', 'half', 'draw', 'plain'):
                s = min(cw - 62, (ch - 40) / hfac(kind), 150); P = self.shape(x + cw / 2, yt - ch / 2 - 3, s, kind, n, var, () if white else sh, col, rec)
            elif mode in ('parts', 'word', 'choose'):
                low = 62 if mode != 'choose' else 70
                s = min(cw - 62, (ch - low - 30) / hfac(kind), 130); P = self.shape(x + cw / 2, yt - 18 - (ch - low - 18) / 2, s, kind, n, var, () if white else sh, col, rec)
                by = yt - ch + low / 2 + 8
                if mode == 'parts':
                    self.wb(x + cw / 2 - 40, by, 40, 30); self.text(x + cw / 2 - 12, by - 4, 'equal parts', 'InM', 11.5, INK)
                elif mode == 'word':
                    ws = [FW[d][1] for d in (2, 3, 4)]; pw = [sw(w_, 'InM', 9.8) + 13 for w_ in ws]; g = min(8, (cw - 28 - sum(pw)) / 2.0); px = x + cw / 2 - (sum(pw) + 2 * g) / 2
                    if g < 3: WARN.append('word pills too tight p%d %s' % (self.n, self.tag))
                    for w_, p_ in zip(ws, pw):
                        self.rbox(px, by - 12, p_, 24, r=12, col=INK, lw=0.9, fill=WHITE); self.text(px + p_ / 2, by - 3.6, w_, 'InM', 9.8, INK, 'c'); px += p_ + g
                else:
                    o = self.opts(n, k); ops.append(o)
                    for j, (a, b_) in enumerate(o):
                        bx = x + cw / 2 + (j - 1) * min(50, (cw - 30) / 3.0); self.sign(bx, by, 22); self.frac(bx, by, a, b_, 12.5)
            else:
                wide = mode in ('table', 'both'); s = min(cw * (0.36 if wide else 0.46), (ch - 44) / hfac(kind), 128)
                P = self.shape(x + cw * (0.25 if wide else 0.30) + 6, yt - ch / 2 - 2, s, kind, n, var, () if white else sh, col, rec)
                rx = x + cw * 0.745; cy = yt - ch / 2 - 2
                if mode == 'name': self.frac(rx, cy, None, None, min(30, ch * 0.19))
                elif mode == 'rest':
                    self.text(rx, cy + 42, 'not colored', 'InB', 10, SOFT, 'c'); self.frac(rx, cy - 6, None, None, min(26, ch * 0.16))
                elif mode == 'color':
                    self.text(rx, cy + 46, 'Color', 'InB', 11, SOFT, 'c'); self.frac(rx, cy - 4, k, n, min(32, ch * 0.2), INK)
                elif mode == 'both':
                    fz = min(19, ch * 0.105); rx = x + cw * 0.72
                    self.text(rx - 36, cy + fz * 1.9, 'colored', 'InB', 9, SOFT, 'c'); self.text(rx + 34, cy + fz * 1.9, 'not colored', 'InB', 9, SOFT, 'c')
                    self.frac(rx - 36, cy - 4, None, None, fz); self.frac(rx + 34, cy - 4, None, None, fz)
                elif mode == 'table':
                    lx = x + cw * 0.49; fz = 10.5; rw = x + cw - 18
                    for j, lab_ in enumerate(['Colored parts', 'Equal parts']):
                        yy = cy + 36 - j * 34; self.text(lx, yy - 4, lab_, 'InM', fz, INK, maxw=rw - lx - 38); self.wb(rw - 16, yy, 32, 26)
                    self.text(lx, cy - 46, 'Fraction', 'InM', fz, INK); self.frac(rw - 16, cy - 42, None, None, 15)
            ar = [area(q) for q in P]; tot = sum(ar); eq_ = max(ar) - min(ar) < 0.004 * tot
            if mode == 'equal': data.append('equal' if eq_ else 'not equal')
            elif mode == 'half': data.append('yes' if abs(sum(a for j, a in enumerate(ar) if j in sh) / tot - target[0] / float(target[1])) < 0.004 else 'no')
            elif mode == 'parts': data.append(str(n))
            elif mode == 'word': data.append(FW[n][1])
            elif mode == 'draw': data.append('answers vary')
            elif mode == 'plain': data.append('color %d' % target[0])
            elif mode == 'color': data.append('color %d %s' % (k, 'part' if k == 1 else 'parts'))
            elif mode == 'rest': data.append(fs(n - k, n))
            elif mode == 'both': data.append('%s and %s' % (fs(k, n), fs(n - k, n)))
            elif mode == 'table': data.append('%d, %d, %s' % (k, n, fs(k, n)))
            else: data.append(fs(k, n))
        if mode == 'draw': self.ans('plain', ['Answers vary. Fold the paper along your lines to check: all %d parts must be the same size.' % target[0]], note={'t': 'draw', 'n': target[0]})
        elif mode == 'plain': self.ans('plain', ['Color %d of the %d parts in every shape. Any %s will do.' % (target[0], target[1], 'part' if target[0] == 1 else 'parts')], note={'t': 'plain', 'k': target[0], 'n': target[1]})
        else: self.ans('text', data, note={'t': 'shape', 'mode': mode, 'opts': ops, 'target': target, 'fr': [[len(k) if isinstance(k, (set, list, tuple)) else k, n] for _, n, _, k in items]})
        self.foot()

    def learn_page(self, de, col):
        one = fword(1, de); plur = FW[de][1]
        alt = ' Fourths are also called quarters.' if de == 4 else ''
        top = self.head(one.capitalize(), 'Cut a whole into %d equal parts. Each part is %s of the whole.%s' % (de, one, alt))
        top, bot = self.area(top); m = self.m; c = self.c; hero = 150; rowh = 76; trh = 88; pkh = 78
        gap = (top - bot - hero - 2 * (rowh + 16) - (trh + 16) - (pkh + 16)) / 4.0
        if gap < 5: WARN.append('learn page %d too tight (%s) gap %.1f' % (de, self.tag, gap))
        y = top - hero; self.rbox(m, y, self.w, hero, r=16, col=None, fill=TINT)
        self.shape(m + 86, y + hero / 2, 122, 'circle', de, None, {0}, col, 'hero')
        fx = m + 216; self.frac(fx, y + hero / 2, 1, de, 50, col if col != MUST else INK)
        tx = fx + 54; tw = self.W - m - tx - 12
        self.arrow(tx + 26, tx, y + hero / 2 + 30, CORAL); self.text(tx + 34, y + hero / 2 + 34, '1 part is colored', 'InB', 12, INK, maxw=tw - 34)
        self.text(tx + 34, y + hero / 2 + 19, 'the top number', 'In', 10.5, SOFT, maxw=tw - 34)
        self.arrow(tx + 26, tx, y + hero / 2 - 30, CORAL); self.text(tx + 34, y + hero / 2 - 26, '%d equal parts in all' % de, 'InB', 12, INK, maxw=tw - 34)
        self.text(tx + 34, y + hero / 2 - 41, 'the bottom number', 'In', 10.5, SOFT, maxw=tw - 34)
        self.text(self.W - m - 14, y + 12, 'We say: %s' % one, 'FrI', 15, INK, 'r')
        y -= gap
        kinds = {2: [('circle', None), ('square', None), ('square', 'd'), ('rect', 'h'), ('hex', None), ('tri', None)],
                 3: [('circle', None), ('square', None), ('rect', 'h'), ('hex', None), ('tri', None), ('bar', None)],
                 4: [('circle', None), ('square', None), ('square', 'x'), ('rect', 'v'), ('oct', None), ('tri', None)]}[de]
        cwd = self.w / 6.0
        self.label(m, y - 9, 'These all show %s' % one)
        for j, (kd, vr) in enumerate(kinds):
            self.shape(m + cwd * (j + 0.5), y - 16 - rowh / 2, min(cwd - 22, (rowh - 8) / hfac(kd)), kd, de, vr, {self.rng.randrange(de)}, RINGS[j % 5], 'show')
        y -= rowh + 16 + gap
        self.label(m, y - 9, 'Trace and write %s' % one); th = 30; by = y - 16 - trh / 2
        for j in range(6):
            cx = m + cwd * (j + 0.5); c.setStrokeColor(INK if j < 2 else LINE); c.setLineWidth(2.2 if j < 2 else 1.4); c.setLineCap(1); c.line(cx - 15, by, cx + 15, by); c.setLineCap(0)
            if j < 3:
                self.trace(cx - 0.3 * th, by + 7, th, 1, 'solid' if j == 0 else 'dash'); self.trace(cx - 0.3 * th, by - 7 - th, th, de, 'solid' if j == 0 else 'dash')
        y -= trh + 16 + gap
        self.label(m, y - 9, 'Color %s of each shape' % one)
        for j, (kd, vr) in enumerate(kinds[::-1]):
            self.shape(m + cwd * (j + 0.5), y - 16 - rowh / 2, min(cwd - 22, (rowh - 8) / hfac(kd)), kd, de, vr, (), None, 'color')
        y -= rowh + 16 + gap
        self.label(m, y - 9, 'Circle the shapes that are cut into %s' % plur)
        other = {2: [3, 4], 3: [2, 4], 4: [2, 3]}[de]
        pk = [('circle', de, None), ('square', other[0], None), ('rect', de, 'h' if de < 4 else None), ('circle', de, 'u'), ('hex' if de != 4 else 'oct', de, None), ('square', other[1], None), ('square', de, 'u')]
        self.rng.shuffle(pk); good = []; cw7 = self.w / 7.0
        for j, (kd, nn, vr) in enumerate(pk):
            P = self.shape(m + cw7 * (j + 0.5), y - 16 - pkh / 2 + 6, min(cw7 - 18, (pkh - 22) / hfac(kd)), kd, nn, vr, (), None, 'pick%d' % (j + 1))
            self.text(m + cw7 * (j + 0.5), y - 16 - pkh + 2, 'ABCDEFG'[j], 'InB', 9, SOFT, 'c'); ar = [area(q) for q in P]
            if nn == de and max(ar) - min(ar) < 0.004 * sum(ar): good.append('ABCDEFG'[j])
        self.ans('plain', ['Color 1 of the %d parts in each shape of the coloring row.' % de, 'Cut into %s: %s' % (plur, ', '.join(good))], note={'t': 'learn', 'de': de, 'good': good})
        self.foot()

    def match_page(self, title, instr, items):
        top = self.head(title, instr); top, bot = self.area(top); n = len(items); rh = (top - bot) / n; m = self.m; c = self.c
        order = list(range(n))
        while any(order[i] == i for i in range(n)): self.rng.shuffle(order)
        data = [''] * n; right = []
        for i, (kind, nn, var, k) in enumerate(items):
            cy = top - rh * (i + 0.5); self.badge(m + 16, cy, i + 1, col=INK, r=9)
            self.shape(m + 110, cy, min(120, (rh - 22) / hfac(kind)), kind, nn, var, shd(nn, k, self.rng.randrange(nn)), RINGS[i % 5], str(i + 1))
            c.setFillColor(INK); c.circle(m + 200, cy, 3.4, stroke=0, fill=1)
        for j, src in enumerate(order):
            cy = top - rh * (j + 0.5); kind, nn, var, k = items[src]; L = 'ABCDEFGH'[j]
            c.setFillColor(INK); c.circle(self.W - m - 190, cy, 3.4, stroke=0, fill=1)
            self.rbox(self.W - m - 160, cy - rh / 2 + 9, 112, rh - 18, r=14, col=None, fill=TINT); self.frac(self.W - m - 104, cy, k, nn, min(26, rh * 0.2))
            self.badge(self.W - m - 18, cy, L, col=self.ac if self.ac != MUST else NAVY, r=11); data[src] = L; right.append([k, nn])
        self.ans('text', data, note={'t': 'match', 'right': right})
        self.foot()

    def fwords_page(self, title, instr, items, cols=2, rows=5):
        top = self.head(title, instr); top, bot = self.area(top); data = []
        for i, ((x, yt, cw, ch), (k, n)) in enumerate(zip(self.grid(top, bot, cols, rows), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - ch / 2, i + 1, col=INK, r=8.5)
            self.text(x + 44, yt - ch / 2 - 6.5, fword(k, n), 'FrM', 20, INK, maxw=cw - 116); self.frac(x + cw - 46, yt - ch / 2, None, None, min(23, ch * 0.21))
            data.append(fs(k, n))
        self.ans('text', data, note={'t': 'words', 'words': [fword(k, n) for k, n in items]})
        self.foot()

    # ---------------------------------------------------------------- groups of objects
    def sobj(self, kind, x, y, s, colname, rec):
        if colname == 'white': self.icon(kind, x, y, s, CORAL, True)
        else: self.icon(kind, x, y, s, CRAY[colname], False)
        self.mark(rec, 'sobj', kind=kind, col=colname)

    def set_page(self, title, instr, items, mode, cols=2, rows=3, mix=False):
        """mode name: (kind, total, k red, per row). mode color: (kind, total, nu, de, per row), objects left white."""
        top = self.head(title, instr); top, bot = self.area(top); data = []; fr = []
        for i, ((x, yt, cw, ch), it) in enumerate(zip(self.grid(top, bot, cols, rows), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5); kind, total = it[0], it[1]; per = it[-1]
            zw = cw * 0.60; nr = (total + per - 1) // per; s = min(38 if mode == 'name' else 30, (zw - 30) / (per * 1.16), (ch - 44) / (nr * 1.16))
            pts = self.spotsr(x + 26 + (zw - 26) / 2, yt - ch / 2 - 4, total, per, s); rx = x + cw * 0.80; cy = yt - ch / 2 - 2
            if mode == 'name':
                k = it[2]; reds = set(range(k)) if not mix else set(self.rng.sample(range(total), k))
                for j, (px, py) in enumerate(pts): self.sobj(kind, px, py, s, 'red' if j in reds else 'blue', str(i + 1))
                self.frac(rx, cy, None, None, min(26, ch * 0.16)); data.append(fs(k, total) + (' (the same as %s)' % fs(Fr(k, total).numerator, Fr(k, total).denominator) if Fr(k, total).denominator != total else ''))
                fr.append([k, total])
            else:
                nu, de = it[2], it[3]
                for px, py in pts: self.sobj(kind, px, py, s, 'white', str(i + 1))
                self.text(rx, cy + 50, 'Color', 'InB', 10.5, SOFT, 'c'); self.frac(rx, cy + 14, nu, de, 19, self.ac if self.ac != MUST else INK)
                self.text(rx - 14, cy - 44, 'That is', 'InM', 10.5, INK, 'r'); self.wb(rx + 10, cy - 40, 36, 28)
                data.append('%d of the %d %s' % (nu * total // de, total, PLURAL[kind])); fr.append([nu, de, total])
        self.ans('text', data, note={'t': 'set', 'mode': mode, 'fr': fr})
        self.foot()

    def fracof_page(self, title, instr, items, cols=2, rows=4):
        top = self.head(title, instr); top, bot = self.area(top); data = []; c = self.c
        for i, ((x, yt, cw, ch), (nu, de, N)) in enumerate(zip(self.grid(top, bot, cols, rows), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5); cy = yt - ch * 0.40; fz = min(22, ch * 0.15); cx = x + cw / 2
            self.frac(cx - 74, cy, nu, de, fz, self.ac if self.ac != MUST else INK); self.text(cx - 40, cy - 5.5, 'of', 'InM', 15, INK, 'c')
            self.text(cx - 6, cy - fz * 0.36, str(N), 'InB', fz * 1.05, INK, 'c'); self.op('=', cx + 30, cy, fz * 0.5); self.wb(cx + 74, cy, 46, 34)
            per = N if N <= 12 else (N + 1) // 2; r = min(6.2, (cw - 50) / (per * 2.7)); nr = (N + per - 1) // per
            for j, (px, py) in enumerate(self.spotsr(cx, yt - ch + 16 + nr * r * 1.35, N, per, r * 2, 1.35)):
                c.setStrokeColor(INK); c.setLineWidth(0.9); c.setFillColor(WHITE); c.circle(px, py, r, stroke=1, fill=1); self.mark(str(i + 1), 'dot')
            data.append(str(nu * N // de))
        self.ans('text', data, note={'t': 'fracof', 'items': [list(t) for t in items]})
        self.foot()

    # ---------------------------------------------------------------- number lines
    def fline(self, x0, x1, y, de, dot=None, labels=False, miss=(), rec=None, fz=10.5):
        c = self.c; c.setStrokeColor(INK); c.setLineWidth(1.7); c.setLineCap(1); c.line(x0, y, x1, y); xs = []
        for i in range(de + 1):
            x = x0 + (x1 - x0) * i / float(de); end = i in (0, de); xs.append(round(x, 2))
            c.setLineWidth(1.7 if end else 1.2); c.line(x, y - (9 if end else 6), x, y + (9 if end else 6))
            if end: self.text(x, y - 27, '0' if i == 0 else '1', 'InB', 14, INK, 'c')
            elif labels:
                if i in miss: self.frac(x, y - 16 - fz * 1.2, None, None, fz)
                else: self.frac(x, y - 14 - fz * 1.2, i, de, fz, SOFT)
        c.setLineCap(0); dx = None
        if dot is not None:
            dx = xs[dot]; c.setFillColor(CORAL); c.circle(dx, y, 5.6, stroke=0, fill=1)
            c.setStrokeColor(CORAL); c.setLineWidth(1.6); c.setLineCap(1); c.line(dx, y + 30, dx, y + 12); c.line(dx, y + 12, dx - 4.5, y + 18); c.line(dx, y + 12, dx + 4.5, y + 18); c.setLineCap(0)
        if rec is not None: self.mark(rec, 'line', xs=xs, dot=dx, miss=sorted(miss))

    def line_page(self, title, instr, items, mode):
        top = self.head(title, instr); top, bot = self.area(top); n = len(items); rh = (top - bot) / n; m = self.m; data = []
        for i, it in enumerate(items):
            yt = top - rh * i; self.rbox(m + 5, yt - rh + 5, self.w - 10, rh - 10, r=14, col=HAIR, lw=1); self.badge(m + 24, yt - 24, i + 1, col=INK, r=8.5)
            de = it[0]
            if mode == 'name':
                self.fline(m + 62, self.W - m - 128, yt - rh / 2 + 2, de, dot=it[1], rec=str(i + 1)); self.frac(self.W - m - 58, yt - rh / 2, None, None, min(24, rh * 0.19)); data.append(fs(it[1], de))
            elif mode == 'fill':
                self.fline(m + 62, self.W - m - 50, yt - rh / 2 + 14, de, labels=True, miss=it[1], rec=str(i + 1), fz=min(13, rh * 0.12)); data.append(', '.join(fs(k, de) for k in sorted(it[1])))
            else:
                self.rbox(m + 46, yt - rh / 2 - 32, 70, 64, r=12, col=None, fill=TINT); self.frac(m + 81, yt - rh / 2, it[1], de, 19, self.ac if self.ac != MUST else INK)
                self.fline(m + 150, self.W - m - 50, yt - rh / 2 + 6, de, rec=str(i + 1)); data.append('the %s mark after 0' % ORD[it[1]])
        self.ans('text', data, note={'t': 'line', 'mode': mode, 'items': [[it[0], sorted(it[1]) if mode == 'fill' else it[1]] for it in items]})
        self.foot()

    # ---------------------------------------------------------------- compare, order, equal fractions
    def cmp_page(self, title, instr, pairs, kind='bar', pics=True, cols=2, rows=4):
        top = self.head(title, instr); top, bot = self.area(top); data = []
        for i, ((x, yt, cw, ch), ((a, b_), (c_, d_))) in enumerate(zip(self.grid(top, bot, cols, rows), pairs)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5 if pics else 7.5)
            xa = x + cw * 0.27 + 6; xb = x + cw * 0.73 + 2; fz = min(20, ch * 0.14) if pics else min(24, ch * 0.21)
            if pics:
                s = cw * 0.37 if kind == 'bar' else min(cw * 0.3, ch - 86); sy = yt - 22 - s * hfac(kind) / 2 - (20 if kind == 'bar' else 0); fy = (sy - s * hfac(kind) / 2 + yt - ch) / 2 + 2
                self.shape(xa, sy, s, kind, b_, None, shd(b_, a), TEAL, '%d:a' % (i + 1)); self.shape(xb, sy, s, kind, d_, None, shd(d_, c_), CORAL, '%d:b' % (i + 1))
            else: fy = yt - ch / 2
            if not pics: xa = x + cw * 0.27 + 8; xb = x + cw * 0.73 + 4
            self.frac(xa, fy, a, b_, fz); self.frac(xb, fy, c_, d_, fz); self.sign((xa + xb) / 2, fy, min(16, ch * 0.14))
            data.append('<' if Fr(a, b_) < Fr(c_, d_) else '>' if Fr(a, b_) > Fr(c_, d_) else '=')
        self.ans('text', data, note={'t': 'cmp', 'pics': pics, 'pairs': [[list(p), list(q)] for p, q in pairs]})
        self.foot()

    def order_page(self, title, instr, sets):
        top = self.head(title, instr); top, bot = self.area(top); n = len(sets); rh = (top - bot) / n; m = self.m; data = []
        for i, st in enumerate(sets):
            yt = top - rh * i; self.rbox(m + 5, yt - rh + 5, self.w - 10, rh - 10, r=14, col=HAIR, lw=1); self.badge(m + 24, yt - 24, i + 1, col=INK, r=8.5)
            zw = self.w * 0.50; bw = (zw - 60) / 3.0
            for j, (a, b_) in enumerate(st):
                cx = m + 50 + bw * (j + 0.5) + j * 6; self.shape(cx, yt - 34, bw - 6, 'bar', b_, None, shd(b_, a), RINGS[j], '%d:%d' % (i + 1, j + 1))
                self.frac(cx, yt - rh / 2 - 22, a, b_, min(17, rh * 0.13))
            ax = m + zw + 10; self.arrow(ax, ax + 22, yt - rh / 2 - 6, CORAL); rx0 = ax + 48; rw = self.W - m - 20 - rx0
            for j in range(3):
                cx = rx0 + rw * (j + 0.5) / 3.0; self.frac(cx, yt - rh / 2 - 8, None, None, min(19, rh * 0.145))
            self.text(rx0 + rw / 6.0, yt - 22, 'smallest', 'InB', 9, SOFT, 'c'); self.text(rx0 + rw * 5 / 6.0, yt - 22, 'largest', 'InB', 9, SOFT, 'c')
            data.append(', '.join(fs(a, b_) for a, b_ in sorted(st, key=lambda t: Fr(*t))))
        self.ans('text', data, note={'t': 'order', 'sets': [[list(t) for t in st] for st in sets]})
        self.foot()

    def equiv_page(self, title, instr, items, mode='name', cols=2, rows=3):
        top = self.head(title, instr); top, bot = self.area(top); data = []
        for i, ((x, yt, cw, ch), ((a, b_), (c_, d_))) in enumerate(zip(self.grid(top, bot, cols, rows), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5); bw = cw - 84; bh = bw * 0.3; cx = x + cw / 2 + 8
            y1 = yt - 20 - bh / 2; y2 = y1 - bh - 7
            self.shape(cx, y1, bw, 'bar', b_, None, shd(b_, a), TEAL, '%d:a' % (i + 1)); self.shape(cx, y2, bw, 'bar', d_, None, shd(d_, c_) if mode == 'name' else (), CORAL, '%d:b' % (i + 1))
            fy = (y2 - bh / 2 + yt - ch) / 2 + 2; fz = min(18, (y2 - bh / 2 - (yt - ch) - 14) / 2.6)
            if mode == 'name': self.frac(cx - 40, fy, None, None, fz); self.frac(cx + 40, fy, None, None, fz); data.append('%s = %s' % (fs(a, b_), fs(c_, d_)))
            else: self.frac(cx - 40, fy, a, b_, fz, TEAL); self.frac(cx + 40, fy, None, d_, fz); data.append('color %d parts, %s = %s' % (c_, fs(a, b_), fs(c_, d_)))
            self.op('=', cx, fy, fz * 0.5)
        self.ans('text', data, note={'t': 'equiv', 'mode': mode, 'items': [[list(p), list(q)] for p, q in items]})
        self.foot()

    def wall_page(self, title, instr):
        top = self.head(title, instr, name=False); top, bot = self.area(top); m = self.m; c = self.c; qh = 176; rows = [1, 2, 3, 4, 6, 8]
        rh = (top - bot - qh - 16) / len(rows); cols = [NAVY, TEAL, CORAL, MUST, SAGE, PURPLE]
        for r, de in enumerate(rows):
            yt = top - 4 - r * rh; pw = self.w / float(de)
            for j in range(de):
                self.rbox(m + j * pw + 1.5, yt - rh + 3, pw - 3, rh - 6, r=7, col=None, fill=cols[r])
                tc = WHITE if cols[r] != MUST else INK
                if de == 1: self.text(m + self.w / 2, yt - rh / 2 - 5, '1 whole', 'InB', 15, tc, 'c')
                else: self.frac(m + (j + 0.5) * pw, yt - rh / 2, 1, de, min(15, rh * 0.24), tc)
            self.mark('wall', 'wallrow', de=de, pieces=de)
        y = top - 4 - len(rows) * rh - 14; self.rbox(m, bot + 2, self.w, y - bot - 2, r=14, col=None, fill=TINT)
        self.label(m + 16, y - 20, 'How many make one whole?')
        ws = [2, 3, 4, 6, 8]; cw = (self.w - 24) / 5.0
        for j, de in enumerate(ws):
            cx = m + 12 + cw * (j + 0.5); self.wb(cx - 28, y - 50, 36, 30); self.text(cx - 5, y - 54.5, FW[de][1], 'InM', 12, INK)
        self.label(m + 16, y - 92, 'Find the same amount on the wall')
        eqs = [((1, 2), 4), ((1, 2), 6), ((1, 2), 8), ((1, 3), 6), ((1, 4), 8), ((3, 4), 8)]; cw = (self.w - 24) / 6.0; out = []
        for j, ((a, b_), d_) in enumerate(eqs):
            cx = m + 12 + cw * (j + 0.5); self.frac(cx - 22, y - 132, a, b_, 14); self.op('=', cx, y - 132, 7); self.frac(cx + 22, y - 132, None, d_, 14); out.append(fs(a * d_ // b_, d_))
        self.ans('plain', ['Make one whole: 2 halves, 3 thirds, 4 fourths, 6 sixths, 8 eighths', 'Same amount: ' + ', '.join('%s = %s' % (fs(*p), o) for (p, _), o in zip(eqs, out))],
                 note={'t': 'wall', 'eqs': [[list(p), d_] for p, d_ in eqs]})
        self.foot()

    # ---------------------------------------------------------------- stories
    def fstory_page(self, title, instr, stories):
        """('part', text, thing, kind, n, variant, k, ask): k of n parts are used, ask 'k' or 'rest'. ('set', text, kind, total, k, ask).
        ('of', text, kind, total, nu, de): how many is nu/de of the group."""
        top = self.head(title, instr); top, bot = self.area(top); n = len(stories); rh = (top - bot) / n; data = []; note = []
        for i, st in enumerate(stories):
            typ, txt = st[0], st[1]; yt = top - rh * i; x = self.m
            self.rbox(x + 5, yt - rh + 5, self.w - 10, rh - 10, r=14, col=HAIR, lw=1); self.badge(x + 24, yt - 24, i + 1, col=INK, r=8.5)
            tw = self.w * 0.52; px = x + 46 + tw + 14; pw = self.W - self.m - 18 - px
            self.para(x + 46, yt - 29, tw, txt, 'InM', 12.5, 18, INK)
            self.rbox(px, yt - rh + 14, pw, rh - 28, r=10, col=None, fill=TINT); cx = px + pw / 2; cy = yt - rh / 2
            self.text(x + 46, yt - rh + 30, 'Answer', 'InB', 10.5, SOFT)
            if typ == 'part':
                _, _, thing, kind, nn, var, k, ask = st; self.shape(cx, cy, min(pw - 30, (rh - 46) / hfac(kind)), kind, nn, var, (), None, str(i + 1))
                self.frac(x + 112, yt - rh + 34, None, None, 13); self.text(x + 134, yt - rh + 30, 'of the %s' % thing, 'InM', 12, INK)
                a = k if ask == 'k' else nn - k; data.append(fs(a, nn)); note.append({'type': typ, 'text': txt, 'ask': ask})
            elif typ == 'set':
                _, _, kind, total, k, ask = st; per = total if total <= 5 else (total + 1) // 2; s = min(32, (pw - 16) / (per * 1.16), (rh - 46) / (((total + per - 1) // per) * 1.16))
                for j, (qx, qy) in enumerate(self.spotsr(cx, cy, total, per, s)): self.sobj(kind, qx, qy, s, 'red' if j < k else 'blue', str(i + 1))
                self.frac(x + 112, yt - rh + 34, None, None, 13); self.text(x + 134, yt - rh + 30, 'of the %s' % PLURAL[kind], 'InM', 12, INK)
                a = k if ask == 'k' else total - k; data.append(fs(a, total)); note.append({'type': typ, 'text': txt, 'ask': ask})
            else:
                _, _, kind, total, nu, de = st; per = total // de if total // de >= 2 and de <= 4 else (total + 1) // 2
                s = min(32, (pw - 16) / (per * 1.16), (rh - 46) / (((total + per - 1) // per) * 1.16))
                for qx, qy in self.spotsr(cx, cy, total, per, s): self.sobj(kind, qx, qy, s, 'white', str(i + 1))
                self.rbox(x + 96, yt - rh + 20, 36, 27, r=6, col=INK, lw=1, fill=WHITE); self.text(x + 140, yt - rh + 30, PLURAL[kind], 'InM', 12, INK)
                data.append('%d %s' % (nu * total // de, PLURAL[kind])); note.append({'type': typ, 'text': txt, 'fr': [nu, de]})
        self.ans('text', data, note={'t': 'fstory', 'items': note})
        self.foot()

    # ---------------------------------------------------------------- fun pages
    def colorfr_page(self, title, instr, pic, key, equal=False):
        """pic: rows of letters. key: letter gives (colour name, (nu, de)). equal: each square shows another name for that amount."""
        top = self.head(title, instr); top, bot = self.area(top); rows = len(pic); cols = len(pic[0]); c = self.c; rng = self.rng
        chips = sorted(((Fr(*f), nm, f) for L, (nm, f) in key.items()), key=lambda t: t[0]); cwd = self.w / len(chips)
        for k, (_, nm, f) in enumerate(chips):
            cx = self.m + cwd * (k + 0.5); wd = min(cwd - 10, 92); tc = WHITE if nm != 'yellow' else INK
            self.rbox(cx - wd / 2, top - 40, wd, 36, r=12, col=None, fill=CRAY[nm])
            if f == (1, 1): self.text(cx - wd / 2 + 20, top - 26.5, '1', 'InB', 15, tc, 'c')
            else: self.frac(cx - wd / 2 + 20, top - 22, f[0], f[1], 10.5, tc)
            self.text(cx + 12, top - 26, nm, 'InB', 11, tc, 'c', maxw=wd - 40)
        top -= 52
        cs = min(self.w / cols, (top - bot) / rows); x0 = self.W / 2 - cs * cols / 2; y0 = top - (top - bot - cs * rows) / 2; cells = []
        for r in range(rows):
            row = []
            for q in range(cols):
                nm, f = key[pic[r][q]]; cxx = x0 + q * cs + cs / 2; cyy = y0 - (r + 0.5) * cs
                c.setStrokeColor(SOFT); c.setLineWidth(0.8); c.setFillColor(WHITE); c.rect(x0 + q * cs, y0 - (r + 1) * cs, cs, cs, stroke=1, fill=1)
                g = rng.choice(EQV[f]) if equal else f
                self.frac(cxx, cyy, g[0], g[1], cs * 0.25); row.append({'f': list(g), 'col': nm})
            cells.append(row)
        c.setStrokeColor(INK); c.setLineWidth(1.6); c.rect(x0, y0 - rows * cs, cs * cols, cs * rows, stroke=1, fill=0)
        self.key.append({'page': self.n, 'title': title, 'kind': 'grid', 'data': [''.join(r) for r in pic],
                         'note': {'t': 'cfrac', 'cells': cells, 'key': {nm: list(f) for _, nm, f in chips}, 'pal': {L: nm for L, (nm, _) in key.items()}, 'equal': equal}})
        self.foot()

    def halfpath_page(self, title, instr, cols, rows, length):
        top = self.head(title, instr); top, bot = self.area(top); c = self.c; rng = self.rng
        path = mkpath(rng, cols, rows, length); assert path, 'no path'
        cs = min(self.w / cols, (top - bot - 8) / rows); x0 = self.W / 2 - cs * cols / 2; y0 = top - (top - bot - cs * rows) / 2
        hp = HALF[:]; rng.shuffle(hp); nh = NOTHALF[:]; rng.shuffle(nh); cells = []; hi = ni = 0
        for r in range(rows):
            for q in range(cols):
                on = (q, r) in path
                if on: kind, n, var, k = hp[hi % len(hp)]; hi += 1
                else: kind, n, var, k = nh[ni % len(nh)]; ni += 1
                self.rbox(x0 + q * cs + 3, y0 - (r + 1) * cs + 3, cs - 6, cs - 6, r=12, col=LINE, lw=1, fill=WHITE)
                self.shape(x0 + (q + 0.5) * cs, y0 - (r + 0.5) * cs, (cs - 34) / max(1.0, hfac(kind) * 1.0), kind, n, var, shd(n, k, rng.randrange(n)), RINGS[(q + r) % 5], 'c%d_%d' % (q, r))
                cells.append([q, r, 1 if on else 0])
        self.text(x0 + 4, y0 + 5, 'Start', 'InB', 10.5, CORAL); self.text(x0 + cs * cols - 4, y0 - rows * cs - 14, 'Finish', 'InB', 10.5, CORAL, 'r')
        self.ans('plain', ['From Start: ' + ' '.join({(1, 0): 'right', (-1, 0): 'left', (0, 1): 'down', (0, -1): 'up'}[(b_[0] - a[0], b_[1] - a[1])] + ',' for a, b_ in zip(path, path[1:]))[:-1]],
                 note={'t': 'hpath', 'path': [list(p) for p in path], 'cols': cols, 'rows': rows})
        self.foot()

    def design_page(self, title, instr, items, cols=2, rows=3):
        """items: (kind, n, variant, [(colour, nu, de), ...])"""
        top = self.head(title, instr); top, bot = self.area(top); data = []
        for i, ((x, yt, cw, ch), (kind, n, var, cl)) in enumerate(zip(self.grid(top, bot, cols, rows), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5)
            s = min(cw - 70, (ch - 92) / hfac(kind), 150); self.shape(x + cw / 2, yt - 18 - (ch - 74) / 2, s, kind, n, var, (), None, str(i + 1))
            cwd = (cw - 30) / len(cl)
            for j, (nm, nu, de) in enumerate(cl):
                cx = x + 15 + cwd * (j + 0.5); wd = sw(nm, 'InB', 10.5) + 16
                self.frac(cx - wd / 2 - 3, yt - ch + 37, nu, de, 11.5); self.rbox(cx - wd / 2 + 12, yt - ch + 26, wd, 22, r=11, col=None, fill=CRAY[nm])
                self.text(cx + 12, yt - ch + 33.4, nm, 'InB', 10.5, WHITE if nm != 'yellow' else INK, 'c')
            data.append(', '.join('%d %s' % (nu * n // de, nm) for nm, nu, de in cl))
        self.ans('text', data, note={'t': 'design', 'items': [[n, [[nm, nu, de] for nm, nu, de in cl]] for _, n, _, cl in items]})
        self.foot()

    def tracker_page(self):
        top = self.head('My fractions tracker', 'Color a star each time: when you have learned a skill, when you have practiced it, and when you know it well.', name=True)
        top, bot = self.area(top); m = self.m; rh = (top - bot - 26) / 10
        heads = ['I learned it', 'I practiced it', 'I know it well']; xs = [m + self.w * f for f in (0.47, 0.63, 0.79)]
        for hx, hd in zip(xs, heads): self.text(hx, top - 14, hd, 'InB', 10.5, SOFT, 'c')
        self.text(self.W - m - 8, top - 14, 'Date', 'InB', 10.5, SOFT, 'r')
        skills = ['Equal parts', 'Halves', 'Fourths', 'Thirds', 'Read and write fractions', 'Fractions of a group', 'Number lines',
                  'Comparing fractions', 'Equal fractions', 'Fraction stories']
        for i, sk in enumerate(skills):
            yt = top - 26 - rh * i; cy = yt - rh / 2; col = RINGS[i % 5]
            if i % 2 == 0: self.rbox(m, yt - rh + 2, self.w, rh - 4, r=12, col=None, fill=TINT)
            self.badge(m + 24, cy, i + 1, col=col, r=11); self.text(m + 46, cy - 4.5, sk, 'InB', 12.5, INK, maxw=self.w * 0.40 - 50)
            for hx in xs: self.icon('star', hx, cy + 1, min(30, rh * 0.62), MUST, True)
            self.hl(self.W - m - 74, self.W - m - 10, cy - 8, col=INK, w=0.8)
        self.foot()


# ------------------------------------------------------------------ lead boxes (worked examples)
def lead_equal(b, x, y, w, h):
    s = h - 44
    for k, (var, lab_, col, ok) in enumerate([(None, 'Equal parts', TEAL, True), ('u', 'Not equal parts', CORAL, False)]):
        cx = x + w * (0.13 + 0.5 * k); b.shape(cx, y + h / 2, s, 'circle', 4, var, (), None)
        tx = cx + s / 2 + 18
        b.text(tx, y + h / 2 + 12, lab_, 'InB', 13.5, col, maxw=w * 0.5 - s - 30)
        b.text(tx, y + h / 2 - 6, 'Every part is the same size.' if ok else 'Some parts are bigger.', 'In', 11, INK, maxw=w * 0.5 - s - 30)
        b.text(tx, y + h / 2 - 22, 'This is a fair share.' if ok else 'This is not a fair share.', 'In', 11, SOFT, maxw=w * 0.5 - s - 30)


def lead_read(b, x, y, w, h):
    s = h - 30; b.shape(x + 24 + s / 2, y + h / 2, s, 'circle', 4, None, {0, 1, 2}, TEAL); fx = x + 24 + s + 56
    b.frac(fx, y + h / 2, 3, 4, 38, INK); tx = fx + 46
    b.arrow(tx + 24, tx, y + h / 2 + 24, CORAL); b.text(tx + 32, y + h / 2 + 28, 'Top number: 3 parts are colored.', 'InB', 11.5, INK, maxw=x + w - tx - 44)
    b.text(tx + 32, y + h / 2 + 13, 'It is called the numerator.', 'In', 10.5, SOFT, maxw=x + w - tx - 44)
    b.arrow(tx + 24, tx, y + h / 2 - 24, CORAL); b.text(tx + 32, y + h / 2 - 20, 'Bottom number: 4 equal parts in all.', 'InB', 11.5, INK, maxw=x + w - tx - 44)
    b.text(tx + 32, y + h / 2 - 35, 'It is called the denominator.', 'In', 10.5, SOFT, maxw=x + w - tx - 44)


def lead_more(b, x, y, w, h):
    s = h - 44
    for k, (de, kind, col) in enumerate([(6, 'hex', TEAL), (8, 'circle', CORAL)]):
        cx = x + w * 0.5 * k + 22 + s / 2; b.shape(cx, y + h / 2 + 8, s, kind, de, None, {0}, col); fx = cx + s / 2 + 28
        b.frac(fx, y + h / 2 + 8, 1, de, 22, INK); tx = fx + 24; mw = x + w * 0.5 * (k + 1) - tx - 6
        b.text(tx, y + h / 2 + 16, '%d equal parts' % de, 'InB', 12, INK, maxw=mw)
        b.text(tx, y + h / 2 - 1, 'Each part is', 'In', 11, SOFT, maxw=mw); b.text(tx, y + h / 2 - 15, fword(1, de) + '.', 'In', 11, SOFT, maxw=mw)
    b.text(x + w / 2, y + 9, 'The more parts you cut, the smaller each part gets.', 'InM', 10.5, INK, 'c', maxw=w - 20)


def lead_set(b, x, y, w, h):
    s = 26
    for j in range(4): b.icon('star', x + 40 + j * 34, y + h / 2, s, CORAL if j < 1 else ad.BLUE)
    fx = x + 40 + 4 * 34 + 30; b.frac(fx, y + h / 2, 1, 4, 26, INK); tx = fx + 34
    b.text(tx, y + h / 2 + 22, 'There are 4 stars in the group.', 'InB', 11.5, INK, maxw=x + w - tx - 12)
    b.text(tx, y + h / 2 + 5, '1 star is red.', 'InB', 11.5, CORAL, maxw=x + w - tx - 12)
    b.text(tx, y + h / 2 - 13, 'One fourth of the stars are red.', 'In', 11, INK, maxw=x + w - tx - 12)
    b.text(tx, y + h / 2 - 29, 'The whole is the whole group.', 'In', 11, SOFT, maxw=x + w - tx - 12)


def lead_line(b, x, y, w, h):
    b.fline(x + 40, x + w * 0.52, y + h / 2 + 4, 4, dot=3, labels=True); tx = x + w * 0.58
    b.text(tx, y + h - 30, 'The line from 0 to 1 is one whole.', 'InB', 11.5, INK, maxw=x + w - tx - 12)
    b.text(tx, y + h - 48, 'It is cut into 4 equal steps.', 'In', 11, INK, maxw=x + w - tx - 12)
    b.text(tx, y + h - 64, 'Each step is one fourth.', 'In', 11, INK, maxw=x + w - tx - 12)
    b.text(tx, y + 22, 'The dot is 3 steps from 0.', 'In', 11, SOFT, maxw=x + w - tx - 12)
    b.text(tx, y + 8, 'It is at three fourths.', 'InB', 11.5, CORAL, maxw=x + w - tx - 12)


def lead_cmp(b, x, y, w, h):
    bw = w * 0.19
    for k, (a, col) in enumerate([(1, TEAL), (3, CORAL)]):
        cx = x + 22 + bw / 2 + k * (bw + 50); b.shape(cx, y + h - 30, bw, 'bar', 4, None, shd(4, a), col); b.frac(cx, y + h / 2 - 22, a, 4, 17)
    mx = x + 22 + bw + 25; b.text(mx, y + h / 2 - 30, '<', 'InB', 24, CORAL, 'c')
    tx = x + 22 + 2 * bw + 50 + 20; mw = x + w - tx - 10
    b.text(tx, y + h - 26, 'The parts are the same size.', 'InB', 11.5, INK, maxw=mw)
    b.text(tx, y + h - 43, 'So more colored parts means', 'In', 10.5, INK, maxw=mw); b.text(tx, y + h - 57, 'a bigger fraction.', 'In', 10.5, INK, maxw=mw)
    b.text(tx, y + 24, 'The open side of the sign', 'In', 10.5, SOFT, maxw=mw); b.text(tx, y + 10, 'faces the bigger one.', 'In', 10.5, SOFT, maxw=mw)


def lead_unit(b, x, y, w, h):
    s = h - 50
    for k, (de, col) in enumerate([(2, TEAL), (4, CORAL), (8, MUST)]):
        cx = x + 26 + s / 2 + k * (s + 40); b.shape(cx, y + h / 2 + 14, s, 'circle', de, None, {0}, col); b.frac(cx, y + 20, 1, de, 10)
        if k < 2: b.text(cx + s / 2 + 20, y + h / 2 + 7, '>', 'InB', 20, CORAL, 'c')
    tx = x + 26 + 3 * s + 2 * 40 + 18; mw = x + w - tx - 8
    b.text(tx, y + h - 30, 'More parts means', 'InB', 11.5, INK, maxw=mw); b.text(tx, y + h - 45, 'smaller parts.', 'InB', 11.5, INK, maxw=mw)
    b.text(tx, y + h - 65, 'A pizza cut into 8 slices', 'In', 10.5, INK, maxw=mw)
    b.text(tx, y + h - 79, 'has smaller slices than', 'In', 10.5, INK, maxw=mw)
    b.text(tx, y + h - 93, 'a pizza cut into 2.', 'In', 10.5, INK, maxw=mw)
    b.text(tx, y + 12, 'One half is the biggest here.', 'In', 10.5, SOFT, maxw=mw)


def lead_equiv(b, x, y, w, h):
    bw = min(w * 0.34, (h - 34) / 0.6); cx = x + 24 + bw / 2; bh = bw * 0.3
    b.shape(cx, y + h - 16 - bh / 2, bw, 'bar', 2, None, {0}, TEAL); b.shape(cx, y + h - 16 - bh * 1.5 - 6, bw, 'bar', 4, None, {0, 1}, CORAL)
    fx = x + 24 + bw + 44; b.frac(fx, y + h / 2, 1, 2, 22, TEAL); b.op('=', fx + 32, y + h / 2, 10); b.frac(fx + 64, y + h / 2, 2, 4, 22, CORAL)
    tx = fx + 100
    b.text(tx, y + h / 2 + 20, 'Same amount,', 'InB', 12, INK, maxw=x + w - tx - 10); b.text(tx, y + h / 2 + 4, 'different name.', 'InB', 12, INK, maxw=x + w - tx - 10)
    b.text(tx, y + h / 2 - 16, 'One half and two fourths', 'In', 10.5, SOFT, maxw=x + w - tx - 10); b.text(tx, y + h / 2 - 30, 'cover the same space.', 'In', 10.5, SOFT, maxw=x + w - tx - 10)


def lead_whole(b, x, y, w, h):
    s = h - 32; cx = x + 26 + s / 2; b.shape(cx, y + h / 2, s, 'circle', 4, None, {0, 1, 2}, TEAL); fx = cx + s / 2 + 44
    b.frac(fx, y + h / 2, 3, 4, 20, TEAL); b.text(fx + 30, y + h / 2 - 5, 'and', 'InM', 12, INK, 'c'); b.frac(fx + 60, y + h / 2, 1, 4, 20, INK)
    tx = fx + 92
    b.text(tx, y + h / 2 + 14, 'make 4 fourths.', 'InB', 12, INK, maxw=x + w - tx - 10)
    b.text(tx, y + h / 2 - 4, '4 fourths is one whole.', 'InB', 12, CORAL, maxw=x + w - tx - 10)
    b.text(tx, y + h / 2 - 22, 'Colored and not colored always make the whole.', 'In', 10, SOFT, maxw=x + w - tx - 10)


def build(path, size, tag, toc=None):
    b = FBook(path, size, tag, toc); c = b.c; W, H, M = b.W, b.H, b.m; rng = b.rng
    toc = toc or {}

    # 1 cover ------------------------------------------------------------
    c.setFillColor(CREAM); c.rect(0, 0, W, H, stroke=0, fill=1)
    b.text(W / 2, H - 128, 'PRINTABLE WORKSHEETS', 'InB', 11, TEAL, 'c')
    b.text(W / 2, H - 190, 'Fractions', 'FrM', 64, INK, 'c')
    b.text(W / 2, H - 240, 'for Beginners', 'FrM', 40, INK, 'c')
    b.text(W / 2, H - 280, 'Halves, thirds and fourths', 'FrI', 24, CORAL, 'c')
    s = W * 0.215; gy = H * 0.50; gap = W * 0.06; x0 = W / 2 - (3 * s + 2 * gap) / 2 + s / 2
    for k, (kind, de, var, col) in enumerate([('circle', 2, None, TEAL), ('square', 4, None, CORAL), ('hex', 3, None, MUST)]):
        cx = x0 + k * (s + gap); b.shape(cx, gy, s, kind, de, var, {0}, col, lw=1.8); b.frac(cx, gy - s / 2 - 40, 1, de, 24, INK)
    ww = 3 * s + 2 * gap; wy = H * 0.285; rh_ = 21
    for r, (de, col) in enumerate([(2, TEAL), (3, CORAL), (4, MUST)]):
        for j in range(de): b.rbox(W / 2 - ww / 2 + j * ww / de + 1.5, wy - r * rh_, ww / de - 3, rh_ - 4, r=5, col=None, fill=col)
    for kind, x, y, sz, col in [('star', 0.11, 0.915, 28, MUST), ('kite', 0.89, 0.905, 44, TEAL), ('star', 0.15, 0.70, 14, CORAL), ('star', 0.85, 0.705, 12, TEAL),
                                ('balloon', 0.105, 0.20, 40, CORAL), ('flower', 0.895, 0.195, 32, SAGE), ('star', 0.20, 0.145, 13, NAVY), ('star', 0.80, 0.15, 13, MUST)]:
        b.icon(kind, W * x, H * y, sz, col)
    labs = ['Grades 1 to 3', '%d pages' % toc.get('_pages', 0), 'Answer key inside']; ws = [sw(s_, 'InB', 11) + 30 for s_ in labs]; x = W / 2 - (sum(ws) + 20) / 2; cy_ = H * 0.135
    for s_, w_, col in zip(labs, ws, [TEAL, NAVY, CORAL]):
        b.rbox(x, cy_ - 8, w_, 27, r=13.5, col=None, fill=col); b.text(x + w_ / 2, cy_ + 1.5, s_, 'InB', 11, WHITE, 'c'); x += w_ + 10
    b.text(W / 2, 52, 'Inkwell and Co', 'FrM', 13, INK, 'c')
    c.showPage(); b.n += 1

    # 2 for the grown ups, 3 tracker ---------------------------------------
    b.start('Start here', NAVY)
    top = b.head('For the grown ups', 'A quick guide to getting the most out of these pages.', name=False)
    y = top - 6; colw = b.w * 0.54
    tips = [('Go in order.', 'The pages move from equal parts to halves, fourths and thirds, then to reading and writing fractions, groups, number lines, comparing and equal fractions.'),
            ('Equal parts come first.', 'A fraction only makes sense when the parts are the same size. Keep asking: is that a fair share?'),
            ('Cut real things.', 'Fold paper, cut toast, share out grapes or blocks. Let your child make halves and fourths by hand before writing them.'),
            ('Say it out loud.', 'Read the fraction with a 3 on top and a 4 below as "three fourths": 3 parts out of 4 equal parts. Fourths are also called quarters.'),
            ('Short and often.', 'One or two pages a day is plenty. Color a star on the tracker on page 3 for each skill.'),
            ('Check together.', 'The answer key starts on page %d. In the key, 3/4 means three fourths.' % toc.get('Answer key', 0))]
    for k, (hd, tx) in enumerate(tips):
        b.badge(M + 11, y - 5, k + 1, col=RINGS[k % 5], r=11)
        b.text(M + 34, y - 9, hd, 'InB', 13, INK)
        y = b.para(M + 34, y - 28, colw - 46, tx, 'In', 11.5, 17, SOFT) - 13
    if y < M + 20: WARN.append('grown ups tips run out of room %s' % tag)
    x = M + colw + 10; wd = b.w - colw - 10; yy = top - 2
    b.rbox(x, M + 30, wd, yy - M - 30, r=14, col=None, fill=TINT)
    b.text(x + 18, yy - 32, "What's inside", 'FrM', 17, INK)
    ty = yy - 58
    for s_, p in [t for t in toc.items() if not t[0].startswith('_') and t[0] != 'Start here']:
        b.text(x + 18, ty, s_, 'InM', 11, INK, maxw=wd - 60); b.text(x + wd - 18, ty, str(p), 'InB', 11, CORAL, 'r')
        b.hl(x + 18, x + wd - 18, ty - 8, col=LINE, w=0.5, dash=(1, 2)); ty -= 22.5
    ty -= 12
    b.text(x + 18, ty, 'You will need', 'FrM', 17, INK); ty -= 27
    for it, dot, gap_ in [('A pencil and an eraser', 1, 21), ('Crayons: red, blue, yellow,', 1, 16), ('green, purple and brown', 0, 21), ('Paper to fold and cut', 1, 16), ('(optional)', 0, 21)]:
        if dot: c.setFillColor(CORAL); c.circle(x + 22, ty + 3.5, 2.6, stroke=0, fill=1)
        b.text(x + 34, ty, it, 'In', 11.5, INK, maxw=wd - 50); ty -= gap_
    if ty < M + 34: WARN.append('grown ups side panel runs out of room %s' % tag)
    b.foot()
    b.tracker_page()

    # equal parts -----------------------------------------------------------------
    b.start('Equal parts', CORAL)
    b._lead = (112, lead_equal)
    b.shape_page('Equal parts', 'Look at the example. Then circle each shape that is cut into equal parts. Put a cross on each shape that is not.',
                 [('square', 2, None, 0), ('circle', 2, 'u', 0), ('rect', 3, None, 0), ('square', 4, 'u2', 0), ('circle', 3, None, 0), ('rect', 2, 'u', 0)], 3, 2, 'equal')
    b.shape_page('Equal or not equal?', 'Circle each shape that is cut into equal parts. Put a cross on each shape that is not.',
                 [('circle', 4, None, 0), ('square', 3, 'u', 0), ('hex', 2, None, 0), ('tri', 2, 'u', 0), ('square', 4, 'x', 0), ('circle', 3, 'u', 0),
                  ('rect', 4, 'u', 0), ('tri', 3, None, 0), ('circle', 4, 'u', 0), ('oct', 4, None, 0), ('hex', 3, 'u', 0), ('square', 2, 'd', 0)], 3, 4, 'equal')
    b.shape_page('How many equal parts?', 'Count the equal parts in each shape. Write the number in the box.',
                 [('circle', 2, None, 0), ('square', 4, None, 0), ('rect', 3, None, 0), ('hex', 6, None, 0), ('circle', 8, None, 0), ('tri', 3, None, 0),
                  ('square', 4, 'v', 0), ('rect', 6, None, 0), ('oct', 8, None, 0)], 3, 3, 'parts')
    b.shape_page('Halves, thirds or fourths?', '2 equal parts are called halves. 3 equal parts are called thirds. 4 equal parts are called fourths. Circle the right word for each shape.',
                 [('circle', 3, None, 0), ('square', 2, 'd', 0), ('rect', 4, None, 0), ('hex', 2, None, 0), ('tri', 4, None, 0), ('rect', 3, 'h', 0),
                  ('circle', 4, None, 0), ('hex', 3, None, 0), ('rect', 2, 'h', 0)], 3, 3, 'word')
    b.shape_page('Cut it into halves', 'Draw one straight line on each shape to cut it into 2 equal parts. Use a ruler if you like.',
                 [('circle', 1, None, 0), ('square', 1, None, 0), ('rect', 1, None, 0), ('hex', 1, None, 0), ('tri', 1, None, 0), ('oct', 1, None, 0)], 2, 3, 'draw', target=(2,))
    b.shape_page('Cut it into fourths', 'Draw two straight lines on each shape to cut it into 4 equal parts. Hint: cut it into halves first, then cut each half in half.',
                 [('square', 1, None, 0), ('circle', 1, None, 0), ('rect', 1, None, 0), ('oct', 1, None, 0), ('bar', 1, None, 0), ('hex', 1, None, 0)], 2, 3, 'draw', target=(4,))

    # halves -----------------------------------------------------------------------
    b.start('Halves', TEAL)
    b.learn_page(2, TEAL)
    b.shape_page('Color one half', 'Each shape is cut into 2 equal parts. Color one half of each shape.',
                 [('circle', 2, None, 0), ('square', 2, None, 0), ('tri', 2, None, 0), ('rect', 2, 'h', 0), ('hex', 2, None, 0), ('square', 2, 'd', 0),
                  ('oct', 2, None, 0), ('circle', 2, 'r', 0), ('rect', 2, 'd', 0)], 3, 3, 'plain', target=(1, 2))
    b.shape_page('Does it show one half?', 'One half means 1 of 2 equal parts. Circle every shape that has one half colored. Put a cross on the others.',
                 [('circle', 2, None, 1), ('square', 2, 'u', {0}), ('rect', 3, None, 1), ('hex', 2, None, 1), ('circle', 2, 'u', {1}), ('square', 2, 'd', 1),
                  ('circle', 4, None, 1), ('tri', 2, None, 1), ('rect', 2, 'u2', {0})], 3, 3, 'half', target=(1, 2))
    b.set_page('Half of a group', 'A group can be cut into halves too. Each row is one half of the group. Color one half of each group. Write how many you colored.',
               [('star', 4, 1, 2, 2), ('apple', 6, 1, 2, 3), ('balloon', 2, 1, 2, 1), ('leaf', 8, 1, 2, 4), ('heart', 10, 1, 2, 5), ('flower', 12, 1, 2, 6)], 'color')
    b.fracof_page('Half of a number', 'To find one half, share the dots into 2 equal groups. Ring the groups. Write how many are in one group.',
                  [(1, 2, 4), (1, 2, 8), (1, 2, 6), (1, 2, 10), (1, 2, 2), (1, 2, 12), (1, 2, 16), (1, 2, 20)])

    # fourths ----------------------------------------------------------------------
    b.start('Fourths', MUST)
    b.learn_page(4, MUST)
    b.shape_page('Color one fourth', 'Each shape is cut into 4 equal parts. Color one fourth of each shape.',
                 [('circle', 4, None, 0), ('square', 4, None, 0), ('rect', 4, 'v', 0), ('square', 4, 'x', 0), ('oct', 4, None, 0), ('tri', 4, None, 0),
                  ('bar', 4, None, 0), ('rect', 4, None, 0), ('square', 4, 'h', 0)], 3, 3, 'plain', target=(1, 4))
    b.shape_page('Color the fourths', 'Read the fraction. The top number tells you how many parts to color.',
                 [('circle', 4, None, 2), ('square', 4, None, 3), ('rect', 4, 'v', 1), ('oct', 4, None, 3), ('square', 4, 'x', 2), ('bar', 4, None, 4)], 2, 3, 'color')
    b.shape_page('How many fourths?', 'Count the colored parts. Write the fraction: colored parts on top, all the equal parts below.',
                 [('square', 4, None, 1), ('circle', 4, None, 3), ('rect', 4, 'v', 2), ('tri', 4, None, 1), ('oct', 4, None, 4), ('square', 4, 'h', 3)], 2, 3, 'name')
    b.set_page('One fourth of a group', 'Each row is one fourth of the group. Color one fourth of each group. Write how many you colored.',
               [('ball', 4, 1, 4, 1), ('star', 8, 1, 4, 2), ('cupcake', 12, 1, 4, 3), ('leaf', 16, 1, 4, 4), ('kite', 8, 1, 4, 2), ('apple', 20, 1, 4, 5)], 'color')

    # thirds -----------------------------------------------------------------------
    b.start('Thirds', NAVY)
    b.learn_page(3, NAVY)
    b.shape_page('Color one third', 'Each shape is cut into 3 equal parts. Color one third of each shape.',
                 [('circle', 3, None, 0), ('square', 3, None, 0), ('hex', 3, None, 0), ('rect', 3, 'h', 0), ('tri', 3, None, 0), ('bar', 3, None, 0),
                  ('rect', 3, None, 0), ('circle', 3, 'r', 0), ('square', 3, 'h', 0)], 3, 3, 'plain', target=(1, 3))
    b.shape_page('Color the thirds', 'Read the fraction. The top number tells you how many parts to color.',
                 [('circle', 3, None, 1), ('rect', 3, None, 2), ('hex', 3, None, 2), ('square', 3, 'h', 1), ('tri', 3, None, 3), ('bar', 3, None, 2)], 2, 3, 'color')
    b.shape_page('How many thirds?', 'Count the colored parts. Write the fraction: colored parts on top, all the equal parts below.',
                 [('circle', 3, None, 2), ('square', 3, None, 1), ('hex', 3, None, 1), ('rect', 3, 'h', 2), ('tri', 3, None, 2), ('bar', 3, None, 3)], 2, 3, 'name')
    b.set_page('One third of a group', 'Each row is one third of the group. Color one third of each group. Write how many you colored.',
               [('heart', 3, 1, 3, 1), ('boat', 6, 1, 3, 2), ('flower', 9, 1, 3, 3), ('star', 12, 1, 3, 4), ('car', 6, 1, 3, 2), ('balloon', 15, 1, 3, 5)], 'color')

    # reading and writing fractions ----------------------------------------------------
    b.start('Read and write fractions', SAGE)
    b._lead = (128, lead_read)
    b.shape_page('Top number, bottom number', 'Look at the example. Count the colored parts. Count all the equal parts. Then write the fraction.',
                 [('square', 4, None, 1), ('circle', 3, None, 2), ('rect', 2, None, 1), ('hex', 3, None, 1)], 2, 2, 'table')
    b.shape_page('Count and write', 'Count the colored parts. Count all the equal parts. Then write the fraction.',
                 [('circle', 4, None, 3), ('rect', 3, 'h', 1), ('tri', 2, None, 1), ('square', 4, 'x', 2), ('bar', 3, None, 2), ('oct', 4, None, 1)], 2, 3, 'table')
    b.shape_page('Write the fraction', 'What fraction of each shape is colored? Write it in the boxes.',
                 [('circle', 2, None, 1), ('square', 4, None, {0, 3}), ('hex', 3, None, 2), ('rect', 4, 'v', 3), ('tri', 3, None, 1), ('circle', 4, None, {0, 2})], 2, 3, 'name')
    b.shape_page('More fractions to write', 'What fraction of each shape is colored? Write it in the boxes. If every part is colored, it is one whole.',
                 [('rect', 3, None, 2), ('oct', 4, None, 3), ('square', 2, 'd', 1), ('circle', 3, None, 3), ('bar', 4, None, {0, 2, 3}), ('tri', 4, None, 3),
                  ('square', 3, 'h', {0, 2}), ('hex', 2, None, 2)], 2, 4, 'name')
    b.shape_page('Choose the fraction', 'Which fraction tells how much of the shape is colored? Color the circle with the right fraction.',
                 [('circle', 4, None, 1), ('rect', 3, None, 2), ('square', 2, None, 1), ('hex', 3, None, 1), ('circle', 4, None, 3), ('square', 4, None, 2),
                  ('tri', 3, None, 2), ('rect', 4, 'v', 1), ('circle', 3, None, 1)], 3, 3, 'choose')
    b.match_page('Match the fraction', 'Draw a line from each shape to the fraction that tells how much of it is colored.',
                 [('circle', 4, None, 3), ('rect', 3, None, 1), ('square', 2, None, 1), ('hex', 3, None, 2), ('square', 4, None, 1)])
    b.fwords_page('Fraction words', 'Read the words. Write the fraction in the boxes.',
                  [(1, 2), (1, 4), (1, 3), (3, 4), (2, 3), (2, 4), (2, 2), (3, 3), (4, 4), (1, 4)])
    b.shape_page('Color the fraction', 'Read the fraction. Count the equal parts. Color as many parts as the top number says.',
                 [('circle', 4, None, 3), ('rect', 3, None, 1), ('square', 2, 'd', 1), ('hex', 3, None, 2), ('square', 4, None, 2), ('tri', 3, None, 2)], 2, 3, 'color')
    b.shape_page('What is not colored?', 'Look at the part that is NOT colored. Write the fraction for that part.',
                 [('circle', 4, None, 1), ('rect', 3, None, 1), ('square', 2, None, 1), ('hex', 3, None, 2), ('square', 4, 'x', 2), ('bar', 4, None, 3)], 2, 3, 'rest')

    # sixths and eighths ----------------------------------------------------------------
    b.start('Sixths and eighths', CORAL)
    b._lead = (112, lead_more)
    b.shape_page('Sixths and eighths', 'Look at the examples. 6 equal parts are sixths. 8 equal parts are eighths. Count and write.',
                 [('hex', 6, None, 2), ('circle', 8, None, 3), ('rect', 6, None, 5), ('oct', 8, None, 5)], 2, 2, 'table')
    b.shape_page('Write the fraction', 'What fraction of each shape is colored? Count carefully. There are more parts now.',
                 [('circle', 6, None, 1), ('rect', 8, None, 3), ('hex', 6, None, 5), ('oct', 8, None, 7), ('bar', 6, None, 4), ('circle', 8, None, 1)], 2, 3, 'name')
    b.shape_page('Color the fraction', 'Read the fraction. Color as many parts as the top number says.',
                 [('hex', 6, None, 3), ('circle', 8, None, 5), ('rect', 6, None, 2), ('bar', 8, None, 6), ('circle', 6, None, 4), ('oct', 8, None, 2)], 2, 3, 'color')
    b.shape_page('Choose the fraction', 'Which fraction tells how much of the shape is colored? Color the circle with the right fraction.',
                 [('circle', 6, None, 5), ('rect', 8, None, 3), ('hex', 6, None, 1), ('oct', 8, None, 7), ('bar', 6, None, 2), ('circle', 8, None, 5),
                  ('rect', 6, None, 4), ('square', 8, None, 1), ('hex', 6, None, 3)], 3, 3, 'choose')

    # fractions of a group ---------------------------------------------------------------
    b.start('Fractions of a group', TEAL)
    b._lead = (108, lead_set)
    b.set_page('What fraction is red?', 'Look at the example. Count the red ones for the top number. Count the whole group for the bottom number.',
               [('apple', 2, 1, 2), ('balloon', 3, 1, 3), ('star', 4, 3, 4), ('heart', 3, 2, 3)], 'name', 2, 2)
    b.set_page('Red ones in a group', 'What fraction of each group is red? Write red ones on top and the whole group below.',
               [('car', 4, 1, 4), ('leaf', 6, 1, 3), ('ball', 8, 5, 4), ('kite', 6, 5, 3), ('cupcake', 8, 3, 4), ('flower', 3, 1, 3)], 'name', mix=True)
    b.set_page('Color part of a group', 'Each row is one equal part of the group. Read the fraction. Color that much of the group. Write how many you colored.',
               [('star', 6, 1, 2, 3), ('apple', 6, 1, 3, 2), ('heart', 8, 1, 4, 2), ('balloon', 9, 1, 3, 3), ('leaf', 10, 1, 2, 5), ('ball', 12, 1, 4, 3)], 'color')
    b.set_page('Color more than one part', 'Each row is one equal part of the group. The top number tells you how many rows to color. Write how many you colored.',
               [('flower', 6, 2, 3, 2), ('kite', 8, 3, 4, 2), ('star', 12, 2, 4, 3), ('apple', 9, 2, 3, 3), ('heart', 4, 3, 4, 1), ('cupcake', 12, 2, 3, 4)], 'color')
    b.fracof_page('A fraction of a number', 'Share the dots into equal groups. The bottom number tells you how many groups. Write how many are in one group.',
                  [(1, 2, 6), (1, 3, 6), (1, 4, 8), (1, 3, 9), (1, 2, 14), (1, 4, 12), (1, 3, 12), (1, 4, 16)])
    b.fracof_page('Harder fractions of a number', 'Share the dots into equal groups. Then count as many groups as the top number says.',
                  [(2, 3, 6), (3, 4, 8), (2, 3, 9), (2, 4, 12), (3, 4, 12), (2, 3, 12), (1, 6, 12), (1, 8, 16)])

    # number lines ------------------------------------------------------------------------
    b.start('Fractions on a number line', MUST)
    b._lead = (118, lead_line)
    b.line_page('Fractions on a number line', 'Look at the example. Count the equal steps from 0 to 1 for the bottom number. Count the steps from 0 to the dot for the top number.',
                [(2, 1), (4, 1), (3, 2), (4, 3)], 'name')
    b.line_page('Where is the dot?', 'Write the fraction that the dot shows. Count the equal steps from 0 to 1 first.',
                [(3, 1), (4, 2), (6, 5), (8, 3), (6, 1)], 'name')
    b.line_page('Fill in the number line', 'Some fractions are missing. Write them in the empty boxes.',
                [(2, {1}), (4, {1, 3}), (3, {2}), (6, {2, 3, 5}), (8, {1, 4, 6, 7})], 'fill')
    b.line_page('Put the dot on the line', 'Read the fraction. Draw a dot on the number line where it belongs.',
                [(1, 2)[::-1], (4, 3), (3, 1), (6, 4), (8, 5)], 'mark')

    # compare and order ---------------------------------------------------------------------
    b.start('Compare and order', NAVY)
    b._lead = (112, lead_cmp)
    b.cmp_page('Same size parts', 'Look at the example. Both bars are cut the same way. Write < or > in the circle.',
               [((1, 3), (2, 3)), ((3, 4), (1, 4)), ((2, 6), (5, 6)), ((1, 2), (2, 2)), ((5, 8), (3, 8)), ((2, 4), (3, 4))], rows=3)
    b._lead = (128, lead_unit)
    b.cmp_page('One part of each', 'Look at the example. One part is colored each time. Which part is bigger? Write < or > in the circle.',
               [((1, 2), (1, 4)), ((1, 4), (1, 3)), ((1, 3), (1, 2)), ((1, 8), (1, 4))], kind='circle', rows=2)
    b.cmp_page('Compare with pictures', 'Look at the colored part of each bar. Write <, > or = in the circle.',
               [((1, 2), (1, 3)), ((2, 4), (3, 4)), ((1, 2), (2, 4)), ((2, 3), (1, 3)), ((1, 6), (1, 3)), ((3, 4), (2, 3)), ((4, 8), (1, 2)), ((5, 6), (3, 6))])
    b.cmp_page('Compare without pictures', 'Write < or > in the circle. If the bottom numbers are the same, look at the top numbers. If the top numbers are both 1, the bigger bottom number is the smaller part.',
               [((1, 4), (3, 4)), ((1, 2), (1, 3)), ((2, 3), (1, 3)), ((1, 6), (1, 2)), ((5, 8), (7, 8)), ((1, 3), (1, 8)),
                ((4, 6), (1, 6)), ((1, 4), (1, 2)), ((2, 8), (5, 8)), ((1, 8), (1, 6)), ((3, 3), (1, 3)), ((1, 4), (1, 6))], pics=False, cols=3, rows=4)
    b.order_page('Put them in order', 'Look at the bars. Write the three fractions in order, from the smallest to the largest.',
                 [((3, 4), (1, 4), (2, 4)), ((1, 2), (1, 4), (1, 3)), ((2, 3), (3, 3), (1, 3)), ((1, 3), (1, 8), (1, 2)), ((5, 6), (1, 6), (3, 6))])

    # equal fractions and wholes ---------------------------------------------------------------
    b.start('Equal fractions', SAGE)
    b.wall_page('The fraction wall', 'Every row is one whole, cut into more and more equal parts. Use the wall to answer the questions. Keep this page: it helps with the next ones.')
    b._lead = (112, lead_equiv)
    b.equiv_page('Same amount, different name', 'Look at the example. The two bars are colored the same amount. Write the fraction for each bar.',
                 [((1, 2), (2, 4)), ((1, 3), (2, 6)), ((1, 4), (2, 8)), ((1, 2), (3, 6))], rows=2)
    b.equiv_page('Equal fractions', 'The two bars are colored the same amount. Write the fraction for each bar.',
                 [((1, 2), (4, 8)), ((2, 3), (4, 6)), ((3, 4), (6, 8)), ((2, 4), (1, 2)), ((2, 2), (4, 4)), ((2, 6), (1, 3))])
    b.equiv_page('Color the same amount', 'Color the second bar so that it shows the same amount as the first bar. Then write the missing top number.',
                 [((1, 2), (2, 4)), ((1, 2), (3, 6)), ((1, 4), (2, 8)), ((1, 3), (2, 6)), ((1, 2), (4, 8)), ((2, 3), (4, 6))], mode='color')
    b._lead = (104, lead_whole)
    b.shape_page('Parts that make a whole', 'Look at the example. Write the fraction that is colored and the fraction that is not colored. Together they make one whole.',
                 [('circle', 4, None, 1), ('rect', 3, None, 2), ('square', 2, None, 1), ('hex', 6, None, 5)], 2, 2, 'both')

    # stories ---------------------------------------------------------------------------------
    b.start('Fraction stories', CORAL)
    b.fstory_page('Fraction stories', 'Read each story. Color the picture to help you. Write the fraction.',
                  [('part', 'A pizza is cut into 4 equal slices. 1 slice is eaten. What fraction of the pizza is eaten?', 'pizza', 'circle', 4, None, 1, 'k'),
                   ('part', 'A sandwich is cut into 2 equal pieces. 1 piece is put in a lunch box. What fraction of the sandwich is in the lunch box?', 'sandwich', 'square', 2, 'd', 1, 'k'),
                   ('part', 'A garden bed is split into 3 equal parts. 2 parts are planted with flowers. What fraction of the garden bed has flowers?', 'garden bed', 'rect', 3, None, 2, 'k'),
                   ('part', 'A window has 4 equal panes. 3 panes are cleaned. What fraction of the window is clean?', 'window', 'square', 4, None, 3, 'k')])
    b.fstory_page('What is left?', 'Read each story. Color the part that is used. Then write the fraction that is left.',
                  [('part', 'A pie is cut into 4 equal slices. 1 slice is eaten. What fraction of the pie is left?', 'pie', 'circle', 4, None, 1, 'rest'),
                   ('part', 'A chocolate bar has 6 equal pieces. 5 pieces are eaten. What fraction of the bar is left?', 'bar', 'rect', 6, None, 5, 'rest'),
                   ('part', 'A ribbon is cut into 3 equal pieces. 1 piece is used to wrap a gift. What fraction of the ribbon is left?', 'ribbon', 'bar', 3, None, 1, 'rest'),
                   ('part', 'A cake is cut into 8 equal slices. 5 slices are eaten. What fraction of the cake is left?', 'cake', 'circle', 8, None, 5, 'rest')])
    b.fstory_page('Stories about groups', 'Read each story. Use the picture to help you. Write the answer.',
                  [('set', 'There are 4 balloons. 1 of them is red. What fraction of the balloons are red?', 'balloon', 4, 1, 'k'),
                   ('set', 'There are 6 apples. 5 of them are red. What fraction of the apples are red?', 'apple', 6, 5, 'k'),
                   ('of', 'There are 8 cupcakes. One half of them have a cherry on top. How many cupcakes have a cherry? Color them.', 'cupcake', 8, 1, 2),
                   ('of', 'There are 12 flowers. One third of them are picked. How many flowers are picked? Color them.', 'flower', 12, 1, 3)])

    # fun ---------------------------------------------------------------------------------------
    b.start('Fraction fun', TEAL)
    b.colorfr_page('Color by fraction: the sailboat', 'Look at the fraction in each square. Find it in the key and color the square.',
                   ['.........', '....R....', '....RR...', '....RRR..', '....RRRR.', '....R....', '.NNNNNNN.', '..NNNNN..', 'BBBBBBBBB', 'BBBBBBBBB'],
                   {'.': ('yellow', (1, 4)), 'R': ('red', (1, 2)), 'N': ('brown', (3, 4)), 'B': ('blue', (1, 3))})
    b.colorfr_page('Color by fraction: the house', 'This one is tricky. A fraction can have more than one name. Color each square by how much it is worth. Use the fraction wall to help.',
                   ['.........', '....R....', '...RRR...', '..RRRRR..', '.RRRRRRR.', '..YYYYY..', '..YPYBY..', '..YPYYY..', 'GGGGGGGGG', 'GGGGGGGGG'],
                   {'.': ('blue', (1, 4)), 'R': ('red', (1, 2)), 'Y': ('yellow', (1, 3)), 'P': ('purple', (3, 4)), 'B': ('brown', (2, 3)), 'G': ('green', (1, 1))}, equal=True)
    b.halfpath_page('Follow the halves', 'Go from Start to Finish. You may only step on shapes that have one half colored. Move up, down, left or right. Color your path.', 5, 5, 13)
    b.design_page('Design with fractions', 'Color each shape with the fractions under it. You choose which parts get each color.',
                  [('rect', 2, None, [('red', 1, 2), ('blue', 1, 2)]), ('circle', 4, None, [('yellow', 1, 4), ('green', 3, 4)]),
                   ('rect', 3, None, [('red', 1, 3), ('yellow', 1, 3), ('blue', 1, 3)]), ('square', 4, None, [('purple', 2, 4), ('yellow', 2, 4)]),
                   ('hex', 6, None, [('blue', 1, 2), ('red', 1, 3), ('yellow', 1, 6)]), ('circle', 8, None, [('red', 1, 2), ('green', 1, 4), ('yellow', 1, 4)])])

    # show what you know ----------------------------------------------------------------------------
    b.start('Show what you know', NAVY)
    b.shape_page('Review: write the fraction', 'What fraction of each shape is colored? Write it in the boxes.',
                 [('circle', 2, None, 1), ('rect', 4, None, 3), ('hex', 3, None, 2), ('square', 4, 'x', 1), ('bar', 6, None, 5), ('circle', 8, None, 3),
                  ('tri', 3, None, 1), ('oct', 4, None, 2)], 2, 4, 'name')
    b.set_page('Review: fractions of a group', 'What fraction of each group is red? Write red ones on top and the whole group below.',
               [('star', 2, 1, 2), ('heart', 4, 3, 4), ('apple', 3, 2, 3), ('leaf', 8, 3, 4), ('balloon', 6, 1, 3), ('car', 4, 1, 4)], 'name', mix=True)
    b.line_page('Review: number lines', 'Write the fraction that the dot shows.', [(4, 3), (2, 1), (3, 1), (8, 5), (6, 2)], 'name')
    b.cmp_page('Review: compare', 'Write <, > or = in the circle. Use the fraction wall if you need it.',
               [((1, 2), (1, 4)), ((2, 3), (1, 3)), ((2, 4), (1, 2)), ((1, 6), (1, 3)), ((3, 8), (5, 8)), ((4, 4), (2, 2)),
                ((1, 3), (1, 2)), ((3, 4), (1, 4)), ((1, 3), (2, 6)), ((1, 8), (1, 4)), ((5, 6), (2, 6)), ((1, 2), (4, 8))], pics=False, cols=3, rows=4)

    # certificate
    c.setFillColor(CREAM); c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setStrokeColor(NAVY); c.setLineWidth(2.2); c.roundRect(30, 30, W - 60, H - 60, 18, stroke=1, fill=0)
    c.setStrokeColor(CORAL); c.setLineWidth(0.9); c.roundRect(40, 40, W - 80, H - 80, 12, stroke=1, fill=0)
    for x, y, r, col in [(0.16, 0.86, 10, MUST), (0.84, 0.86, 10, MUST), (0.16, 0.14, 8, TEAL), (0.84, 0.14, 8, CORAL)]:
        b.icon('star', W * x, H * y, r * 2, col)
    b.text(W / 2, H - 122, 'CERTIFICATE', 'InB', 12, TEAL, 'c')
    b.text(W / 2, H - 176, 'I know my fractions!', 'FrM', 38, INK, 'c', maxw=W - 110)
    s = W * 0.15; gy = H * 0.60; gap = W * 0.055; x0 = W / 2 - (3 * s + 2 * gap) / 2 + s / 2
    for k, (kind, de, kk, col) in enumerate([('circle', 2, 1, TEAL), ('square', 4, 3, CORAL), ('hex', 3, 2, MUST)]):
        cx = x0 + k * (s + gap); b.shape(cx, gy, s, kind, de, None, shd(de, kk), col, lw=1.5); b.frac(cx, gy - s / 2 - 34, kk, de, 17, INK)
    y = gy - s / 2 - 104
    b.text(W / 2, y, 'This certificate goes to', 'FrI', 17, SOFT, 'c'); b.hl(W * 0.24, W * 0.76, y - 54, col=INK, w=1)
    b.text(W / 2, y - 84, 'for learning halves, thirds, fourths and many more fractions.', 'In', 12, INK, 'c', maxw=W - 110)
    b.hl(W * 0.18, W * 0.44, 96, col=INK, w=0.8); b.text(W * 0.31, 80, 'Date', 'InM', 9.5, SOFT, 'c')
    b.hl(W * 0.56, W * 0.82, 96, col=INK, w=0.8); b.text(W * 0.69, 80, 'Signed', 'InM', 9.5, SOFT, 'c')
    c.showPage(); b.n += 1

    # answer key ---------------------------------------------------------------
    b.start('Answer key', NAVY)
    colw = (b.w - 26) / 2; st = {'col': 0, 'y': 0, 'low': []}; bot = M + 22; LP = 13.6          # line pitch of the key

    def khead(): return b.head('Answer key', 'Answers are in the same order as the numbers on each page. Here 3/4 means three fourths: 3 on top, 4 below.', name=False) - 4

    def room(need):
        if st['y'] - need < bot:
            if st['col'] == 0: st['low'].append(st['y']); st['col'] = 1; st['y'] = st['top']
            else: b.foot(); st['top'] = st['y'] = khead(); st['col'] = 0; st['low'] = []
        return M + st['col'] * (colw + 26)
    st['top'] = st['y'] = khead()
    for e in list(b.key):
        lab_ = 'Page %s' % e['page']; lw_ = sw(lab_, 'InB', 8.5) + 18
        if e['kind'] == 'grid':
            g = 6.6; rows_ = e['data']; need = 22 + len(rows_) * g + 8; x = room(need); y = st['y']
            for r, row in enumerate(rows_):
                for q, L in enumerate(row):
                    c.setFillColor(CRAY[e['note']['pal'][L]]); c.setStrokeColor(WHITE); c.setLineWidth(0.5); c.rect(x + 6 + q * g, y - 24 - (r + 1) * g, g, g, stroke=1, fill=1)
            b.para(x + 6 + len(rows_[0]) * g + 14, y - 24 - len(rows_) * g / 2 + 5, colw - len(rows_[0]) * g - 30, 'The colored squares make this picture.', 'In', 10, 14, INK)
        else:
            plain = e['kind'] == 'plain'
            items = [a_ if plain else '%d.  %s' % (i + 1, a_) for i, a_ in enumerate(e['data'])]
            lines = []
            for it in items:
                if plain:                                                   # wrap long sentences
                    cur = ''
                    for wd_ in it.split():
                        t_ = (cur + ' ' + wd_).strip()
                        if sw(t_, 'In', 10) > colw - 10: lines.append(cur); cur = wd_
                        else: cur = t_
                    lines.append(cur); continue
                tline = (lines[-1] + '     ' + it) if lines else it
                if not lines or sw(tline, 'In', 10) > colw - 10: lines.append(it)
                else: lines[-1] = tline
            need = 22 + len(lines) * LP + 2; x = room(need); y = st['y']; yy = y - 23
            for ln in lines: yy -= 11; b.text(x + 6, yy, ln, 'In', 10, INK, maxw=colw - 6); yy -= LP - 11
        b.rbox(x, y - 15, lw_, 17, r=8.5, col=None, fill=TINT); b.text(x + lw_ / 2, y - 10.8, lab_, 'InB', 8.5, INK, 'c')
        b.text(x + lw_ + 8, y - 11, e['title'], 'InM', 10, INK, maxw=colw - lw_ - 8)
        st['y'] -= need + 6; b.hl(x, x + colw, st['y'] + 4, col=HAIR, w=0.6)
    y = min(st['low'] + [st['y']]) if st['col'] == 1 else st['y']
    if y - bot > 106:
        bh = 96; by = bot + 2; b.rbox(M, by, b.w, bh, r=14, col=None, fill=TINT)
        b.icon('star', M + 38, by + bh / 2, 30, MUST); b.icon('star', M + 62, by + bh / 2 + 22, 14, CORAL); b.icon('star', M + 60, by + bh / 2 - 24, 12, TEAL)
        b.text(M + 92, by + bh - 40, 'Well done, fraction star!', 'FrM', 20, INK)
        b.text(M + 92, by + bh - 62, 'Keep spotting fractions in real life: half an apple, a quarter of an hour.', 'In', 10.5, SOFT, maxw=b.w - 104)
        b.text(M + 92, by + bh - 80, 'More printables at inkwellandco.gumroad.com', 'InM', 10.5, CORAL)
    elif st['col'] == 1 and st['y'] - bot > 120:
        bh = 100; by = bot + 2; x = M + colw + 26; b.rbox(x, by, colw, bh, r=14, col=None, fill=TINT)
        b.icon('star', x + colw - 24, by + bh - 24, 16, MUST)
        b.text(x + 18, by + bh - 32, 'Well done, fraction star!', 'FrM', 13.5, INK, maxw=colw - 62)
        b.text(x + 18, by + bh - 54, 'Keep spotting fractions in real life:', 'In', 10, SOFT, maxw=colw - 30)
        b.text(x + 18, by + bh - 68, 'half an apple, a quarter of an hour.', 'In', 10, SOFT, maxw=colw - 30)
        b.text(x + 18, by + bh - 86, 'More printables at inkwellandco.gumroad.com', 'InM', 9.5, CORAL, maxw=colw - 30)
    b.foot()
    c.save()
    return b


if __name__ == '__main__':
    import os
    os.makedirs(OUT, exist_ok=True); allw = []
    for size, tag, fn in [(letter, 'US Letter', 'Fractions_Worksheets_for_Beginners_US_Letter.pdf'), (A4, 'A4', 'Fractions_Worksheets_for_Beginners_A4.pdf')]:
        b = build(OUT + fn, size, tag)
        toc = dict(b.seen); toc['_pages'] = b.n - 1
        WARN[:] = []
        b = build(OUT + fn, size, tag, toc=toc); allw += WARN
        print(tag, 'pages', b.n - 1, 'sections', b.seen)
        json.dump({'key': b.key, 'marks': b.man, 'pages': b.n - 1}, open(OUT + fn.replace('.pdf', '.json'), 'w'))
    for w_ in allw: print('WARN', w_)
    print('WARNINGS', len(allw))
