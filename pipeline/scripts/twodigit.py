# Two Digit Addition and Subtraction Worksheets: kids worksheet bundle (rotation C).
# Builds US Letter and A4 PDFs into /home/claude/book/out/twodigit/ and a manifest JSON (every sum as shown, every rod, cube,
# crossed piece and number line hop as drawn, every answer) that verify_twodigit.py checks.
# Must print WARNINGS 0. Subclasses PBook from placevalue.py (which uses division.py, times_tables.py, addsub.py and
# numbers_1_20.py), so keep all six files.
import sys
sys.dont_write_bytecode = True
import numbers_1_20 as nb
import addsub as ad
import times_tables as tt
import division as dv
import placevalue as pv
from placevalue import *

NAME = nb.NAME = ad.NAME = tt.NAME = dv.NAME = pv.NAME = 'Two Digit Addition and Subtraction Worksheets'
OUT = '/home/claude/book/out/twodigit/'


def rg(a, o, b):
    """True when the sum needs regrouping."""
    return a % 10 + b % 10 >= 10 if o == '+' else a % 10 < b % 10


def gen(rng, n, o, mode, small=False, lo=11, avoid=()):
    """n different problems (a, o, b) with answers from 1 to 99. mode none: no regrouping, re: regrouping, mix: half and half."""
    out = []; seen = set(avoid)
    want = {'none': [False] * n, 're': [True] * n, 'mix': [k % 2 == 0 for k in range(n)]}[mode]
    for need in want:
        for _ in range(5000):
            a = rng.randint(lo, 89 if o == '+' else 98); b = rng.randint(2, 9) if small else rng.randint(11, 78)
            r = a + b if o == '+' else a - b
            if not (1 <= r <= 99) or rg(a, o, b) != need or (a, b) in seen or (b, a) in seen or a == b: continue
            if not small and (a % 10 == 0 or b % 10 == 0) and rng.random() < 0.85: continue
            if o == '-' and r < 4 and rng.random() < 0.9: continue
            if o == '-' and not small and need is False and a % 10 == b % 10 and rng.random() < 0.8: continue
            if any(abs(a - p[0]) < 3 and abs(b - p[2]) < 3 for p in out[-3:]): continue
            out.append((a, o, b)); seen.add((a, b)); break
        else: raise ValueError('no problem found')
    if mode == 'mix': rng.shuffle(out)
    return out


def H(p, box='r'):
    """(a, o, b) as a one line spec. box r: the answer is empty, a or b: that number is empty."""
    a, o, b = p; r = a + b if o == '+' else a - b
    return '%s%s%s=%s' % (('[%d]' if box == 'a' else '%d') % a, o, ('[%d]' if box == 'b' else '%d') % b, ('[%d]' if box == 'r' else '%d') % r)


STORY = {
    'apples': ('+', 'A fruit stand has %d red apples and %d green apples. How many apples are there in all?', 'apples'),
    'cars': ('+', 'There are %d cars on the first floor of a car park and %d cars on the second floor. How many cars are there altogether?', 'cars'),
    'cupcakes': ('+', 'A bakery made %d cupcakes in the morning and %d cupcakes in the afternoon. How many cupcakes did it make in all?', 'cupcakes'),
    'pages': ('+', 'A book has two chapters. The first has %d pages and the second has %d pages. How many pages are there altogether?', 'pages'),
    'flowers': ('+', 'A garden has %d red flowers and %d yellow flowers. How many flowers are there in all?', 'flowers'),
    'books': ('+', 'A shelf has %d books. Then %d more books are put on it. How many books are on the shelf now?', 'books'),
    'balloons': ('-', 'A shop has %d balloons. It sells %d of them. How many balloons are left?', 'balloons'),
    'seats': ('-', 'A train has %d seats. %d seats are taken. How many seats are free?', 'seats'),
    'leaves': ('-', 'A small tree had %d leaves. The wind blew %d leaves away. How many leaves are left?', 'leaves'),
    'boats': ('-', 'There were %d boats in the harbor. Then %d boats sailed away. How many boats are still in the harbor?', 'boats'),
    'blocks': ('-', 'A red tower has %d blocks. A blue tower has %d blocks. How many more blocks does the red tower have?', 'blocks'),
    'marbles': ('-', 'A big jar holds %d marbles. A small jar holds %d marbles. How many fewer marbles does the small jar hold?', 'marbles'),
    'pieces': ('-', 'A puzzle has %d pieces. %d pieces are already in place. How many pieces are still missing?', 'pieces'),
    'spaces': ('-', 'A car park has %d spaces. %d spaces are full. How many spaces are empty?', 'spaces'),
    'stars': ('-', 'A sticker sheet has %d stars. %d stars have been used. How many stars are left?', 'stars'),
    'kites': ('+', 'A kite shop sold %d kites on Saturday and %d kites on Sunday. How many kites did it sell in all?', 'kites'),
    'meters': ('-', 'A blue ribbon is %d centimeters long. A red ribbon is %d centimeters long. How many centimeters longer is the blue ribbon?', 'centimeters'),
    'crayons': ('-', 'A box holds %d crayons. %d crayons are taken out. How many crayons are left in the box?', 'crayons'),
}


class TD(PBook):
    def __init__(self, path, size, tag, toc=None):
        PBook.__init__(self, path, size, tag, toc)
        self.c.setSubject('Printable two digit addition and subtraction worksheets for kids. For personal use.')
        self.rng = random.Random(3012)

    def expr_for(self, v, mx, used=None, ops='+-'):
        """A two digit sum or difference with the value v."""
        for _ in range(600):
            if self.rng.choice(ops) == '+':
                if v < 22: continue
                a = self.rng.randint(11, v - 11); s = '%d+%d' % (a, v - a)
            else:
                if v > 88: continue
                b = self.rng.randint(11, 99 - v); s = '%d-%d' % (v + b, b)
            if used is None or s not in used: return s
        raise ValueError('no unused sum for %d' % v)

    # ---------------------------------------------------------------- sums in columns
    def vh(self, size, helper=None, heads=False):
        return size * ((0.55 if heads else 0) + (0.74 if helper else 0) + 3.76)

    def vert(self, cx, ytop, a, o, b, size, helper=None, heads=False, res=None, hv=None, hide=(), rescol=None):
        """A sum written in columns, its top edge at ytop. res None draws an empty answer box. hide holds (row, digit from the right)."""
        c = self.c; dw = size * 0.80; xo = cx + dw * 0.93; xt = xo - dw; y = ytop
        if heads:
            for x_, lab, col in ((xt, 'Tens', TEAL), (xo, 'Ones', CORAL)): self.text(x_, y - size * 0.40, lab, 'InB', max(6.5, size * 0.27), col, 'c')
            y -= size * 0.55
        if helper:
            bs = size * 0.58
            for k, x_ in enumerate((xt, xo)):
                if helper == 'carry' and k == 1: continue
                bw_ = bs * (1.0 if k == 0 else 1.22)
                self.rbox(x_ - bw_ / 2, y - bs - size * 0.06, bw_, bs, r=bs * 0.22, col=SOFT, lw=0.8, dash=(2, 2), fill=WHITE)
                if hv and hv[k] is not None: self.text(x_, y - bs - size * 0.06 + bs * 0.24, str(hv[k]), 'InB', bs * 0.74, CORAL, 'c')
            y -= size * 0.74

        def row(v, yc, tag, col=INK, font='InB'):
            for k, ch_ in enumerate(reversed(str(v))):
                x_ = xo - k * dw
                if (tag, k) in hide: self.rbox(x_ - dw * 0.40, yc - size * 0.50, dw * 0.80, size * 1.0, r=size * 0.18, col=INK, lw=max(0.8, size * 0.045), fill=WHITE)
                else: self.text(x_, yc - size * 0.355, ch_, font, size, col, 'c')
        ya = y - size * 0.56; yb = ya - size * 1.12
        row(a, ya, 'a'); row(b, yb, 'b'); self.op(o, xt - dw * 1.02, yb, size * 0.44, INK)
        yl = yb - size * 0.66
        c.setStrokeColor(INK); c.setLineWidth(max(1.2, size * 0.06)); c.setLineCap(1); c.line(xt - dw * 1.45, yl, xo + dw * 0.60, yl); c.setLineCap(0)
        yr = yl - size * 0.80
        if res is None: self.rbox(xt - dw * 0.66, yr - size * 0.60, dw * 2.32, size * 1.2, r=size * 0.22, col=INK, lw=max(0.8, size * 0.045), fill=WHITE)
        else: row(res, yr, 'r', rescol or INK)

    def vert_page(self, title, instr, probs, cols, rows, mode, helper=None, heads=False, cap=34):
        top = self.head(title, instr); top, bot = self.area(top); data = []; items = []
        cells = self.grid(top, bot, cols, rows); cw, ch = cells[0][2], cells[0][3]
        size = min(cap, (ch - 26) / self.vh(1, helper, heads), (cw - 36) / 2.5)
        for i, ((x, yt, _, _), (a, o, b)) in enumerate(zip(cells, probs)):
            self.panel(x, yt, cw, ch, pad=4); self.badge(x + 19, yt - 19, i + 1, col=INK, r=8.5)
            h = self.vh(size, helper, heads); self.vert(x + cw / 2 + 5, yt - (ch - h) / 2 + size * (0.02 if helper or heads else 0.10), a, o, b, size, helper=helper, heads=heads)
            data.append(str(a + b if o == '+' else a - b)); items.append([a, o, b])
        self.ans('text', data, note={'t': 'vert', 'items': items, 'mode': mode})
        self.foot()

    def fix_page(self, title, instr, items):
        """items: (a, o, b, the answer as written on the page). Some answers are wrong."""
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []; c = self.c
        cells = self.grid(top, bot, 4, 2); cw, ch = cells[0][2], cells[0][3]; size = min(34, (ch - 150) / self.vh(1), (cw - 36) / 2.5)
        for i, ((x, yt, _, _), (a, o, b, shown)) in enumerate(zip(cells, items)):
            self.panel(x, yt, cw, ch, pad=4); self.badge(x + 19, yt - 19, i + 1, col=INK, r=8.5); h = self.vh(size)
            y0 = yt - (ch - (h + 112)) / 2 - 4; self.vert(x + cw / 2 + 5, y0, a, o, b, size, res=shown, rescol=BLUE); cy = y0 - h - 18
            for k, lab in enumerate(['Right', 'Wrong']):
                cx = x + cw / 2 + (k - 0.5) * 50; c.setStrokeColor(INK); c.setLineWidth(1); c.setFillColor(WHITE); c.circle(cx, cy, 19, stroke=1, fill=1)
                self.text(cx, cy - 3.2, lab, 'InB', 9, INK, 'c')
            self.text(x + cw / 2, cy - 38, 'If it is wrong, fix it', 'In', 9, SOFT, 'c', maxw=cw - 16)
            self.wb(x + cw / 2, cy - 62, 64, 32)
            r = a + b if o == '+' else a - b
            data.append('right' if r == shown else 'wrong, it is %d' % r); note.append([a, o, b, shown])
        self.ans('text', data, note={'t': 'fix', 'items': note})
        self.foot()

    def vdig_page(self, title, instr, items):
        """items: (a, o, b, hidden places) where a place is a letter (a, b or r for the answer) and the digit counted from the right."""
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []
        cells = self.grid(top, bot, 4, 2); cw, ch = cells[0][2], cells[0][3]; size = min(34, (ch - 40) / self.vh(1), (cw - 36) / 2.5)
        for i, ((x, yt, _, _), (a, o, b, hid)) in enumerate(zip(cells, items)):
            self.panel(x, yt, cw, ch, pad=4); self.badge(x + 19, yt - 19, i + 1, col=INK, r=8.5); h = self.vh(size); r = a + b if o == '+' else a - b
            self.vert(x + cw / 2 + 5, yt - (ch - h) / 2, a, o, b, size, res=r, hide=set(hid))
            rows_ = {'a': str(a), 'b': str(b), 'r': str(r)}; shown = {}; miss = []
            for tag in 'abr':
                s = rows_[tag]; shown[tag] = ''.join('_' if (tag, len(s) - 1 - j) in hid else ch_ for j, ch_ in enumerate(s))
                miss += [ch_ for j, ch_ in enumerate(s) if (tag, len(s) - 1 - j) in hid]
            data.append(', '.join(miss)); note.append({'a': shown['a'], 'o': o, 'b': shown['b'], 'r': shown['r']})
        self.ans('text', data, note={'t': 'vdig', 'items': note})
        self.foot()

    # ---------------------------------------------------------------- blocks
    def xblocks(self, cx, cy, tens, ones, u, xt, xo, rec):
        """Rods and cubes like blocks(), with the last xt rods and the last xo cubes crossed out."""
        c = self.c; x = cx - self.bwu(tens, ones) * u / 2; y0 = cy - 5 * u
        for k in range(tens):
            cut = k >= tens - xt
            c.setFillColor(GREY if cut else TEAL); c.rect(x, y0, u, 10 * u, stroke=0, fill=1)
            c.setStrokeColor(WHITE); c.setLineWidth(max(0.6, u * 0.10))
            for j in range(1, 10): c.line(x, y0 + j * u, x + u, y0 + j * u)
            if cut:
                c.setStrokeColor(INK); c.setLineWidth(max(1.3, u * 0.17)); c.setLineCap(1); c.line(x - u * 0.2, y0 - u * 0.25, x + u * 1.2, y0 + 10.25 * u); c.setLineCap(0)
            self.mark(rec, 'xrod' if cut else 'rod'); x += u * 1.45
        if tens and ones: x += u * 0.65
        for k in range(ones):
            cut = k >= ones - xo; q, r = divmod(k, 5); bx = x + q * u * 1.35; by = y0 + r * u * 1.32
            c.setFillColor(GREY if cut else CORAL); c.rect(bx, by, u, u, stroke=0, fill=1)
            if cut:
                c.setStrokeColor(INK); c.setLineWidth(max(1.1, u * 0.14)); c.setLineCap(1)
                c.line(bx - u * 0.12, by - u * 0.12, bx + u * 1.12, by + u * 1.12); c.line(bx - u * 0.12, by + u * 1.12, bx + u * 1.12, by - u * 0.12); c.setLineCap(0)
            self.mark(rec, 'xunit' if cut else 'unit')

    def blockadd_page(self, title, instr, items, cols=2, rows=3):
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []
        for i, ((x, yt, cw, ch), (a, b)) in enumerate(zip(self.grid(top, bot, cols, rows), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5)
            toks = [None, '+', None, '=', None]; esz = min(21, (cw - 36) / self.eqw(toks, 1.0)[1]); ey = yt - ch + 15 + esz * 0.7
            ptop = yt - 14; pbot = ey + esz * 0.95; wa = self.bwu(a // 10, a % 10); wb_ = self.bwu(b // 10, b % 10); gap = 3.8
            u = min(11.5 if rows > 2 else 14, (cw - 64) / (wa + wb_ + gap), (ptop - pbot) / 10.8)
            x0 = x + cw / 2 + 8 - (wa + wb_ + gap) * u / 2; cy = (ptop + pbot) / 2
            self.blocks(x0 + wa * u / 2, cy, a // 10, a % 10, u, '%dA' % (i + 1))
            self.op('+', x0 + (wa + gap / 2) * u, cy, u * 1.6, INK)
            self.blocks(x0 + (wa + gap + wb_ / 2) * u, cy, b // 10, b % 10, u, '%dB' % (i + 1))
            self.eq(x + cw / 2, ey, toks, esz); data.append('%d + %d = %d' % (a, b, a + b)); note.append({'shown': toks})
        self.ans('text', data, note={'t': 'blockadd', 'items': note})
        self.foot()

    def blocksub_page(self, title, instr, items, cols=2, rows=3):
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []
        for i, ((x, yt, cw, ch), (a, b)) in enumerate(zip(self.grid(top, bot, cols, rows), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5)
            toks = [None, '-', None, '=', None]; esz = min(21, (cw - 36) / self.eqw(toks, 1.0)[1]); ey = yt - ch + 15 + esz * 0.7
            ptop = yt - 14; pbot = ey + esz * 0.95; u = min(12 if rows > 2 else 14.5, (cw - 80) / self.bwu(a // 10, a % 10), (ptop - pbot) / 11)
            self.xblocks(x + cw / 2 + 8, (ptop + pbot) / 2, a // 10, a % 10, u, b // 10, b % 10, i + 1)
            self.eq(x + cw / 2, ey, toks, esz); data.append('%d - %d = %d' % (a, b, a - b)); note.append({'shown': toks})
        self.ans('text', data, note={'t': 'blocksub', 'items': note})
        self.foot()

    # ---------------------------------------------------------------- open number line
    def jumpline(self, x1, x2, y, a, b, back=False, fill=False, rec=None):
        """The start number in a tile, one hop for every ten and one hop for the ones, a box under every landing."""
        c = self.c; t, o = divmod(b, 10); hops = [10] * t + ([o] if o else []); us = [1.0] * t + ([0.86] if o else [])
        U = min(96, (x2 - x1 - 56) / sum(us)); span = U * sum(us); d = -1 if back else 1
        x = (x1 + x2) / 2 - d * span / 2; v = a
        c.setStrokeColor(INK); c.setLineWidth(1.4); c.setLineCap(1); c.line(x1, y, x2, y); c.line(x, y - 5, x, y + 5); c.setLineCap(0)
        self.tile(x, y - 25, 30, a, NAVY, size=14)
        if rec is not None: self.mark(rec, 'start', at=a)
        for h, uw in zip(hops, us):
            xn = x + d * U * uw; col = TEAL if h == 10 else CORAL; hg = 30 if h == 10 else 23
            p = c.beginPath(); p.moveTo(x, y + 4); p.curveTo(x + (xn - x) * 0.22, y + 4 + hg * 1.3, x + (xn - x) * 0.78, y + 4 + hg * 1.3, xn, y + 4)
            c.setStrokeColor(col); c.setLineWidth(1.8); c.setLineCap(1); c.drawPath(p, stroke=1, fill=0)
            c.line(xn, y + 4, xn - d * 7.5, y + 7.5); c.line(xn, y + 4, xn - d * 1.5, y + 12.5); c.setLineCap(0)
            self.eq((x + xn) / 2, y + 4 + hg + 10, ['-' if back else '+', h], 11, col=col)
            v += -h if back else h
            c.setStrokeColor(INK); c.setLineWidth(1.4); c.setLineCap(1); c.line(xn, y - 5, xn, y + 5); c.setLineCap(0)
            if fill: self.text(xn, y - 30, str(v), 'InB', 14, INK, 'c')
            else: self.wb(xn, y - 25, 40, 28)
            if rec is not None: self.mark(rec, 'hop', size=-h if back else h)
            x = xn

    def jump_page(self, title, instr, items, back=False):
        top = self.head(title, instr); top, bot = self.area(top); n = len(items); rh = (top - bot) / n; data = []; note = []
        for i, (a, b) in enumerate(items):
            yt = top - rh * i; x = self.m
            self.rbox(x + 5, yt - rh + 5, self.w - 10, rh - 10, r=14, col=HAIR, lw=1); self.badge(x + 24, yt - 24, i + 1, col=INK, r=8.5)
            toks = [a, '-' if back else '+', b, '=', None]; self.eq(x + 44, yt - 25, toks, 17, align='l')
            self.jumpline(x + 26, self.W - self.m - 26, yt - rh + min(54, rh * 0.38), a, b, back, rec=i + 1)
            t, o = divmod(b, 10); v = a; land = []
            for h in [10] * t + ([o] if o else []): v += -h if back else h; land.append(str(v))
            data.append(', '.join(land)); note.append({'shown': toks})
        self.ans('text', data, note={'t': 'jump', 'items': note, 'back': back})
        self.foot()

    # ---------------------------------------------------------------- sums in steps
    def steps_page(self, title, instr, items, mode, cols=2, rows=3):
        """mode split: tens and ones apart. bridge: a small number in two hops through the next ten. check: subtract, then add back."""
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []
        for i, ((x, yt, cw, ch), (a, o, b)) in enumerate(zip(self.grid(top, bot, cols, rows), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5); r = a + b if o == '+' else a - b
            if mode == 'split':
                T = a // 10 * 10 + b // 10 * 10 if o == '+' else a // 10 * 10 - b // 10 * 10; O = a % 10 + b % 10 if o == '+' else a % 10 - b % 10
                lines = [('Tens', '%d%s%d=[%d]' % (a // 10 * 10, o, b // 10 * 10, T)), ('Ones', '%d%s%d=[%d]' % (a % 10, o, b % 10, O)), ('In all', '[%d]+[%d]=[%d]' % (T, O, r))]
            elif mode == 'bridge':
                ten = (a // 10 + 1) * 10 if o == '+' else a // 10 * 10; k = abs(ten - a)
                lines = [('To the ten', '%d%s[%d]=%d' % (a, o, k, ten)), ('The rest', '%d%s[%d]=[%d]' % (ten, o, b - k, r))]
            else:
                lines = [('Subtract', '%d-%d=[%d]' % (a, b, r)), ('Add back', '[%d]+%d=[%d]' % (r, b, a))]
            hd = [a, o, b]; hs = min(23, ch * 0.13); hw = self.eqw(hd, hs)[1] + 34; hy = yt - 16 - hs * 0.85
            self.rbox(x + cw / 2 + 8 - hw / 2, hy - hs * 0.85, hw, hs * 1.7, r=hs * 0.85, col=None, fill=TINT); self.eq(x + cw / 2 + 8, hy, hd, hs)
            ltop = hy - hs * 0.85 - 6; lbot = yt - ch + 12; lh = (ltop - lbot) / len(lines); par = [P(s) for _, s in lines]
            lw_ = max(sw(lab, 'InB', 9.5) for lab, _ in lines) + 12
            esz = min(19 if len(lines) > 2 else 22, lh * 0.42, (cw - 44 - lw_) / max(self.eqw(sh, 1.0)[1] for sh, _ in par))
            for k, ((lab, _), (sh, hid)) in enumerate(zip(lines, par)):
                cy = ltop - lh * (k + 0.5); self.text(x + 22, cy - 3.4, lab, 'InB', 9.5, SOFT); self.eq(x + 22 + lw_, cy, sh, esz, align='l')
            data.append(', '.join(v for _, hid in par for v in hid)); note.append({'head': hd, 'lines': [sh for sh, _ in par]})
        self.ans('text', data, note={'t': 'steps', 'items': note, 'mode': mode})
        self.foot()

    def regq_page(self, title, instr, specs):
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []; c = self.c
        for i, ((x, yt, cw, ch), (a, o, b)) in enumerate(zip(self.grid(top, bot, 2, len(specs) // 2), specs)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - ch / 2, i + 1, col=INK, r=8.5)
            toks = [a, o, b]; self.eq(x + 46, yt - ch / 2, toks, min(24, ch * 0.3), align='l')
            for k, lab in enumerate(['Yes', 'No']):
                cx = x + cw - 64 + k * 38; c.setStrokeColor(INK); c.setLineWidth(1); c.setFillColor(WHITE); c.circle(cx, yt - ch / 2, 16, stroke=1, fill=1)
                self.text(cx, yt - ch / 2 - 3.4, lab, 'InB', 9.5, INK, 'c')
            data.append('Yes' if rg(a, o, b) else 'No'); note.append(toks)
        self.ans('text', data, note={'t': 'regq', 'items': note})
        self.foot()

    def family2_page(self, title, instr, fams):
        top = self.head(title, instr); top, bot = self.area(top); n = len(fams); rh = (top - bot) / n; data = []; note = []; c = self.c
        for i, (wh, p1, p2) in enumerate(fams):
            yt = top - rh * i; x = self.m
            self.rbox(x + 5, yt - rh + 5, self.w - 10, rh - 10, r=14, col=HAIR, lw=1); self.badge(x + 24, yt - 24, i + 1, col=INK, r=8.5)
            hw = min(150, self.w * 0.30); hx = x + 46 + hw / 2; hb = yt - rh + 24; hh = rh - 50; col = RINGS[i % 5]
            p = c.beginPath(); p.moveTo(hx - hw / 2 - 8, hb + hh * 0.52); p.lineTo(hx, hb + hh); p.lineTo(hx + hw / 2 + 8, hb + hh * 0.52); p.close()
            c.setFillColor(col); c.setStrokeColor(col); c.setLineJoin(1); c.setLineWidth(6); c.drawPath(p, stroke=1, fill=1); c.setLineJoin(0)
            self.rbox(hx - hw / 2, hb, hw, hh * 0.52, r=4, col=None, fill=TINT); r = min(21, hh * 0.15)
            self.bubble(hx, hb + hh * 0.70, r, wh, WHITE); self.bubble(hx - hw * 0.24, hb + hh * 0.26, r, p1, WHITE); self.bubble(hx + hw * 0.24, hb + hh * 0.26, r, p2, WHITE)
            ex = hx + hw / 2 + 30; ew = self.W - self.m - 16 - ex; esz = min(19, ew / 2 / 6.6, rh * 0.12)
            for k, o in enumerate(['+', '+', '-', '-']):
                self.eq(ex + ew * (0.25 + 0.5 * (k % 2)), yt - rh * (0.33 if k < 2 else 0.68), [None, o, None, '=', None], esz)
            data.append('%d + %d = %d,  %d + %d = %d,  %d - %d = %d,  %d - %d = %d' % (p1, p2, wh, p2, p1, wh, wh, p1, p2, wh, p2, p1)); note.append([wh, p1, p2])
        self.ans('plain', data, note={'t': 'family', 'items': note})
        self.foot()

    def pyr_page(self, title, instr, items):
        """items: (bottom row of three numbers, the places that are printed). Places: b0 b1 b2, m0 m1, t."""
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []
        for i, ((x, yt, cw, ch), (base, given)) in enumerate(zip(self.grid(top, bot, 2, 3), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5); col = RINGS[i % 5]
            mid = [base[0] + base[1], base[1] + base[2]]; vals = {'b0': base[0], 'b1': base[1], 'b2': base[2], 'm0': mid[0], 'm1': mid[1], 't': mid[0] + mid[1]}
            bw = min(66, (cw - 50) / 3); bh = min(38, (ch - 40) / 3); cx = x + cw / 2 + 6; y0 = yt - ch / 2 - bh * 1.5
            pos = {'b0': (-1, 0), 'b1': (0, 0), 'b2': (1, 0), 'm0': (-0.5, 1), 'm1': (0.5, 1), 't': (0, 2)}
            for k, (px, py) in pos.items():
                bx = cx + px * bw - bw / 2; by = y0 + py * bh
                if k in given:
                    self.rbox(bx + 2, by + 2, bw - 4, bh - 4, r=7, col=None, fill=col)
                    self.text(bx + bw / 2, by + bh / 2 - bh * 0.16, str(vals[k]), 'InB', bh * 0.46, WHITE if col != MUST else INK, 'c')
                else: self.rbox(bx + 2, by + 2, bw - 4, bh - 4, r=7, col=INK, lw=1.1, fill=WHITE)
            parts = []
            for lab, ks in (('top', ['t']), ('middle', ['m0', 'm1']), ('bottom', ['b0', 'b1', 'b2'])):
                ms = [str(vals[k]) for k in ks if k not in given]
                if ms: parts.append(lab + ' ' + ', '.join(ms))
            data.append('; '.join(parts)); note.append({k: (vals[k] if k in given else None) for k in pos})
        self.ans('text', data, note={'t': 'pyr', 'items': note})
        self.foot()

    def story2_page(self, title, instr, stories):
        """stories: (name in STORY, first number, second number)."""
        top = self.head(title, instr); top, bot = self.area(top); n = len(stories); rh = (top - bot) / n; data = []; note = []
        for i, (nm, a, b) in enumerate(stories):
            o, tpl, unit = STORY[nm]; txt = tpl % (a, b); yt = top - rh * i; x = self.m; r = a + b if o == '+' else a - b
            self.rbox(x + 5, yt - rh + 5, self.w - 10, rh - 10, r=14, col=HAIR, lw=1); self.badge(x + 24, yt - 24, i + 1, col=INK, r=8.5)
            tw = self.w * 0.50; px = x + 46 + tw + 14; pw = self.W - self.m - 18 - px
            self.para(x + 46, yt - 30, tw, txt, 'InM', 13, 19, INK)
            self.eq(x + 46, yt - rh + 56, [None, '?', None, '=', None], 18, align='l')
            self.text(x + 46, yt - rh + 21, 'Answer', 'InB', 10.5, SOFT); self.rbox(x + 92, yt - rh + 12, 38, 25, r=6, col=INK, lw=1, fill=WHITE)
            self.text(x + 138, yt - rh + 21, unit, 'InM', 12, INK)
            self.rbox(px, yt - rh + 14, pw, rh - 28, r=10, col=None, fill=TINT); self.text(px + pw / 2, yt - 34, 'Work it out here', 'In', 10, SOFT, 'c')
            data.append('%d %s %d = %d %s' % (a, o, b, r, unit)); note.append({'text': txt, 'unit': unit})
        self.ans('text', data, note={'t': 'story2', 'items': note})
        self.foot()

    def color2_page(self, title, instr, pic, key, ops):
        """pic: rows of letters. key: letter gives (colour name, the answer)."""
        top = self.head(title, instr); top, bot = self.area(top); rows = len(pic); cols = len(pic[0]); c = self.c
        chips = sorted((v, nm) for L, (nm, v) in key.items()); cwd = self.w / len(chips)
        for k, (v, nm) in enumerate(chips):
            cx = self.m + cwd * (k + 0.5); wd = min(cwd - 8, 96)
            self.rbox(cx - wd / 2, top - 30, wd, 26, r=13, col=None, fill=CRAY[nm]); self.text(cx, top - 21.5, '%d  %s' % (v, nm), 'InB', 11, WHITE if nm != 'yellow' else INK, 'c', maxw=wd - 6)
        top -= 42
        cs = min(self.w / cols, (top - bot) / rows); x0 = self.W / 2 - cs * cols / 2; y0 = top - (top - bot - cs * rows) / 2; cells = []
        for r in range(rows):
            row = []
            for q in range(cols):
                nm, v = key[pic[r][q]]; s = self.expr_for(v, 100, ops=ops); row.append({'e': s, 'col': nm})
                c.setStrokeColor(SOFT); c.setLineWidth(0.8); c.setFillColor(WHITE); c.rect(x0 + q * cs, y0 - (r + 1) * cs, cs, cs, stroke=1, fill=1)
                self.eq(x0 + q * cs + cs / 2, y0 - (r + 0.5) * cs, P(s)[0], cs * 0.225)
            cells.append(row)
        c.setStrokeColor(INK); c.setLineWidth(1.6); c.rect(x0, y0 - rows * cs, cs * cols, cs * rows, stroke=1, fill=0)
        self.key.append({'page': self.n, 'title': title, 'kind': 'grid', 'data': [''.join(r) for r in pic],
                         'note': {'t': 'color', 'cells': cells, 'key': {str(v): nm for v, nm in chips}, 'pal': {L: nm for L, (nm, _) in key.items()}}})
        self.foot()

    def tracker_page(self):
        top = self.head('My adding and subtracting tracker', 'Color a star each time: when you have learned a skill, when you have practiced it, and when you know it well.', name=True)
        top, bot = self.area(top); m = self.m; rh = (top - bot - 26) / 10
        heads = ['I learned it', 'I practiced it', 'I know it well']; xs = [m + self.w * f for f in (0.53, 0.67, 0.81)]
        for hx, hd in zip(xs, heads): self.text(hx, top - 14, hd, 'InB', 9.5, SOFT, 'c')
        self.text(self.W - m - 8, top - 14, 'Date', 'InB', 9.5, SOFT, 'r')
        skills = ['Adding tens and ones', 'Adding in columns', 'Adding with a new ten', 'Adding on a number line', 'Taking away tens and ones',
                  'Subtracting in columns', 'Subtracting with a swapped ten', 'Checking with addition', 'Missing numbers', 'Story problems']
        for i, sk in enumerate(skills):
            yt = top - 26 - rh * i; cy = yt - rh / 2; col = RINGS[i % 5]
            if i % 2 == 0: self.rbox(m, yt - rh + 2, self.w, rh - 4, r=12, col=None, fill=TINT)
            self.badge(m + 24, cy, i + 1, col=col, r=11); self.text(m + 46, cy - 4.5, sk, 'InB', 12, INK, maxw=self.w * 0.53 - 66)
            for hx in xs: self.icon('star', hx, cy + 1, min(28, rh * 0.60), MUST, True)
            self.hl(self.W - m - 62, self.W - m - 8, cy - 8, col=INK, w=0.8)
        self.foot()


# ------------------------------------------------------------------ lead boxes (worked examples)
def lead_tens(b, x, y, w, h):
    u = (h - 30) / 10; cx = x + w * 0.20
    b.blocks(cx - 3.4 * u, y + h / 2, 3, 0, u); b.op('+', cx, y + h / 2, u * 1.5, INK); b.blocks(cx + 2.7 * u, y + h / 2, 2, 0, u)
    tx = x + w * 0.42
    b.eq(tx, y + h - 30, [3, '~tens', '+', 2, '~tens', '=', 5, '~tens'], 17, align='l')
    b.eq(tx, y + h - 62, [30, '+', 20, '=', 50], 23, align='l')
    b.text(tx, y + 14, 'Add the tens like small numbers: 3 + 2 = 5, so 30 + 20 = 50.', 'In', 10.5, SOFT, maxw=w * 0.58 - 12)


def lead_badd(b, x, y, w, h):
    u = (h - 30) / 10; cx = x + w * 0.20
    b.blocks(cx - 4.3 * u, y + h / 2, 2, 3, u); b.op('+', cx + 0.2 * u, y + h / 2, u * 1.5, INK); b.blocks(cx + 4.3 * u, y + h / 2, 1, 4, u)
    tx = x + w * 0.44
    b.eq(tx, y + h - 32, [23, '+', 14, '=', 37], 24, align='l')
    b.text(tx, y + 50, 'Count the rods: 2 tens and 1 ten make 3 tens.', 'InB', 11, TEAL, maxw=w * 0.56 - 12)
    b.text(tx, y + 32, 'Count the cubes: 3 ones and 4 ones make 7 ones.', 'InB', 11, CORAL, maxw=w * 0.56 - 12)
    b.text(tx, y + 13, '3 tens and 7 ones make 37.', 'In', 11, SOFT, maxw=w * 0.56 - 12)


def lead_vadd(b, x, y, w, h):
    s = (h - 20) / b.vh(1, None, True); b.vert(x + w * 0.16, y + h - 10, 34, '+', 25, s, heads=True, res=59, rescol=CORAL)
    tx = x + w * 0.36
    b.text(tx, y + h - 32, 'Write the numbers under each other.', 'InB', 12, INK, maxw=w * 0.64 - 12)
    b.text(tx, y + h - 50, 'Tens go under tens. Ones go under ones.', 'In', 11.5, SOFT, maxw=w * 0.64 - 12)
    b.badge(tx + 9, y + h - 78, 1, col=CORAL, r=9); b.text(tx + 26, y + h - 82, 'Add the ones first: 4 + 5 = 9', 'InM', 11.5, INK, maxw=w * 0.64 - 38)
    b.badge(tx + 9, y + h - 104, 2, col=TEAL, r=9); b.text(tx + 26, y + h - 108, 'Then add the tens: 3 + 2 = 5', 'InM', 11.5, INK, maxw=w * 0.64 - 38)
    b.text(tx, y + 14, 'The answer is 59.', 'InB', 11.5, INK)


def lead_jump(b, x, y, w, h):
    b.eq(x + 22, y + h - 24, [34, '+', 23, '=', 57], 17, align='l')
    b.text(x + w - 18, y + h - 28, 'Hop the tens first, then the ones.', 'In', 11, SOFT, 'r', maxw=w * 0.55)
    b.jumpline(x + 26, x + w - 26, y + 50, 34, 23, fill=True)


def lead_jumpback(b, x, y, w, h):
    b.eq(x + 22, y + h - 24, [57, '-', 23, '=', 34], 17, align='l')
    b.text(x + w - 18, y + h - 28, 'Start on the right. Hop back the tens, then the ones.', 'In', 11, SOFT, 'r', maxw=w * 0.62)
    b.jumpline(x + 26, x + w - 26, y + 50, 57, 23, back=True, fill=True)


def lead_chart(b, x, y, w, h, sub=False):
    cs = (h - 20) / 10; x0 = x + 14; y0 = y + h - 10; c = b.c
    hi = {57: CORAL, 47: TEAL, 37: TEAL, 36: MUST, 35: MUST, 34: MUST} if sub else {34: CORAL, 44: TEAL, 54: TEAL, 55: MUST, 56: MUST, 57: MUST}
    for r in range(10):
        for q in range(10):
            v = r * 10 + q + 1; col = hi.get(v)
            b.rbox(x0 + q * cs + 1, y0 - (r + 1) * cs + 1, cs - 2, cs - 2, r=4, col=None, fill=col or WHITE)
            b.text(x0 + q * cs + cs / 2, y0 - (r + 0.5) * cs - cs * 0.13, str(v), 'InB' if col else 'InM', cs * 0.38, (INK if col == MUST else WHITE) if col else INK, 'c')
    tx = x0 + 10 * cs + 20; tw = x + w - 12 - tx
    if sub:
        b.eq(tx, y + h - 30, [57, '-', 23, '=', 34], 20, align='l')
        yy = b.para(tx, y + h - 64, tw, 'Find 57 on the chart.', 'InB', 11.5, 16, CORAL)
        yy = b.para(tx, yy - 6, tw, 'To take away 20, go up 2 rows. Each row up is 10 less.', 'InB', 11.5, 16, TEAL)
        yy = b.para(tx, yy - 6, tw, 'To take away 3, go left 3 squares. You land on 34.', 'InB', 11.5, 16, INK)
        b.para(tx, yy - 10, tw, 'Adding goes the other way: down for tens and right for ones.', 'In', 11, 15.5, SOFT)
        return
    b.eq(tx, y + h - 30, [34, '+', 23, '=', 57], 20, align='l')
    yy = b.para(tx, y + h - 64, tw, 'Find 34 on the chart.', 'InB', 11.5, 16, CORAL)
    yy = b.para(tx, yy - 6, tw, 'To add 20, go down 2 rows. Each row down is 10 more.', 'InB', 11.5, 16, TEAL)
    yy = b.para(tx, yy - 6, tw, 'To add 3, go right 3 squares. You land on 57.', 'InB', 11.5, 16, INK)
    b.para(tx, yy - 10, tw, 'To take away, go the other way: up for tens and left for ones.', 'In', 11, 15.5, SOFT)


def lead_newten(b, x, y, w, h):
    u = (h - 34) / 10; cx = x + w * 0.21
    b.blocks(cx - 5.4 * u, y + h / 2, 2, 7, u); b.op('+', cx + 0.3 * u, y + h / 2, u * 1.5, INK); b.blocks(cx + 5.0 * u, y + h / 2, 1, 5, u)
    tx = x + w * 0.47
    b.eq(tx, y + h - 30, [27, '+', 15, '=', 42], 23, align='l')
    b.text(tx, y + h - 60, 'Ones: 7 + 5 = 12. That is too many for the ones place.', 'InB', 10.5, CORAL, maxw=w * 0.53 - 12)
    b.text(tx, y + h - 78, 'Swap 10 ones for 1 new ten. 2 ones are left.', 'InB', 10.5, INK, maxw=w * 0.53 - 12)
    b.text(tx, y + h - 96, 'Tens: 2 + 1 and the 1 new ten make 4 tens.', 'InB', 10.5, TEAL, maxw=w * 0.53 - 12)
    b.text(tx, y + 13, '4 tens and 2 ones make 42.', 'In', 11, SOFT, maxw=w * 0.53 - 12)


def lead_carry(b, x, y, w, h):
    s = (h - 20) / b.vh(1, 'carry', True); b.vert(x + w * 0.16, y + h - 10, 27, '+', 15, s, helper='carry', heads=True, res=42, rescol=CORAL, hv=(1, None))
    tx = x + w * 0.36
    b.badge(tx + 9, y + h - 30, 1, col=CORAL, r=9); b.text(tx + 26, y + h - 34, 'Add the ones: 7 + 5 = 12', 'InM', 11.5, INK, maxw=w * 0.64 - 38)
    b.badge(tx + 9, y + h - 56, 2, col=NAVY, r=9); b.text(tx + 26, y + h - 60, 'Write the 2 under the ones.', 'InM', 11.5, INK, maxw=w * 0.64 - 38)
    b.text(tx + 26, y + h - 76, 'Write the 1 new ten in the small box above the tens.', 'InM', 11.5, INK, maxw=w * 0.64 - 38)
    b.badge(tx + 9, y + h - 102, 3, col=TEAL, r=9); b.text(tx + 26, y + h - 106, 'Add all the tens: 1 + 2 + 1 = 4', 'InM', 11.5, INK, maxw=w * 0.64 - 38)
    b.text(tx, y + 13, 'The answer is 42.', 'InB', 11.5, INK)


def lead_bridge(b, x, y, w, h):
    b.eq(x + 26, y + h / 2, [28, '+', 5], 27, align='l')
    tx = x + w * 0.30
    b.eq(tx, y + h - 26, [28, '+', 2, '=', 30], 18, align='l'); b.text(tx + 150, y + h - 30, 'First hop to the next ten.', 'In', 11, SOFT, maxw=w * 0.70 - 162)
    b.eq(tx, y + h - 56, [30, '+', 3, '=', 33], 18, align='l'); b.text(tx + 150, y + h - 60, 'Then add what is left of the 5.', 'In', 11, SOFT, maxw=w * 0.70 - 162)
    b.text(tx, y + 12, '5 is split into 2 and 3. So 28 + 5 = 33.', 'InB', 11.5, INK, maxw=w * 0.70 - 12)


def lead_bridgeback(b, x, y, w, h):
    b.eq(x + 26, y + h / 2, [32, '-', 5], 27, align='l')
    tx = x + w * 0.30
    b.eq(tx, y + h - 26, [32, '-', 2, '=', 30], 18, align='l'); b.text(tx + 150, y + h - 30, 'First hop back to the ten.', 'In', 11, SOFT, maxw=w * 0.70 - 162)
    b.eq(tx, y + h - 56, [30, '-', 3, '=', 27], 18, align='l'); b.text(tx + 150, y + h - 60, 'Then take away what is left of the 5.', 'In', 11, SOFT, maxw=w * 0.70 - 162)
    b.text(tx, y + 12, '5 is split into 2 and 3. So 32 - 5 = 27.'.replace(' - ', ' minus '), 'InB', 11.5, INK, maxw=w * 0.70 - 12)


def lead_bsub(b, x, y, w, h):
    u = (h - 34) / 10.6; b.xblocks(x + w * 0.20, y + h / 2, 4, 6, u, 2, 3, None)
    tx = x + w * 0.42
    b.eq(tx, y + h - 32, [46, '-', 23, '=', 23], 24, align='l')
    b.text(tx, y + 50, 'There are 46 blocks. 23 of them are crossed out.', 'InB', 11, INK, maxw=w * 0.58 - 12)
    b.text(tx, y + 32, 'Count what is left: 2 tens and 3 ones.', 'InB', 11, TEAL, maxw=w * 0.58 - 12)
    b.text(tx, y + 13, 'Crossing out is taking away.', 'In', 11, SOFT, maxw=w * 0.58 - 12)


def lead_vsub(b, x, y, w, h):
    s = (h - 20) / b.vh(1, None, True); b.vert(x + w * 0.16, y + h - 10, 58, '-', 23, s, heads=True, res=35, rescol=CORAL)
    tx = x + w * 0.36
    b.text(tx, y + h - 32, 'The bigger number goes on top.', 'InB', 12, INK, maxw=w * 0.64 - 12)
    b.text(tx, y + h - 50, 'Tens go under tens. Ones go under ones.', 'In', 11.5, SOFT, maxw=w * 0.64 - 12)
    b.badge(tx + 9, y + h - 78, 1, col=CORAL, r=9); b.text(tx + 26, y + h - 82, 'Subtract the ones first: 8 take away 3 is 5', 'InM', 11.5, INK, maxw=w * 0.64 - 38)
    b.badge(tx + 9, y + h - 104, 2, col=TEAL, r=9); b.text(tx + 26, y + h - 108, 'Then subtract the tens: 5 take away 2 is 3', 'InM', 11.5, INK, maxw=w * 0.64 - 38)
    b.text(tx, y + 14, 'The answer is 35.', 'InB', 11.5, INK)


def lead_swap(b, x, y, w, h):
    u = (h - 34) / 10; b.blocks(x + w * 0.12, y + h / 2, 4, 2, u); b.arrow(x + w * 0.225, x + w * 0.265, y + h / 2, CORAL); b.blocks(x + w * 0.385, y + h / 2, 3, 12, u)
    tx = x + w * 0.54
    b.eq(tx, y + h - 30, [4, '~tens', 2, '~ones'], 18, align='l')
    b.eq(tx, y + h - 58, ['=', 3, '~tens', 12, '~ones'], 18, align='l')
    b.text(tx, y + 38, 'Swap one ten for ten ones.', 'InB', 11.5, INK, maxw=w * 0.46 - 12)
    b.text(tx, y + 21, 'The number is still 42, but now', 'In', 11, SOFT, maxw=w * 0.46 - 12)
    b.text(tx, y + 7, 'there are enough ones to take some away.', 'In', 11, SOFT, maxw=w * 0.46 - 12)


def lead_borrow(b, x, y, w, h):
    s = (h - 20) / b.vh(1, 'borrow', True); b.vert(x + w * 0.16, y + h - 10, 52, '-', 27, s, helper='borrow', heads=True, res=25, rescol=CORAL, hv=(4, 12))
    tx = x + w * 0.36
    b.badge(tx + 9, y + h - 28, 1, col=CORAL, r=9); b.text(tx + 26, y + h - 32, 'Look at the ones: 2 take away 7 does not work.', 'InM', 11, INK, maxw=w * 0.64 - 38)
    b.badge(tx + 9, y + h - 52, 2, col=NAVY, r=9); b.text(tx + 26, y + h - 56, 'Swap a ten: 5 tens become 4, and 2 ones become 12.', 'InM', 11, INK, maxw=w * 0.64 - 38)
    b.text(tx + 26, y + h - 71, 'Write 4 and 12 in the small boxes.', 'InM', 11, INK, maxw=w * 0.64 - 38)
    b.badge(tx + 9, y + h - 95, 3, col=CORAL, r=9); b.text(tx + 26, y + h - 99, 'Ones: 12 take away 7 is 5', 'InM', 11, INK, maxw=w * 0.64 - 38)
    b.badge(tx + 9, y + h - 119, 4, col=TEAL, r=9); b.text(tx + 26, y + h - 123, 'Tens: 4 take away 2 is 2. The answer is 25.', 'InM', 11, INK, maxw=w * 0.64 - 38)


def lead_check(b, x, y, w, h):
    b.eq(x + 26, y + h - 30, [53, '-', 27, '=', 26], 21, align='l'); b.eq(x + 26, y + 26, [26, '+', 27, '=', 53], 21, align='l')
    tx = x + w * 0.42
    b.text(tx, y + h - 34, 'Adding undoes subtracting.', 'InB', 12, INK, maxw=w * 0.58 - 12)
    b.text(tx, y + h - 54, 'Add your answer to the number you took away.', 'In', 11, SOFT, maxw=w * 0.58 - 12)
    b.text(tx, y + 20, 'If you get the number you started with, you are right.', 'In', 11, SOFT, maxw=w * 0.58 - 12)


def lead_countup(b, x, y, w, h):
    b.eq(x + 22, y + h - 24, [62, '-', 58, '=', 4], 17, align='l')
    b.text(x + w - 18, y + h - 28, 'When two numbers are close, count up from the smaller one.', 'In', 11, SOFT, 'r', maxw=w * 0.66)
    c = b.c; x1 = x + 60; x2 = x + w - 60; yy = y + 42; sp = (x2 - x1) / 6
    c.setStrokeColor(INK); c.setLineWidth(1.4); c.setLineCap(1); c.line(x1 - 20, yy, x2 + 20, yy)
    for k in range(7):
        v = 57 + k; c.setStrokeColor(INK); c.setLineWidth(1.2); c.line(x1 + k * sp, yy - 5, x1 + k * sp, yy + 5)
        b.text(x1 + k * sp, yy - 22, str(v), 'InB', 13, CORAL if v in (58, 62) else INK, 'c')
    c.setLineCap(0)
    for k in range(1, 5):
        xa = x1 + k * sp; xb = xa + sp; p = c.beginPath(); p.moveTo(xa, yy + 4); p.curveTo(xa + sp * 0.25, yy + 26, xa + sp * 0.75, yy + 26, xb, yy + 4)
        c.setStrokeColor(TEAL); c.setLineWidth(1.6); c.drawPath(p, stroke=1, fill=0); b.eq((xa + xb) / 2, yy + 30, ['+', 1], 9.5, col=TEAL)


def build(path, size, tag, toc=None):
    b = TD(path, size, tag, toc); c = b.c; W, H_, M = b.W, b.H, b.m; rng = b.rng
    toc = toc or {}

    # 1 cover ------------------------------------------------------------
    c.setFillColor(CREAM); c.rect(0, 0, W, H_, stroke=0, fill=1)
    b.text(W / 2, H_ - 124, 'PRINTABLE WORKSHEETS', 'InB', 11, TEAL, 'c')
    b.text(W / 2, H_ - 180, 'Two Digit Addition', 'FrM', 50, INK, 'c', maxw=W - 70)
    b.text(W / 2, H_ - 234, 'and Subtraction', 'FrM', 50, INK, 'c', maxw=W - 70)
    b.text(W / 2, H_ - 276, 'With and without regrouping', 'FrI', 24, CORAL, 'c')
    ts = W * 0.125; gy = H_ * 0.475; gap = 10; x0 = W / 2 - (5 * ts + 4 * gap) / 2 + ts / 2
    for k, (v, col) in enumerate([(27, TEAL), ('+', NAVY), (15, CORAL), ('=', NAVY), (42, MUST)]):
        cx = x0 + k * (ts + gap)
        if isinstance(v, int): b.tile(cx, gy, ts, v, col, tcol=WHITE if col != MUST else INK)
        else: b.op(v, cx, gy, ts * 0.36, NAVY)
    b.blocks(W / 2, H_ * 0.29, 4, 2, 11.5)
    for kind, x, y, s, col in [('star', 0.11, 0.915, 28, MUST), ('kite', 0.89, 0.905, 44, TEAL), ('star', 0.20, 0.60, 14, CORAL), ('star', 0.80, 0.61, 12, TEAL),
                               ('balloon', 0.14, 0.30, 44, CORAL), ('flower', 0.86, 0.295, 34, SAGE), ('star', 0.235, 0.215, 14, NAVY), ('star', 0.775, 0.225, 14, MUST)]:
        b.icon(kind, W * x, H_ * y, s, col)
    labs = ['Ages 6 to 9', '%d pages' % toc.get('_pages', 0), 'Answer key inside']; ws = [sw(s, 'InB', 11) + 30 for s in labs]; x = W / 2 - (sum(ws) + 20) / 2; cy_ = H_ * 0.145
    for s, w_, col in zip(labs, ws, [TEAL, NAVY, CORAL]):
        b.rbox(x, cy_ - 8, w_, 27, r=13.5, col=None, fill=col); b.text(x + w_ / 2, cy_ + 1.5, s, 'InB', 11, WHITE, 'c'); x += w_ + 10
    b.text(W / 2, 52, 'Inkwell and Co', 'FrM', 13, INK, 'c')
    c.showPage(); b.n += 1

    # 2 for the grown ups, 3 tracker ---------------------------------------
    b.start('Start here', NAVY)
    top = b.head('For the grown ups', 'A quick guide to getting the most out of these pages.', name=False)
    y = top - 6; colw = b.w * 0.54
    tips = [('Go in order.', 'Adding comes first, then subtracting. Each part starts with blocks, moves to tens and ones, and ends with sums in columns.'),
            ('Regrouping is a swap.', 'Ten ones are swapped for one ten when adding. One ten is swapped for ten ones when subtracting. Some schools say carrying and borrowing. It is the same idea.'),
            ('Ones first.', 'In a column sum, always start with the ones. The small dashed boxes are for the swapped ten.'),
            ('Use real things.', 'Bundles of ten straws and loose straws make every swap easy to see.'),
            ('Short and often.', 'One or two pages a day is plenty. Color a star on the tracker on page 3 for each skill.'),
            ('Check together.', 'The answer key starts on page %d. Print any page again for more practice.' % toc.get('Answer key', 0))]
    for k, (hd, tx) in enumerate(tips):
        b.badge(M + 11, y - 5, k + 1, col=RINGS[k % 5], r=11)
        b.text(M + 34, y - 9, hd, 'InB', 13, INK)
        y = b.para(M + 34, y - 28, colw - 46, tx, 'In', 11.5, 17, SOFT) - 12
    if y < M + 20: WARN.append('grown ups tips run out of room %s' % tag)
    x = M + colw + 10; wd = b.w - colw - 10; yy = top - 2
    b.rbox(x, M + 30, wd, yy - M - 30, r=14, col=None, fill=TINT)
    b.text(x + 18, yy - 32, "What's inside", 'FrM', 17, INK)
    ty = yy - 60
    for s_, p in [t for t in toc.items() if not t[0].startswith('_') and t[0] != 'Start here']:
        b.text(x + 18, ty, s_, 'InM', 11, INK, maxw=wd - 56); b.text(x + wd - 18, ty, str(p), 'InB', 11.5, CORAL, 'r')
        b.hl(x + 18, x + wd - 18, ty - 9, col=LINE, w=0.5, dash=(1, 2)); ty -= 25
    ty -= 12
    b.text(x + 18, ty, 'You will need', 'FrM', 17, INK); ty -= 28
    for it, dot, gap_ in [('A pencil and an eraser', 1, 22), ('Crayons: red, blue, yellow,', 1, 17), ('green, purple and brown', 0, 22), ('Sticks or straws to bundle', 1, 17), ('in tens (optional)', 0, 22)]:
        if dot: c.setFillColor(CORAL); c.circle(x + 22, ty + 3.5, 2.6, stroke=0, fill=1)
        b.text(x + 34, ty, it, 'In', 11.5, INK, maxw=wd - 50); ty -= gap_
    if ty < M + 34: WARN.append('grown ups side panel runs out of room %s' % tag)
    b.foot()
    b.tracker_page()

    # add tens and ones ------------------------------------------------------------
    b.start('Add tens and ones', CORAL)
    b._lead = (128, lead_tens)
    b.eq_page('Add the tens', 'Look at the example. Adding tens works just like adding small numbers. Write the answers.',
              ['20+30=[50]', '40+10=[50]', '50+20=[70]', '30+30=[60]', '10+60=[70]', '40+40=[80]', '20+70=[90]', '60+30=[90]', '50+50=[100]'], 3, 3, mx=100, cap=24)
    b.blockadd_page('Add some ones', 'Count the blocks in each group and write the two numbers. Then count all the blocks and write how many there are in all.',
                    [(23, 4), (31, 6), (42, 5), (54, 3)], 2, 2)
    b.eq_page('A two digit number plus ones', 'Only the ones change. The tens stay the same. Write the answers.',
              ['32+5=[37]', '41+7=[48]', '63+4=[67]', '25+3=[28]', '54+5=[59]', '70+8=[78]', '83+6=[89]', '16+2=[18]', '91+7=[98]', '44+4=[48]', '6+52=[58]', '3+75=[78]'], 3, 4, mx=100, cap=24)
    b.blockadd_page('Add some tens', 'Count the blocks in each group and write the two numbers. Then count all the tens and all the ones and write how many there are in all.',
                    [(24, 20), (35, 30), (13, 40), (42, 20)], 2, 2)
    b.eq_page('A two digit number plus tens', 'Only the tens change. The ones stay the same. Write the answers.',
              ['34+20=[54]', '45+30=[75]', '12+50=[62]', '56+40=[96]', '23+60=[83]', '67+20=[87]', '18+70=[88]', '39+10=[49]', '41+50=[91]', '28+30=[58]', '40+27=[67]', '60+35=[95]'], 3, 4, mx=100, cap=24)
    b.pvmachine_page('Adding machines', 'A number goes in, and the machine adds to it. Write the number that comes out.',
                     [(20, [13, 45, 60, 37, 78]), (30, [24, 51, 8, 46, 69]), (5, [22, 43, 64, 81, 90]), (40, [15, 32, 57, 9, 26])])

    # add without regrouping ---------------------------------------------------------
    b.start('Add two digit numbers', TEAL)
    b._lead = (132, lead_badd)
    b.blockadd_page('Add with blocks', 'Look at the example. Write the two numbers. Count all the rods and all the cubes, then write how many there are in all.',
                    [(24, 13), (32, 15), (21, 26), (43, 14)], 2, 2)
    b.blockadd_page('More adding with blocks', 'Write the two numbers. Count all the tens, then all the ones. Write how many there are in all.',
                    [(34, 23), (25, 32), (41, 27), (16, 33), (52, 24), (35, 43)])
    b.steps_page('Tens with tens, ones with ones', 'Split each sum. Add the tens. Add the ones. Then put the two answers together.',
                 [(34, '+', 25), (42, '+', 16), (23, '+', 51), (61, '+', 27), (35, '+', 43), (54, '+', 32)], 'split')
    b._lead = (150, lead_vadd)
    b.vert_page('Add in columns', 'Look at the example. Add the ones first, then the tens. Write the answer in the box.',
                [(23, '+', 14), (41, '+', 36), (52, '+', 25), (35, '+', 43), (61, '+', 17), (24, '+', 72), (46, '+', 31), (13, '+', 55)], 4, 2, 'none', heads=True)
    b.vert_page('Column sums', 'Add the ones first, then the tens. Write the answer in the box.', gen(rng, 12, '+', 'none'), 4, 3, 'none')
    b.vert_page('More column sums', 'Add the ones first, then the tens. How many can you get right?', gen(rng, 16, '+', 'none'), 4, 4, 'none')
    b._lead = (142, lead_jump)
    b.jump_page('Hop along the number line', 'Look at the example. Start at the first number. Hop on once for every ten, then once for the ones. Write where each hop lands, then the answer.',
                [(25, 32), (41, 24), (36, 43)])
    b.jump_page('More hops', 'Hop on once for every ten, then once for the ones. Write where each hop lands. The last landing is the answer.', [(52, 26), (17, 41), (64, 33), (23, 54)])
    b._lead = (250, lead_chart)
    b.eq_page('Add on the hundred chart', 'Look at the example. Use the chart to add: go down for the tens and right for the ones.',
              ['42+25=[67]', '16+33=[49]', '51+34=[85]', '27+52=[79]', '63+24=[87]', '35+41=[76]'], 3, 2, mx=100, cap=22)
    b.eq_page('Find the missing number', 'One number is missing in each sum. Think about the tens and the ones, and write it in the box.',
              ['23+[14]=37', '[31]+25=56', '42+[36]=78', '[15]+62=77', '54+[23]=77', '[40]+38=78', '36+[52]=88', '[21]+47=68', '65+[24]=89', '[33]+33=66', '12+[75]=87', '[50]+49=99'],
              3, 4, mx=100, cap=22)

    # add with regrouping ------------------------------------------------------------
    b.start('Add with regrouping', MUST)
    b._lead = (104, lead_bridge)
    b.steps_page('Hop to the next ten', 'Look at the example. First add just enough to reach the next ten. Then add the rest.',
                 [(27, '+', 5), (38, '+', 6), (46, '+', 7), (59, '+', 4)], 'bridge', 2, 2)
    b.eq_page('Past the next ten', 'These sums go past a ten. Hop to the ten first, then add the rest. Write the answers.',
              ['28+5=[33]', '37+6=[43]', '49+3=[52]', '56+7=[63]', '65+8=[73]', '18+4=[22]', '77+5=[82]', '29+9=[38]', '86+6=[92]', '45+8=[53]', '7+68=[75]', '9+34=[43]'], 3, 4, mx=100, cap=24)
    b._lead = (150, lead_newten)
    b.blockadd_page('Make a new ten', 'Look at the example. Write the two numbers. Count the cubes: ring ten of them to make a new ten. Then write how many there are in all.',
                    [(26, 17), (35, 18), (28, 14), (17, 37)], 2, 2)
    b.blockadd_page('More new tens', 'Write the two numbers. Ring ten cubes to make a new ten. Count all the tens and the ones that are left, and write how many there are in all.',
                    [(38, 25), (27, 46), (19, 33), (45, 29), (36, 36), (48, 17)])
    b.steps_page('Tens, ones, then together', 'Split each sum. Add the tens. Add the ones: this time they make more than ten. Then put the two answers together.',
                 [(27, '+', 15), (38, '+', 24), (46, '+', 37), (19, '+', 55), (64, '+', 28), (35, '+', 49)], 'split')
    b._lead = (156, lead_carry)
    b.vert_page('Regroup in columns', 'Look at the example. Add the ones first. Write the new ten in the small box above the tens. Then add all the tens.',
                [(28, '+', 15), (37, '+', 26), (46, '+', 38), (19, '+', 54), (55, '+', 27), (64, '+', 18), (29, '+', 43), (36, '+', 57)], 4, 2, 're', helper='carry', heads=True)
    b.vert_page('Column sums with a new ten', 'Every sum here makes a new ten. Write it in the small box. Then add all the tens.', gen(rng, 12, '+', 're'), 4, 3, 're', helper='carry')
    b.vert_page('More sums with a new ten', 'Add the ones first. Do not forget the new ten in the small box.', gen(rng, 16, '+', 're'), 4, 4, 're', helper='carry')
    b.regq_page('New ten or not?', 'Look at the ones in each sum. Do they make ten or more? Color Yes if the sum needs a new ten. Color No if it does not. You do not have to work out the answers.',
                [(34, '+', 25), (47, '+', 36), (28, '+', 51), (55, '+', 37), (62, '+', 29), (43, '+', 44), (16, '+', 75), (39, '+', 30), (24, '+', 68), (71, '+', 18)])
    b.vert_page('Mixed column sums', 'Some of these sums make a new ten and some do not. Look at the ones each time. Use the small box only when you need it.',
                gen(rng, 16, '+', 'mix'), 4, 4, 'mix', helper='carry')
    b.jump_page('Hops past the tens', 'Hop on once for every ten, then once for the ones. The last hop goes past a ten. Write where each hop lands.', [(27, 25), (38, 34), (46, 17), (59, 23)])
    b.bond_page('Make one hundred', 'The two numbers at the bottom add up to 100. One number is missing in each bond. Write it in the empty circle.',
                [(100, 60, 40, 2), (100, 30, 70, 1), (100, 50, 50, 2), (100, 75, 25, 2), (100, 45, 55, 1), (100, 85, 15, 2), (100, 35, 65, 1), (100, 90, 10, 2), (100, 20, 80, 0)], mx=100)

    # subtract tens and ones ---------------------------------------------------------
    b.start('Subtract tens and ones', NAVY)
    b.eq_page('Take away tens', 'Taking away tens works just like taking away small numbers: 7 take away 3 is 4, so 70 take away 30 is 40. Write the answers.',
              ['50-20=[30]', '70-30=[40]', '40-10=[30]', '90-50=[40]', '60-40=[20]', '80-20=[60]', '30-30=[0]', '100-40=[60]', '90-70=[20]', '60-10=[50]', '80-50=[30]', '100-90=[10]'],
              3, 4, mx=100, cap=24)
    b.blocksub_page('Take away some ones', 'Some cubes are crossed out. Write how many blocks there are, how many are crossed out and how many are left.',
                    [(27, 4), (36, 5), (48, 6), (59, 7)], 2, 2)
    b.blocksub_page('Take away some tens', 'Some rods are crossed out. Write how many blocks there are, how many are crossed out and how many are left.',
                    [(45, 20), (63, 30), (58, 40), (74, 50)], 2, 2)
    b.eq_page('Ones or tens?', 'Look closely. Are ones or tens taken away? Write the answers.',
              ['47-5=[42]', '47-20=[27]', '68-6=[62]', '68-30=[38]', '59-4=[55]', '59-40=[19]', '86-3=[83]', '86-50=[36]', '75-10=[65]', '75-1=[74]', '99-7=[92]', '99-70=[29]'],
              3, 4, mx=100, cap=24)
    b.pvmachine_page('Take away machines', 'A number goes in, and the machine takes some away. Write the number that comes out.',
                     [(-20, [45, 63, 80, 27, 91]), (-30, [54, 76, 38, 99, 60]), (-4, [28, 46, 65, 89, 17]), (-50, [72, 95, 58, 61, 83])])

    # subtract without regrouping ------------------------------------------------------
    b.start('Subtract two digit numbers', SAGE)
    b._lead = (132, lead_bsub)
    b.blocksub_page('Subtract with blocks', 'Look at the example. Write how many blocks there are, how many are crossed out and how many are left.',
                    [(35, 12), (47, 23), (58, 34), (64, 21)], 2, 2)
    b.blocksub_page('More subtracting with blocks', 'Write how many blocks there are, how many are crossed out and how many are left.',
                    [(48, 25), (56, 31), (67, 42), (39, 16), (75, 43), (89, 54)])
    b.steps_page('Tens from tens, ones from ones', 'Split each sum. Subtract the tens. Subtract the ones. Then put the two answers together.',
                 [(47, '-', 23), (68, '-', 35), (59, '-', 14), (86, '-', 42), (75, '-', 51), (99, '-', 36)], 'split')
    b._lead = (150, lead_vsub)
    b.vert_page('Subtract in columns', 'Look at the example. Subtract the ones first, then the tens. Write the answer in the box.',
                [(47, '-', 23), (68, '-', 35), (59, '-', 14), (86, '-', 42), (75, '-', 51), (99, '-', 36), (64, '-', 21), (38, '-', 17)], 4, 2, 'none', heads=True)
    b.vert_page('Column subtraction', 'Subtract the ones first, then the tens. Write the answer in the box.', gen(rng, 12, '-', 'none'), 4, 3, 'none')
    b.vert_page('More column subtraction', 'Subtract the ones first, then the tens. How many can you get right?', gen(rng, 16, '-', 'none'), 4, 4, 'none')
    b._lead = (142, lead_jumpback)
    b.jump_page('Hop back along the number line', 'Look at the example. Start at the first number on the right. Hop back once for every ten, then once for the ones. Write where each hop lands.',
                [(68, 25), (59, 34), (87, 42)], back=True)
    b._lead = (250, lambda b_, x, y, w, h: lead_chart(b_, x, y, w, h, sub=True))
    b.eq_page('Subtract on the hundred chart', 'Look at the example. Use the chart to subtract: go up for the tens and left for the ones.',
              ['57-23=[34]', '68-35=[33]', '49-16=[33]', '86-42=[44]', '75-31=[44]', '99-54=[45]'], 3, 2, mx=100, cap=22)
    b.eq_page('Find the missing number', 'One number is missing each time. Think about the tens and the ones, and write it in the box.',
              ['58-[23]=35', '[67]-25=42', '49-[16]=33', '[88]-42=46', '76-[31]=45', '[59]-27=32', '95-[52]=43', '[78]-14=64', '64-[24]=40', '[96]-63=33', '37-[15]=22', '[85]-50=35'],
              3, 4, mx=100, cap=22)

    # subtract with regrouping ---------------------------------------------------------
    b.start('Subtract with regrouping', CORAL)
    b._lead = (104, lead_bridgeback)
    b.steps_page('Hop back to the ten', 'Look at the example. First take away just enough to reach the ten. Then take away the rest.',
                 [(33, '-', 5), (42, '-', 6), (54, '-', 7), (61, '-', 4)], 'bridge', 2, 2)
    b.eq_page('Back past the ten', 'These go back past a ten. Hop back to the ten first, then take away the rest. Write the answers.',
              ['32-5=[27]', '41-6=[35]', '53-4=[49]', '64-7=[57]', '75-8=[67]', '22-3=[19]', '81-5=[76]', '36-9=[27]', '93-6=[87]', '45-8=[37]', '60-7=[53]', '90-2=[88]'], 3, 4, mx=100, cap=24)
    b._lead = (140, lead_swap)
    b.eq_page('Swap a ten for ten ones', 'Look at the example. One ten is swapped for ten ones. Write how many ones there are after the swap.',
              ['3{tens}4{ones}=2{tens}[14]{ones}', '5{tens}1{ones}=4{tens}[11]{ones}', '6{tens}3{ones}=5{tens}[13]{ones}', '4{tens}6{ones}=3{tens}[16]{ones}',
               '7{tens}0{ones}=6{tens}[10]{ones}', '8{tens}5{ones}=7{tens}[15]{ones}', '2{tens}7{ones}=1{ten}[17]{ones}', '9{tens}2{ones}=8{tens}[12]{ones}'], 2, 4, mx=100, cap=20)
    b._lead = (158, lead_borrow)
    b.vert_page('Regroup to subtract', 'Look at the example. When there are not enough ones, swap a ten. Write the new tens and the new ones in the small boxes. Then subtract.',
                [(42, '-', 15), (53, '-', 27), (61, '-', 34), (74, '-', 38), (85, '-', 46), (32, '-', 14), (96, '-', 59), (60, '-', 23)], 4, 2, 're', helper='borrow', heads=True)
    b.vert_page('Column subtraction with a swap', 'Every one of these needs a swap. Write the new tens and the new ones in the small boxes. Then subtract.',
                gen(rng, 12, '-', 're'), 4, 3, 're', helper='borrow')
    b.vert_page('More subtraction with a swap', 'Subtract the ones first. Swap a ten each time and use the small boxes.', gen(rng, 16, '-', 're'), 4, 4, 're', helper='borrow')
    b.regq_page('Swap or not?', 'Look at the ones in each one. Are there enough ones on top to take away from? Color Yes if you need to swap a ten. Color No if you do not. You do not have to work out the answers.',
                [(47, '-', 23), (52, '-', 37), (68, '-', 29), (75, '-', 41), (80, '-', 36), (94, '-', 54), (63, '-', 18), (39, '-', 15), (71, '-', 46), (56, '-', 26)])
    b.vert_page('Mixed column subtraction', 'Some of these need a swap and some do not. Look at the ones each time. Use the small boxes only when you need them.',
                gen(rng, 16, '-', 'mix'), 4, 4, 'mix', helper='borrow')
    b.vert_page('Subtract from tens', 'The top number has no ones at all, so you always need to swap a ten. Use the small boxes.',
                [(50, '-', 27), (40, '-', 16), (70, '-', 38), (60, '-', 45), (90, '-', 53), (80, '-', 24), (30, '-', 19), (70, '-', 52), (90, '-', 36), (50, '-', 11), (80, '-', 67), (60, '-', 28)],
                4, 3, 're', helper='borrow')
    b._lead = (122, lead_countup)
    b.eq_page('Close numbers: count up', 'Look at the example. These numbers are close together. Count up from the smaller number to the bigger one to find the difference.',
              ['41-38=[3]', '52-47=[5]', '63-59=[4]', '70-66=[4]', '34-28=[6]', '81-78=[3]', '95-89=[6]', '23-18=[5]', '62-56=[6]'], 3, 3, mx=100, cap=24)
    b._lead = (96, lead_check)
    b.steps_page('Check with addition', 'Look at the example. Subtract. Then add your answer to the number you took away. Do you get back to the start?',
                 [(45, '-', 18), (62, '-', 35), (71, '-', 46), (83, '-', 27), (54, '-', 29), (90, '-', 64)], 'check')

    # mix it up ----------------------------------------------------------------------
    b.start('Mix it up', TEAL)
    b.family2_page('Fact families', 'The three numbers in each house make a fact family. Write two addition sums and two subtraction sums with them.',
                   [(57, 23, 34), (82, 45, 37), (64, 28, 36)])
    b.eq_page('Plus or minus?', 'The sign is missing. Is it plus or minus? Draw the right sign in each circle.',
              ['34[+]25=59', '68[-]23=45', '47[-]19=28', '26[+]38=64', '90[-]45=45', '15[+]67=82', '73[-]36=37', '52[+]29=81', '81[-]27=54', '44[+]44=88', '60[-]18=42', '39[+]43=82'],
              3, 4, mx=100, cap=22)
    b.eq_page('Missing numbers', 'One number is missing each time. Use what you know about adding and subtracting to find it.',
              ['37+[25]=62', '[48]+36=84', '71-[26]=45', '[63]-28=35', '29+[54]=83', '[17]+65=82', '90-[43]=47', '[82]-57=25', '46+[46]=92', '[55]-19=36', '18+[73]=91', '[74]-38=36'],
              3, 4, mx=100, cap=22)
    b.vdig_page('Missing digits', 'One digit is missing in each sum. Work out which digit makes the sum right and write it in the box.',
                [(34, '+', 25, [('a', 0)]), (47, '+', 36, [('b', 1)]), (58, '+', 27, [('r', 0)]), (26, '+', 49, [('a', 1)]),
                 (68, '-', 23, [('b', 0)]), (75, '-', 41, [('a', 0)]), (82, '-', 37, [('b', 1)]), (93, '-', 58, [('a', 1)])])
    b.fix_page('Spot the mistakes', 'Somebody has worked out these sums, but some of the answers are wrong. Color Right or Wrong. If an answer is wrong, write the right one in the box.',
               [(36, '+', 27, 63), (48, '+', 35, 73), (54, '+', 23, 77), (29, '+', 46, 615), (72, '-', 35, 37), (63, '-', 28, 45), (85, '-', 42, 43), (50, '-', 26, 34)])
    b.tf_page('Is it true?', 'Work out each sum. Color Yes if the answer shown is right. Color No if it is not.',
              ['34+28=62', '45+37=72', '56+26=82', '19+63=81', '70-25=45', '82-46=46', '61-34=27', '93-58=45', '27+27=54', '100-35=75'], mx=100)
    b.sign_page('Greater than, less than', 'Work out the sum on the left. Then write <, > or = in the circle.',
                [('34+25', '60'), ('47+38', '85'), ('26+26', '50'), ('58+33', '90'), ('19+49', '70'), ('72-35', '40'), ('90-45', '45'), ('63-28', '30'), ('81-17', '65'), ('55-26', '29')],
                cols=2, rows=5)
    b.cmp_page('The bigger card', 'Work out both cards. Color the card with the bigger answer.',
               [('34+28', '45+15'), ('72-35', '80-46'), ('26+47', '91-17'), ('65-28', '19+19'), ('53+38', '100-10'), ('84-39', '27+16')], mx=100)
    b.pyr_page('Number pyramids', 'Each brick is the sum of the two bricks under it. Write the missing numbers.',
               [((12, 15, 21), ('b0', 'b1', 'b2')), ((23, 14, 18), ('b0', 'b1', 'b2')), ((16, 27, 19), ('b0', 'b1', 'b2')),
                ((25, 13, 24), ('b0', 'b1', 'm1')), ((18, 26, 17), ('b1', 'm0', 'm1')), ((14, 22, 29), ('t', 'm0', 'b0'))])
    b.story2_page('Story problems: put together', 'Read each story or listen to it. Write the sum with a + or a - sign, work it out, and write the answer.'.replace('a + or a - sign', 'a plus or a minus sign'),
                  [('apples', 34, 25), ('cars', 46, 38), ('cupcakes', 27, 45)])
    b.story2_page('Story problems: take away', 'Read each story or listen to it. Write the sum with a plus or a minus sign, work it out, and write the answer.',
                  [('balloons', 68, 23), ('seats', 85, 47), ('leaves', 52, 28)])
    b.story2_page('Story problems: how many more?', 'Read each story or listen to it. Write the sum with a plus or a minus sign, work it out, and write the answer.',
                  [('blocks', 43, 27), ('marbles', 75, 48), ('meters', 92, 56)])
    b.story2_page('Story problems: plus or minus?', 'Read carefully. Some stories need adding and some need subtracting. Write the sum, work it out, and write the answer.',
                  [('books', 37, 18), ('pieces', 60, 34), ('kites', 29, 26)])
    b.story2_page('More mixed story problems', 'Read carefully. Some stories need adding and some need subtracting. Write the sum, work it out, and write the answer.',
                  [('spaces', 80, 53), ('pages', 48, 47), ('stars', 71, 36)])
    b.pvmachine_page('Mixed machines', 'Each machine has its own rule. Read the rule, then write the number that comes out.',
                     [(25, [14, 36, 48, 59, 67]), (-18, [40, 53, 62, 75, 91]), (37, [22, 45, 18, 56, 39]), (-26, [58, 71, 44, 80, 93])])
    b.color2_page('Color by sum: the house', 'Work out each sum. Find the answer in the key and color the square.',
                  ['.........', '....R....', '...RRR...', '..RRRRR..', '.RRRRRRR.', '..YYYYY..', '..YPYPY..', '..YYYYY..', '..YYNYY..', '..YYNYY..', 'GGGGGGGGG'],
                  {'.': ('blue', 45), 'R': ('red', 62), 'Y': ('yellow', 71), 'P': ('purple', 54), 'N': ('brown', 83), 'G': ('green', 90)}, '+')
    b.color2_page('Color by difference: the sailboat', 'Work out each one. Find the answer in the key and color the square.',
                  ['....N....', '....NR...', '...YNRR..', '..YYNRR..', '.YYYNRRR.', '....N....', '.PPPPPPP.', '..PPPPP..', 'GGGGGGGGG', 'GGGGGGGGG'],
                  {'.': ('blue', 25), 'R': ('red', 36), 'Y': ('yellow', 47), 'P': ('purple', 18), 'N': ('brown', 52), 'G': ('green', 64)}, '-')
    b.path_page('The path of 50', 'Find the way from Start to Finish. Step only on boxes that make 50. Move up, down, left or right.', 50, 4, 5, 9, mx=100)

    # show what you know -------------------------------------------------------------
    b.start('Show what you know', NAVY)
    b.eq_page('Challenge: adding', 'How many can you solve in five minutes? Try again another day and beat your score.',
              [H(p) for p in gen(rng, 24, '+', 'mix')], 4, 6, mx=100, compact=True)
    b.eq_page('Challenge: subtracting', 'How many can you solve in five minutes? Try again another day and beat your score.',
              [H(p) for p in gen(rng, 24, '-', 'mix')], 4, 6, mx=100, compact=True)
    ps = gen(rng, 12, '+', 'mix') + gen(rng, 12, '-', 'mix'); rng.shuffle(ps)
    b.eq_page('Challenge: plus and minus', 'Look at the sign each time. How many can you solve in five minutes?', [H(p) for p in ps], 4, 6, mx=100, compact=True)
    ps = gen(rng, 8, '+', 'mix') + gen(rng, 8, '-', 'mix'); rng.shuffle(ps)
    b.vert_page('Mixed review in columns', 'Look at the sign each time. Some need a swap and some do not. There are no small boxes this time: write small numbers above the sum if they help you.',
                ps, 4, 4, 'mix')
    b.eq_page('Mixed review', 'Read each one carefully. The boxes are in different places.',
              ['46+37=[83]', '82-45=[37]', '[28]+54=82', '70-[32]=38', '65+[27]=92', '[91]-56=35', '39+39=[78]', '100-64=[36]', '57+[43]=100', '[60]-27=33'], 2, 5, mx=100, cap=22)

    # certificate
    c.setFillColor(CREAM); c.rect(0, 0, W, H_, stroke=0, fill=1)
    c.setStrokeColor(NAVY); c.setLineWidth(2.2); c.roundRect(30, 30, W - 60, H_ - 60, 18, stroke=1, fill=0)
    c.setStrokeColor(CORAL); c.setLineWidth(0.9); c.roundRect(40, 40, W - 80, H_ - 80, 12, stroke=1, fill=0)
    for x, y, r, col in [(0.16, 0.86, 10, MUST), (0.84, 0.86, 10, MUST), (0.16, 0.14, 8, TEAL), (0.84, 0.14, 8, CORAL)]:
        b.icon('star', W * x, H_ * y, r * 2, col)
    b.text(W / 2, H_ - 122, 'CERTIFICATE', 'InB', 12, TEAL, 'c')
    b.text(W / 2, H_ - 176, 'I can add and subtract to 100!', 'FrM', 32, INK, 'c', maxw=W - 110)
    ts = W * 0.12; gy = H_ * 0.585; gap = 10; x0 = W / 2 - (5 * ts + 4 * gap) / 2 + ts / 2
    for k, (v, col) in enumerate([(64, TEAL), ('+', NAVY), (36, CORAL), ('=', NAVY), (100, MUST)]):
        cx = x0 + k * (ts + gap)
        if isinstance(v, int): b.tile(cx, gy, ts, v, col, size=ts * (0.5 if v < 100 else 0.40), tcol=WHITE if col != MUST else INK)
        else: b.op(v, cx, gy, ts * 0.36, NAVY)
    y = gy - ts / 2 - 64
    b.text(W / 2, y, 'This certificate goes to', 'FrI', 17, SOFT, 'c'); b.hl(W * 0.24, W * 0.76, y - 54, col=INK, w=1)
    b.text(W / 2, y - 84, 'for adding and subtracting two digit numbers, with and without regrouping.', 'In', 12, INK, 'c', maxw=W - 110)
    b.hl(W * 0.18, W * 0.44, 96, col=INK, w=0.8); b.text(W * 0.31, 80, 'Date', 'InM', 9.5, SOFT, 'c')
    b.hl(W * 0.56, W * 0.82, 96, col=INK, w=0.8); b.text(W * 0.69, 80, 'Signed', 'InM', 9.5, SOFT, 'c')
    c.showPage(); b.n += 1

    # answer key ---------------------------------------------------------------
    b.start('Answer key', NAVY)
    colw = (b.w - 26) / 2; st = {'col': 0, 'y': 0, 'low': []}; bot = M + 22; LP = 12.7          # line pitch of the key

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
            plain = e['kind'] == 'plain'
            items = [a_ if plain else '%d.  %s' % (i + 1, a_) for i, a_ in enumerate(e['data'])]
            lines = []
            for it in items:
                tline = (lines[-1] + '     ' + it) if lines else it
                if not lines or plain or sw(tline, 'In', 10) > colw - 10: lines.append(it)
                else: lines[-1] = tline
            need = 22 + len(lines) * LP + 2; x = room(need); y = st['y']; yy = y - 23
            for ln in lines: yy -= 11; b.text(x + 6, yy, ln, 'In', 10 if not plain else 9.2, INK, maxw=colw - 6); yy -= LP - 11
        b.rbox(x, y - 15, lw_, 17, r=8.5, col=None, fill=TINT); b.text(x + lw_ / 2, y - 10.8, lab_, 'InB', 8.5, INK, 'c')
        b.text(x + lw_ + 8, y - 11, e['title'], 'InM', 10, INK, maxw=colw - lw_ - 8)
        st['y'] -= need + 4; b.hl(x, x + colw, st['y'] + 3, col=HAIR, w=0.6)
    y = min(st['low'] + [st['y']]) if st['col'] == 1 else st['y']
    if y - bot > 106:
        bh = 96; by = bot + 2; b.rbox(M, by, b.w, bh, r=14, col=None, fill=TINT)
        b.icon('star', M + 38, by + bh / 2, 30, MUST); b.icon('star', M + 62, by + bh / 2 + 22, 14, CORAL); b.icon('star', M + 60, by + bh / 2 - 24, 12, TEAL)
        b.text(M + 92, by + bh - 40, 'Well done, number star!', 'FrM', 20, INK)
        b.text(M + 92, by + bh - 62, 'Keep adding and subtracting in real life: prices, pages, points in a game.', 'In', 10.5, SOFT, maxw=b.w - 104)
        b.text(M + 92, by + bh - 80, 'More printables at inkwellandco.gumroad.com', 'InM', 10.5, CORAL)
    elif st['col'] == 1 and st['y'] - bot > 120:
        bh = 100; by = bot + 2; x = M + colw + 26; b.rbox(x, by, colw, bh, r=14, col=None, fill=TINT)
        b.icon('star', x + colw - 24, by + bh - 24, 16, MUST)
        b.text(x + 18, by + bh - 32, 'Well done, number star!', 'FrM', 13.5, INK, maxw=colw - 62)
        b.text(x + 18, by + bh - 54, 'Keep adding and subtracting in real life:', 'In', 10, SOFT, maxw=colw - 30)
        b.text(x + 18, by + bh - 68, 'prices, pages, points in a game.', 'In', 10, SOFT, maxw=colw - 30)
        b.text(x + 18, by + bh - 86, 'More printables at inkwellandco.gumroad.com', 'InM', 9.5, CORAL, maxw=colw - 30)
    b.foot()
    c.save()
    return b


if __name__ == '__main__':
    import os
    os.makedirs(OUT, exist_ok=True); allw = []
    for size, tag, fn in [(letter, 'US Letter', 'Two_Digit_Addition_and_Subtraction_Worksheets_US_Letter.pdf'), (A4, 'A4', 'Two_Digit_Addition_and_Subtraction_Worksheets_A4.pdf')]:
        b = build(OUT + fn, size, tag)
        toc = dict(b.seen); toc['_pages'] = b.n - 1
        WARN[:] = []
        b = build(OUT + fn, size, tag, toc=toc); allw += WARN
        print(tag, 'pages', b.n - 1, 'sections', b.seen)
        json.dump({'key': b.key, 'marks': b.man, 'pages': b.n - 1}, open(OUT + fn.replace('.pdf', '.json'), 'w'))
    for w_ in allw: print('WARN', w_)
    print('WARNINGS', len(allw))
