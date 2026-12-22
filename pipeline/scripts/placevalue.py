# Place Value Worksheets, Tens and Ones to 100: kids worksheet bundle (rotation C).
# Builds US Letter and A4 PDFs into /home/claude/book/out/placevalue/ and a manifest JSON (every equation as shown,
# every rod, cube, dot, object, arrow and grid number as drawn, every answer) that verify_placevalue.py checks.
# Must print WARNINGS 0. Subclasses DBook from division.py (which uses times_tables.py, addsub.py and numbers_1_20.py), so keep all five files.
import sys
sys.dont_write_bytecode = True
import numbers_1_20 as nb
import addsub as ad
import times_tables as tt
import division as dv
from division import *

NAME = nb.NAME = ad.NAME = tt.NAME = dv.NAME = 'Place Value Worksheets: Tens and Ones to 100'
OUT = '/home/claude/book/out/placevalue/'
TENW = ['', 'ten', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety']
TOK6 = [None, '~tens', None, '~ones', '=', None]


def word(n):
    if n <= 20: return WORDS[n]
    if n == 100: return 'one hundred'
    t, o = divmod(n, 10); return TENW[t] + ('-' + WORDS[o] if o else '')


def pval(toks):
    """Value of a side such as [3, '~tens', 4, '~ones'] or [30, '+', 4]."""
    v = 0; sg = 1; i = 0
    while i < len(toks):
        t = toks[i]
        if t == '+': sg = 1
        elif t == '-': sg = -1
        elif isinstance(t, int):
            m = 1
            if i + 1 < len(toks) and toks[i + 1] in ('~tens', '~ten'): m = 10; i += 1
            elif i + 1 < len(toks) and toks[i + 1] == '~ones': i += 1
            v += sg * t * m
        i += 1
    return v


def riddle(spec):
    k = spec[0]; a = spec[1:]
    if k == 'to': s, v = 'I have %d tens and %d ones.' % a, 10 * a[0] + a[1]
    elif k == 'ot': s, v = 'I have %d ones and %d tens.' % a, a[0] + 10 * a[1]
    elif k == 'more': s, v = 'I am %d more than %d.' % a, a[0] + a[1]
    elif k == 'less': s, v = 'I am %d less than %d.' % a, a[1] - a[0]
    elif k == 'dig': s, v = 'My tens digit is %d. My ones digit is %d.' % a, 10 * a[0] + a[1]
    elif k == 'btw': s, v = 'I am between %d and %d. My ones digit is %d.' % (10 * a[0], 10 * a[0] + 10, a[1]), 10 * a[0] + a[1]
    elif k == 'same': s, v = 'I have %d tens. I have the same number of ones.' % a, 11 * a[0]
    elif k == 'tens': s, v = 'I have %d tens and no ones.' % a, 10 * a[0]
    elif k == 'sum': s, v = 'I am between %d and %d. My two digits add up to %d.' % (10 * a[0], 10 * a[0] + 10, a[1]), 10 * a[0] + a[1] - a[0]
    return s + ' What number am I?', v


class PBook(DBook):
    def __init__(self, path, size, tag, toc=None):
        DBook.__init__(self, path, size, tag, toc)
        self.c.setSubject('Printable place value worksheets for kids. For personal use.')
        self.rng = random.Random(2212)

    def arrow(self, x1, x2, y, col):
        c = self.c; c.setStrokeColor(col); c.setLineWidth(1.8); c.setLineCap(1)
        c.line(x1, y, x2, y); c.line(x2, y, x2 - 7, y + 5.5); c.line(x2, y, x2 - 7, y - 5.5); c.setLineCap(0)

    def wb(self, cx, cy, w=50, h=32):
        self.rbox(cx - w / 2, cy - h / 2, w, h, r=8, col=INK, lw=1.1, fill=WHITE)

    # ---------------------------------------------------------------- base ten blocks
    def bwu(self, tens, ones):
        oc = (ones + 4) // 5
        return tens + max(0, tens - 1) * 0.45 + (1.1 if tens and ones else 0) + oc + max(0, oc - 1) * 0.35

    def blocks(self, cx, cy, tens, ones, u, rec=None):
        """Rods (one ten each) and cubes (one each), centred on cx, cy. A rod is 10 u high."""
        c = self.c; x = cx - self.bwu(tens, ones) * u / 2; y0 = cy - 5 * u
        for k in range(tens):
            c.setFillColor(TEAL); c.rect(x, y0, u, 10 * u, stroke=0, fill=1)
            c.setStrokeColor(WHITE); c.setLineWidth(max(0.6, u * 0.10))
            for j in range(1, 10): c.line(x, y0 + j * u, x + u, y0 + j * u)
            if rec is not None: self.mark(rec, 'rod')
            x += u * 1.45
        if tens and ones: x += u * 0.65
        for k in range(ones):
            q, r = divmod(k, 5)
            c.setFillColor(CORAL); c.rect(x + q * u * 1.35, y0 + r * u * 1.32, u, u, stroke=0, fill=1)
            if rec is not None: self.mark(rec, 'unit')

    def blocks_page(self, title, instr, nums, cols=2, rows=3, mode='full'):
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []
        for i, ((x, yt, cw, ch), n) in enumerate(zip(self.grid(top, bot, cols, rows), nums)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5); t, o = divmod(n, 10)
            if mode == 'tens': toks = [None, '~tens', '=', None]; data.append('%d, %d' % (t, n))
            else: toks = list(TOK6); data.append('%d, %d, %d' % (t, o, n))
            esz = min(21, (cw - 36) / self.eqw(toks, 1.0)[1]); ey = yt - ch + 15 + esz * 0.7
            ptop = yt - 14; pbot = ey + esz * 0.95
            u = min(13, (cw - 76) / self.bwu(t, o), (ptop - pbot) / 10.6)
            self.blocks(x + cw / 2 + 8, (ptop + pbot) / 2, t, o, u, i + 1)
            self.eq(x + cw / 2, ey, toks, esz); note.append({'shown': toks})
        self.ans('text', data, note={'t': 'blocks', 'items': note, 'mode': mode})
        self.foot()

    def teen_page(self, title, instr, nums, cols=2, rows=3):
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []
        for i, ((x, yt, cw, ch), n) in enumerate(zip(self.grid(top, bot, cols, rows), nums)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5)
            toks = [10, '+', None, '=', None]; esz = min(24, ch * 0.13); ey = yt - ch + 16 + esz * 0.7
            cell = min(21, (cw - 64) / 10.5, (yt - 40 - ey - esz) / 2)
            self.frames(x + cw / 2 + 6, (yt - 12 + ey + esz * 0.9) / 2 + cell, cell, n, RINGS[i % 5], rec=i + 1, double=True, side=True)
            self.eq(x + cw / 2, ey, toks, esz); data.append('%d, %d' % (n - 10, n)); note.append({'shown': toks})
        self.ans('text', data, note={'t': 'teen', 'items': note})
        self.foot()

    def ring_page(self, title, instr, items, cols=2, rows=2):
        """items: (how many objects, kind, objects in one printed row)."""
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []
        for i, ((x, yt, cw, ch), (n, kind, per)) in enumerate(zip(self.grid(top, bot, cols, rows), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5); col = RINGS[i % 5]; toks = list(TOK6)
            esz = min(21, (cw - 36) / self.eqw(toks, 1.0)[1]); ey = yt - ch + 15 + esz * 0.7
            self.text(x + cw / 2 + 8, yt - 27, 'Ring every group of ten', 'InB', 12, CORAL, 'c')
            nr = len(self.rowsof(n, per)); otop = yt - 40; obot = ey + esz * 0.95
            s = min(28, (cw - 60) / (per * 1.2), (otop - obot) / (nr * 1.2))
            for (px, py) in self.spots(x + cw / 2 + 4, (otop + obot) / 2, n, s, per=per, pitch=1.2): self.icon(kind, px, py, s, col, False, i + 1)
            self.eq(x + cw / 2, ey, toks, esz); data.append('%d, %d, %d' % (n // 10, n % 10, n)); note.append({'shown': toks, 'kind': kind})
        self.ans('text', data, note={'t': 'ring', 'items': note})
        self.foot()

    def tensobj_page(self, title, instr, items):
        """items: (how many, kind). Full strips of ten objects and some loose ones."""
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []
        for i, ((x, yt, cw, ch), (n, kind)) in enumerate(zip(self.grid(top, bot, 2, 2), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5); col = RINGS[i % 5]; toks = list(TOK6); t, o = divmod(n, 10)
            esz = min(21, (cw - 36) / self.eqw(toks, 1.0)[1]); ey = yt - ch + 15 + esz * 0.7
            otop = yt - 34; obot = ey + esz * 0.95; nrows = t + (1 if o else 0)
            s = min(18, (cw - 40) / (10 * 1.12 + 0.6), (otop - obot) / (nrows * 1.5)); rowh = s * 1.5; sw_ = 10 * s * 1.12 + s * 0.6
            cx = x + cw / 2; yy = (otop + obot) / 2 + nrows * rowh / 2
            for r in range(nrows):
                cyr = yy - rowh * (r + 0.5)
                if r < t: self.rbox(cx - sw_ / 2, cyr - s * 0.66, sw_, s * 1.32, r=s * 0.5, col=LINE, lw=1, fill=WHITE)
                for q in range(10 if r < t else o):
                    self.icon(kind, cx - sw_ / 2 + s * 0.3 + s * 1.12 * (q + 0.5), cyr, s, col, False, '%d:%s' % (i + 1, r + 1 if r < t else 'L'))
            self.eq(x + cw / 2, ey, toks, esz); data.append('%d, %d, %d' % (t, o, n)); note.append({'shown': toks, 'kind': kind})
        self.ans('text', data, note={'t': 'tensobj', 'items': note})
        self.foot()

    def drawblocks_page(self, title, instr, nums, rows=3):
        top = self.head(title, instr); top, bot = self.area(top); data = []
        for i, ((x, yt, cw, ch), n) in enumerate(zip(self.grid(top, bot, 2, rows), nums)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5)
            self.tile(x + 64, yt - 36, 42, n, RINGS[i % 5], tcol=WHITE if RINGS[i % 5] != MUST else INK)
            self.text(x + 94, yt - 40, 'Draw lines and dots', 'In', 10.5, SOFT)
            self.rbox(x + 18, yt - ch + 18, cw - 36, ch - 84, r=10, col=LINE, lw=1, dash=(3, 3))
            data.append('lines %d, dots %d' % divmod(n, 10))
        self.ans('text', data, note={'t': 'draw', 'items': list(nums)})
        self.foot()

    # ---------------------------------------------------------------- place value chart, digits
    def pvchart(self, cx, cy, bw, bh, t=None, o=None):
        c = self.c; hh = 17; y1 = cy + (bh + hh) / 2
        for k, (lab, col, v) in enumerate([('Tens', TEAL, t), ('Ones', CORAL, o)]):
            x0 = cx - bw + k * bw
            c.setFillColor(col); c.rect(x0, y1 - hh, bw, hh, stroke=0, fill=1); self.text(x0 + bw / 2, y1 - hh + 5.4, lab, 'InB', 8.6, WHITE, 'c')
            c.setStrokeColor(INK); c.setLineWidth(1.1); c.setFillColor(WHITE); c.rect(x0, y1 - hh - bh, bw, bh, stroke=1, fill=1)
            if v is not None: self.text(x0 + bw / 2, y1 - hh - bh / 2 - bh * 0.2, str(v), 'InB', bh * 0.58, INK, 'c')

    def chart_page(self, title, instr, nums, read=False, cols=2, rows=4):
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []
        for i, ((x, yt, cw, ch), n) in enumerate(zip(self.grid(top, bot, cols, rows), nums)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5); col = RINGS[i % 5]; t, o = divmod(n, 10)
            cy = yt - ch / 2; bh = min(46, ch - 62); bw = 46
            if read:
                self.pvchart(x + cw * 0.38, cy, bw, bh, t, o); self.arrow(x + cw * 0.38 + bw + 12, x + cw * 0.38 + bw + 36, cy - 8, col)
                self.wb(x + cw * 0.38 + bw + 36 + 40, cy - 8, 56, bh); data.append(str(n)); note.append({'tens': t, 'ones': o})
            else:
                self.tile(x + cw * 0.27, cy - 8, min(50, bh + 6), n, col, tcol=WHITE if col != MUST else INK)
                self.arrow(x + cw * 0.27 + 36, x + cw * 0.27 + 60, cy - 8, col); self.pvchart(x + cw * 0.27 + 72 + bw, cy, bw, bh)
                data.append('%d, %d' % (t, o)); note.append({'n': n})
        self.ans('text', data, note={'t': 'chart', 'items': note, 'read': read})
        self.foot()

    def digit_page(self, title, instr, items, cols=3, rows=4):
        """items: (number, 0 for the tens digit or 1 for the ones digit)."""
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []; c = self.c
        for i, ((x, yt, cw, ch), (n, pos)) in enumerate(zip(self.grid(top, bot, cols, rows), items)):
            self.panel(x, yt, cw, ch, pad=4); self.badge(x + 20, yt - 20, i + 1, col=INK, r=8.5); s = str(n); size = min(44, ch * 0.32)
            ws = [sw(d_, 'InB', size) for d_ in s]; x0 = x + cw / 2 - sum(ws) / 2; by = yt - ch * 0.46
            for k, d_ in enumerate(s):
                self.text(x0, by, d_, 'InB', size, CORAL if k == pos else INK)
                if k == pos: c.setStrokeColor(CORAL); c.setLineWidth(2.6); c.setLineCap(1); c.line(x0 + 2, by - 7, x0 + ws[k] - 2, by - 7); c.setLineCap(0)
                x0 += ws[k]
            self.wb(x + cw / 2, yt - ch + 14 + min(17, ch * 0.13), 62, min(34, ch * 0.26))
            data.append(str(int(s[pos]) * (10 if pos == 0 else 1))); note.append({'n': n, 'pos': pos})
        self.ans('text', data, note={'t': 'digit', 'items': note})
        self.foot()

    # ---------------------------------------------------------------- hundred chart
    def hchart_page(self, title, instr, hidden):
        top = self.head(title, instr); top, bot = self.area(top)
        cs = min(self.w / 10, (top - bot - 6) / 10); x0 = self.W / 2 - cs * 5; y0 = top - (top - bot - cs * 10) / 2; shown = []
        for r in range(10):
            for q in range(10):
                v = r * 10 + q + 1
                if v in hidden: self.rbox(x0 + q * cs + 2, y0 - (r + 1) * cs + 2, cs - 4, cs - 4, r=8, col=INK, lw=1.1, fill=WHITE); shown.append(None)
                else:
                    self.rbox(x0 + q * cs + 2, y0 - (r + 1) * cs + 2, cs - 4, cs - 4, r=8, col=None, fill=TINT); shown.append(v)
                    self.text(x0 + q * cs + cs / 2, y0 - (r + 0.5) * cs - cs * 0.12, str(v), 'InM', cs * 0.34, INK, 'c')
        data = []
        for r in range(10):
            ms = [v for v in range(r * 10 + 1, r * 10 + 11) if v in hidden]
            if ms: data.append('Row %d: %s' % (r + 1, ', '.join(str(v) for v in ms)))
        self.ans('plain', data, note={'t': 'hchart', 'shown': shown})
        self.foot()

    def pieces_page(self, title, instr, items):
        """items: (middle number, which cell is printed: u, l, c, r or d). A cross cut out of the hundred chart."""
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []
        for i, ((x, yt, cw, ch), (n, sh)) in enumerate(zip(self.grid(top, bot, 2, 3), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5); col = RINGS[i % 5]
            cs = min(48, (ch - 30) / 3.15); cx = x + cw / 2; cy = yt - ch / 2
            vals = {'u': n - 10, 'l': n - 1, 'c': n, 'r': n + 1, 'd': n + 10}; pos = {'u': (0, 1), 'l': (-1, 0), 'c': (0, 0), 'r': (1, 0), 'd': (0, -1)}
            for k in 'ulcrd':
                bx = cx + pos[k][0] * cs - cs / 2; by = cy + pos[k][1] * cs - cs / 2
                if k == sh:
                    self.rbox(bx + 2, by + 2, cs - 4, cs - 4, r=8, col=None, fill=col)
                    self.text(bx + cs / 2, by + cs / 2 - cs * 0.14, str(vals[k]), 'InB', cs * 0.40, WHITE if col != MUST else INK, 'c')
                else: self.rbox(bx + 2, by + 2, cs - 4, cs - 4, r=8, col=INK, lw=1.1, fill=WHITE)
            data.append(', '.join(str(vals[k]) for k in 'ulcrd' if k != sh)); note.append({'cells': [vals[k] if k == sh else None for k in 'ulcrd']})
        self.ans('text', data, note={'t': 'pieces', 'items': note})
        self.foot()

    def fourways_page(self, title, instr, nums):
        top = self.head(title, instr); top, bot = self.area(top); n_ = len(nums); rh = (top - bot - 26) / n_; data = []
        xs = [self.m + self.w * f for f in (0.14, 0.32, 0.50, 0.68, 0.86)]
        for hx, hd, col in zip(xs, ['10 less', '1 less', 'Number', '1 more', '10 more'], [TEAL, CORAL, INK, CORAL, TEAL]): self.text(hx, top - 15, hd, 'InB', 11, col, 'c')
        for i, n in enumerate(nums):
            yt = top - 26 - rh * i; cy = yt - rh / 2
            if i % 2 == 0: self.rbox(self.m, yt - rh + 2, self.w, rh - 4, r=12, col=None, fill=TINT)
            self.text(self.m + 14, cy - 3.5, str(i + 1), 'InB', 9.5, SOFT, 'c'); bh = min(38, rh - 16)
            for k, hx in enumerate(xs):
                if k == 2: self.tile(hx, cy, bh + 4, n, RINGS[i % 5], tcol=WHITE if RINGS[i % 5] != MUST else INK)
                else: self.wb(hx, cy, 60, bh)
            data.append('%d, %d, %d, %d' % (n - 10, n - 1, n + 1, n + 10))
        self.ans('text', data, note={'t': 'fourways', 'items': list(nums)})
        self.foot()

    def seqs_page(self, title, instr, rows):
        """rows: (start, step, how many, hidden positions). A negative step counts back."""
        top = self.head(title, instr); top, bot = self.area(top); m = self.m; n = len(rows); rh = (top - bot) / n; data = []; note = []
        for i, (st, step, cnt, hid) in enumerate(rows):
            seq = [st + step * k for k in range(cnt)]; yt = top - rh * i; cy = yt - rh / 2 - 9; col = RINGS[i % 5]
            self.rbox(m + 5, yt - rh + 5, self.w - 10, rh - 10, r=14, col=HAIR, lw=1); self.badge(m + 24, yt - 23, i + 1, col=INK, r=8.5)
            lab = ('Count on by %d' if step > 0 else 'Count back by %d') % abs(step); self.text(m + 42, yt - 27, lab, 'InB', 11.5, INK)
            bw = min(42, (self.w - 36) / cnt - 6); stp = bw + 6; x0 = self.W / 2 - (stp * cnt - 6) / 2
            self.hl(x0 + bw / 2, x0 + stp * (cnt - 1) + bw / 2, cy, col=LINE, w=1.6)
            for k, v in enumerate(seq):
                x = x0 + stp * k
                if k in hid: self.rbox(x, cy - bw / 2, bw, bw, r=9, col=INK, lw=1.1, fill=WHITE)
                else:
                    self.rbox(x, cy - bw / 2, bw, bw, r=9, col=None, fill=col)
                    self.text(x + bw / 2, cy - bw * (0.16 if v < 100 else 0.13), str(v), 'InB', bw * (0.46 if v < 100 else 0.36), WHITE if col != MUST else INK, 'c')
            data.append(', '.join(str(seq[k]) for k in sorted(hid))); note.append({'shown': [None if k in hid else v for k, v in enumerate(seq)], 'label': lab})
        self.ans('text', data, note={'t': 'seqs', 'items': note})
        self.foot()

    def countpath_page(self, title, instr, start, step, cols, rows, length):
        """A grid of numbers. Counting on from start in steps makes one path from the top row to the bottom row."""
        top = self.head(title, instr); top, bot = self.area(top); rng = self.rng; D = ((1, 0), (-1, 0), (0, 1), (0, -1))
        while True:
            path = [(rng.randrange(cols), 0)]
            while len(path) < length:
                x, y = path[-1]; nbs = [(x + dx, y + dy) for dx, dy in D]
                nbs = [p for p in nbs if 0 <= p[0] < cols and 0 <= p[1] < rows and p not in path and
                       sum((p[0] + dx, p[1] + dy) in path for dx, dy in D) == 1]
                if not nbs: break
                path.append(rng.choice(nbs))
            if len(path) == length and path[-1][1] == rows - 1: break
        seq = [start + step * k for k in range(length)]; grid = dict(zip(path, seq))
        pool = [v for v in range(max(1, min(seq) - 9), min(100, max(seq) + 9) + 1) if v not in seq]
        pool += [w for w in (int(str(v)[::-1]) for v in seq if v >= 10 and v % 10) if w not in seq and 1 <= w <= 100]
        for y in range(rows):
            for x in range(cols):
                if (x, y) not in grid: grid[(x, y)] = rng.choice(pool)
        cs = min((self.w - 10) / cols, (top - bot - 44) / rows); x0 = self.W / 2 - cs * cols / 2; y0 = top - 22
        for y in range(rows):
            for x in range(cols):
                bx = x0 + x * cs; by = y0 - (y + 1) * cs; st = (x, y) == path[0]; en = (x, y) == path[-1]
                self.rbox(bx + 3, by + 3, cs - 6, cs - 6, r=12, col=CORAL if st else (TEAL if en else LINE), lw=2.4 if st or en else 1, fill=TINT if st or en else None)
                self.text(bx + cs / 2, by + cs / 2 - cs * 0.115, str(grid[(x, y)]), 'InB', cs * 0.32, INK, 'c')
        self.text(x0 + path[0][0] * cs + cs / 2, y0 + 6, 'Start', 'InB', 10.5, CORAL, 'c')
        self.text(x0 + path[-1][0] * cs + cs / 2, y0 - rows * cs - 14, 'Finish', 'InB', 10.5, TEAL, 'c')
        mv = {(1, 0): 'right', (-1, 0): 'left', (0, 1): 'down', (0, -1): 'up'}
        steps = [mv[(q[0] - p[0], q[1] - p[1])] for p, q in zip(path, path[1:])]; h = (len(steps) + 2) // 3
        self.ans('plain', ['From Start go ' + ', '.join(steps[:h]) + ',', ', '.join(steps[h:2 * h]) + ',', ', '.join(steps[2 * h:]) + ' to Finish.'],
                 note={'t': 'cpath', 'grid': [[grid[(x, y)] for x in range(cols)] for y in range(rows)], 'path': [list(p) for p in path], 'start': start, 'step': step})
        self.foot()

    # ---------------------------------------------------------------- compare and order
    def sign_page(self, title, instr, pairs, cols=2, rows=6):
        """pairs: (left, right) as short specs, for example ('34', '43') or ('30+5', '4{tens}2{ones}')."""
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []; c = self.c
        par = [(P(l)[0], P(r)[0]) for l, r in pairs]; cells = self.grid(top, bot, cols, rows); cw, ch = cells[0][2], cells[0][3]
        w1 = max(self.eqw(t, 1.0)[1] for p in par for t in p); size = min(26, (cw / 2 - 62) / w1, ch * 0.36); r = min(16, max(11, size * 0.72))
        for i, ((x, yt, _, _), (tl, tr)) in enumerate(zip(cells, par)):
            self.panel(x, yt, cw, ch, pad=4); self.badge(x + 20, yt - ch / 2, i + 1, col=INK, r=8.5); cx = x + cw / 2 + 14; cy = yt - ch / 2
            wl = self.eqw(tl, size)[1]; self.eq(cx - r - 12 - wl, cy, tl, size, align='l'); self.eq(cx + r + 12, cy, tr, size, align='l')
            c.setStrokeColor(INK); c.setLineWidth(1.2); c.setFillColor(WHITE); c.circle(cx, cy, r, stroke=1, fill=1)
            a, b_ = pval(tl), pval(tr); data.append('<' if a < b_ else ('>' if a > b_ else '=')); note.append([tl, tr])
        self.ans('text', data, note={'t': 'sign', 'items': note})
        self.foot()

    def blockcmp_page(self, title, instr, pairs):
        top = self.head(title, instr); top, bot = self.area(top); n = len(pairs); rh = (top - bot) / n; data = []; c = self.c
        for i, (a, b_) in enumerate(pairs):
            yt = top - rh * i; cxm = self.W / 2
            self.rbox(self.m + 5, yt - rh + 5, self.w - 10, rh - 10, r=14, col=HAIR, lw=1); self.badge(self.m + 24, yt - 24, i + 1, col=INK, r=8.5)
            by = yt - rh / 2; ptop = yt - 14; pbot = yt - rh + 14
            for j, v in enumerate((a, b_)):
                pcx = cxm + (j - 0.5) * self.w * 0.64 - (j - 0.5) * 16; t, o = divmod(v, 10)
                u = min(10.5, (ptop - pbot) / 10.2, self.w * 0.24 / self.bwu(t, o)); self.blocks(pcx, (ptop + pbot) / 2, t, o, u, '%d%s' % (i + 1, 'AB'[j]))
                self.wb(cxm + (j - 0.5) * 100, by, 50, 32)
            c.setStrokeColor(INK); c.setLineWidth(1.2); c.setFillColor(WHITE); c.circle(cxm, by, 15, stroke=1, fill=1)
            data.append('%d %s %d' % (a, '<' if a < b_ else ('>' if a > b_ else '='), b_))
        self.ans('text', data, note={'t': 'blockcmp', 'n': n})
        self.foot()

    def pick_page(self, title, instr, rows):
        top = self.head(title, instr); top, bot = self.area(top); n = len(rows); rh = (top - bot) / n; data = []; c = self.c
        for i, nums in enumerate(rows):
            yt = top - rh * i; cy = yt - rh / 2; r = min(27, rh * 0.36)
            self.rbox(self.m + 5, yt - rh + 5, self.w - 10, rh - 10, r=14, col=HAIR, lw=1); self.badge(self.m + 26, cy, i + 1, col=INK, r=8.5)
            for k, v in enumerate(nums):
                cx = self.m + 50 + (self.w - 64) * (k + 0.5) / len(nums)
                c.setStrokeColor(INK); c.setLineWidth(1.3); c.setFillColor(WHITE); c.circle(cx, cy, r, stroke=1, fill=1); self.text(cx, cy - r * 0.27, str(v), 'InB', r * 0.78, INK, 'c')
            data.append('%d, %d' % (max(nums), min(nums)))
        self.ans('text', data, note={'t': 'pick', 'items': [list(r_) for r_ in rows]})
        self.foot()

    def order2_page(self, title, instr, sets, desc=False):
        top = self.head(title, instr); top, bot = self.area(top); m = self.m; res = []; rh = (top - bot) / len(sets); c = self.c
        for i, st in enumerate(sets):
            yt = top - rh * i; cy = yt - rh / 2; self.badge(m + 10, cy, i + 1, col=INK)
            self.rbox(m + 28, yt - rh + 6, self.w - 28, rh - 12, r=14, col=HAIR, lw=1); bw = min(44, rh - 34); half = (self.w - 28) / 2
            for k, v in enumerate(st):
                col = RINGS[(i + k) % 5]; self.tile(m + 28 + half * (k + 0.5) / len(st) * 0.92 + 10, cy, bw, v, col, tcol=WHITE if col != MUST else INK)
            ax = m + 28 + half * 0.96 + 2; self.arrow(ax, ax + 24, cy, self.ac)
            for k in range(len(st)): self.wb(ax + 40 + (self.W - m - 12 - ax - 40) * (k + 0.5) / len(st), cy, bw, bw)
            res.append(', '.join(str(v) for v in sorted(st, reverse=desc)))
        self.ans('text', res, note={'t': 'order', 'items': [list(s) for s in sets], 'desc': desc})
        self.foot()

    def digits_page(self, title, instr, items):
        """items: two or three digit cards. Two of them make the biggest and the smallest two digit number."""
        top = self.head(title, instr); top, bot = self.area(top); data = []
        for i, ((x, yt, cw, ch), ds) in enumerate(zip(self.grid(top, bot, 2, 4), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5); ts = min(40, ch * 0.30)
            for k, d_ in enumerate(ds):
                col = RINGS[(i + k) % 5]; self.tile(x + cw / 2 + (k - (len(ds) - 1) / 2) * (ts + 10), yt - 16 - ts / 2, ts, d_, col, tcol=WHITE if col != MUST else INK)
            by = yt - ch + 16 + 16
            self.text(x + cw * 0.27, by + 24, 'Biggest', 'InB', 10, SOFT, 'c'); self.wb(x + cw * 0.27, by, 62, 32)
            self.text(x + cw * 0.73, by + 24, 'Smallest', 'InB', 10, SOFT, 'c'); self.wb(x + cw * 0.73, by, 62, 32)
            s = sorted(ds); data.append('%d%d, %d%d' % (s[-1], s[-2], s[0], s[1]))
        self.ans('text', data, note={'t': 'digits', 'items': [list(d_) for d_ in items]})
        self.foot()

    # ---------------------------------------------------------------- number lines
    def between_page(self, title, instr, nums):
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []
        cells = self.grid(top, bot, 2, len(nums) // 2); cw, ch = cells[0][2], cells[0][3]
        for i, ((x, yt, _, _), n) in enumerate(zip(cells, nums)):
            self.panel(x, yt, cw, ch, pad=4); self.badge(x + 20, yt - ch / 2, i + 1, col=INK, r=8.5); toks = [n, '~is between', None, '~and', None]
            self.eq(x + cw / 2 + 10, yt - ch / 2, toks, min(21, (cw - 54) / self.eqw(toks, 1.0)[1], ch * 0.3))
            data.append('%d, %d' % (n // 10 * 10, n // 10 * 10 + 10)); note.append(toks)
        self.ans('text', data, note={'t': 'between', 'items': note})
        self.foot()

    def nearer_page(self, title, instr, nums):
        top = self.head(title, instr); top, bot = self.area(top); data = []; c = self.c
        for i, ((x, yt, cw, ch), n) in enumerate(zip(self.grid(top, bot, 2, 3), nums)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5); lo = n // 10 * 10
            x1 = x + 34; x2 = x + cw - 34; y = yt - ch * 0.46; sp = (x2 - x1) / 10
            c.setStrokeColor(INK); c.setLineWidth(1.4); c.setLineCap(1); c.line(x1 - 6, y, x2 + 6, y)
            for k in range(11):
                big = k in (0, 10); c.setLineWidth(1.4 if big else 1.0); h_ = 7 if big else (5.5 if k == 5 else 4); c.line(x1 + k * sp, y - h_, x1 + k * sp, y + h_)
            c.setLineCap(0)
            self.text(x1, y - 25, str(lo), 'InB', 15, INK, 'c'); self.text(x2, y - 25, str(lo + 10), 'InB', 15, INK, 'c')
            px = x1 + (n - lo) * sp; c.setFillColor(CORAL); c.circle(px, y, 5, stroke=0, fill=1); self.text(px, y + 13, str(n), 'InB', 13, CORAL, 'c')
            self.mark(i + 1, 'point', lo=lo, at=n)
            by = yt - ch + 34; lab = '%d is nearer to' % n; wd = sw(lab, 'InM', 13); tx = x + cw / 2 - (wd + 68) / 2; self.text(tx, by - 4.5, lab, 'InM', 13, INK)
            self.wb(tx + wd + 12 + 28, by, 56, 32)
            data.append(str(lo if n - lo < 5 else lo + 10))
        self.ans('text', data, note={'t': 'nearer', 'n': len(nums)})
        self.foot()

    def linefill_page(self, title, instr, rows):
        """rows: (first number, step, how many ticks, hidden positions)."""
        top = self.head(title, instr); top, bot = self.area(top); n = len(rows); rh = (top - bot) / n; data = []; note = []; c = self.c
        for i, (lo, step, cnt, hid) in enumerate(rows):
            yt = top - rh * i; y = yt - rh * 0.40
            self.rbox(self.m + 5, yt - rh + 5, self.w - 10, rh - 10, r=14, col=HAIR, lw=1); self.badge(self.m + 24, yt - 24, i + 1, col=INK, r=8.5)
            x1 = self.m + 48; x2 = self.W - self.m - 36; sp = (x2 - x1) / (cnt - 1)
            c.setStrokeColor(INK); c.setLineWidth(1.4); c.setLineCap(1); c.line(x1 - 10, y, x2 + 10, y); shown = []
            for k in range(cnt):
                v = lo + step * k; big = v % 10 == 0; c.setStrokeColor(INK); c.setLineWidth(1.4 if big else 1.0); c.setLineCap(1)
                c.line(x1 + k * sp, y - (7 if big else 5), x1 + k * sp, y + (7 if big else 5)); c.setLineCap(0)
                if k in hid: self.wb(x1 + k * sp, y - 27, min(30, sp - 3), 24); shown.append(None)
                else: self.text(x1 + k * sp, y - 31, str(v), 'InB' if big else 'InM', 12 if v < 100 else 10.5, INK, 'c'); shown.append(v)
            data.append(', '.join(str(lo + step * k) for k in sorted(hid))); note.append({'shown': shown})
        self.ans('text', data, note={'t': 'linefill', 'items': note})
        self.foot()

    def arrow_page(self, title, instr, lines):
        """lines: (first number, last number, numbers the arrows point at)."""
        top = self.head(title, instr); top, bot = self.area(top); n = len(lines); rh = (top - bot) / n; data = []; note = []; c = self.c
        for i, (lo, hi, pts) in enumerate(lines):
            yt = top - rh * i; y = yt - rh + 46
            self.rbox(self.m + 5, yt - rh + 5, self.w - 10, rh - 10, r=14, col=HAIR, lw=1); self.badge(self.m + 24, yt - 24, i + 1, col=INK, r=8.5)
            x1 = self.m + 36; x2 = self.W - self.m - 36; sp = (x2 - x1) / (hi - lo)
            c.setStrokeColor(INK); c.setLineWidth(1.4); c.setLineCap(1); c.line(x1 - 10, y, x2 + 10, y)
            for v in range(lo, hi + 1):
                big = v % 10 == 0; mid = v % 5 == 0; c.setLineWidth(1.4 if big else 0.9); h_ = 7.5 if big else (5.5 if mid else 3.5); c.line(x1 + (v - lo) * sp, y - h_, x1 + (v - lo) * sp, y + h_)
                if big: self.text(x1 + (v - lo) * sp, y - 23, str(v), 'InB', 12 if v < 100 else 10.5, INK, 'c')
            c.setLineCap(0); ax = self.m + 52
            for k, v in enumerate(pts):
                L = 'ABC'[k]; col = [CORAL, TEAL, NAVY][k]; px = x1 + (v - lo) * sp
                c.setStrokeColor(col); c.setLineWidth(1.6); c.line(px, y + 30, px, y + 12)
                p = c.beginPath(); p.moveTo(px, y + 7); p.lineTo(px - 4.2, y + 15); p.lineTo(px + 4.2, y + 15); p.close(); c.setFillColor(col); c.drawPath(p, stroke=0, fill=1)
                self.badge(px, y + 39, L, col=col, r=9); self.mark(i + 1, 'arrow', letter=L, at=v, lo=lo, hi=hi)
                self.badge(ax, yt - 24, L, col=col, r=9); self.wb(ax + 42, yt - 24, 48, 26); ax += 96
            data.append(', '.join('%s %d' % ('ABC'[k], v) for k, v in enumerate(pts))); note.append({'lo': lo, 'hi': hi})
        self.ans('text', data, note={'t': 'arrows', 'items': note})
        self.foot()

    # ---------------------------------------------------------------- riddles, words, stories, machines
    def riddle_page(self, title, instr, specs):
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []
        for i, ((x, yt, cw, ch), sp) in enumerate(zip(self.grid(top, bot, 2, len(specs) // 2), specs)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5); txt, v = riddle(sp)
            self.para(x + 42, yt - 26, cw - 60, txt, 'InM', 12.5, 17.5, INK)
            self.text(x + cw - 96, yt - ch + 27, 'I am', 'InB', 10.5, SOFT, 'r'); self.wb(x + cw - 54, yt - ch + 31, 60, 30)
            data.append(str(v)); note.append(txt)
        self.ans('text', data, note={'t': 'riddle', 'items': note})
        self.foot()

    def wordsnum_page(self, title, instr, nums, rows=6):
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []
        for i, ((x, yt, cw, ch), n) in enumerate(zip(self.grid(top, bot, 2, rows), nums)):
            self.panel(x, yt, cw, ch, pad=4); self.badge(x + 20, yt - ch / 2, i + 1, col=INK, r=8.5); cy = yt - ch / 2; pw = cw - 128
            self.rbox(x + 40, cy - 17, pw, 34, r=17, col=None, fill=TINT); self.text(x + 40 + pw / 2, cy - 5, word(n), 'InM', 14.5, INK, 'c', maxw=pw - 14)
            self.wb(x + cw - 46, cy, 58, min(36, ch - 22)); data.append(str(n)); note.append(word(n))
        self.ans('text', data, note={'t': 'words', 'items': note})
        self.foot()

    def pvstory_page(self, title, instr, stories):
        """stories: ('make', container, tens, ones, kind, picture or not) or ('pack', container, how many, kind)."""
        top = self.head(title, instr); top, bot = self.area(top); n = len(stories); rh = (top - bot) / n; data = []; note = []
        for i, st in enumerate(stories):
            yt = top - rh * i; x = self.m; mode, cont = st[0], st[1]; cp = CONT[cont]
            self.rbox(x + 5, yt - rh + 5, self.w - 10, rh - 10, r=14, col=HAIR, lw=1); self.badge(x + 24, yt - 24, i + 1, col=INK, r=8.5)
            tw = self.w * 0.47; px = x + 46 + tw + 14; pw = self.W - self.m - 18 - px
            self.rbox(px, yt - rh + 14, pw, rh - 28, r=10, col=None, fill=TINT)
            if mode == 'make':
                t, o, kind, pic = st[2:]; pl = PLURAL[kind]
                txt = 'There are %d %s with 10 %s in each %s, and %d more %s. How many %s are there in all?' % (t, cp, pl, cont, o, pl, pl)
                self.para(x + 46, yt - 30, tw, txt, 'InM', 13, 19, INK)
                self.eq(x + 46, yt - rh + 54, [None, '+', None, '=', None], 18, align='l')
                self.text(x + 46, yt - rh + 21, 'Answer', 'InB', 10.5, SOFT); self.rbox(x + 92, yt - rh + 12, 38, 25, r=6, col=INK, lw=1, fill=WHITE)
                self.text(x + 138, yt - rh + 21, pl, 'InM', 12, INK)
                if pic:
                    col = CORAL if kind == 'apple' else RINGS[(i + 1) % 5]; lh = 26
                    self.pots(px + 6, yt - rh + 20 + lh, pw - 12, rh - 40 - lh, t, 10, kind, i + 1, col)
                    for q in range(o): self.icon(kind, px + pw / 2 + (q - (o - 1) / 2) * 21, yt - rh + 31, 17, col, False, '%d:L' % (i + 1))
                else: self.text(px + pw / 2, yt - 34, 'Draw tens and ones here', 'In', 10, SOFT, 'c')
                data.append('%d + %d = %d %s' % (10 * t, o, 10 * t + o, pl)); note.append({'text': txt, 'mode': mode, 'kind': kind, 'cont': cont, 'pic': pic})
            else:
                v, kind = st[2:]; pl = PLURAL[kind]
                txt = 'There are %d %s. They are packed into %s of 10. How many full %s are there, and how many %s are left over?' % (v, pl, cp, cp, pl)
                self.para(x + 46, yt - 30, tw, txt, 'InM', 13, 19, INK); by = yt - rh + 26
                self.rbox(x + 46, by - 13, 38, 26, r=6, col=INK, lw=1, fill=WHITE); wd = self.text(x + 92, by - 4, 'full ' + cp, 'InM', 12, INK)
                self.rbox(x + 104 + wd, by - 13, 38, 26, r=6, col=INK, lw=1, fill=WHITE); self.text(x + 150 + wd, by - 4, 'left over', 'InM', 12, INK, maxw=tw - 104 - wd)
                self.text(px + pw / 2, yt - 34, 'Draw tens and ones here', 'In', 10, SOFT, 'c')
                data.append('%d full %s, %d left over' % (v // 10, cp, v % 10)); note.append({'text': txt, 'mode': mode, 'kind': kind, 'cont': cont, 'pic': False})
        self.ans('text', data, note={'t': 'pvstory', 'items': note})
        self.foot()

    def pvmachine_page(self, title, instr, machines):
        """machines: (change, inputs). The change is +10, -10, +1 or -1 and so on."""
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []; c = self.c
        for i, ((x, yt, cw, ch), (k, ins)) in enumerate(zip(self.grid(top, bot, 2, 2), machines)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5); col = RINGS[i % 5]
            lab = ('Add %d' if k > 0 else 'Take away %d') % abs(k); lw_ = sw(lab, 'InB', 15) + 36; cx = x + cw / 2
            self.rbox(cx - lw_ / 2, yt - 52, lw_, 30, r=15, col=None, fill=col); self.text(cx, yt - 42, lab, 'InB', 15, WHITE if col != MUST else INK, 'c')
            tw = min(cw - 70, 190); rh = min(40, (ch - 104) / (len(ins) + 1)); ty = yt - 66; x0 = cx - tw / 2
            self.text(x0 + tw * 0.25, ty - rh * 0.62, 'In', 'InB', 11.5, SOFT, 'c'); self.text(x0 + tw * 0.75, ty - rh * 0.62, 'Out', 'InB', 11.5, SOFT, 'c')
            for j, v in enumerate(ins):
                y = ty - rh * (j + 1)
                self.rbox(x0, y - rh + 3, tw * 0.5 - 14, rh - 6, r=8, col=None, fill=TINT); self.text(x0 + tw * 0.25 - 7, y - rh / 2 - 6.5, str(v), 'InB', 18, INK, 'c')
                self.arrow(cx - 8, cx + 6, y - rh / 2, col)
                self.rbox(x0 + tw * 0.5 + 14, y - rh + 3, tw * 0.5 - 14, rh - 6, r=8, col=INK, lw=1, fill=WHITE)
            data.append(', '.join(str(v + k) for v in ins)); note.append({'rule': lab, 'in': list(ins)})
        self.ans('text', data, note={'t': 'pvmachine', 'items': note})
        self.foot()

    def colortens_page(self, title, instr, pic, key, mode='tens'):
        """pic: rows of letters. key: letter gives (colour name, digit). mode tens: the cell number has that tens digit.
        mode ones: it has that ones digit. mode calc: the cell is a ten more or ten less sum whose answer has that tens digit."""
        top = self.head(title, instr); top, bot = self.area(top); rows = len(pic); cols = len(pic[0]); c = self.c; rng = self.rng
        chips = sorted((d_, nm) for L, (nm, d_) in key.items()); cwd = self.w / len(chips)
        for k, (d_, nm) in enumerate(chips):
            cx = self.m + cwd * (k + 0.5); lab = '%d %s  %s' % (d_, 'ones' if mode == 'ones' else 'tens', nm); wd = sw(lab, 'InB', 10.5) + 18
            self.rbox(cx - wd / 2, top - 30, wd, 26, r=13, col=None, fill=CRAY[nm]); self.text(cx, top - 21.3, lab, 'InB', 10.5, WHITE if nm != 'yellow' else INK, 'c', maxw=cwd - 8)
        top -= 42
        cs = min(self.w / cols, (top - bot) / rows); x0 = self.W / 2 - cs * cols / 2; y0 = top - (top - bot - cs * rows) / 2; cells = []
        for r in range(rows):
            row = []
            for q in range(cols):
                nm, d_ = key[pic[r][q]]; cxx = x0 + q * cs + cs / 2; cyy = y0 - (r + 0.5) * cs
                c.setStrokeColor(SOFT); c.setLineWidth(0.8); c.setFillColor(WHITE); c.rect(x0 + q * cs, y0 - (r + 1) * cs, cs, cs, stroke=1, fill=1)
                if mode == 'ones': s = str(rng.randint(1, 9) * 10 + d_)
                elif mode == 'tens': s = str(d_ * 10 + rng.randint(0, 9))
                else:
                    v = d_ * 10 + rng.randint(0, 9); up = rng.random() < 0.5
                    if v + 10 > 99: up = True
                    if v - 10 < 1: up = False
                    s = '%d+10' % (v - 10) if up else '%d-10' % (v + 10)
                if mode == 'calc': self.eq(cxx, cyy, P(s)[0], cs * 0.215)
                else: self.text(cxx, cyy - cs * 0.125, s, 'InB', cs * 0.36, INK, 'c')
                row.append({'e': s, 'col': nm})
            cells.append(row)
        c.setStrokeColor(INK); c.setLineWidth(1.6); c.rect(x0, y0 - rows * cs, cs * cols, cs * rows, stroke=1, fill=0)
        self.key.append({'page': self.n, 'title': title, 'kind': 'grid', 'data': [''.join(r) for r in pic],
                         'note': {'t': 'ctens', 'cells': cells, 'key': {str(d_): nm for d_, nm in chips}, 'pal': {L: nm for L, (nm, _) in key.items()}, 'mode': mode}})
        self.foot()

    def tracker_page(self):
        top = self.head('My place value tracker', 'Color a star each time: when you have learned a skill, when you have practiced it, and when you know it well.', name=True)
        top, bot = self.area(top); m = self.m; rh = (top - bot - 26) / 10
        heads = ['I learned it', 'I practiced it', 'I know it well']; xs = [m + self.w * f for f in (0.47, 0.63, 0.79)]
        for hx, hd in zip(xs, heads): self.text(hx, top - 14, hd, 'InB', 10.5, SOFT, 'c')
        self.text(self.W - m - 8, top - 14, 'Date', 'InB', 10.5, SOFT, 'r')
        skills = ['Ten and some more', 'Counting in tens', 'Tens and ones', 'What a digit is worth', 'Expanded form', 'The hundred chart',
                  '10 more and 10 less', 'Comparing numbers', 'Ordering numbers', 'Number lines']
        for i, sk in enumerate(skills):
            yt = top - 26 - rh * i; cy = yt - rh / 2; col = RINGS[i % 5]
            if i % 2 == 0: self.rbox(m, yt - rh + 2, self.w, rh - 4, r=12, col=None, fill=TINT)
            self.badge(m + 24, cy, i + 1, col=col, r=11); self.text(m + 46, cy - 4.5, sk, 'InB', 13, INK, maxw=self.w * 0.38 - 50)
            for hx in xs: self.icon('star', hx, cy + 1, min(30, rh * 0.62), MUST, True)
            self.hl(self.W - m - 74, self.W - m - 10, cy - 8, col=INK, w=0.8)
        self.foot()


# ------------------------------------------------------------------ lead boxes (worked examples)
def lead_teen(b, x, y, w, h):
    cell = 17; b.frames(x + 24 + 5.25 * cell, y + h / 2 + cell, cell, 13, CORAL, None, double=True, side=True)
    tx = x + w * 0.52
    b.eq(tx, y + h - 34, [10, '+', 3, '=', 13], 26, align='l')
    b.text(tx, y + 44, '13 is one full ten and 3 more ones.', 'InB', 12, INK, maxw=w * 0.48 - 12)
    b.text(tx, y + 26, 'The 1 in 13 stands for the ten.', 'In', 11, SOFT, maxw=w * 0.48 - 12)
    b.text(tx, y + 11, 'The 3 stands for the ones.', 'In', 11, SOFT, maxw=w * 0.48 - 12)


def lead_tens(b, x, y, w, h):
    u = (h - 30) / 10; b.blocks(x + w * 0.22, y + h / 2, 3, 4, u)
    tx = x + w * 0.46
    b.eq(tx, y + h - 36, [3, '~tens', 4, '~ones', '=', 34], 24, align='l')
    b.text(tx, y + 62, 'Each long rod is one ten.', 'InB', 12, INK, maxw=w * 0.54 - 12)
    b.text(tx, y + 44, 'Each small cube is one.', 'InB', 12, INK, maxw=w * 0.54 - 12)
    b.text(tx, y + 24, 'Count the tens first, then the ones.', 'In', 11, SOFT, maxw=w * 0.54 - 12)
    b.text(tx, y + 9, 'The tens go on the left when you write the number.', 'In', 11, SOFT, maxw=w * 0.54 - 12)


def lead_draw(b, x, y, w, h):
    c = b.c; b.tile(x + 44, y + h / 2, 44, 23, NAVY); b.arrow(x + 78, x + 102, y + h / 2, CORAL)
    bx = x + 116; b.rbox(bx, y + 14, 132, h - 28, r=10, col=LINE, lw=1, fill=WHITE)
    c.setStrokeColor(INK); c.setLineWidth(2.4); c.setLineCap(1)
    for k in range(2): c.line(bx + 26 + k * 18, y + 26, bx + 26 + k * 18, y + h - 26)
    c.setLineCap(0); c.setFillColor(INK)
    for k in range(3): c.circle(bx + 72 + k * 17, y + 32, 4.2, stroke=0, fill=1)
    tx = x + 272
    b.text(tx, y + h - 32, 'A line stands for one ten.', 'InB', 12, INK, maxw=w - 284)
    b.text(tx, y + h - 50, 'A dot stands for one.', 'InB', 12, INK, maxw=w - 284)
    b.text(tx, y + 20, '23 is 2 lines and 3 dots.', 'In', 11.5, SOFT, maxw=w - 284)


def lead_expand(b, x, y, w, h):
    b.eq(x + 30, y + h / 2, [34, '=', 30, '+', 4], 30, align='l')
    tx = x + w * 0.48
    b.text(tx, y + h - 30, 'The 3 is in the tens place. It is worth 30.', 'InB', 11.5, TEAL, maxw=w * 0.52 - 12)
    b.text(tx, y + h - 50, 'The 4 is in the ones place. It is worth 4.', 'InB', 11.5, CORAL, maxw=w * 0.52 - 12)
    b.text(tx, y + 16, 'Tens plus ones is called expanded form.', 'In', 11, SOFT, maxw=w * 0.52 - 12)


def lead_regroup(b, x, y, w, h):
    u = (h - 34) / 10; b.blocks(x + w * 0.13, y + h / 2, 3, 4, u); b.arrow(x + w * 0.245, x + w * 0.285, y + h / 2, CORAL); b.blocks(x + w * 0.40, y + h / 2, 2, 14, u)
    tx = x + w * 0.55
    b.eq(tx, y + h - 30, [3, '~tens', 4, '~ones'], 19, align='l')
    b.eq(tx, y + h - 60, ['=', 2, '~tens', 14, '~ones'], 19, align='l')
    b.text(tx, y + 38, 'Swap one ten for ten ones.', 'InB', 11.5, INK, maxw=w * 0.45 - 12)
    b.text(tx, y + 21, 'The number is still 34.', 'In', 11, SOFT, maxw=w * 0.45 - 12)


def lead_cmp(b, x, y, w, h):
    for k, (a, s, c_, say) in enumerate([(34, '<', 43, '34 is less than 43'), (52, '>', 25, '52 is greater than 25')]):
        cx = x + w * (0.25 + 0.5 * k)
        b.text(cx - 30, y + h - 42, str(a), 'InB', 26, INK, 'r'); b.text(cx, y + h - 42, s, 'InB', 26, CORAL, 'c'); b.text(cx + 30, y + h - 42, str(c_), 'InB', 26, INK)
        b.text(cx, y + h - 62, say, 'InM', 11.5, SOFT, 'c')
    b.text(x + w / 2, y + 30, 'Look at the tens first. If the tens are the same, look at the ones.', 'InB', 11.5, INK, 'c', maxw=w - 24)
    b.text(x + w / 2, y + 12, 'The open side of the sign always faces the bigger number.', 'In', 11, SOFT, 'c', maxw=w - 24)


def build(path, size, tag, toc=None):
    b = PBook(path, size, tag, toc); c = b.c; W, H, M = b.W, b.H, b.m; rng = b.rng
    toc = toc or {}
    E = lambda n: '%d+%d=[%d]' % (n // 10 * 10, n % 10, n)

    # 1 cover ------------------------------------------------------------
    c.setFillColor(CREAM); c.rect(0, 0, W, H, stroke=0, fill=1)
    b.text(W / 2, H - 128, 'PRINTABLE WORKSHEETS', 'InB', 11, TEAL, 'c')
    b.text(W / 2, H - 186, 'Place Value', 'FrM', 58, INK, 'c')
    b.text(W / 2, H - 238, 'Tens and Ones to 100', 'FrM', 40, INK, 'c', maxw=W - 80)
    b.text(W / 2, H - 278, 'See it, build it, write it', 'FrI', 24, CORAL, 'c')
    ts = W * 0.125; gy = H * 0.47; gap = 10; x0 = W / 2 - (5 * ts + 4 * gap) / 2 + ts / 2
    for k, (v, col) in enumerate([(30, TEAL), ('+', NAVY), (4, CORAL), ('=', NAVY), (34, MUST)]):
        cx = x0 + k * (ts + gap)
        if isinstance(v, int): b.tile(cx, gy, ts, v, col, tcol=WHITE if col != MUST else INK)
        else: b.op(v, cx, gy, ts * 0.36, NAVY)
    b.blocks(W / 2, H * 0.285, 3, 4, 11.5)
    for kind, x, y, s, col in [('star', 0.11, 0.915, 28, MUST), ('kite', 0.89, 0.905, 44, TEAL), ('star', 0.20, 0.60, 14, CORAL), ('star', 0.80, 0.61, 12, TEAL),
                               ('balloon', 0.14, 0.30, 44, CORAL), ('flower', 0.86, 0.295, 34, SAGE), ('star', 0.235, 0.215, 14, NAVY), ('star', 0.775, 0.225, 14, MUST)]:
        b.icon(kind, W * x, H * y, s, col)
    labs = ['Ages 6 to 8', '%d pages' % toc.get('_pages', 0), 'Answer key inside']; ws = [sw(s, 'InB', 11) + 30 for s in labs]; x = W / 2 - (sum(ws) + 20) / 2; cy_ = H * 0.145
    for s, w_, col in zip(labs, ws, [TEAL, NAVY, CORAL]):
        b.rbox(x, cy_ - 8, w_, 27, r=13.5, col=None, fill=col); b.text(x + w_ / 2, cy_ + 1.5, s, 'InB', 11, WHITE, 'c'); x += w_ + 10
    b.text(W / 2, 52, 'Inkwell and Co', 'FrM', 13, INK, 'c')
    c.showPage(); b.n += 1

    # 2 for the grown ups, 3 tracker ---------------------------------------
    b.start('Start here', NAVY)
    top = b.head('For the grown ups', 'A quick guide to getting the most out of these pages.', name=False)
    y = top - 6; colw = b.w * 0.54
    tips = [('Go in order.', 'The pages move from teen numbers to counting in tens, then to tens and ones, expanded form, the hundred chart, comparing and number lines. Each step leans on the one before.'),
            ('Build real numbers.', 'Bundle ten straws, sticks or pencils with a rubber band. Loose ones stay loose. Let your child build 34 before writing it.'),
            ('Say it two ways.', 'Read 47 as "forty-seven" and as "4 tens and 7 ones".'),
            ('Tens come first.', 'To compare two numbers, look at the tens. Only look at the ones if the tens are the same.'),
            ('Short and often.', 'One or two pages a day is plenty. Color a star on the tracker on page 3 for each skill.'),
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
    for it, dot, gap_ in [('A pencil and an eraser', 1, 22), ('Crayons: red, blue, yellow,', 1, 17), ('green, purple and brown', 0, 22), ('Sticks or straws to bundle', 1, 17), ('in tens (optional)', 0, 22)]:
        if dot: c.setFillColor(CORAL); c.circle(x + 22, ty + 3.5, 2.6, stroke=0, fill=1)
        b.text(x + 34, ty, it, 'In', 11.5, INK, maxw=wd - 50); ty -= gap_
    if ty < M + 34: WARN.append('grown ups side panel runs out of room %s' % tag)
    b.foot()
    b.tracker_page()

    # ten and some more -----------------------------------------------------------
    b.start('Ten and some more', CORAL)
    b._lead = (118, lead_teen)
    b.teen_page('A full ten and some more', 'Look at the example. The first frame is full: that is one ten. Count the dots in the second frame. Write how many more, then the whole number.',
                [12, 15, 11, 17], 2, 2)
    b.teen_page('Teen numbers on ten frames', 'One frame is full, so there is one ten. Count the extra dots. Write how many more, then the whole number.', [14, 18, 13, 16, 19, 20])
    b.blocks_page('Teen numbers with blocks', 'The long rod is one ten. The small cubes are ones. Write how many tens, how many ones, and the number they make.', [13, 16, 11, 18, 15, 19])
    b.ring_page('Ring ten', 'Draw a ring around ten objects. That is one ten. Count the ones that are left outside the ring. Write the tens, the ones and the number.',
                [(14, 'star', 5), (12, 'apple', 4), (17, 'balloon', 6), (19, 'leaf', 5)])
    b.eq_page('Ten plus some ones', 'A teen number is ten and some more. Write the missing number in each box.',
              ['10+3=[13]', '10+7=[17]', '10+[5]=15', '[10]+8=18', '10+1=[11]', '10+9=[19]', '10+[2]=12', '10+6=[16]', '[10]+4=14', '10+[10]=20', '14=10+[4]', '19=[10]+9'], 3, 4, mx=20, cap=24)

    # counting in tens -------------------------------------------------------------
    b.start('Counting in tens', TEAL)
    b.blocks_page('Count the tens', 'Each rod is one ten. Count the rods: ten, twenty, thirty and so on. Write how many tens there are and the number they make.', [30, 50, 20, 70, 40, 60], mode='tens')
    b.blocks_page('More tens to count', 'Count the rods in tens. Write how many tens there are and the number they make. Ten tens make one hundred.', [80, 10, 90, 60, 100, 70], mode='tens')
    b.seqs_page('Count in tens', 'Count on or count back in tens. Write the missing numbers.',
                [(10, 10, 10, {3, 4, 6, 8}), (100, -10, 10, {2, 3, 5, 8}), (20, 10, 8, {1, 2, 5, 7}), (90, -10, 8, {1, 4, 5, 7}), (10, 10, 10, {1, 2, 4, 5, 7, 9})])
    b.eq_page('How many tens?', 'Write the missing number. 4 tens is the same as 40, and 40 is the same as 4 tens.',
              ['3{tens}=[30]', '5{tens}=[50]', '[2]{tens}=20', '8{tens}=[80]', '[6]{tens}=60', '9{tens}=[90]', '[4]{tens}=40', '7{tens}=[70]',
               '[1]{ten}=10', '10{tens}=[100]', '[5]{tens}=50', '[9]{tens}=90'], 3, 4, mx=100, cap=24)
    b.wordsnum_page('Tens in words', 'Read each number word. Write the number in the box.', [20, 50, 30, 80, 10, 60, 40, 90, 70, 100], rows=5)

    # tens and ones ------------------------------------------------------------------
    b.start('Tens and ones', MUST)
    b._lead = (150, lead_tens)
    b.blocks_page('Tens and ones', 'Look at the example. Then count the rods and the cubes. Write how many tens, how many ones, and the number they make.', [23, 32, 25, 41], 2, 2)
    b.blocks_page('Count the blocks', 'Count the tens first, then the ones. Write the tens, the ones and the number.', [36, 27, 44, 52, 38, 45])
    b.blocks_page('Bigger numbers', 'There are more tens now. Count carefully. Write the tens, the ones and the number.', [63, 58, 76, 84, 69, 97])
    b.blocks_page('Look closely', 'Some of these have no ones, and one has no tens. If there are none, write 0 in the box.', [40, 7, 61, 16, 70, 81])
    b.tensobj_page('Tens and ones in real things', 'Each strip holds ten things. Count the full strips, then the loose ones. Write the tens, the ones and the number.',
                   [(24, 'apple'), (32, 'star'), (45, 'ball'), (53, 'heart')])
    b._lead = (104, lead_draw)
    b.drawblocks_page('Draw the number', 'Look at the example. Draw a line for every ten and a dot for every one to show each number.', [14, 21, 32, 26], rows=2)
    b.drawblocks_page('Draw bigger numbers', 'Draw a line for every ten and a dot for every one to show each number.', [35, 43, 50, 62, 58, 71])
    b.chart_page('The place value chart', 'Every digit has a place. Write the tens digit under Tens and the ones digit under Ones.', [47, 29, 63, 85, 30, 54, 91, 18])
    b.chart_page('Read the chart', 'The chart shows the tens and the ones. Write the number they make.', [52, 38, 74, 16, 90, 67, 45, 83], read=True)
    b.eq_page('From tens and ones to a number', 'Write the number that the tens and ones make.',
              ['4{tens}7{ones}=[47]', '2{tens}5{ones}=[25]', '6{tens}1{ones}=[61]', '3{tens}9{ones}=[39]', '8{tens}2{ones}=[82]', '5{tens}0{ones}=[50]',
               '1{ten}6{ones}=[16]', '7{tens}4{ones}=[74]', '9{tens}8{ones}=[98]', '0{tens}6{ones}=[6]', '5{tens}5{ones}=[55]', '6{tens}3{ones}=[63]'], 2, 6, mx=100, cap=22)
    b.eq_page('From a number to tens and ones', 'Write how many tens and how many ones are in each number. Write one digit in each box.',
              ['35=[3]{tens}[5]{ones}', '62=[6]{tens}[2]{ones}', '48=[4]{tens}[8]{ones}', '91=[9]{tens}[1]{ones}', '27=[2]{tens}[7]{ones}', '70=[7]{tens}[0]{ones}',
               '56=[5]{tens}[6]{ones}', '13=[1]{tens}[3]{ones}', '84=[8]{tens}[4]{ones}', '99=[9]{tens}[9]{ones}', '40=[4]{tens}[0]{ones}', '73=[7]{tens}[3]{ones}'], 2, 6, mx=100, cap=22)
    b.digit_page('What is the digit worth?', 'One digit in each number is underlined. Write what it is worth. In 47 the 4 is worth 40, and the 7 is worth 7.',
                 [(35, 0), (62, 1), (48, 0), (71, 0), (29, 1), (86, 0), (53, 1), (94, 0), (17, 0), (60, 0), (38, 1), (75, 0)])

    # expanded form ------------------------------------------------------------------
    b.start('Expanded form', NAVY)
    b._lead = (96, lead_expand)
    b.eq_page('Tens plus ones', 'Look at the example. Add the tens and the ones to make the number.',
              [E(n) for n in (23, 45, 61, 38, 72, 56, 94, 17, 83, 69, 41, 28)], 3, 4, mx=100, cap=24)
    b.eq_page('Break the number apart', 'Write each number as tens plus ones. The tens go in the first box and the ones in the second box.',
              ['47=[40]+[7]', '25=[20]+[5]', '63=[60]+[3]', '81=[80]+[1]', '39=[30]+[9]', '52=[50]+[2]', '76=[70]+[6]', '18=[10]+[8]', '94=[90]+[4]', '68=[60]+[8]'], 2, 5, mx=100, cap=24)
    b.eq_page('Find the missing part', 'One part of each number is missing. Is it the tens or the ones? Write it in the box.',
              ['50+[3]=53', '[60]+8=68', '30+[7]=37', '[20]+4=24', '90+[1]=91', '[40]+6=46', '70+[9]=79', '[80]+5=85',
               '42=40+[2]', '67=[60]+7', '15=[10]+5', '99=90+[9]', '[30]+3=33', '20+[8]=28', '[70]+2=72', '51=[50]+1'], 4, 4, mx=100, cap=24)
    b.bond_page('Number bonds with tens and ones', 'The top number is split into tens and ones. One number is missing in each bond. Write it in the empty circle.',
                [(34, 30, 4, 0), (57, 50, 7, 2), (62, 60, 2, 1), (45, 40, 5, 0), (78, 70, 8, 1), (29, 20, 9, 2), (86, 80, 6, 0), (93, 90, 3, 2), (71, 70, 1, 1)], mx=100)
    b.tf_page('Is it true?', 'Add the tens and the ones. Color Yes if the sum is right. Color No if it is not.',
              ['60+3=63', '20+9=92', '40+5=45', '70+1=17', '30+8=38', '50+6=65', '80+4=84', '10+7=17', '90+2=29', '60+6=66'], mx=100)
    b._lead = (140, lead_regroup)
    b.eq_page('Another way to make it', 'Look at the example. A ten can be swapped for ten ones. Write the number that each set of tens and ones makes.',
              ['2{tens}14{ones}=[34]', '3{tens}12{ones}=[42]', '1{ten}15{ones}=[25]', '4{tens}11{ones}=[51]', '5{tens}13{ones}=[63]', '2{tens}18{ones}=[38]',
               '6{tens}10{ones}=[70]', '3{tens}16{ones}=[46]'], 2, 4, mx=100, cap=22)

    # the hundred chart --------------------------------------------------------------
    b.start('The hundred chart', SAGE)
    hid = set(rng.sample(range(2, 100), 30))
    b.hchart_page('Fill in the hundred chart', 'Some numbers are missing. Count along each row and write them in. Every row ends with a full ten.', hid)
    keep = set(range(1, 101, 11)) | {10, 5, 46, 50, 91, 100, 37, 73, 28, 82, 64, 19}
    hid = set(rng.sample([v for v in range(1, 101) if v not in keep], 56))
    b.hchart_page('Almost empty', 'Only a few numbers are left. Use them to work out all the others. Going down one row is always 10 more.', hid)
    b.pieces_page('Pieces of the hundred chart', 'Each cross is cut out of a hundred chart. Left is 1 less and right is 1 more. Up is 10 less and down is 10 more. Write the missing numbers.',
                  [(34, 'c'), (57, 'c'), (22, 'c'), (68, 'u'), (45, 'l'), (83, 'd')])
    b.fourways_page('One more, one less, ten more, ten less', 'Start from the number in the middle of each row. Write the numbers that are 10 less, 1 less, 1 more and 10 more.', [25, 42, 67, 38, 51, 74, 89, 16])
    b.eq_page('Ten more and ten less', 'Adding 10 makes the tens digit go up by one. Taking away 10 makes it go down by one. The ones digit stays the same.',
              ['34+10=[44]', '56-10=[46]', '27+10=[37]', '83-10=[73]', '61+10=[71]', '45-10=[35]', '18+10=[28]', '72-10=[62]',
               '49+10=[59]', '90-10=[80]', '5+10=[15]', '38-10=[28]', '80+10=[90]', '19-10=[9]', '66+10=[76]', '100-10=[90]'], 4, 4, mx=100, cap=22)
    b.eq_page('One more, one less, ten more, ten less', 'Look at the sign and at the number that is added or taken away. Is it 1 or 10?',
              ['39+1=[40]', '39+10=[49]', '50-1=[49]', '50-10=[40]', '67+1=[68]', '67-10=[57]', '80-1=[79]', '21+10=[31]',
               '99+1=[100]', '74-1=[73]', '15+10=[25]', '60-10=[50]', '29+1=[30]', '43-10=[33]', '88+10=[98]', '70-1=[69]'], 4, 4, mx=100, cap=22)
    b.seqs_page('Count on past the tens', 'Count on in ones. Take care when you pass a ten. Write the missing numbers.',
                [(26, 1, 10, {3, 4, 5, 8}), (45, 1, 10, {2, 5, 6, 9}), (67, 1, 10, {1, 3, 4, 7}), (88, 1, 10, {2, 3, 6, 8}), (36, 1, 10, {1, 4, 5, 7, 9})])
    b.seqs_page('Count back past the tens', 'Count back in ones. Take care when you pass a ten. Write the missing numbers.',
                [(34, -1, 10, {2, 4, 5, 8}), (53, -1, 10, {1, 3, 4, 7}), (72, -1, 10, {2, 3, 6, 9}), (95, -1, 10, {4, 5, 6, 8}), (61, -1, 10, {1, 2, 5, 7, 9})])
    b.seqs_page('Tens from any number', 'Count on or count back in tens. The ones digit never changes. Write the missing numbers.',
                [(3, 10, 10, {3, 4, 6, 8}), (7, 10, 10, {2, 5, 6, 9}), (95, -10, 10, {2, 3, 5, 8}), (12, 10, 9, {1, 4, 5, 7}), (98, -10, 10, {1, 3, 6, 7, 9})])
    b.pvmachine_page('Number machines', 'A number goes in, and the rule changes it. Write the number that comes out.',
                     [(10, [24, 61, 8, 47, 85]), (-10, [53, 30, 76, 19, 92]), (1, [29, 60, 49, 78, 99]), (-1, [40, 81, 20, 66, 100])])
    b.countpath_page('The counting path', 'Start at 27 and count on in ones: 27, 28, 29 and so on. Follow the numbers in order from Start to Finish. Move up, down, left or right.', 27, 1, 5, 6, 14)
    b.countpath_page('The path of tens', 'Start at 6 and count on in tens: 6, 16, 26 and so on. Follow the numbers in order from Start to Finish. Move up, down, left or right.', 6, 10, 4, 5, 10)

    # compare and order ---------------------------------------------------------------
    b.start('Compare and order', CORAL)
    b._lead = (124, lead_cmp)
    b.blockcmp_page('Which is more?', 'Look at the example. Count each set of blocks and write the two numbers in the boxes. Then write < or > in the circle.', [(23, 32), (41, 35), (27, 24)])
    b.sign_page('Greater than, less than', 'Write <, > or = in each circle. Look at the tens first. The open side of the sign faces the bigger number.',
                [('34', '43'), ('56', '51'), ('28', '82'), ('70', '67'), ('19', '91'), ('45', '45'), ('62', '59'), ('38', '40'), ('87', '78'), ('66', '66'), ('93', '39'), ('50', '15')])
    b.sign_page('Compare in different ways', 'Work out the number on each side first. Then write <, > or = in the circle.',
                [('30+5', '53'), ('4{tens}2{ones}', '24'), ('60+8', '68'), ('71', '70+7'), ('5{tens}6{ones}', '65'), ('20+9', '30+1'),
                 ('3{tens}3{ones}', '33'), ('80+4', '8{tens}0{ones}'), ('49', '50+1'), ('9{tens}1{ones}', '90+1')], cols=1, rows=10)
    b.cmp_page('The bigger card', 'Work out both cards. Color the card with the bigger number.',
               [('30+7', '40+2'), ('65', '50+6'), ('20+8', '80+2'), ('70+3', '74'), ('90+1', '80+9'), ('44', '40+5')], mx=100)
    b.pick_page('Biggest and smallest', 'Color the biggest number in each row red. Color the smallest number blue.',
                [(34, 43, 29, 51, 38), (67, 76, 70, 59, 61), (18, 81, 80, 11, 28), (45, 54, 49, 44, 50), (92, 29, 89, 98, 90), (73, 37, 33, 77, 70)])
    b.order2_page('Smallest to biggest', 'Write the numbers in order from the smallest to the biggest. Look at the tens first.',
                  [(34, 12, 56, 27), (61, 16, 45, 54), (80, 78, 87, 70), (23, 32, 20, 30), (95, 59, 55, 99), (48, 41, 84, 14)])
    b.order2_page('Biggest to smallest', 'Write the numbers in order from the biggest to the smallest. Look at the tens first.',
                  [(25, 52, 38, 71), (66, 60, 46, 64), (19, 91, 90, 10), (73, 37, 77, 33), (82, 28, 80, 88), (57, 75, 50, 70)], desc=True)
    b.digits_page('Make the biggest and the smallest', 'Use two of the digit cards to make a two digit number. Write the biggest number you can make, then the smallest. Each card can be used once.',
                  [(3, 7), (5, 2), (8, 4), (1, 9), (2, 6, 4), (7, 3, 5), (9, 1, 8), (4, 6, 2)])

    # number lines --------------------------------------------------------------------
    b.start('Number lines', TEAL)
    b.linefill_page('Fill in the number line', 'Some numbers have fallen off the number lines. Write them in the boxes.',
                    [(0, 10, 11, {2, 4, 7, 9}), (30, 1, 11, {3, 5, 6, 9}), (55, 1, 11, {2, 5, 7, 9}), (20, 5, 11, {2, 3, 6, 8}), (84, 1, 11, {1, 4, 6, 9})])
    b.arrow_page('Where is the arrow?', 'Each small mark is one step. Find the number that each arrow points at and write it in the box with the same letter.',
                 [(0, 30, [7, 16, 24]), (30, 60, [34, 45, 58]), (50, 80, [53, 67, 71]), (70, 100, [78, 86, 99])])
    b.between_page('Between two tens', 'Every number sits between two tens. Write the ten just before it and the ten just after it.', [47, 23, 68, 81, 35, 14, 92, 56, 79, 6])
    b.nearer_page('Which ten is nearer?', 'Find the dot on the number line. Is it nearer to the ten on the left or the ten on the right? Write the nearer ten.', [47, 22, 68, 31, 86, 59])

    # mix it up -----------------------------------------------------------------------
    b.start('Mix it up', MUST)
    b.riddle_page('Number riddles', 'Read each riddle or listen to it. Write the number.',
                  [('to', 4, 7), ('to', 6, 2), ('ot', 5, 3), ('dig', 8, 4), ('tens', 7), ('more', 10, 35), ('less', 10, 62), ('same', 4)])
    b.riddle_page('Harder riddles', 'These riddles need two steps. Read carefully and write the number.',
                  [('ot', 9, 2), ('btw', 6, 4), ('more', 10, 89), ('less', 1, 70), ('btw', 2, 8), ('sum', 4, 10), ('less', 10, 100), ('sum', 7, 9)])
    b.wordsnum_page('Numbers in words', 'Read each number word. Write the number in the box.', [34, 58, 71, 26, 99, 45, 63, 17, 82, 12, 77, 40])
    b.pvstory_page('Story problems: tens and some more', 'Read the story or listen to it. The picture shows the full tens and the loose ones. Write the sum, then the answer.',
                   [('make', 'bag', 2, 4, 'apple', True), ('make', 'box', 3, 6, 'ball', True), ('make', 'tray', 4, 3, 'cupcake', True)])
    b.pvstory_page('Story problems: bigger numbers', 'There is no picture this time. Draw lines for tens and dots for ones if it helps. Write the sum, then the answer.',
                   [('make', 'box', 6, 5, 'car', False), ('make', 'bunch', 5, 8, 'balloon', False), ('make', 'vase', 7, 2, 'flower', False)])
    b.pvstory_page('Story problems: packing in tens', 'Read the story or listen to it. Think about the tens and the ones in the number. Write how many full tens there are and how many are left over.',
                   [('pack', 'box', 52, 'ball'), ('pack', 'bag', 37, 'apple'), ('pack', 'tray', 86, 'cupcake')])
    b.colortens_page('Color by tens: the rocket', 'Look at the tens digit of each number. Find it in the key and color the square.',
                     ['....R....', '...RRR...', '...RYR...', '...RRR...', '...RRR...', '..GRRRG..', '.GGRRRGG.', '.G.RRR.G.', '...YYY...', '....Y....'],
                     {'.': ('blue', 2), 'R': ('red', 5), 'Y': ('yellow', 7), 'G': ('green', 4)})
    b.colortens_page('Color by ones: the flower', 'This time look at the ones digit of each number. Find it in the key and color the square.',
                     ['.........', '...PPP...', '..PPPPP..', '..PPYPP..', '..PPPPP..', '...PPP...', '....G....', '.GG.G.GG.', '..GGGGG..', '....G....', 'NNNNNNNNN'],
                     {'.': ('blue', 1), 'P': ('purple', 6), 'Y': ('yellow', 3), 'G': ('green', 8), 'N': ('brown', 0)}, mode='ones')
    b.colortens_page('Color by tens: the truck', 'Work out each sum. Look at the tens digit of the answer, find it in the key and color the square.',
                     ['.........', '.........', '.RRRRR...', '.RRRRR...', '.RRRRRGG.', '.RRRRRGYG', '.RRRRRGGG', '.PP...PP.', 'NNNNNNNNN'],
                     {'.': ('blue', 3), 'R': ('red', 6), 'G': ('green', 4), 'Y': ('yellow', 9), 'P': ('purple', 2), 'N': ('brown', 8)}, mode='calc')

    # show what you know ----------------------------------------------------------------
    b.start('Show what you know', NAVY)
    ns = uniq(rng, [n for n in range(11, 100) if n % 10], 30)
    b.eq_page('Challenge: tens plus ones', 'How many can you solve in two minutes? Try again another day and beat your score.', [E(n) for n in ns], 5, 6, mx=100, compact=True)
    ns = uniq(rng, [n for n in range(11, 90)], 30)
    b.eq_page('Challenge: ten more, ten less', 'Look at the sign each time. How many can you solve in two minutes?',
              [('%d+10=[%d]' % (n, n + 10)) if j % 2 == 0 else ('%d-10=[%d]' % (n, n - 10)) for j, n in enumerate(ns)], 5, 6, mx=100, compact=True)
    ns = uniq(rng, [n for n in range(11, 100) if n % 10], 30)
    b.eq_page('Challenge: the missing part', 'The tens or the ones are missing. How many can you solve in three minutes?',
              [('%d+[%d]=%d' % (n // 10 * 10, n % 10, n)) if j % 2 == 0 else ('[%d]+%d=%d' % (n // 10 * 10, n % 10, n)) for j, n in enumerate(ns)], 5, 6, mx=100, compact=True)
    b.eq_page('Mixed review', 'Read each one carefully. The boxes are in different places.',
              ['6{tens}8{ones}=[68]', '53=[50]+[3]', '40+[9]=49', '77-10=[67]', '[20]+6=26', '85=[8]{tens}[5]{ones}', '59+1=[60]', '3{tens}11{ones}=[41]', '91=90+[1]', '48+10=[58]'], 2, 5, mx=100, cap=22)
    b.sign_page('Compare: last check', 'Write <, > or = in each circle. Work out both sides first.',
                [('46', '64'), ('70+2', '72'), ('89', '98'), ('5{tens}0{ones}', '49'), ('31', '13'), ('60+6', '6{tens}6{ones}'),
                 ('27', '20+9'), ('100', '99'), ('8{tens}3{ones}', '38'), ('54', '50+5')], cols=1, rows=10)

    # certificate
    c.setFillColor(CREAM); c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setStrokeColor(NAVY); c.setLineWidth(2.2); c.roundRect(30, 30, W - 60, H - 60, 18, stroke=1, fill=0)
    c.setStrokeColor(CORAL); c.setLineWidth(0.9); c.roundRect(40, 40, W - 80, H - 80, 12, stroke=1, fill=0)
    for x, y, r, col in [(0.16, 0.86, 10, MUST), (0.84, 0.86, 10, MUST), (0.16, 0.14, 8, TEAL), (0.84, 0.14, 8, CORAL)]:
        b.icon('star', W * x, H * y, r * 2, col)
    b.text(W / 2, H - 122, 'CERTIFICATE', 'InB', 12, TEAL, 'c')
    b.text(W / 2, H - 176, 'I know my tens and ones!', 'FrM', 36, INK, 'c', maxw=W - 110)
    ts = W * 0.12; gy = H * 0.585; gap = 10; x0 = W / 2 - (5 * ts + 4 * gap) / 2 + ts / 2
    for k, (v, col) in enumerate([(90, TEAL), ('+', NAVY), (9, CORAL), ('=', NAVY), (99, MUST)]):
        cx = x0 + k * (ts + gap)
        if isinstance(v, int): b.tile(cx, gy, ts, v, col, tcol=WHITE if col != MUST else INK)
        else: b.op(v, cx, gy, ts * 0.36, NAVY)
    y = gy - ts / 2 - 64
    b.text(W / 2, y, 'This certificate goes to', 'FrI', 17, SOFT, 'c'); b.hl(W * 0.24, W * 0.76, y - 54, col=INK, w=1)
    b.text(W / 2, y - 84, 'for learning place value with tens and ones, all the way to 100.', 'In', 12, INK, 'c', maxw=W - 110)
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
            plain = e['kind'] == 'plain'
            items = [a_ if plain else '%d.  %s' % (i + 1, a_) for i, a_ in enumerate(e['data'])]
            if e['note']['t'] == 'family': plain = True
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
        b.text(M + 92, by + bh - 40, 'Well done, place value star!', 'FrM', 20, INK)
        b.text(M + 92, by + bh - 62, 'Keep spotting tens and ones in real life: page numbers, prices, house numbers.', 'In', 10.5, SOFT, maxw=b.w - 104)
        b.text(M + 92, by + bh - 80, 'More printables at inkwellandco.gumroad.com', 'InM', 10.5, CORAL)
    elif st['col'] == 1 and st['y'] - bot > 120:
        bh = 100; by = bot + 2; x = M + colw + 26; b.rbox(x, by, colw, bh, r=14, col=None, fill=TINT)
        b.icon('star', x + colw - 24, by + bh - 24, 16, MUST)
        b.text(x + 18, by + bh - 32, 'Well done, place value star!', 'FrM', 13.5, INK, maxw=colw - 62)
        b.text(x + 18, by + bh - 54, 'Keep spotting tens and ones in real life:', 'In', 10, SOFT, maxw=colw - 30)
        b.text(x + 18, by + bh - 68, 'page numbers, prices, house numbers.', 'In', 10, SOFT, maxw=colw - 30)
        b.text(x + 18, by + bh - 86, 'More printables at inkwellandco.gumroad.com', 'InM', 9.5, CORAL, maxw=colw - 30)
    b.foot()
    c.save()
    return b


if __name__ == '__main__':
    import os
    os.makedirs(OUT, exist_ok=True); allw = []
    for size, tag, fn in [(letter, 'US Letter', 'Place_Value_Worksheets_Tens_and_Ones_to_100_US_Letter.pdf'), (A4, 'A4', 'Place_Value_Worksheets_Tens_and_Ones_to_100_A4.pdf')]:
        b = build(OUT + fn, size, tag)
        toc = dict(b.seen); toc['_pages'] = b.n - 1
        WARN[:] = []
        b = build(OUT + fn, size, tag, toc=toc); allw += WARN
        print(tag, 'pages', b.n - 1, 'sections', b.seen)
        json.dump({'key': b.key, 'marks': b.man, 'pages': b.n - 1}, open(OUT + fn.replace('.pdf', '.json'), 'w'), indent=1)
    for w_ in allw: print('WARN', w_)
    print('WARNINGS', len(allw))
