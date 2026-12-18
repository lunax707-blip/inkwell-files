# Division Worksheets, Divide by 1 to 10: kids worksheet bundle (rotation C).
# Builds US Letter and A4 PDFs into /home/claude/book/out/division/ and a manifest JSON (every equation as shown,
# every object, box, dot, jump and grid number as drawn, every answer) that verify_division.py checks.
# Must print WARNINGS 0. Subclasses TBook from times_tables.py (which uses addsub.py and numbers_1_20.py), so keep all four files.
import sys, re
sys.dont_write_bytecode = True
import numbers_1_20 as nb
import addsub as ad
import times_tables as tt
from times_tables import *

NAME = nb.NAME = ad.NAME = tt.NAME = 'Division Worksheets: Divide by 1 to 10'
OUT = '/home/claude/book/out/division/'
X = chr(0xD7); D = chr(0xF7)                      # the times and division signs in running text
SIGN = {'+': 'plus', '-': 'minus', '*': 'times', '/': 'divide'}


def P(s):
    """'12/[3]=4' gives the tokens as shown and the hidden values. None is an empty number box, '?' an empty sign
    circle, 'd' the division sign, 'x' the times sign, '~r' the remainder letter, {words} become a word token."""
    shown = []; hid = []
    for t in re.findall(r'\{[^}]*\}|\[[^\]]+\]|\d+|[+\-=*/r]', s):
        if t[0] == '{': shown.append('~' + t[1:-1])
        elif t[0] == '[':
            v = t[1:-1]
            if v in SIGN: shown.append('?'); hid.append(SIGN[v])
            else: shown.append(None); hid.append(v)
        elif t.isdigit(): shown.append(int(t))
        elif t == 'r': shown.append('~r')
        else: shown.append({'*': 'x', '/': 'd'}.get(t, t))
    return shown, hid


ad.P = tt.P = P


class DBook(TBook):
    def __init__(self, path, size, tag, toc=None):
        TBook.__init__(self, path, size, tag, toc)
        self.c.setSubject('Printable division worksheets for kids. For personal use.')
        self.rng = random.Random(1812); self.tabs = None

    # ---------------------------------------------------------------- equations with a division sign
    def op(self, o, cx, cy, s, col=INK):
        if o != 'd': return TBook.op(self, o, cx, cy, s, col)
        c = self.c; c.setStrokeColor(col); c.setLineWidth(s * 0.19); c.setLineCap(1); h = s * 0.5
        c.line(cx - h, cy, cx + h, cy); c.setLineCap(0); c.setFillColor(col)
        c.circle(cx, cy + s * 0.40, s * 0.135, stroke=0, fill=1); c.circle(cx, cy - s * 0.40, s * 0.135, stroke=0, fill=1)

    def eqw(self, toks, size):
        ws = []
        for t in toks:
            if isinstance(t, int): ws.append(sw(str(t), 'InB', size))
            elif t is None: ws.append(size * 1.38)
            elif t == '?': ws.append(size * 0.98)
            elif t[0] == '~': ws.append(sw(t[1:], 'InM', size * 0.66))
            else: ws.append(size * 0.46)
        return ws, sum(ws) + size * 0.30 * (len(toks) - 1)

    def eq(self, x, cy, toks, size, col=INK, align='c'):
        ws, tot = self.eqw(toks, size); c = self.c
        if align == 'c': x -= tot / 2
        for t, w in zip(toks, ws):
            mx = x + w / 2
            if isinstance(t, int): self.text(mx, cy - size * 0.355, str(t), 'InB', size, col, 'c')
            elif t is None: self.rbox(x, cy - size * 0.64, w, size * 1.28, r=size * 0.24, col=INK, lw=max(0.8, size * 0.045), fill=WHITE)
            elif t == '?':
                c.setStrokeColor(INK); c.setLineWidth(max(0.8, size * 0.045)); c.setFillColor(WHITE); c.circle(mx, cy, w / 2, stroke=1, fill=1)
            elif t[0] == '~': self.text(x, cy - size * 0.66 * 0.33, t[1:], 'InM', size * 0.66, col)
            else: self.op(t, mx, cy, size * 0.46, col)
            x += w + size * 0.30
        return tot

    def expr_for(self, v, mx, used=None, ops=None):
        """A division fact with the answer v. The divisor comes from self.tabs when that is set."""
        bs = [b for b in range(2, 11) if self.tabs is None or b in self.tabs]
        for _ in range(200):
            b = self.rng.choice(bs); s = '%d/%d' % (v * b, b)
            if used is None or s not in used: return s
        raise ValueError('no unused fact for %d' % v)

    def ans(self, kind, data, note=None, page=None, title=None):
        if note and note.get('t') == 'eq':                       # a remainder prints as "3 r 1" in the key
            data = [a.replace(', ', ' r ') if len(lines) == 1 and '~r' in lines[0] else a for a, lines in zip(data, note['items'])]
        TBook.ans(self, kind, data, note, page, title)

    # ---------------------------------------------------------------- sharing and grouping pictures
    def lay(self, n):
        return n if n <= 6 else ((n + 1) // 2 if n <= 16 else (n + 2) // 3)

    def share_page(self, title, instr, items, cols=2, rows=3):
        """items: (how many objects, how many boxes to share them between, kind)."""
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []
        for i, ((x, yt, cw, ch), (n, g, kind)) in enumerate(zip(self.grid(top, bot, cols, rows), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5); col = RINGS[i % 5]
            esz = min(22, ch * 0.115); ey = yt - ch + 14 + esz * 0.7; sy = ey + esz * 1.55
            by = sy + esz * 0.95; bh = min(50, ch * 0.21); bw = min(58, (cw - 44) / g - 6); x0 = x + cw / 2 - (g * (bw + 6) - 6) / 2
            for k in range(g):
                self.rbox(x0 + k * (bw + 6), by, bw, bh, r=9, col=INK, lw=1.1, fill=WHITE); self.mark(i + 1, 'box')
            per = self.lay(n); nr = len(self.rowsof(n, per)); otop = yt - 14; obot = by + bh + 8
            s = min(21, (cw - 76) / (per * 1.12), (otop - obot) / (nr * 1.12))
            for (px, py) in self.spots(x + cw / 2 + 6, (otop + obot) / 2, n, s, per=per): self.icon(kind, px, py, s, col, False, i + 1)
            t1 = [n, '~shared between', g]; t2 = [n, 'd', g, '=', None]
            self.eq(x + cw / 2, sy, t1, esz * 0.9); self.eq(x + cw / 2, ey, t2, esz)
            data.append(str(n // g)); note.append({'shown': [t1, t2], 'kind': kind})
        self.ans('text', data, note={'t': 'share', 'items': note})
        self.foot()

    def circle_page(self, title, instr, items, cols=2, rows=3, rem=False):
        """items: (how many objects, size of each group, kind, objects in one printed row)."""
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []
        for i, ((x, yt, cw, ch), (n, s_, kind, per)) in enumerate(zip(self.grid(top, bot, cols, rows), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5); col = RINGS[i % 5]
            esz = min(22, ch * 0.115); ey = yt - ch + 14 + esz * 0.7; sy = ey + esz * 1.55
            self.text(x + cw / 2 + 8, yt - 27, 'Circle groups of %d' % s_, 'InB', 12.5, CORAL, 'c')
            nr = len(self.rowsof(n, per)); otop = yt - 40; obot = sy + esz * 0.95
            s = min(24, (cw - 60) / (per * 1.3), (otop - obot) / (nr * 1.3))
            for (px, py) in self.spots(x + cw / 2 + 4, (otop + obot) / 2, n, s, per=per, pitch=1.3): self.icon(kind, px, py, s, col, False, i + 1)
            if rem:
                t1 = [None, '~groups and', None, '~left over']; t2 = [n, 'd', s_, '=', None, '~r', None]
                data.append('%d r %d' % (n // s_, n % s_))
            else:
                t1 = [None, '~groups of', s_]; t2 = [n, 'd', s_, '=', None]; data.append(str(n // s_))
            self.eq(x + cw / 2, sy, t1, esz * 0.9); self.eq(x + cw / 2, ey, t2, esz)
            note.append({'shown': [t1, t2], 'kind': kind})
        self.ans('text', data, note={'t': 'circle', 'items': note, 'rem': rem})
        self.foot()

    def nline_back(self, x1, x2, y, hi, start, hop=None, rec=None):
        c = self.c; sp = (x2 - x1) / hi; c.setStrokeColor(INK); c.setLineWidth(1.4); c.setLineCap(1); c.line(x1 - 8, y, x2 + 8, y)
        for i in range(hi + 1):
            big = i % 5 == 0; c.setStrokeColor(INK); c.setLineWidth(1.4 if big else 1.0); c.line(x1 + i * sp, y - (6 if big else 4.5), x1 + i * sp, y + (6 if big else 4.5))
            self.text(x1 + i * sp, y - 20, str(i), 'InB' if big else 'InM', 10.5 if hi <= 20 else 8.6, INK, 'c')
        c.setLineCap(0)
        if hop:
            k, s = hop; col = TEAL
            for j in range(k):
                a = start - s * j; b = a - s; xa = x1 + a * sp; xb = x1 + b * sp; hh = min(24, (xa - xb) * 0.42)
                p = c.beginPath(); p.moveTo(xa, y + 8); p.curveTo(xa - (xa - xb) * 0.1, y + 8 + hh * 1.3, xb + (xa - xb) * 0.1, y + 8 + hh * 1.3, xb, y + 8)
                c.setStrokeColor(col); c.setLineWidth(1.6); c.drawPath(p, stroke=1, fill=0)
                p = c.beginPath(); p.moveTo(xb, y + 6.5); p.lineTo(xb - 3.6, y + 13.5); p.lineTo(xb + 3.6, y + 13.5); p.close()
                c.setFillColor(col); c.drawPath(p, stroke=0, fill=1)
                self.mark(rec, 'hop', a=a, b=b)
        c.setFillColor(CORAL); c.circle(x1 + start * sp, y, 4.6, stroke=0, fill=1); self.mark(rec, 'start', at=start)

    def jumpback_page(self, title, instr, items, hi=20, drawn=True):
        """items: (start number, size of each jump back). The jumps always end on 0."""
        top = self.head(title, instr); top, bot = self.area(top); n = len(items); rh = (top - bot) / n; data = []; note = []
        for i, (st, s) in enumerate(items):
            yt = top - rh * i
            self.rbox(self.m + 5, yt - rh + 5, self.w - 10, rh - 10, r=14, col=HAIR, lw=1); self.badge(self.m + 24, yt - 26, i + 1, col=INK, r=8.5)
            t1 = [st, '~in jumps of', s]; t2 = [st, 'd', s, '=', None]; esz = min(20, rh * 0.18)
            wd = self.eq(self.m + 46, yt - 27, t1, esz * 0.9, align='l')
            self.eq(self.m + 46 + wd + 34, yt - 27, t2, esz, align='l')
            self.nline_back(self.m + 34, self.W - self.m - 34, yt - rh + 38, hi, st, (st // s, s) if drawn else None, i + 1)
            data.append(str(st // s)); note.append({'shown': [t1, t2]})
        self.ans('text', data, note={'t': 'jumpback', 'items': note, 'hi': hi, 'drawn': drawn})
        self.foot()

    def darray_page(self, title, instr, items, cols=2, rows=3, two=False):
        """items: (rows, dots in each row). two: write both division facts of the array."""
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []
        for i, ((x, yt, cw, ch), (r, c_)) in enumerate(zip(self.grid(top, bot, cols, rows), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5); n = r * c_
            esz = min(22, ch * 0.115); ey = yt - ch + 14 + esz * 0.7; sy = ey + esz * 1.55
            ptop = yt - 14; pbot = sy + esz * 0.9; d = min(21, (cw - 70) / (c_ * 1.16), (ptop - pbot) / (r * 1.16))
            self.array(x + cw / 2 + 4, (ptop + pbot) / 2, r, c_, d, RINGS[i % 5], i + 1)
            if two:
                t1 = [n, 'd', r, '=', None]; t2 = [n, 'd', c_, '=', None]; data.append('%d, %d' % (c_, r))
            else:
                t1 = [n, '~dots in', r, '~rows']; t2 = [n, 'd', r, '=', None]; data.append(str(c_))
            self.eq(x + cw / 2, sy, t1, esz * (1.0 if two else 0.9)); self.eq(x + cw / 2, ey, t2, esz)
            note.append({'shown': [t1, t2]})
        self.ans('text', data, note={'t': 'darray', 'items': note, 'two': two})
        self.foot()

    # ---------------------------------------------------------------- fact families
    def dfamily_page(self, title, instr, fams):
        """fams: (product, factor, factor). Two times facts and two division facts for each house."""
        top = self.head(title, instr); top, bot = self.area(top); n = len(fams); rh = (top - bot) / n; data = []; note = []; c = self.c
        for i, (wh, p1, p2) in enumerate(fams):
            yt = top - rh * i; x = self.m
            self.rbox(x + 5, yt - rh + 5, self.w - 10, rh - 10, r=14, col=HAIR, lw=1); self.badge(x + 24, yt - 24, i + 1, col=INK, r=8.5)
            hw = min(150, self.w * 0.30); hx = x + 46 + hw / 2; hb = yt - rh + 24; hh = rh - 50; col = RINGS[i % 5]
            p = c.beginPath(); p.moveTo(hx - hw / 2 - 8, hb + hh * 0.52); p.lineTo(hx, hb + hh); p.lineTo(hx + hw / 2 + 8, hb + hh * 0.52); p.close()
            c.setFillColor(col); c.setStrokeColor(col); c.setLineJoin(1); c.setLineWidth(6); c.drawPath(p, stroke=1, fill=1); c.setLineJoin(0)
            self.rbox(hx - hw / 2, hb, hw, hh * 0.52, r=4, col=None, fill=TINT)
            r = min(21, hh * 0.15)
            self.bubble(hx, hb + hh * 0.70, r, wh, WHITE); self.bubble(hx - hw * 0.24, hb + hh * 0.26, r, p1, WHITE); self.bubble(hx + hw * 0.24, hb + hh * 0.26, r, p2, WHITE)
            ex = hx + hw / 2 + 30; ew = self.W - self.m - 16 - ex; esz = min(19, ew / 2 / 6.6, rh * 0.12)
            for k, o in enumerate(['x', 'x', 'd', 'd']):
                self.eq(ex + ew * (0.25 + 0.5 * (k % 2)), yt - rh * (0.33 if k < 2 else 0.68), [None, o, None, '=', None], esz)
            data.append('%d %s %d = %d,  %d %s %d = %d,  %d %s %d = %d,  %d %s %d = %d' % (p1, X, p2, wh, p2, X, p1, wh, wh, D, p1, p2, wh, D, p2, p1))
            note.append([wh, p1, p2])
        self.ans('plain', data, note={'t': 'dfamily', 'items': note})
        self.foot()

    def tri_page(self, title, instr, items, cols=3, rows=3):
        """items: (product, factor, factor, index of the hidden one: 0 the product on top, 1 or 2 a factor)."""
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []; c = self.c
        for i, ((x, yt, cw, ch), (wh, p1, p2, hd)) in enumerate(zip(self.grid(top, bot, cols, rows), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5); col = RINGS[i % 5]
            r = min(24, ch * 0.15, cw * 0.14); cx = x + cw / 2; ty = yt - ch * 0.27; by = yt - ch * 0.73; dx = min(cw * 0.27, r * 2.3)
            p = c.beginPath(); p.moveTo(cx, ty + r * 1.25); p.lineTo(cx - dx - r * 1.15, by - r * 0.75); p.lineTo(cx + dx + r * 1.15, by - r * 0.75); p.close()
            c.setFillColor(TINT); c.setStrokeColor(col); c.setLineJoin(1); c.setLineWidth(2.2); c.drawPath(p, stroke=1, fill=1); c.setLineJoin(0)
            self.op('x', cx - r * 0.42, by + r * 0.05, r * 0.36, SOFT); self.op('d', cx + r * 0.42, by + r * 0.05, r * 0.36, SOFT)
            vals = [wh, p1, p2]; sh = [None if k == hd else v for k, v in enumerate(vals)]
            self.bubble(cx, ty, r * 1.06, sh[0], WHITE); self.bubble(cx - dx, by, r, sh[1], WHITE); self.bubble(cx + dx, by, r, sh[2], WHITE)
            data.append(str(vals[hd])); note.append({'top': sh[0], 'bottom': [sh[1], sh[2]]})
        self.ans('text', data, note={'t': 'tri', 'items': note})
        self.foot()

    # ---------------------------------------------------------------- one divisor
    def dlearn_page(self, N, tip):
        def tipbox(b, x, y, w, h):
            ts = h - 22; b.rbox(x + 12, y + 11, ts * 1.5, ts, r=12, col=None, fill=self.ac)
            b.eq(x + 12 + ts * 0.75, y + 11 + ts / 2, ['d', N], ts * 0.5, col=WHITE if self.ac != MUST else INK)
            b.text(x + 30 + ts * 1.5, y + h - 26, 'A trick that helps', 'InB', 11.5, INK)
            b.para(x + 30 + ts * 1.5, y + h - 44, w - ts * 1.5 - 48, tip, 'In', 11.5, 15.5, SOFT)
        self._lead = (78, tipbox)
        top = self.head('Divide by %d' % N, 'Count by %d to fill the strip. It shows every number in the %d times table. Then write each answer.' % (N, N)); top, bot = self.area(top)
        bw = min(42, (self.w - 20) / 10 - 6); st = bw + 6; x0 = self.W / 2 - (st * 10 - 6) / 2; cy = top - 6 - bw / 2; strip = []
        self.hl(x0 + bw / 2, x0 + st * 9 + bw / 2, cy, col=LINE, w=1.6)
        for k in range(10):
            x = x0 + st * k; v = N * (k + 1)
            if k < 2:
                self.rbox(x, cy - bw / 2, bw, bw, r=9, col=None, fill=self.ac); strip.append(v)
                self.text(x + bw / 2, cy - bw * 0.16, str(v), 'InB', bw * 0.46, WHITE if self.ac != MUST else INK, 'c')
            else: self.rbox(x, cy - bw / 2, bw, bw, r=9, col=INK, lw=1.1, fill=WHITE); strip.append(None)
        top = cy - bw / 2 - 12; cells = self.grid(top, bot, 2, 5); items = []; data = []
        for i in range(10):
            x, yt, cw, ch = cells[(i % 5) * 2 + i // 5]; toks = [N * (i + 1), 'd', N, '=', None]
            self.panel(x, yt, cw, ch, pad=4); self.eq(x + cw / 2, yt - ch / 2, toks, min(28, ch * 0.36)); items.append(toks); data.append(str(i + 1))
        self.ans('text', data, note={'t': 'dlearn', 'n': N, 'strip': strip, 'items': items})
        self.foot()

    def dwheel(self, cx, cy, R, N, order, col):
        c = self.c; r1 = R * 0.30; r2 = R * 0.68
        c.setStrokeColor(INK); c.setLineWidth(1.4); c.setFillColor(WHITE); c.circle(cx, cy, R, stroke=1, fill=1)
        c.setFillColor(TINT); c.setLineWidth(1.1); c.circle(cx, cy, r2, stroke=1, fill=1)
        for k in range(10):
            a = math.radians(90 + 18 - 36 * k); c.setLineWidth(1.0); c.line(cx + r1 * math.cos(a), cy + r1 * math.sin(a), cx + R * math.cos(a), cy + R * math.sin(a))
            a = math.radians(90 - 36 * k); rm = (r1 + r2) / 2 + R * 0.02; v = N * order[k]
            self.text(cx + rm * math.cos(a), cy + rm * math.sin(a) - R * 0.045, str(v), 'InB', R * (0.135 if v < 100 else 0.105), INK, 'c')
        c.setFillColor(col); c.circle(cx, cy, r1, stroke=0, fill=1); self.eq(cx, cy, ['d', N], r1 * 0.62, col=WHITE if col != MUST else INK)

    def dwheel_page(self, title, instr, tables):
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []
        R = min((top - bot) / 4 - 6, self.w * 0.30)
        for i, N in enumerate(tables):
            order = list(range(1, 11)); self.rng.shuffle(order)
            cx = self.m + self.w * (0.31 if i == 0 else 0.69); cy = top - (top - bot) * (0.27 if i == 0 else 0.73)
            self.badge(cx - R - 4 if i == 0 else cx + R + 4, cy + R * 0.86, i + 1, col=INK, r=9.5)
            self.dwheel(cx, cy, R, N, order, RINGS[i % 5])
            data.append(', '.join(str(k) for k in order)); note.append({'n': N, 'inner': [N * k for k in order]})
        self.ans('text', data, note={'t': 'dwheel', 'items': note})
        self.foot()

    def dmachine_page(self, title, instr, machines):
        """machines: (divisor, inputs)."""
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []; c = self.c
        for i, ((x, yt, cw, ch), (k, ins)) in enumerate(zip(self.grid(top, bot, 2, 2), machines)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5); col = RINGS[i % 5]
            lab = 'Divide by %d' % k; lw_ = sw(lab, 'InB', 15) + 36; cx = x + cw / 2
            self.rbox(cx - lw_ / 2, yt - 52, lw_, 30, r=15, col=None, fill=col); self.text(cx, yt - 42, lab, 'InB', 15, WHITE if col != MUST else INK, 'c')
            tw = min(cw - 70, 190); rh = min(40, (ch - 104) / (len(ins) + 1)); ty = yt - 66; x0 = cx - tw / 2
            self.text(x0 + tw * 0.25, ty - rh * 0.62, 'In', 'InB', 11.5, SOFT, 'c'); self.text(x0 + tw * 0.75, ty - rh * 0.62, 'Out', 'InB', 11.5, SOFT, 'c')
            for j, v in enumerate(ins):
                y = ty - rh * (j + 1)
                self.rbox(x0, y - rh + 3, tw * 0.5 - 14, rh - 6, r=8, col=None, fill=TINT); self.text(x0 + tw * 0.25 - 7, y - rh / 2 - 6.5, str(v), 'InB', 18, INK, 'c')
                c.setStrokeColor(col); c.setLineWidth(1.6); c.setLineCap(1); c.line(cx - 8, y - rh / 2, cx + 6, y - rh / 2)
                c.line(cx + 2, y - rh / 2 + 4, cx + 6, y - rh / 2); c.line(cx + 2, y - rh / 2 - 4, cx + 6, y - rh / 2); c.setLineCap(0)
                self.rbox(x0 + tw * 0.5 + 14, y - rh + 3, tw * 0.5 - 14, rh - 6, r=8, col=INK, lw=1, fill=WHITE)
            data.append(', '.join(str(v // k) for v in ins)); note.append({'rule': lab, 'in': list(ins)})
        self.ans('text', data, note={'t': 'dmachine', 'items': note})
        self.foot()

    # ---------------------------------------------------------------- stories
    def dstory_page(self, title, instr, stories):
        """stories: ('share' or 'group', container, how many containers, how many in each, kind, picture or not)."""
        top = self.head(title, instr); top, bot = self.area(top); n = len(stories); rh = (top - bot) / n; data = []; note = []
        for i, (mode, cont, g, k, kind, pic) in enumerate(stories):
            yt = top - rh * i; x = self.m; pl = PLURAL[kind]; cp = CONT[cont]; tot = g * k
            self.rbox(x + 5, yt - rh + 5, self.w - 10, rh - 10, r=14, col=HAIR, lw=1); self.badge(x + 24, yt - 24, i + 1, col=INK, r=8.5)
            tw = self.w * 0.46; px = x + 46 + tw + 14; pw = self.W - self.m - 18 - px
            if mode == 'share':
                txt = 'There are %d %s in %d %s. Each %s has the same number. How many %s are in each %s?' % (tot, pl, g, cp, cont, pl, cont); unit = pl
                data.append('%d %s %d = %d %s' % (tot, D, g, k, pl))
            else:
                txt = 'There are %d %s. Each %s has %d %s. How many %s are there?' % (tot, pl, cont, k, pl, cp); unit = cp
                data.append('%d %s %d = %d %s' % (tot, D, k, g, cp))
            self.para(x + 46, yt - 30, tw, txt, 'InM', 13, 19, INK)
            self.eq(x + 46, yt - rh + 54, [None, 'd', None, '=', None], 18, align='l')
            self.text(x + 46, yt - rh + 21, 'Answer', 'InB', 10.5, SOFT)
            self.rbox(x + 92, yt - rh + 12, 38, 25, r=6, col=INK, lw=1, fill=WHITE); self.text(x + 138, yt - rh + 21, unit, 'InM', 12, INK)
            self.rbox(px, yt - rh + 14, pw, rh - 28, r=10, col=None, fill=TINT)
            if pic: self.pots(px + 6, yt - rh + 20, pw - 12, rh - 40, g, k, kind, i + 1, CORAL if kind == 'apple' else RINGS[(i + 1) % 5])
            else: self.text(px + pw / 2, yt - 34, 'Draw it or work it out here', 'In', 10, SOFT, 'c')
            note.append({'text': txt, 'kind': kind, 'cont': cont, 'pic': pic, 'mode': mode})
        self.ans('text', data, note={'t': 'dstory', 'items': note})
        self.foot()

    def tracker_page(self):
        top = self.head('My division tracker', 'Color a star each time: when you have learned to divide by a number, when you have practiced it, and when you know it fast.', name=True)
        top, bot = self.area(top); m = self.m; rh = (top - bot - 26) / 10
        heads = ['I learned it', 'I practiced it', 'I know it fast']; xs = [m + self.w * f for f in (0.36, 0.56, 0.76)]
        for hx, hd in zip(xs, heads): self.text(hx, top - 14, hd, 'InB', 10.5, SOFT, 'c')
        self.text(self.W - m - 8, top - 14, 'Date', 'InB', 10.5, SOFT, 'r')
        for i in range(10):
            yt = top - 26 - rh * i; cy = yt - rh / 2; col = RINGS[i % 5]
            if i % 2 == 0: self.rbox(m, yt - rh + 2, self.w, rh - 4, r=12, col=None, fill=TINT)
            ts = rh - 14; self.rbox(m + 12, cy - ts / 2, ts * 1.7, ts, r=10, col=None, fill=col)
            self.eq(m + 12 + ts * 0.85, cy, ['d', i + 1], ts * 0.52, col=WHITE if col != MUST else INK)
            for hx in xs: self.icon('star', hx, cy + 1, min(30, rh * 0.62), MUST, True)
            self.hl(self.W - m - 74, self.W - m - 10, cy - 8, col=INK, w=0.8)
        self.foot()


# ------------------------------------------------------------------ lead boxes (worked examples)
def lead_share(b, x, y, w, h):
    n0 = len(b.man); b.pots(x + 14, y + 12, w * 0.46, h - 24, 3, 4, 'apple', 0, CORAL); del b.man[n0:]
    tx = x + w * 0.54
    b.eq(tx, y + h - 30, [12, '~shared between', 3], 19, align='l')
    b.eq(tx, y + h - 70, [12, 'd', 3, '=', 4], 26, align='l')
    b.text(tx, y + 52, 'We say: 12 divided by 3 equals 4.', 'InB', 12, INK, maxw=w * 0.46 - 12)
    b.text(tx, y + 34, 'Dividing shares things out equally,', 'In', 11, SOFT, maxw=w * 0.46 - 12)
    b.text(tx, y + 19, 'so every box gets the same number.', 'In', 11, SOFT, maxw=w * 0.46 - 12)


def lead_group(b, x, y, w, h):
    n0 = len(b.man); s = 21; cx = x + w * 0.25; cy = y + h / 2
    for r_ in range(3):
        yy = cy + (1 - r_) * s * 1.55
        b.rbox(cx - 2 * s * 1.3 - 4, yy - s * 0.66, 4 * s * 1.3 + 8, s * 1.32, r=s * 0.66, col=CORAL, lw=1.5, dash=(4, 3))
        for q in range(4): b.icon('star', cx + (q - 1.5) * s * 1.3, yy, s, MUST)
    del b.man[n0:]
    tx = x + w * 0.54
    b.eq(tx, y + h - 30, [12, '~in groups of', 4], 19, align='l')
    b.eq(tx, y + h - 70, [12, 'd', 4, '=', 3], 26, align='l')
    b.text(tx, y + 52, 'There are 3 groups of 4 in 12.', 'InB', 12, INK, maxw=w * 0.46 - 12)
    b.text(tx, y + 34, 'Dividing also tells you how many', 'In', 11, SOFT, maxw=w * 0.46 - 12)
    b.text(tx, y + 19, 'equal groups you can make.', 'In', 11, SOFT, maxw=w * 0.46 - 12)


def lead_arr(b, x, y, w, h):
    n0 = len(b.man); cx = x + w * 0.22; cy = y + h / 2 - 2; d = 19
    b.array(cx, cy, 3, 4, d, TEAL, 0); del b.man[n0:]
    c = b.c; c.setStrokeColor(CORAL); c.setLineWidth(1.4); lx = cx - 2.5 * d * 1.16 - 2
    c.line(lx, cy + 1.45 * d, lx, cy - 1.45 * d); c.line(lx, cy + 1.45 * d, lx + 5, cy + 1.45 * d); c.line(lx, cy - 1.45 * d, lx + 5, cy - 1.45 * d)
    b.text(lx - 8, cy - 4, '3 rows', 'InB', 10.5, CORAL, 'r')
    b.text(cx, y + h - 20, '12 dots in all', 'InB', 10.5, CORAL, 'c')
    tx = x + w * 0.50
    b.eq(tx, y + h - 34, [12, '~dots in', 3, '~rows'], 19, align='l')
    b.eq(tx, y + h - 72, [12, 'd', 3, '=', 4], 26, align='l')
    b.text(tx, y + 34, 'Every row has the same number of dots.', 'In', 11, SOFT, maxw=w * 0.5 - 12)
    b.text(tx, y + 17, 'Count one row: there are 4 dots in it.', 'InB', 11.5, INK, maxw=w * 0.5 - 12)


def lead_think(b, x, y, w, h):
    tx = x + 24; hw = w / 2 - 34
    b.text(tx, y + h - 25, 'The question', 'InB', 11, CORAL); b.eq(tx, y + h - 55, [24, 'd', 6, '=', None], 24, align='l')
    b.text(tx, y + 38, 'How many sixes are in 24?', 'In', 11.5, SOFT, maxw=hw)
    b.text(tx, y + 21, 'Turn it into a times fact.', 'In', 11.5, SOFT, maxw=hw)
    tx = x + w / 2 + 6
    b.text(tx, y + h - 25, 'Think times', 'InB', 11, TEAL); b.eq(tx, y + h - 55, [6, 'x', 4, '=', 24], 24, align='l')
    b.text(tx, y + 38, '6 times 4 makes 24,', 'In', 11.5, SOFT, maxw=hw)
    b.eq(tx, y + 24, ['~so', 24, 'd', 6, '=', 4], 16, align='l')
    c = b.c; c.setStrokeColor(LINE); c.setLineWidth(0.8); c.setDash(2, 3); c.line(x + w / 2 - 12, y + 16, x + w / 2 - 12, y + h - 16); c.setDash()


def lead_rem(b, x, y, w, h):
    n0 = len(b.man); s = 19; cx = x + w * 0.21; cy = y + h / 2
    for r_ in range(3):
        yy = cy + (1 - r_) * s * 1.55
        b.rbox(cx - 2 * s * 1.3 - 4, yy - s * 0.66, 4 * s * 1.3 + 8, s * 1.32, r=s * 0.66, col=CORAL, lw=1.5, dash=(4, 3))
        for q in range(4): b.icon('ball', cx + (q - 1.5) * s * 1.3, yy, s, TEAL)
    lx = cx + 2 * s * 1.3 + 30; b.icon('ball', lx, cy, s, TEAL); b.text(lx, cy - s * 1.25, '1 left over', 'InB', 9.5, CORAL, 'c')
    del b.man[n0:]
    tx = x + w * 0.54
    b.eq(tx, y + h - 30, [13, '~in groups of', 4], 19, align='l')
    b.eq(tx, y + h - 70, [13, 'd', 4, '=', 3, '~r', 1], 26, align='l')
    b.text(tx, y + 52, '3 groups of 4, and 1 left over.', 'InB', 12, INK, maxw=w * 0.46 - 12)
    b.text(tx, y + 34, 'The r stands for remainder. That is', 'In', 11, SOFT, maxw=w * 0.46 - 12)
    b.text(tx, y + 19, 'what is left when no more groups fit.', 'In', 11, SOFT, maxw=w * 0.46 - 12)


TIPS = {2: 'Dividing by 2 is halving. If you know your doubles, turn them around: double 7 is 14, so 14 %s 2 is 7.' % D,
        5: 'Count by fives until you reach the number, and keep track of how many fives you say. For 30 %s 5: 5, 10, 15, 20, 25, 30. That is 6 fives.' % D,
        10: 'A number of whole tens divided by 10 is just the number of tens. 70 is 7 tens, so 70 %s 10 is 7.' % D,
        3: 'Think of the 3 times table. For 21 %s 3, ask: 3 times what makes 21? 3 %s 7 = 21, so the answer is 7.' % (D, X),
        4: 'Dividing by 4 is halving, then halving again. For 28 %s 4: half of 28 is 14, and half of 14 is 7.' % D,
        6: 'Dividing by 6 is halving, then dividing by 3. For 42 %s 6: half of 42 is 21, and 21 %s 3 is 7.' % (D, D),
        7: 'Use the 7 times table backwards. For 56 %s 7, ask: 7 times what makes 56? 7 %s 8 = 56, so the answer is 8.' % (D, X),
        8: 'Dividing by 8 is halving three times. For 48 %s 8: half of 48 is 24, half of 24 is 12, and half of 12 is 6.' % D,
        9: 'Look at the tens digit and add one. For 54 %s 9 the tens digit is 5, so the answer is 6. It works from 9 %s 9 all the way to 90 %s 9.' % (D, D, D)}


def dprac(rng, N):
    """Twenty problems for one divisor: every fact, some turned around, and six with a missing number at the start or in the middle."""
    out = ['%d/%d=[%d]' % (N * k, N, k) for k in range(1, 11)]
    ks = [k for k in range(2, 11) if k != N]; rng.shuffle(ks)
    out += ['%d/%d=[%d]' % (N * k, k, N) for k in ks[:4]]
    ms = [k for k in range(2, 10)]; rng.shuffle(ms)
    out += [('[%d]/%d=%d' % (N * k, N, k)) if j < 4 else ('%d/[%d]=%d' % (N * k, N, k)) for j, k in enumerate(ms[:6])]
    rng.shuffle(out); return out


def dmixed(rng, tabs, n, lo=2):
    pool = [(a * b, a) for a in tabs for b in range(lo, 11)]                  # the divisor always comes from tabs
    return ['%d/%d=[%d]' % (v, d_, v // d_) for v, d_ in uniq(rng, pool, n)]


def build(path, size, tag, toc=None):
    b = DBook(path, size, tag, toc); c = b.c; W, H, M = b.W, b.H, b.m; rng = b.rng
    toc = toc or {}
    F = lambda a, d_: '%d/%d=[%d]' % (a, d_, a // d_)

    # 1 cover ------------------------------------------------------------
    c.setFillColor(CREAM); c.rect(0, 0, W, H, stroke=0, fill=1)
    b.text(W / 2, H - 128, 'PRINTABLE WORKSHEETS', 'InB', 11, TEAL, 'c')
    b.text(W / 2, H - 186, 'Division', 'FrM', 58, INK, 'c')
    b.text(W / 2, H - 238, 'Divide by 1 to 10', 'FrM', 40, INK, 'c', maxw=W - 80)
    b.text(W / 2, H - 278, 'Share it, group it, know it', 'FrI', 24, CORAL, 'c')
    ts = W * 0.125; gy = H * 0.455; gap = 10; x0 = W / 2 - (5 * ts + 4 * gap) / 2 + ts / 2
    for k, (v, col) in enumerate([(12, CORAL), ('d', NAVY), (3, TEAL), ('=', NAVY), (4, MUST)]):
        cx = x0 + k * (ts + gap)
        if isinstance(v, int): b.tile(cx, gy, ts, v, col, tcol=WHITE if col != MUST else INK)
        else: b.op(v, cx, gy, ts * 0.36, NAVY)
    n0 = len(b.man); b.pots(W / 2 - 150, H * 0.315 - 44, 300, 88, 3, 4, 'apple', 0, CORAL); del b.man[n0:]
    for kind, x, y, s, col in [('star', 0.11, 0.915, 28, MUST), ('kite', 0.89, 0.905, 44, TEAL), ('star', 0.20, 0.60, 14, CORAL), ('star', 0.80, 0.61, 12, TEAL),
                               ('balloon', 0.12, 0.31, 44, CORAL), ('flower', 0.88, 0.315, 34, SAGE), ('star', 0.215, 0.25, 14, NAVY), ('star', 0.785, 0.255, 14, MUST)]:
        b.icon(kind, W * x, H * y, s, col)
    labs = ['Ages 7 to 9', '%d pages' % toc.get('_pages', 0), 'Answer key inside']; ws = [sw(s, 'InB', 11) + 30 for s in labs]; x = W / 2 - (sum(ws) + 20) / 2; cy_ = H * 0.165
    for s, w_, col in zip(labs, ws, [TEAL, NAVY, CORAL]):
        b.rbox(x, cy_ - 8, w_, 27, r=13.5, col=None, fill=col); b.text(x + w_ / 2, cy_ + 1.5, s, 'InB', 11, WHITE, 'c'); x += w_ + 10
    b.text(W / 2, 52, 'Inkwell and Co', 'FrM', 13, INK, 'c')
    c.showPage(); b.n += 1

    # 2 for the grown ups, 3 tracker ---------------------------------------
    b.start('Start here', NAVY)
    top = b.head('For the grown ups', 'A quick guide to getting the most out of these pages.', name=False)
    y = top - 6; colw = b.w * 0.54
    tips = [('Go in order.', 'The pages move from sharing and equal groups to arrays and fact families, and only then to dividing by each number. Each step leans on the one before.'),
            ('Share real things.', 'Buttons, beans or bricks make it easy to see. Let your child share 12 buttons between 3 cups before writing 12 %s 3.' % D),
            ('Say it out loud.', 'Read each fact as a sentence: "12 divided by 3 equals 4".'),
            ('Think times.', 'Every division fact is a times fact turned around. For 24 %s 6, ask: 6 times what makes 24?' % D),
            ('Short and often.', 'One or two pages a day is plenty. Color a star on the tracker on page 3 for each number.'),
            ('Check together.', 'The answer key starts on page %d. Print any page again for more practice.' % toc.get('Answer key', 0))]
    for k, (hd, tx) in enumerate(tips):
        b.badge(M + 11, y - 5, k + 1, col=RINGS[k % 5], r=11)
        b.text(M + 34, y - 9, hd, 'InB', 13, INK)
        y = b.para(M + 34, y - 28, colw - 46, tx, 'In', 11.5, 17, SOFT) - 14
    x = M + colw + 10; wd = b.w - colw - 10; yy = top - 2
    b.rbox(x, M + 30, wd, yy - M - 30, r=14, col=None, fill=TINT)
    b.text(x + 18, yy - 32, "What's inside", 'FrM', 17, INK)
    ty = yy - 60
    for s_, p in [t for t in toc.items() if not t[0].startswith('_') and t[0] != 'Start here']:
        b.text(x + 18, ty, s_, 'InM', 11.5, INK, maxw=wd - 60); b.text(x + wd - 18, ty, str(p), 'InB', 11.5, CORAL, 'r')
        b.hl(x + 18, x + wd - 18, ty - 9, col=LINE, w=0.5, dash=(1, 2)); ty -= 25
    ty -= 14
    b.text(x + 18, ty, 'You will need', 'FrM', 17, INK); ty -= 28
    for it, dot, gap_ in [('A pencil and an eraser', 1, 22), ('Crayons: red, blue, yellow,', 1, 17), ('green, purple and brown', 0, 22), ('Counters or buttons (optional)', 1, 22)]:
        if dot: c.setFillColor(CORAL); c.circle(x + 22, ty + 3.5, 2.6, stroke=0, fill=1)
        b.text(x + 34, ty, it, 'In', 11.5, INK, maxw=wd - 50); ty -= gap_
    if ty < M + 34: WARN.append('grown ups side panel runs out of room %s' % tag)
    b.foot()
    b.tracker_page()

    # sharing ------------------------------------------------------------------
    b.start('Sharing equally', CORAL)
    b._lead = (150, lead_share)
    b.share_page('Share equally', 'Look at the example. Then share the objects between the boxes: draw one dot in each box in turn until none are left. Write how many each box gets.',
                 [(6, 2, 'apple'), (6, 3, 'star'), (8, 2, 'balloon'), (8, 4, 'flower')], 2, 2)
    b.share_page('Share them out', 'Share the objects equally between the boxes. Draw a dot for each one, and cross it off at the top as you go. Write how many each box gets.',
                 [(10, 2, 'leaf'), (9, 3, 'kite'), (12, 4, 'car'), (10, 5, 'heart'), (12, 2, 'cupcake'), (12, 3, 'boat')])
    b.share_page('Sharing more', 'There are more to share now. Share them equally between the boxes and write how many each box gets.',
                 [(15, 3, 'ball'), (16, 4, 'star'), (18, 3, 'apple'), (20, 5, 'tree'), (18, 6, 'rocket'), (20, 4, 'umbrella')])

    # equal groups -------------------------------------------------------------
    b.start('Equal groups', TEAL)
    b._lead = (150, lead_group)
    b.circle_page('Make equal groups', 'Look at the example. Then draw a ring around each group. Count the rings and write how many groups you made.',
                  [(6, 2, 'balloon', 2), (8, 2, 'star', 4), (9, 3, 'apple', 3), (10, 5, 'flower', 5)], 2, 2)
    b.circle_page('Circle the groups', 'Draw a ring around each equal group. Count the rings and write how many groups you made.',
                  [(12, 3, 'car', 6), (10, 2, 'leaf', 5), (12, 4, 'heart', 4), (15, 5, 'boat', 5), (16, 4, 'kite', 8), (14, 2, 'cupcake', 7)])
    b.circle_page('More groups to circle', 'The objects are not lined up in groups this time. Ring them carefully and write how many groups you made.',
                  [(15, 3, 'star', 5), (18, 6, 'ball', 9), (20, 4, 'apple', 10), (16, 2, 'tree', 8), (18, 3, 'rocket', 6), (20, 5, 'umbrella', 10)])
    b.eq_page('Take away again and again', 'Dividing is taking away the same number again and again until nothing is left. Take away to reach 0. Count how many times you took away: that is the answer.',
              [('6-2-2-2=[0]', '6/2=[3]'), ('15-5-5-5=[0]', '15/5=[3]'), ('12-3-3-3-3=[0]', '12/3=[4]'), ('30-10-10-10=[0]', '30/10=[3]'),
               ('12-4-4-4=[0]', '12/4=[3]'), ('10-2-2-2-2-2=[0]', '10/2=[5]'), ('12-6-6=[0]', '12/6=[2]'), ('20-5-5-5-5=[0]', '20/5=[4]')], 2, 4, cap=22)
    b.jumpback_page('Jumps back to 0', 'Start at the dot and follow the equal jumps back to 0. Count the jumps and write how many there are.',
                    [(6, 2), (10, 5), (12, 3), (12, 4), (10, 2)], hi=15)
    b.jumpback_page('Draw the jumps back', 'Start at the dot. Draw equal jumps back until you land on 0, then write how many jumps you made.',
                    [(8, 4), (8, 2), (15, 5), (20, 10), (18, 3)], hi=20, drawn=False)
    b._lead = (132, lead_arr)
    b.darray_page('Rows of dots', 'Look at the example. The dots are shared equally between the rows. Count the dots in one row and write the answer.',
                  [(2, 3), (3, 3), (2, 5), (4, 4)], 2, 2)
    b.darray_page('Arrays', 'The number of dots and the number of rows are given. Count the dots in one row and write the answer.',
                  [(3, 5), (4, 3), (2, 6), (5, 4), (3, 6), (4, 6)])
    b.darray_page('One array, two facts', 'Every array gives two division facts. Divide by the number of rows, then by the number of dots in a row.',
                  [(2, 4), (3, 4), (2, 7), (3, 7), (4, 5), (5, 6)], two=True)

    # times and divide -----------------------------------------------------------
    b.start('Times and divide', MUST)
    b._lead = (132, lead_think)
    b.eq_page('Think times to divide', 'Look at the example. Fill in the times fact first. The number you wrote is the answer to the division fact below it.',
              [('2*[5]=10', '10/2=[5]'), ('5*[3]=15', '15/5=[3]'), ('3*[4]=12', '12/3=[4]'), ('10*[6]=60', '60/10=[6]'),
               ('4*[5]=20', '20/4=[5]'), ('2*[8]=16', '16/2=[8]'), ('5*[7]=35', '35/5=[7]'), ('3*[6]=18', '18/3=[6]')], 2, 4, cap=22)
    b.dfamily_page('Fact family houses', 'The three numbers in each house make two times facts and two division facts. The biggest number is the answer to both times facts. Write all four.',
                   [(12, 3, 4), (10, 2, 5), (18, 3, 6), (20, 4, 5)])
    b.dfamily_page('More fact families', 'Use the three numbers in each house to write two times facts and two division facts.',
                   [(24, 4, 6), (30, 5, 6), (28, 4, 7), (40, 5, 8)])
    b.tri_page('Fact triangles', 'The top number is the two bottom numbers multiplied. One number is missing in each triangle. Multiply to find a top number. Divide to find a bottom number.',
               [(12, 2, 6, 0), (15, 3, 5, 2), (20, 2, 10, 1), (16, 4, 4, 2), (30, 5, 6, 0), (18, 2, 9, 2), (24, 3, 8, 1), (35, 5, 7, 2), (36, 4, 9, 1)])
    b.eq_page('Three facts, three numbers', 'Each box uses the same three numbers three times. Write the missing number in every fact.',
              [('3*5=[15]', '15/3=[5]', '15/5=[3]'), ('2*7=[14]', '14/2=[7]', '14/7=[2]'), ('4*6=[24]', '24/4=[6]', '24/6=[4]'),
               ('5*8=[40]', '40/5=[8]', '40/8=[5]'), ('3*9=[27]', '27/3=[9]', '27/9=[3]'), ('6*7=[42]', '42/6=[7]', '42/7=[6]')], 2, 3, cap=22)

    def table(N, extra):
        b.dlearn_page(N, TIPS[N])
        b.eq_page('Practice dividing by %d' % N, 'The facts are mixed up now, and some are turned around. In a few, the missing number is at the start or in the middle.', dprac(rng, N), 4, 5, cap=24)
        extra()

    # divide by 2, 5 and 10 ------------------------------------------------------------
    b.start('Divide by 2, 5 and 10', CORAL)
    table(2, lambda: b.eq_page('Halves', 'Half of a number and the number divided by 2 are the same thing. Write both answers.',
                               [('{Half of}8{is}[4]', '8/2=[4]'), ('{Half of}12{is}[6]', '12/2=[6]'), ('{Half of}6{is}[3]', '6/2=[3]'), ('{Half of}20{is}[10]', '20/2=[10]'),
                                ('{Half of}14{is}[7]', '14/2=[7]'), ('{Half of}18{is}[9]', '18/2=[9]'), ('{Half of}10{is}[5]', '10/2=[5]'), ('{Half of}16{is}[8]', '16/2=[8]')], 2, 4, cap=22))
    table(5, lambda: b.dwheel_page('Division wheels', 'Divide each number in the inner ring by the number in the middle. Write the answers in the outer ring.', [5, 2]))
    table(10, lambda: b.dmachine_page('Division machines', 'Each machine divides. A number goes in, and the rule changes it. Write the number that comes out.',
                                      [(10, [30, 70, 50, 90, 60]), (5, [20, 10, 40, 30, 50]), (2, [14, 18, 8, 12, 16]), (10, [20, 100, 40, 80, 10])]))
    b.eq_page('Divide by 1, by itself, and 0', 'A number divided by 1 stays the same. A number divided by itself is 1. And 0 shared out is still 0.',
              [F(6, 1), F(8, 8), '0/5=[0]', F(9, 1), F(4, 4), '0/3=[0]', F(7, 1), F(10, 10), '0/9=[0]', F(1, 1)], 2, 5)
    b.tabs = {2, 5, 10}
    b.color_page('Color by answer: the balloon', 'Work out each fact. Find the answer in the key and color the square.',
                 ['.........', '...RRR...', '..RRRRR..', '..RYRRR..', '..RRRRR..', '..RRRRR..', '...RRR...', '....R....', '....P....', '...P.....', '....P....', '.....P...'],
                 {'.': ('blue', [2, 3]), 'R': ('red', [4, 5]), 'Y': ('yellow', [6]), 'P': ('purple', [7, 8])}, mx=100)

    # divide by 3, 4 and 6 --------------------------------------------------------------
    b.start('Divide by 3, 4 and 6', TEAL)
    b.tabs = {3}
    table(3, lambda: b.color_page('Color by answer: the sailboat', 'Work out each fact. Find the answer in the key and color the square.',
                                  ['.........', '....R....', '....RR...', '....RRR..', '....RRRR.', '....R....', '.NNNNNNN.', '..NNNNN..', 'BBBBBBBBB', 'BBBBBBBBB'],
                                  {'.': ('yellow', [2, 3]), 'R': ('red', [4, 5]), 'N': ('brown', [6, 7]), 'B': ('blue', [8, 9])}, mx=100))
    table(4, lambda: b.eq_page('Halve, then halve again', 'Dividing by 4 is dividing by 2 twice. Halve the number on the first line. Halve that answer on the second line. Then write the answer to the last line.',
                               [('12/2=[6]', '6/2=[3]', '12/4=[3]'), ('20/2=[10]', '10/2=[5]', '20/4=[5]'), ('16/2=[8]', '8/2=[4]', '16/4=[4]'),
                                ('28/2=[14]', '14/2=[7]', '28/4=[7]'), ('36/2=[18]', '18/2=[9]', '36/4=[9]'), ('32/2=[16]', '16/2=[8]', '32/4=[8]')], 2, 3, cap=22))
    table(6, lambda: b.mult_path('The path of sixes', 'Go from Start to Finish. You may only step on numbers that can be divided by 6 with nothing left over. Move up, down, left or right.', 6, 5, 6, 12))
    b.dwheel_page('Wheels for 3 and 4', 'Divide each number in the inner ring by the number in the middle. Write the answers in the outer ring.', [3, 4])
    b.eq_page('Mixed practice: divide by 3, 4 and 6', 'Three numbers to divide by are mixed together. Read each fact carefully.', dmixed(rng, [3, 4, 6], 20), 4, 5, cap=24)

    # divide by 7, 8 and 9 --------------------------------------------------------------
    b.start('Divide by 7, 8 and 9', NAVY)
    b.tabs = {7}
    table(7, lambda: b.color_page('Color by answer: the house', 'Work out each fact. Find the answer in the key and color the square.',
                                  ['.........', '....R....', '...RRR...', '..RRRRR..', '.RRRRRRR.', '..YYYYY..', '..YNYNY..', '..YYYYY..', '..YYNYY..', '..YYNYY..', 'GGGGGGGGG'],
                                  {'.': ('blue', [2, 3]), 'R': ('red', [4, 5]), 'Y': ('yellow', [6, 7]), 'N': ('brown', [8]), 'G': ('green', [9])}, mx=100))
    table(8, lambda: b.dmachine_page('More division machines', 'Each machine divides. A number goes in, and the rule changes it. Write the number that comes out.',
                                     [(7, [21, 42, 14, 56, 35]), (8, [24, 40, 56, 72, 48]), (6, [18, 54, 30, 42, 24]), (8, [16, 64, 32, 80, 8])]))
    table(9, lambda: b.dwheel_page('Wheels for 9 and 8', 'Divide each number in the inner ring by the number in the middle. Write the answers in the outer ring.', [9, 8]))
    b.tabs = None
    b.path_page('The path of sevens', 'Go from Start to Finish. You may only step on facts with the answer 7. Move up, down, left or right.', 7, 4, 5, 8, mx=10)
    b.tabs = None
    b.eq_page('Mixed practice: divide by 7, 8 and 9', 'Three numbers to divide by are mixed together. Read each fact carefully.', dmixed(rng, [7, 8, 9], 20), 4, 5, cap=24)

    # left overs -----------------------------------------------------------------------
    b.start('Left overs', SAGE)
    b._lead = (150, lead_rem)
    b.circle_page('Some are left over', 'Sometimes the groups do not come out evenly. Look at the example. Then ring the groups and write how many groups you made and how many are left over.',
                  [(7, 2, 'star', 4), (7, 3, 'apple', 4), (9, 4, 'balloon', 5), (11, 5, 'leaf', 6)], 2, 2, rem=True)
    b.circle_page('Groups and left overs', 'Ring the equal groups. Write how many groups you made and how many are left over. The r stands for remainder.',
                  [(9, 2, 'heart', 5), (10, 3, 'car', 5), (13, 4, 'flower', 7), (14, 3, 'boat', 7), (17, 5, 'ball', 9), (15, 6, 'kite', 8)], rem=True)
    b.eq_page('Remainders', 'Use a times table you know. For 14 %s 4, the nearest answer below 14 in the 4 times table is 12, which is 3 fours. Then 2 are left over, so the answer is 3 r 2.' % D,
              ['7/2=[3]r[1]', '11/5=[2]r[1]', '10/3=[3]r[1]', '9/4=[2]r[1]', '13/2=[6]r[1]', '17/5=[3]r[2]', '14/3=[4]r[2]', '23/10=[2]r[3]',
               '19/4=[4]r[3]', '22/5=[4]r[2]', '20/3=[6]r[2]', '26/6=[4]r[2]'], 3, 4, cap=20)

    # mix it up -----------------------------------------------------------------------
    b.start('Mix it up', CORAL)
    b.eq_page('Find the missing number', 'What number goes in the box to make the fact true? Think: which times table is it in?',
              ['15/[3]=5', '[8]/2=4', '30/[5]=6', '[70]/10=7', '16/[4]=4', '[18]/6=3', '16/[8]=2', '[27]/3=9', '36/[6]=6', '[45]/9=5',
               '28/[7]=4', '[40]/5=8', '18/[9]=2', '[42]/7=6', '100/[10]=10', '[64]/8=8'], 4, 4, cap=24)
    b.eq_page('Both sides the same', 'The = sign means "the same as". Write the number that makes both sides equal.',
              ['12/3=[8]/2', '20/4=10/[2]', '24/6=[12]/3', '18/2=[27]/3', '40/10=[8]/2', '36/6=30/[5]', '16/8=[4]/2', '30/5=[60]/10'], 2, 4, cap=24)
    b.tf_page('Is it true?', 'Work out each one. Color Yes if it is true. Color No if it is not.',
              ['12/4=3', '25/5=4', '18/2=9', '18/3=5', '32/8=4', '35/7=6', '60/10=6', '27/9=4', '16/2=8', '49/7=7'], mx=100)
    b.cmp_page('Which is more?', 'Work out both cards. Color the card with the bigger answer.',
               [('15/3', '16/4'), ('18/2', '15/5'), ('24/6', '25/5'), ('21/3', '20/10'), ('32/4', '36/6'), ('45/9', '42/6')], mx=100)
    b.eq_page('Times or divide?', 'The sign is missing. Write %s or %s in the circle to make each fact true.' % (X, D),
              ['6[*]3=18', '18[/]3=6', '20[/]5=4', '4[*]5=20', '24[/]4=6', '7[*]2=14', '30[/]10=3', '9[*]3=27', '40[/]8=5', '8[*]6=48',
               '36[/]9=4', '5[*]5=25', '56[/]7=8', '6[*]7=42', '63[/]9=7', '8[*]8=64'], 4, 4, cap=24)
    b.dstory_page('Story problems: sharing', 'Read the story or listen to it. The picture shows the sharing. Write the division fact, then the answer.',
                  [('share', 'bowl', 3, 4, 'apple', True), ('share', 'vase', 4, 5, 'flower', True), ('share', 'row', 2, 6, 'car', True)])
    b.dstory_page('Story problems: how many groups?', 'Read the story or listen to it. The picture shows the groups. Write the division fact, then the answer.',
                  [('group', 'bunch', 5, 3, 'balloon', True), ('group', 'tray', 6, 4, 'cupcake', True), ('group', 'page', 4, 8, 'star', True)])
    b.dstory_page('Story problems with bigger numbers', 'There is no picture this time. Draw the groups, or use a times table you know. Write the division fact, then the answer.',
                  [('share', 'box', 7, 6, 'ball', False), ('group', 'row', 8, 9, 'tree', False), ('share', 'bag', 9, 7, 'apple', False)])
    b.eq_page('The tricky ten', 'These ten facts take the longest to learn. Take your time, and think of the times fact that goes with each one.',
              [F(42, 6), F(56, 7), F(48, 8), F(72, 9), F(49, 7), F(54, 6), F(64, 8), F(63, 9), F(28, 7), F(32, 4)], 2, 5)
    b.tabs = {6, 7, 8, 9}
    b.color_page('Color by answer: the apple tree', 'Work out each fact. Find the answer in the key and color the square.',
                 ['.........', '...GGG...', '..GGGGG..', '.GGGRGGG.', '.GGGGGRG.', '.GRGGGGG.', '..GGGGG..', '...GNG...', '....N....', '....N....', 'YYYYNYYYY'],
                 {'.': ('blue', [3, 4]), 'G': ('green', [6, 7]), 'R': ('red', [8]), 'N': ('brown', [9]), 'Y': ('yellow', [5])}, mx=100)
    b.tabs = None

    # show what you know ----------------------------------------------------------------
    b.start('Show what you know', NAVY)
    b.eq_page('Challenge: divide by 2, 5 and 10', 'How many can you solve in two minutes? Try again another day and beat your score.', dmixed(rng, [2, 5, 10], 30, lo=1), 5, 6, compact=True)
    b.eq_page('Challenge: divide by 3, 4 and 6', 'How many can you solve in two minutes? Try again another day and beat your score.', dmixed(rng, [3, 4, 6], 30, lo=1), 5, 6, compact=True)
    b.eq_page('Challenge: divide by 7, 8 and 9', 'How many can you solve in two minutes? Try again another day and beat your score.', dmixed(rng, [7, 8, 9], 30, lo=1), 5, 6, compact=True)
    b.eq_page('Challenge: all the facts', 'Every number to divide by is in here. How many can you solve in three minutes?', dmixed(rng, [2, 3, 4, 5, 6, 7, 8, 9], 30, lo=3), 5, 6, compact=True)
    tm = uniq(rng, [(a, b_) for a in range(3, 10) for b_ in range(3, 10)], 30)
    b.eq_page('Challenge: times and divide', 'Times facts and division facts are mixed together. Look at the sign each time. How many can you solve in three minutes?',
              [('%d*%d=[%d]' % (a, b_, a * b_)) if j % 2 == 0 else ('%d/%d=[%d]' % (a * b_, a, b_)) for j, (a, b_) in enumerate(tm)], 5, 6, compact=True)
    b.eq_page('Mixed review', 'Read each one carefully. Some boxes are at the start or in the middle, and two have a remainder.',
              ['24/6=[4]', '[27]/9=3', '35/[5]=7', '24/3=[8]', '[36]/6=6', '36/[4]=9', '70/10=[7]', '17/3=[5]r[2]', '45/[9]=5', '29/4=[7]r[1]'], 2, 5)

    # certificate
    c.setFillColor(CREAM); c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setStrokeColor(NAVY); c.setLineWidth(2.2); c.roundRect(30, 30, W - 60, H - 60, 18, stroke=1, fill=0)
    c.setStrokeColor(CORAL); c.setLineWidth(0.9); c.roundRect(40, 40, W - 80, H - 80, 12, stroke=1, fill=0)
    for x, y, r, col in [(0.16, 0.86, 10, MUST), (0.84, 0.86, 10, MUST), (0.16, 0.14, 8, TEAL), (0.84, 0.14, 8, CORAL)]:
        b.icon('star', W * x, H * y, r * 2, col)
    b.text(W / 2, H - 122, 'CERTIFICATE', 'InB', 12, TEAL, 'c')
    b.text(W / 2, H - 176, 'I can divide!', 'FrM', 40, INK, 'c', maxw=W - 110)
    ts = W * 0.12; gy = H * 0.585; gap = 10; x0 = W / 2 - (5 * ts + 4 * gap) / 2 + ts / 2
    for k, (v, col) in enumerate([(100, CORAL), ('d', NAVY), (10, TEAL), ('=', NAVY), (10, MUST)]):
        cx = x0 + k * (ts + gap)
        if isinstance(v, int): b.tile(cx, gy, ts, v, col, size=ts * (0.5 if v < 100 else 0.40), tcol=WHITE if col != MUST else INK)
        else: b.op(v, cx, gy, ts * 0.36, NAVY)
    y = gy - ts / 2 - 64
    b.text(W / 2, y, 'This certificate goes to', 'FrI', 17, SOFT, 'c'); b.hl(W * 0.24, W * 0.76, y - 54, col=INK, w=1)
    b.text(W / 2, y - 84, 'for learning to divide by every number from 1 to 10.', 'In', 12, INK, 'c', maxw=W - 110)
    b.hl(W * 0.18, W * 0.44, 96, col=INK, w=0.8); b.text(W * 0.31, 80, 'Date', 'InM', 9.5, SOFT, 'c')
    b.hl(W * 0.56, W * 0.82, 96, col=INK, w=0.8); b.text(W * 0.69, 80, 'Signed', 'InM', 9.5, SOFT, 'c')
    c.showPage(); b.n += 1

    # answer key ---------------------------------------------------------------
    b.start('Answer key', NAVY)
    colw = (b.w - 26) / 2; st = {'col': 0, 'y': 0, 'low': []}; bot = M + 22; LP = 13.6          # line pitch of the key

    def khead(): return b.head('Answer key', 'Answers are listed in the same order as the numbers on each page.', name=False) - 4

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
            plain = e['kind'] == 'plain'; t = e['note']['t']
            items = [a_ if plain else '%d.  %s' % (i + 1, a_) for i, a_ in enumerate(e['data'])]
            if t == 'dlearn': items = [', '.join(e['data'])]
            if t == 'dfamily':
                items = []
                for i, a_ in enumerate(e['data']):
                    h1, h2 = a_.split(',  ')[:2], a_.split(',  ')[2:]; items += ['%d.  %s' % (i + 1, ',  '.join(h1)), '     ' + ',  '.join(h2)]
                plain = True
            lines = []
            for it in items:
                tline = (lines[-1] + '     ' + it) if lines else it
                if not lines or plain or sw(tline, 'In', 10) > colw - 10: lines.append(it)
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
        b.text(M + 92, by + bh - 40, 'Well done, division star!', 'FrM', 20, INK)
        b.text(M + 92, by + bh - 62, 'Keep sharing things out in real life: grapes, cards, crayons, slices.', 'In', 10.5, SOFT, maxw=b.w - 104)
        b.text(M + 92, by + bh - 80, 'More printables at inkwellandco.gumroad.com', 'InM', 10.5, CORAL)
    elif st['col'] == 1 and st['y'] - bot > 120:
        bh = 100; by = bot + 2; x = M + colw + 26; b.rbox(x, by, colw, bh, r=14, col=None, fill=TINT)
        b.icon('star', x + colw - 24, by + bh - 24, 16, MUST)
        b.text(x + 18, by + bh - 32, 'Well done, division star!', 'FrM', 15, INK, maxw=colw - 62)
        b.text(x + 18, by + bh - 54, 'Keep sharing things out in real life:', 'In', 10, SOFT, maxw=colw - 30)
        b.text(x + 18, by + bh - 68, 'grapes, cards, crayons, slices.', 'In', 10, SOFT, maxw=colw - 30)
        b.text(x + 18, by + bh - 86, 'More printables at inkwellandco.gumroad.com', 'InM', 9.5, CORAL, maxw=colw - 30)
    b.foot()
    c.save()
    return b


if __name__ == '__main__':
    import os
    os.makedirs(OUT, exist_ok=True); allw = []
    for size, tag, fn in [(letter, 'US Letter', 'Division_Worksheets_Divide_by_1_to_10_US_Letter.pdf'), (A4, 'A4', 'Division_Worksheets_Divide_by_1_to_10_A4.pdf')]:
        b = build(OUT + fn, size, tag)
        toc = dict(b.seen); toc['_pages'] = b.n - 1
        WARN[:] = []
        b = build(OUT + fn, size, tag, toc=toc); allw += WARN
        print(tag, 'pages', b.n - 1, 'sections', b.seen)
        json.dump({'key': b.key, 'marks': b.man, 'pages': b.n - 1}, open(OUT + fn.replace('.pdf', '.json'), 'w'), indent=1)
    for w_ in allw: print('WARN', w_)
    print('WARNINGS', len(allw))
