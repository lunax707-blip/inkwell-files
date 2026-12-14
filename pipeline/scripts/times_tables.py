# Multiplication Worksheets, Times Tables 1 to 10: kids worksheet bundle (rotation C).
# Builds US Letter and A4 PDFs into /home/claude/book/out/times/ and a manifest JSON (every equation as shown,
# every object, dot, jump and grid number as drawn, every answer) that verify_times_tables.py checks.
# Must print WARNINGS 0. Subclasses MBook from addsub.py (which uses numbers_1_20.py), so keep all three files.
import sys, re
sys.dont_write_bytecode = True
import numbers_1_20 as nb
import addsub as ad
from addsub import *

NAME = nb.NAME = ad.NAME = 'Multiplication Worksheets: Times Tables 1 to 10'
OUT = '/home/claude/book/out/times/'
X = chr(0xD7)                                     # the times sign in running text
ad.CRAY['brown'] = BROWN; ad.CRAY['orange'] = ORANGE
CONT = {'bowl': 'bowls', 'vase': 'vases', 'tray': 'trays', 'box': 'boxes', 'bunch': 'bunches', 'row': 'rows', 'page': 'pages',
        'shelf': 'shelves', 'bag': 'bags', 'pot': 'pots'}


def P(s):
    """'3*[4]=12' gives the tokens as shown (None is an empty number box) and the hidden values."""
    shown = []; hid = []
    for t in re.findall(r'\[[^\]]+\]|\d+|[+\-=*]', s.replace(' ', '')):
        if t[0] == '[': shown.append(None); hid.append(t[1:-1])
        elif t.isdigit(): shown.append(int(t))
        else: shown.append('x' if t == '*' else t)
    return shown, hid


ad.P = P


class TBook(MBook):
    def __init__(self, path, size, tag, toc=None):
        MBook.__init__(self, path, size, tag, toc)
        self.c.setSubject('Printable multiplication and times tables worksheets for kids. For personal use.')
        self.rng = random.Random(1412); self.tabs = None

    # ---------------------------------------------------------------- equations with a times sign and words
    def op(self, o, cx, cy, s, col=INK):
        if o != 'x': return MBook.op(self, o, cx, cy, s, col)
        c = self.c; c.setStrokeColor(col); c.setLineWidth(s * 0.19); c.setLineCap(1); h = s * 0.40
        c.line(cx - h, cy - h, cx + h, cy + h); c.line(cx - h, cy + h, cx + h, cy - h); c.setLineCap(0)

    def eqw(self, toks, size):
        ws = []
        for t in toks:
            if isinstance(t, int): ws.append(sw(str(t), 'InB', size))
            elif t is None: ws.append(size * 1.38)
            elif t[0] == '~': ws.append(sw(t[1:], 'InM', size * 0.66))
            else: ws.append(size * 0.46)
        return ws, sum(ws) + size * 0.30 * (len(toks) - 1)

    def eq(self, x, cy, toks, size, col=INK, align='c'):
        ws, tot = self.eqw(toks, size)
        if align == 'c': x -= tot / 2
        for t, w in zip(toks, ws):
            mx = x + w / 2
            if isinstance(t, int): self.text(mx, cy - size * 0.355, str(t), 'InB', size, col, 'c')
            elif t is None: self.rbox(x, cy - size * 0.64, w, size * 1.28, r=size * 0.24, col=INK, lw=max(0.8, size * 0.045), fill=WHITE)
            elif t[0] == '~': self.text(x, cy - size * 0.66 * 0.33, t[1:], 'InM', size * 0.66, col)
            else: self.op(t, mx, cy, size * 0.46, col)
            x += w + size * 0.30
        return tot

    # ---------------------------------------------------------------- skip counting
    def skip_page(self, title, instr, rows, rule=True):
        """rows: (start, step, how many, hidden positions). rule False hides the step and asks for it."""
        top = self.head(title, instr); top, bot = self.area(top); m = self.m; n = len(rows); rh = (top - bot) / n; data = []; note = []
        for i, (st, step, cnt, hid) in enumerate(rows):
            seq = [st + step * k for k in range(cnt)]; yt = top - rh * i; cy = yt - rh / 2 - 9; col = RINGS[i % 5]
            self.rbox(m + 5, yt - rh + 5, self.w - 10, rh - 10, r=14, col=HAIR, lw=1); self.badge(m + 24, yt - 23, i + 1, col=INK, r=8.5)
            if rule: self.text(m + 42, yt - 27, 'Count by %d' % step, 'InB', 11.5, INK)
            else:
                self.text(m + 42, yt - 27, 'Count by', 'InB', 11.5, INK); self.rbox(m + 96, yt - 35, 30, 22, r=6, col=INK, lw=1, fill=WHITE)
            bw = min(42, (self.w - 36) / cnt - 6); stp = bw + 6; x0 = self.W / 2 - (stp * cnt - 6) / 2
            self.hl(x0 + bw / 2, x0 + stp * (cnt - 1) + bw / 2, cy, col=LINE, w=1.6)
            for k, v in enumerate(seq):
                x = x0 + stp * k
                if k in hid: self.rbox(x, cy - bw / 2, bw, bw, r=9, col=INK, lw=1.1, fill=WHITE)
                else:
                    self.rbox(x, cy - bw / 2, bw, bw, r=9, col=None, fill=col)
                    self.text(x + bw / 2, cy - bw * (0.16 if v < 100 else 0.13), str(v), 'InB', bw * (0.46 if v < 100 else 0.36), WHITE if col != MUST else INK, 'c')
            miss = ', '.join(str(seq[k]) for k in sorted(hid))
            data.append(miss if rule else 'by %d: %s' % (step, miss))
            note.append({'shown': [None if k in hid else v for k, v in enumerate(seq)], 'step': step, 'rule': rule})
        self.ans('text', data, note={'t': 'skip', 'items': note})
        self.foot()

    def hundred_page(self, title, instr, tasks):
        """A hundred chart. tasks: (label for the key, step)."""
        top = self.head(title, instr); top, bot = self.area(top); c = self.c
        cs = min(self.w / 10, (top - bot - 6) / 10); x0 = self.W / 2 - cs * 5; y0 = top - (top - bot - cs * 10) / 2; shown = []
        for r in range(10):
            for q in range(10):
                v = r * 10 + q + 1; shown.append(v)
                self.rbox(x0 + q * cs + 2, y0 - (r + 1) * cs + 2, cs - 4, cs - 4, r=8, col=LINE, lw=0.9, fill=WHITE)
                self.text(x0 + q * cs + cs / 2, y0 - (r + 0.5) * cs - cs * 0.12, str(v), 'InM', cs * 0.34, INK, 'c')
        data = []
        for lab, step in tasks:
            vals = [v for v in range(1, 101) if v % step == 0]
            for k in range(0, len(vals), 10): data.append((lab + ': ' if k == 0 else '') + ', '.join(str(v) for v in vals[k:k + 10]) + (',' if k + 10 < len(vals) else ''))
        self.ans('plain', data, note={'t': 'hundred', 'shown': shown, 'tasks': [[lab, step] for lab, step in tasks]})
        self.foot()

    def mult_path(self, title, instr, N, cols, rows, length, ordered=False):
        """A grid of numbers. The boxes in the N times table make one path from the top row to the bottom row."""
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
        grid = {}; hi = N * (length if ordered else 10); last = None
        for i, p in enumerate(path):
            v = N * (i + 1) if ordered else rng.choice([N * k for k in range(1, 11) if N * k != last]); grid[p] = v; last = v
        for y in range(rows):
            for x in range(cols):
                if (x, y) not in grid: grid[(x, y)] = rng.choice([v for v in range(max(2, N - 1), hi + 1) if v % N])
        cs = min((self.w - 10) / cols, (top - bot - 44) / rows); x0 = self.W / 2 - cs * cols / 2; y0 = top - 22
        for y in range(rows):
            for x in range(cols):
                bx = x0 + x * cs; by = y0 - (y + 1) * cs; st = (x, y) == path[0]; en = (x, y) == path[-1]
                self.rbox(bx + 3, by + 3, cs - 6, cs - 6, r=12, col=CORAL if st else (TEAL if en else LINE), lw=2.4 if st or en else 1, fill=TINT if st or en else None)
                self.text(bx + cs / 2, by + cs / 2 - cs * 0.115, str(grid[(x, y)]), 'InB', cs * 0.32, INK, 'c')
        self.text(x0 + path[0][0] * cs + cs / 2, y0 + 6, 'Start', 'InB', 10.5, CORAL, 'c')
        self.text(x0 + path[-1][0] * cs + cs / 2, y0 - rows * cs - 14, 'Finish', 'InB', 10.5, TEAL, 'c')
        mv = {(1, 0): 'right', (-1, 0): 'left', (0, 1): 'down', (0, -1): 'up'}
        steps = [mv[(q[0] - p[0], q[1] - p[1])] for p, q in zip(path, path[1:])]; h = (len(steps) + 1) // 2
        self.ans('plain', ['From Start go ' + ', '.join(steps[:h]) + ','] + [', '.join(steps[h:]) + ' to Finish.'],
                 note={'t': 'mpath', 'grid': [[grid[(x, y)] for x in range(cols)] for y in range(rows)], 'path': [list(p) for p in path], 'n': N, 'steps': steps, 'ordered': ordered})
        self.foot()

    # ---------------------------------------------------------------- groups, arrays, jumps
    def pots(self, x, y, w, h, g, n, kind, rec, col):
        """g containers with n icons each inside the box whose lower left corner is (x, y)."""
        cols = g if g <= 3 else (g + 1) // 2; rws = 1 if g <= 3 else 2
        gw = min(w / cols - 6, 86); gh = min(h / rws - 6, 78); x0 = x + w / 2 - cols * (gw + 6) / 2 + 3; y0 = y + h / 2 + rws * (gh + 6) / 2 - 3
        for k in range(g):
            r_, q = divmod(k, cols); nrow = cols if (r_ < rws - 1 or g % cols == 0) else g % cols
            bx = x0 + q * (gw + 6) + (cols - nrow) * (gw + 6) / 2; by = y0 - (r_ + 1) * (gh + 6) + 6
            self.rbox(bx, by, gw, gh, r=10, col=LINE, lw=1, fill=WHITE)
            rr = self.rowsof(n, 'pat'); s = min(24, (gw - 8) / (max(rr) * 1.12), (gh - 8) / (len(rr) * 1.12))
            for (px, py) in self.spots(bx + gw / 2, by + gh / 2, n, s): self.icon(kind, px, py, s, col, False, '%s:%d' % (rec, k + 1))

    def groups_page(self, title, instr, items, cols=2, rows=3, write=False):
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []
        for i, ((x, yt, cw, ch), (g, n, kind)) in enumerate(zip(self.grid(top, bot, cols, rows), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5)
            esz = min(22, ch * 0.115); ey = yt - ch + 14 + esz * 0.7; sy = ey + esz * 1.55
            self.pots(x + 34, sy + esz * 0.8, cw - 54, (yt - 12) - (sy + esz * 0.8), g, n, kind, i + 1, RINGS[i % 5])
            t1 = [None, '~groups of', None] if write else [g, '~groups of', n]
            t2 = [None, 'x', None, '=', None] if write else [g, 'x', n, '=', None]
            self.eq(x + cw / 2, sy, t1, esz * 0.9); self.eq(x + cw / 2, ey, t2, esz)
            data.append('%d groups of %d,  %d %s %d = %d' % (g, n, g, X, n, g * n) if write else str(g * n)); note.append({'shown': [t1, t2], 'kind': kind})
        self.ans('text', data, note={'t': 'groups', 'items': note, 'write': write})
        self.foot()

    def array(self, cx, cy, r, c_, d, col, rec):
        for ri in range(r):
            for qi in range(c_):
                self.c.setFillColor(col); self.c.circle(cx + (qi - (c_ - 1) / 2) * d * 1.16, cy + ((r - 1) / 2 - ri) * d * 1.16, d * 0.44, stroke=0, fill=1)
                self.mark(rec, 'dot', r=ri, q=qi)

    def array_page(self, title, instr, items, cols=2, rows=3, write=False, pair=False):
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []
        for i, ((x, yt, cw, ch), (r, c_)) in enumerate(zip(self.grid(top, bot, cols, rows), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5)
            esz = min(22, ch * 0.115); ey = yt - ch + 14 + esz * 0.7; sy = ey + esz * 1.55 if not pair else ey
            ptop = yt - 14; pbot = sy + esz * 0.9; d = min(21, (cw - 70) / (c_ * 1.16), (ptop - pbot) / (r * 1.16))
            self.array(x + cw / 2 + 4, (ptop + pbot) / 2, r, c_, d, (BLUE if i % 2 else CORAL) if pair else RINGS[i % 5], i + 1)
            t1 = [None, '~rows of', None] if write else [r, '~rows of', c_]
            t2 = [None, 'x', None, '=', None] if write else [r, 'x', c_, '=', None]
            if not pair: self.eq(x + cw / 2, sy, t1, esz * 0.9)
            self.eq(x + cw / 2, ey, t2, esz)
            data.append('%d rows of %d,  %d %s %d = %d' % (r, c_, r, X, c_, r * c_) if write else str(r * c_)); note.append({'shown': [t1, t2] if not pair else [t2]})
        self.ans('text', data, note={'t': 'array', 'items': note, 'write': write, 'pair': pair})
        self.foot()

    def draw_array_page(self, title, instr, items, gr=5, gc=8):
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []; c = self.c
        for i, ((x, yt, cw, ch), (r, c_)) in enumerate(zip(self.grid(top, bot, 2, 3), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5)
            esz = min(22, ch * 0.115); ey = yt - ch + 14 + esz * 0.7
            self.text(x + cw / 2 + 8, yt - 27, 'Color %d rows of %d' % (r, c_), 'InB', 12.5, CORAL, 'c')
            ptop = yt - 38; pbot = ey + esz * 0.95; d = min(22, (cw - 60) / (gc * 1.16), (ptop - pbot) / (gr * 1.16)); cy = (ptop + pbot) / 2
            for ri in range(gr):
                for qi in range(gc):
                    c.setStrokeColor(LINE); c.setLineWidth(0.9); c.setFillColor(WHITE)
                    c.circle(x + cw / 2 + 4 + (qi - (gc - 1) / 2) * d * 1.16, cy + ((gr - 1) / 2 - ri) * d * 1.16, d * 0.44, stroke=1, fill=1)
            t2 = [r, 'x', c_, '=', None]; self.eq(x + cw / 2, ey, t2, esz)
            data.append(str(r * c_)); note.append({'shown': t2, 'rows': r, 'each': c_, 'grid': [gr, gc]})
        self.ans('text', data, note={'t': 'drawarray', 'items': note})
        self.foot()

    def nline2(self, x1, x2, y, hi, hop=None, rec=None):
        c = self.c; sp = (x2 - x1) / hi; c.setStrokeColor(INK); c.setLineWidth(1.4); c.setLineCap(1); c.line(x1 - 8, y, x2 + 8, y)
        for i in range(hi + 1):
            big = i % 5 == 0; c.setStrokeColor(INK); c.setLineWidth(1.4 if big else 1.0); c.line(x1 + i * sp, y - (6 if big else 4.5), x1 + i * sp, y + (6 if big else 4.5))
            self.text(x1 + i * sp, y - 20, str(i), 'InB' if big else 'InM', 10.5 if hi <= 20 else 8.6, INK, 'c')
        c.setLineCap(0)
        if hop:
            k, s = hop; col = TEAL
            for j in range(k):
                a = s * j; b = a + s; xa = x1 + a * sp; xb = x1 + b * sp; hh = min(24, (xb - xa) * 0.42)
                p = c.beginPath(); p.moveTo(xa, y + 8); p.curveTo(xa + (xb - xa) * 0.1, y + 8 + hh * 1.3, xb - (xb - xa) * 0.1, y + 8 + hh * 1.3, xb, y + 8)
                c.setStrokeColor(col); c.setLineWidth(1.6); c.drawPath(p, stroke=1, fill=0)
                p = c.beginPath(); p.moveTo(xb, y + 6.5); p.lineTo(xb - 3.6, y + 13.5); p.lineTo(xb + 3.6, y + 13.5); p.close()
                c.setFillColor(col); c.drawPath(p, stroke=0, fill=1)
                self.mark(rec, 'hop', a=a, b=b)
        c.setFillColor(CORAL); c.circle(x1, y, 4.6, stroke=0, fill=1)

    def jump_page(self, title, instr, items, hi=20, drawn=True):
        """items: (how many jumps, size of each jump), always starting at 0."""
        top = self.head(title, instr); top, bot = self.area(top); n = len(items); rh = (top - bot) / n; data = []; note = []
        for i, (k, s) in enumerate(items):
            yt = top - rh * i
            self.rbox(self.m + 5, yt - rh + 5, self.w - 10, rh - 10, r=14, col=HAIR, lw=1); self.badge(self.m + 24, yt - 26, i + 1, col=INK, r=8.5)
            t1 = [k, '~jumps of', s]; t2 = [k, 'x', s, '=', None]; esz = min(20, rh * 0.18)
            wd = self.eq(self.m + 46, yt - 27, t1, esz * 0.9, align='l')
            self.eq(self.m + 46 + wd + 34, yt - 27, t2, esz, align='l')
            self.nline2(self.m + 34, self.W - self.m - 34, yt - rh + 38, hi, (k, s) if drawn else None, i + 1)
            data.append(str(k * s)); note.append({'shown': [t1, t2]})
        self.ans('text', data, note={'t': 'jump', 'items': note, 'hi': hi, 'drawn': drawn})
        self.foot()

    # ---------------------------------------------------------------- one table
    def learn_page(self, N, tip):
        def tipbox(b, x, y, w, h):
            ts = h - 22; b.rbox(x + 12, y + 11, ts * 1.5, ts, r=12, col=None, fill=self.ac)
            b.eq(x + 12 + ts * 0.75, y + 11 + ts / 2, ['x', N], ts * 0.5, col=WHITE)
            b.text(x + 30 + ts * 1.5, y + h - 26, 'A trick that helps', 'InB', 11.5, INK)
            b.para(x + 30 + ts * 1.5, y + h - 44, w - ts * 1.5 - 48, tip, 'In', 11.5, 15.5, SOFT)
        self._lead = (78, tipbox)
        top = self.head('The %d times table' % N, 'Count by %d to fill the strip. Then write each answer.' % N); top, bot = self.area(top)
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
            x, yt, cw, ch = cells[(i % 5) * 2 + i // 5]; toks = [N, 'x', i + 1, '=', None]
            self.panel(x, yt, cw, ch, pad=4); self.eq(x + cw / 2, yt - ch / 2, toks, min(28, ch * 0.36)); items.append(toks); data.append(str(N * (i + 1)))
        self.ans('text', data, note={'t': 'learn', 'n': N, 'strip': strip, 'items': items})
        self.foot()

    def wheel(self, cx, cy, R, N, order, col):
        c = self.c; r1 = R * 0.30; r2 = R * 0.66
        c.setStrokeColor(INK); c.setLineWidth(1.4); c.setFillColor(WHITE); c.circle(cx, cy, R, stroke=1, fill=1)
        c.setFillColor(TINT); c.setLineWidth(1.1); c.circle(cx, cy, r2, stroke=1, fill=1)
        for k in range(10):
            a = math.radians(90 + 18 - 36 * k); c.setLineWidth(1.0); c.line(cx + r1 * math.cos(a), cy + r1 * math.sin(a), cx + R * math.cos(a), cy + R * math.sin(a))
            a = math.radians(90 - 36 * k); rm = (r1 + r2) / 2
            self.text(cx + rm * math.cos(a), cy + rm * math.sin(a) - R * 0.052, str(order[k]), 'InB', R * 0.15, INK, 'c')
        c.setFillColor(col); c.circle(cx, cy, r1, stroke=0, fill=1); self.eq(cx, cy, ['x', N], r1 * 0.62, col=WHITE if col != MUST else INK)

    def wheel_page(self, title, instr, tables):
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []
        R = min((top - bot) / 4 - 6, self.w * 0.30)
        for i, N in enumerate(tables):
            order = list(range(1, 11)); self.rng.shuffle(order)
            cx = self.m + self.w * (0.31 if i == 0 else 0.69); cy = top - (top - bot) * (0.27 if i == 0 else 0.73)
            self.badge(cx - R - 4 if i == 0 else cx + R + 4, cy + R * 0.86, i + 1, col=INK, r=9.5)
            self.wheel(cx, cy, R, N, order, RINGS[i % 5])
            data.append(', '.join(str(N * k) for k in order)); note.append({'n': N, 'order': order})
        self.ans('text', data, note={'t': 'wheel', 'items': note})
        self.foot()

    def machine_page(self, title, instr, machines):
        """machines: (multiplier, inputs)."""
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []; c = self.c
        for i, ((x, yt, cw, ch), (k, ins)) in enumerate(zip(self.grid(top, bot, 2, 2), machines)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5); col = RINGS[i % 5]
            lab = 'Times %d' % k; lw_ = sw(lab, 'InB', 15) + 36; cx = x + cw / 2
            self.rbox(cx - lw_ / 2, yt - 52, lw_, 30, r=15, col=None, fill=col); self.text(cx, yt - 42, lab, 'InB', 15, WHITE if col != MUST else INK, 'c')
            tw = min(cw - 70, 190); rh = min(40, (ch - 104) / (len(ins) + 1)); ty = yt - 66; x0 = cx - tw / 2
            self.text(x0 + tw * 0.25, ty - rh * 0.62, 'In', 'InB', 11.5, SOFT, 'c'); self.text(x0 + tw * 0.75, ty - rh * 0.62, 'Out', 'InB', 11.5, SOFT, 'c')
            for j, v in enumerate(ins):
                y = ty - rh * (j + 1)
                self.rbox(x0, y - rh + 3, tw * 0.5 - 14, rh - 6, r=8, col=None, fill=TINT); self.text(x0 + tw * 0.25 - 7, y - rh / 2 - 6.5, str(v), 'InB', 18, INK, 'c')
                c.setStrokeColor(col); c.setLineWidth(1.6); c.setLineCap(1); c.line(cx - 8, y - rh / 2, cx + 6, y - rh / 2)
                c.line(cx + 2, y - rh / 2 + 4, cx + 6, y - rh / 2); c.line(cx + 2, y - rh / 2 - 4, cx + 6, y - rh / 2); c.setLineCap(0)
                self.rbox(x0 + tw * 0.5 + 14, y - rh + 3, tw * 0.5 - 14, rh - 6, r=8, col=INK, lw=1, fill=WHITE)
            data.append(', '.join(str(v * k) for v in ins)); note.append({'rule': lab, 'in': list(ins)})
        self.ans('text', data, note={'t': 'machine', 'items': note})
        self.foot()

    def mtable_page(self, title, instr, given):
        top = self.head(title, instr); top, bot = self.area(top); n = 11
        cs = min((self.w - 6) / n, (top - bot - 10) / n); x0 = self.W / 2 - cs * n / 2; y0 = top - (top - bot - cs * n) / 2
        for r in range(n):
            for q in range(n):
                x = x0 + q * cs; y = y0 - (r + 1) * cs; hd = r == 0 or q == 0
                fill = NAVY if (r == 0 and q == 0) else (CORAL if r == 0 else (TEAL if q == 0 else WHITE))
                self.rbox(x + 1.5, y + 1.5, cs - 3, cs - 3, r=7, col=None if hd else LINE, lw=1, fill=fill)
                if r == 0 and q == 0: self.op('x', x + cs / 2, y + cs / 2, cs * 0.30, WHITE)
                elif hd: self.text(x + cs / 2, y + cs / 2 - cs * 0.125, str(q if r == 0 else r), 'InB', cs * 0.36, WHITE, 'c')
                elif (r, q) in given: self.text(x + cs / 2, y + cs / 2 - cs * 0.115, str(r * q), 'InM', cs * 0.33, SOFT, 'c')
        data = ['Row %d:  %s' % (h, ', '.join(str(h * g) for g in range(1, 11))) for h in range(1, 11)]
        self.ans('plain', data, note={'t': 'mtable', 'given': sorted([list(g) for g in given])})
        self.foot()

    def expr_for(self, v, mx, used=None, ops=None):
        pr = [(a, b) for a in range(1, 11) for b in range(1, 11) if a * b == v and (a, b) != (10, 10) and (self.tabs is None or a in self.tabs or b in self.tabs)]
        if any(1 not in p for p in pr): pr = [p for p in pr if 1 not in p]
        a, b = self.rng.choice(pr); return '%d*%d' % (a, b)

    # ---------------------------------------------------------------- stories
    def story_page(self, title, instr, stories):
        """stories: (container, how many containers, how many in each, kind, picture or not)."""
        top = self.head(title, instr); top, bot = self.area(top); n = len(stories); rh = (top - bot) / n; data = []; note = []
        for i, (cont, g, k, kind, pic) in enumerate(stories):
            yt = top - rh * i; x = self.m; pl = PLURAL[kind]; cp = CONT[cont]
            self.rbox(x + 5, yt - rh + 5, self.w - 10, rh - 10, r=14, col=HAIR, lw=1); self.badge(x + 24, yt - 24, i + 1, col=INK, r=8.5)
            tw = self.w * 0.46; px = x + 46 + tw + 14; pw = self.W - self.m - 18 - px
            if cont == 'row': txt = 'There are %d rows of %s. Each row has %d %s. How many %s are there in all?' % (g, pl, k, pl, pl)
            else: txt = 'There are %d %s. Each %s has %d %s. How many %s are there in all?' % (g, cp, cont, k, pl, pl)
            self.para(x + 46, yt - 30, tw, txt, 'InM', 13, 19, INK)
            self.eq(x + 46, yt - rh + 54, [None, 'x', None, '=', None], 18, align='l')
            self.text(x + 46, yt - rh + 21, 'Answer', 'InB', 10.5, SOFT)
            self.rbox(x + 92, yt - rh + 12, 38, 25, r=6, col=INK, lw=1, fill=WHITE); self.text(x + 138, yt - rh + 21, pl, 'InM', 12, INK)
            self.rbox(px, yt - rh + 14, pw, rh - 28, r=10, col=None, fill=TINT)
            if pic: self.pots(px + 6, yt - rh + 20, pw - 12, rh - 40, g, k, kind, i + 1, RINGS[(i + 1) % 5])
            else: self.text(px + pw / 2, yt - 34, 'Draw it or work it out here', 'In', 10, SOFT, 'c')
            data.append('%d %s %d = %d %s' % (g, X, k, g * k, pl)); note.append({'text': txt, 'kind': kind, 'cont': cont, 'pic': pic})
        self.ans('text', data, note={'t': 'story', 'items': note})
        self.foot()

    def tracker_page(self):
        top = self.head('My times tables tracker', 'Color a star each time: when you have learned a table, when you have practiced it, and when you know it fast.', name=True)
        top, bot = self.area(top); c = self.c; m = self.m; rh = (top - bot - 26) / 10
        heads = ['I learned it', 'I practiced it', 'I know it fast']; xs = [m + self.w * f for f in (0.36, 0.56, 0.76)]
        for hx, hd in zip(xs, heads): self.text(hx, top - 14, hd, 'InB', 10.5, SOFT, 'c')
        self.text(self.W - m - 8, top - 14, 'Date', 'InB', 10.5, SOFT, 'r')
        for i in range(10):
            yt = top - 26 - rh * i; cy = yt - rh / 2; col = RINGS[i % 5]
            if i % 2 == 0: self.rbox(m, yt - rh + 2, self.w, rh - 4, r=12, col=None, fill=TINT)
            ts = rh - 14; self.rbox(m + 12, cy - ts / 2, ts * 1.7, ts, r=10, col=None, fill=col)
            self.eq(m + 12 + ts * 0.85, cy, ['x', i + 1], ts * 0.52, col=WHITE if col != MUST else INK)
            for hx in xs: self.icon('star', hx, cy + 1, min(30, rh * 0.62), MUST, True)
            self.hl(self.W - m - 74, self.W - m - 10, cy - 8, col=INK, w=0.8)
        self.foot()


# ------------------------------------------------------------------ lead boxes
def lead_mul(b, x, y, w, h):
    n0 = len(b.man); b.pots(x + 14, y + 12, w * 0.46, h - 24, 3, 2, 'apple', 0, CORAL); del b.man[n0:]
    tx = x + w * 0.54
    b.eq(tx, y + h - 28, [3, '~groups of', 2], 19, align='l')
    b.eq(tx, y + h - 60, [2, '+', 2, '+', 2, '=', 6], 20, align='l')
    b.eq(tx, y + h - 97, [3, 'x', 2, '=', 6], 26, align='l')
    b.text(tx, y + 35, 'We say: 3 times 2 equals 6.', 'InB', 12, INK, maxw=w * 0.46 - 12)
    b.text(tx, y + 18, 'Multiplying adds equal groups quickly.', 'In', 11, SOFT, maxw=w * 0.46 - 12)


def lead_arr(b, x, y, w, h):
    n0 = len(b.man); cx = x + w * 0.22; cy = y + h / 2 - 2; d = 19
    b.array(cx, cy, 3, 4, d, TEAL, 0); del b.man[n0:]
    c = b.c; c.setStrokeColor(CORAL); c.setLineWidth(1.4); lx = cx - 2.5 * d * 1.16 - 2
    c.line(lx, cy + 1.45 * d, lx, cy - 1.45 * d); c.line(lx, cy + 1.45 * d, lx + 5, cy + 1.45 * d); c.line(lx, cy - 1.45 * d, lx + 5, cy - 1.45 * d)
    b.text(lx - 8, cy - 4, '3 rows', 'InB', 10.5, CORAL, 'r')
    b.text(cx, y + h - 20, '4 in each row', 'InB', 10.5, CORAL, 'c')
    tx = x + w * 0.50
    b.eq(tx, y + h - 34, [3, '~rows of', 4], 19, align='l')
    b.eq(tx, y + h - 72, [3, 'x', 4, '=', 12], 26, align='l')
    b.text(tx, y + 34, 'An array is equal rows, lined up neatly.', 'In', 11, SOFT, maxw=w * 0.5 - 12)
    b.text(tx, y + 17, 'Count by 4 three times: 4, 8, 12.', 'InB', 11.5, INK, maxw=w * 0.5 - 12)


TIPS = {2: 'Times 2 is a double. 2 %s 6 is the same as 6 + 6. If you know your doubles, you already know this table.' % X,
        5: 'Count by fives. Every answer ends in 5 or 0, just like the minutes around a clock: 5, 10, 15, 20.',
        10: 'Count by tens. The answer is the number of tens: 10 %s 4 is 4 tens, and 4 tens is 40.' % X,
        3: 'Times 3 is a double and one more group. 3 %s 4 is double 4 and 4 more: 8 + 4 = 12.' % X,
        4: 'Times 4 is double, then double again. For 4 %s 6: double 6 is 12, and double 12 is 24.' % X,
        6: 'Times 6 is times 5 and one more group. 6 %s 7 is 5 %s 7 and 7 more: 35 + 7 = 42.' % (X, X),
        7: 'You know most of this table from the others, turned around. Only 7 %s 7, 7 %s 8 and 7 %s 9 are new.' % (X, X, X),
        8: 'Times 8 is double, double, double. For 8 %s 3: double 3 is 6, double 6 is 12, double 12 is 24.' % X,
        9: 'Times 9 is times 10 take away one group. 9 %s 6 is 60 take away 6, which is 54. The two digits of each answer add up to 9.' % X}


def prac(rng, N, direct=16, miss=4):
    """Twenty problems for one table: facts both ways round, and a few with the second number missing."""
    pool = list(dict.fromkeys([(N, k) for k in range(1, 11)] + [(k, N) for k in range(1, 11)])); rng.shuffle(pool)
    pool.sort(key=lambda p: 1 in p)                                        # times 1 goes last, so it is picked least
    out = ['%d*%d=[%d]' % (a, b, a * b) for a, b in pool[:direct]]
    ks = [k for k in range(2, 10)]; rng.shuffle(ks)
    out += [('%d*[%d]=%d' if j % 2 == 0 else '[%d]*%d=%d') % ((N, k, N * k) if j % 2 == 0 else (k, N, N * k)) for j, k in enumerate(ks[:miss])]
    rng.shuffle(out); return out


def mixed(rng, tabs, n, lo=2):
    pool = list(dict.fromkeys([(a, b) for a in tabs for b in range(lo, 11)] + [(b, a) for a in tabs for b in range(lo, 11)]))
    return ['%d*%d=[%d]' % (a, b, a * b) for a, b in uniq(rng, pool, n)]


def build(path, size, tag, toc=None):
    b = TBook(path, size, tag, toc); c = b.c; W, H, M = b.W, b.H, b.m; rng = b.rng
    toc = toc or {}
    F = lambda a, b_: '%d*%d=[%d]' % (a, b_, a * b_)

    # 1 cover ------------------------------------------------------------
    c.setFillColor(CREAM); c.rect(0, 0, W, H, stroke=0, fill=1)
    b.text(W / 2, H - 128, 'PRINTABLE WORKSHEETS', 'InB', 11, TEAL, 'c')
    b.text(W / 2, H - 186, 'Multiplication', 'FrM', 54, INK, 'c')
    b.text(W / 2, H - 238, 'Times Tables 1 to 10', 'FrM', 40, INK, 'c', maxw=W - 80)
    b.text(W / 2, H - 278, 'Skip count it, build it, know it', 'FrI', 24, CORAL, 'c')
    ts = W * 0.125; gy = H * 0.455; gap = 10; x0 = W / 2 - (5 * ts + 4 * gap) / 2 + ts / 2
    for k, (v, col) in enumerate([(3, CORAL), ('x', NAVY), (4, TEAL), ('=', NAVY), (12, MUST)]):
        cx = x0 + k * (ts + gap)
        if isinstance(v, int): b.tile(cx, gy, ts, v, col, tcol=WHITE if col != MUST else INK)
        else: b.op(v, cx, gy, ts * 0.36, NAVY)
    n0 = len(b.man); b.array(W / 2, H * 0.315, 3, 4, 19, TEAL, 0); del b.man[n0:]
    for kind, x, y, s, col in [('star', 0.11, 0.915, 28, MUST), ('balloon', 0.89, 0.905, 44, CORAL), ('star', 0.20, 0.60, 14, CORAL), ('star', 0.80, 0.61, 12, TEAL),
                               ('apple', 0.15, 0.30, 40, CORAL), ('kite', 0.85, 0.31, 44, TEAL), ('star', 0.29, 0.265, 16, NAVY), ('flower', 0.71, 0.275, 28, SAGE)]:
        b.icon(kind, W * x, H * y, s, col)
    labs = ['Ages 6 to 9', '%d pages' % toc.get('_pages', 0), 'Answer key inside']; ws = [sw(s, 'InB', 11) + 30 for s in labs]; x = W / 2 - (sum(ws) + 20) / 2; cy_ = H * 0.165
    for s, w_, col in zip(labs, ws, [TEAL, NAVY, CORAL]):
        b.rbox(x, cy_ - 8, w_, 27, r=13.5, col=None, fill=col); b.text(x + w_ / 2, cy_ + 1.5, s, 'InB', 11, WHITE, 'c'); x += w_ + 10
    b.text(W / 2, 52, 'Inkwell and Co', 'FrM', 13, INK, 'c')
    c.showPage(); b.n += 1

    # 2 for the grown ups, 3 tracker ---------------------------------------
    b.start('Start here', NAVY)
    top = b.head('For the grown ups', 'A quick guide to getting the most out of these pages.', name=False)
    y = top - 6; colw = b.w * 0.54
    tips = [('Go in order.', 'The pages move from skip counting to equal groups and arrays, and only then to the tables. Each step leans on the one before.'),
            ('Build it first.', 'Buttons, beans or bricks in equal rows make every fact easy to see. Let your child build 3 rows of 4 before writing 3 %s 4.' % X),
            ('Say it out loud.', 'Read each fact as a sentence: "3 times 4 equals 12". Saying a table while skip counting helps it stick.'),
            ('Turn it around.', '3 %s 4 and 4 %s 3 give the same answer, so every table your child learns makes the next one shorter.' % (X, X)),
            ('Short and often.', 'One or two pages a day is plenty. Color a star on the tracker on page 3 for each table.'),
            ('Check together.', 'The answer key starts on page %d. Print any page again for more practice.' % toc.get('Answer key', 0))]
    for k, (hd, tx) in enumerate(tips):
        b.badge(M + 11, y - 5, k + 1, col=RINGS[k % 5], r=11)
        b.text(M + 34, y - 9, hd, 'InB', 13, INK)
        y = b.para(M + 34, y - 28, colw - 46, tx, 'In', 11.5, 17, SOFT) - 14
    x = M + colw + 10; wd = b.w - colw - 10; yy = top - 2
    b.rbox(x, M + 30, wd, yy - M - 30, r=14, col=None, fill=TINT)
    b.text(x + 18, yy - 32, "What's inside", 'FrM', 17, INK)
    ty = yy - 62
    for s_, p in [t for t in toc.items() if not t[0].startswith('_') and t[0] != 'Start here']:
        b.text(x + 18, ty, s_, 'InM', 11.5, INK, maxw=wd - 60); b.text(x + wd - 18, ty, str(p), 'InB', 11.5, CORAL, 'r')
        b.hl(x + 18, x + wd - 18, ty - 9, col=LINE, w=0.5, dash=(1, 2)); ty -= 27
    ty -= 16
    b.text(x + 18, ty, 'You will need', 'FrM', 17, INK); ty -= 28
    for it, dot, gap_ in [('A pencil and an eraser', 1, 22), ('Crayons: red, blue, yellow,', 1, 17), ('green, purple and brown', 0, 22), ('Counters or buttons (optional)', 1, 22)]:
        if dot: c.setFillColor(CORAL); c.circle(x + 22, ty + 3.5, 2.6, stroke=0, fill=1)
        b.text(x + 34, ty, it, 'In', 11.5, INK, maxw=wd - 50); ty -= gap_
    b.foot()
    b.tracker_page()

    # skip counting ----------------------------------------------------------
    b.start('Skip counting', CORAL)
    b.skip_page('Count by 2', 'Skip counting means jumping over numbers. Count by 2 and write the missing numbers.',
                [(2, 2, 10, {4, 5, 6, 7, 8, 9}), (2, 2, 10, {2, 3, 5, 7, 9}), (10, 2, 10, {3, 4, 6, 8, 9}), (22, 2, 10, {1, 2, 5, 6, 9}), (0, 2, 10, {1, 3, 5, 7, 9})])
    b.hundred_page('Hundred chart: count by 2', 'Count by 2 from 2 to 100. Color every number you land on. What pattern do you see?', [('Colored', 2)])
    b.skip_page('Count by 5', 'Count by 5 and write the missing numbers. Look at the last digit each time.',
                [(5, 5, 10, {4, 5, 6, 7, 8, 9}), (5, 5, 10, {1, 3, 5, 7, 9}), (30, 5, 10, {2, 3, 6, 7, 9}), (50, 5, 10, {1, 4, 5, 8, 9}), (0, 5, 10, {2, 4, 6, 8, 9})])
    b.skip_page('Count by 10', 'Count by 10 and write the missing numbers. Only the tens digit changes.',
                [(10, 10, 10, {3, 4, 5, 6, 7, 8, 9}), (10, 10, 10, {1, 2, 4, 6, 8}), (0, 10, 10, {2, 3, 5, 7, 9}), (3, 10, 10, {2, 3, 5, 6, 9}), (7, 10, 10, {1, 3, 4, 7, 8})])
    b.hundred_page('Hundred chart: count by 5 and 10', 'Count by 5 and color every number you land on yellow. Then count by 10 and circle those numbers.',
                   [('Yellow', 5), ('Circled', 10)])
    b.skip_page('Count by 3 and by 4', 'Count by 3 in the first three rows and by 4 in the last two. Write the missing numbers.',
                [(3, 3, 10, {3, 4, 5, 6, 7, 8, 9}), (3, 3, 10, {1, 2, 4, 6, 8}), (0, 3, 10, {2, 4, 5, 7, 9}), (4, 4, 10, {3, 4, 5, 6, 7, 8, 9}), (4, 4, 10, {1, 3, 4, 6, 8})])
    b.skip_page('What is the rule?', 'Work out what each row counts by. Write the rule in the small box, then fill in the missing numbers.',
                [(4, 2, 8, {5, 6, 7}), (15, 5, 8, {4, 6, 7}), (20, 10, 8, {5, 6, 7}), (6, 3, 8, {4, 6, 7}), (8, 4, 8, {5, 6, 7})], rule=False)
    b.mult_path('The count by 5 path', 'Start at 5 and count by 5 all the way to 60. Follow the numbers from Start to Finish. Move up, down, left or right.', 5, 5, 6, 12, ordered=True)

    # what is multiplying ------------------------------------------------------
    b.start('What is multiplying?', TEAL)
    b._lead = (176, lead_mul)
    b.groups_page('Equal groups', 'Look at the example. Then count the groups, count how many are in each group, and write how many in all.',
                  [(2, 3, 'star'), (3, 3, 'balloon'), (2, 5, 'flower'), (4, 2, 'car')], 2, 2)
    b.groups_page('How many in all?', 'Every group has the same number. Skip count the groups and write how many in all.',
                  [(3, 4, 'apple'), (2, 6, 'leaf'), (4, 3, 'kite'), (5, 2, 'boat'), (3, 5, 'heart'), (6, 2, 'cupcake')])
    b.groups_page('Write the groups', 'Count the groups. Count how many are in each group. Write both numbers, then how many in all.',
                  [(2, 4, 'ball'), (3, 2, 'rocket'), (4, 4, 'star'), (5, 3, 'tree'), (2, 7, 'apple'), (6, 3, 'umbrella')], write=True)
    b.eq_page('Add it again and again', 'Multiplying is adding the same number again and again. Add first. Then write the same answer for the times fact.',
              [('2+2+2=[6]', '3*2=[6]'), ('5+5+5=[15]', '3*5=[15]'), ('3+3+3+3=[12]', '4*3=[12]'), ('10+10+10=[30]', '3*10=[30]'),
               ('4+4+4=[12]', '3*4=[12]'), ('2+2+2+2+2=[10]', '5*2=[10]'), ('6+6=[12]', '2*6=[12]'), ('5+5+5+5=[20]', '4*5=[20]')], 2, 4, cap=22)
    b.jump_page('Jumps on the number line', 'Every jump is the same size. Count the jumps from 0 and write the number you land on.',
                [(3, 2), (2, 5), (4, 3), (3, 4), (5, 2)], hi=15)
    b.jump_page('Draw the jumps', 'Start at 0. Draw the equal jumps yourself, then write where you land.',
                [(2, 4), (4, 2), (3, 5), (2, 10), (6, 3)], hi=20, drawn=False)
    b._lead = (132, lead_arr)
    b.array_page('Rows of dots', 'Look at the example. Then count the rows, count the dots in one row, and write how many dots in all.',
                 [(2, 3), (3, 3), (2, 5), (4, 4)], 2, 2)
    b.array_page('Arrays', 'Count the rows and the dots in one row. Skip count the rows to find how many in all.',
                 [(3, 5), (4, 3), (2, 6), (5, 4), (3, 6), (4, 6)])
    b.array_page('Write the array', 'Count the rows. Count the dots in one row. Write both numbers, then how many in all.',
                 [(2, 4), (3, 4), (5, 5), (4, 7), (3, 8), (5, 6)], write=True)
    b.draw_array_page('Color the array', 'Color the rows it says, starting at the top left. Then count what you colored and write the answer.',
                      [(2, 3), (3, 5), (4, 2), (2, 8), (5, 3), (4, 6)])
    b.array_page('Turn it around', 'Each pair shows the same dots turned on their side. Write both answers. What do you notice?',
                 [(2, 5), (5, 2), (3, 4), (4, 3), (3, 6), (6, 3)], pair=True)

    def table(N, extra):
        b.learn_page(N, TIPS[N])
        b.eq_page('Practice the %d times table' % N, 'The facts are mixed up now, and some are turned around. In a few, the missing number is in the middle or at the start.', prac(rng, N), 4, 5, cap=24)
        extra()

    # tables 2, 5 and 10 ------------------------------------------------------------
    b.start('Tables 2, 5 and 10', MUST)
    table(2, lambda: b.mult_path('The path of twos', 'Go from Start to Finish. You may only step on answers from the 2 times table. Move up, down, left or right.', 2, 5, 6, 12))
    table(5, lambda: b.wheel_page('Times table wheels', 'Multiply the number in the middle by each number around it. Write the answers in the outer ring.', [5, 2]))
    table(10, lambda: b.machine_page('Times machines', 'Each machine multiplies. A number goes in, and the rule changes it. Write the number that comes out.',
                                     [(10, [3, 7, 5, 9, 6]), (5, [4, 2, 8, 6, 10]), (2, [7, 9, 4, 6, 8]), (10, [2, 10, 4, 8, 1])]))
    b.eq_page('Times 1 and times 0', 'One group of a number is just that number. No groups at all, or groups of nothing, make 0.',
              [F(1, 6), F(4, 0), F(8, 1), F(0, 9), F(1, 1), F(0, 5), F(7, 1), F(10, 0), F(1, 10), F(0, 0)], 2, 5)
    b.tabs = {2, 5, 10}
    b.color_page('Color by answer: the balloon', 'Work out each fact. Find the answer in the key and color the square.',
                 ['.........', '...RRR...', '..RRRRR..', '..RYRRR..', '..RRRRR..', '..RRRRR..', '...RRR...', '....R....', '....P....', '...P.....', '....P....', '.....P...'],
                 {'.': ('blue', [10, 20]), 'R': ('red', [30, 40]), 'Y': ('yellow', [50]), 'P': ('purple', [16, 18])}, mx=100)

    # tables 3, 4 and 6 --------------------------------------------------------------
    b.start('Tables 3, 4 and 6', CORAL)
    b.tabs = {3}
    table(3, lambda: b.color_page('Color by answer: the sailboat', 'Work out each fact. Find the answer in the key and color the square.',
                                  ['.........', '....R....', '....RR...', '....RRR..', '....RRRR.', '....R....', '.NNNNNNN.', '..NNNNN..', 'BBBBBBBBB', 'BBBBBBBBB'],
                                  {'.': ('yellow', [12, 15]), 'R': ('red', [18, 21]), 'N': ('brown', [24]), 'B': ('blue', [27, 30])}, mx=100))
    table(4, lambda: b.eq_page('Double, then double again', 'Times 4 is times 2 done twice. Double the number on the first line. Double that answer on the second line.',
                               [('2*3=[6]', '4*3=[12]'), ('2*5=[10]', '4*5=[20]'), ('2*6=[12]', '4*6=[24]'), ('2*8=[16]', '4*8=[32]'),
                                ('2*7=[14]', '4*7=[28]'), ('2*9=[18]', '4*9=[36]'), ('2*4=[8]', '4*4=[16]'), ('2*10=[20]', '4*10=[40]')], 2, 4, cap=24))
    table(6, lambda: b.mult_path('The path of sixes', 'Go from Start to Finish. You may only step on answers from the 6 times table. Move up, down, left or right.', 6, 5, 6, 12))
    b.wheel_page('Wheels for 3 and 4', 'Multiply the number in the middle by each number around it. Write the answers in the outer ring.', [3, 4])
    b.eq_page('Mixed practice: tables 3, 4 and 6', 'Three tables are mixed together. Read each fact carefully.', mixed(rng, [3, 4, 6], 20), 4, 5, cap=24)

    # tables 7, 8 and 9 --------------------------------------------------------------
    b.start('Tables 7, 8 and 9', TEAL)
    b.tabs = {7}
    table(7, lambda: b.color_page('Color by answer: the house', 'Work out each fact. Find the answer in the key and color the square.',
                                  ['.........', '....R....', '...RRR...', '..RRRRR..', '.RRRRRRR.', '..YYYYY..', '..YNYNY..', '..YYYYY..', '..YYNYY..', '..YYNYY..', 'GGGGGGGGG'],
                                  {'.': ('blue', [21]), 'R': ('red', [28, 35]), 'Y': ('yellow', [42, 49]), 'N': ('brown', [56]), 'G': ('green', [63])}, mx=100))
    table(8, lambda: b.machine_page('Times machines', 'Each machine multiplies. Write the number that comes out. Look at machines 2, 3 and 4: what do you notice?',
                                    [(7, [3, 6, 2, 8, 5]), (2, [3, 5, 7, 9, 6]), (4, [3, 5, 7, 9, 6]), (8, [3, 5, 7, 9, 6])]))
    table(9, lambda: b.wheel_page('Wheels for 9 and 8', 'Multiply the number in the middle by each number around it. Write the answers in the outer ring.', [9, 8]))
    b.array_page('Square numbers', 'When the rows and the dots in each row are the same, the array is a square. Write how many dots in all.',
                 [(2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (7, 7)])
    b.eq_page('Mixed practice: tables 7, 8 and 9', 'Three tables are mixed together. Read each fact carefully.', mixed(rng, [7, 8, 9], 20), 4, 5, cap=24)

    # mix it up -----------------------------------------------------------------------
    b.start('Mix it up', MUST)
    b.mtable_page('The times table chart', 'Pick a number at the side and a number at the top. Multiply them and write the answer where they meet. Some are done for you.',
                  {(r, q) for r in range(1, 11) for q in range(1, 11) if r == 1 or q == 1 or r == q or (r, q) in ((2, 5), (5, 2), (3, 4), (10, 6))})
    b.eq_page('Find the missing number', 'What number goes in the box to make the fact true? Think: which table is it in?',
              ['3*[5]=15', '[4]*2=8', '5*[6]=30', '[7]*10=70', '4*[4]=16', '[3]*6=18', '8*[2]=16', '[9]*3=27', '6*[6]=36', '[5]*9=45',
               '7*[4]=28', '[8]*5=40', '9*[2]=18', '[6]*7=42', '10*[10]=100', '[8]*8=64'], 4, 4, cap=24)
    b.eq_page('Both sides the same', 'The = sign means "the same as". Write the number that makes both sides equal.',
              ['2*6=[3]*4', '4*5=2*[10]', '3*8=[4]*6', '2*9=3*[6]', '4*10=[5]*8', '6*6=4*[9]', '2*8=[4]*4', '3*10=5*[6]'], 2, 4, cap=24)
    b.tf_page('Is it true?', 'Work out each one. Color Yes if it is true. Color No if it is not.',
              ['3*4=12', '5*5=20', '2*9=18', '6*3=16', '4*8=32', '7*5=30', '10*6=60', '9*3=28', '8*2=16', '7*7=49'], mx=100)
    b.cmp_page('Which is more?', 'Work out both cards. Color the card with the bigger answer.',
               [('3*5', '4*4'), ('2*9', '5*3'), ('6*4', '5*5'), ('7*3', '2*10'), ('8*4', '6*6'), ('9*5', '7*6')], mx=100)
    b.story_page('Story problems: equal groups', 'Read the story or listen to it. Write the times fact, then the answer.',
                 [('bowl', 3, 4, 'apple', True), ('vase', 4, 5, 'flower', True), ('row', 2, 6, 'car', True)])
    b.story_page('More story problems', 'Read the story or listen to it. Write the times fact, then the answer.',
                 [('bunch', 5, 3, 'balloon', True), ('tray', 6, 4, 'cupcake', True), ('page', 4, 8, 'star', True)])
    b.story_page('Story problems with bigger numbers', 'There is no picture this time. Draw the groups, or use a table you know. Write the times fact, then the answer.',
                 [('box', 7, 6, 'ball', False), ('row', 8, 9, 'tree', False), ('bag', 9, 7, 'apple', False)])
    b.eq_page('The tricky ten', 'These ten facts take the longest to learn. Take your time, and use a trick from the table pages.',
              [F(6, 7), F(7, 8), F(6, 8), F(8, 9), F(7, 7), F(6, 9), F(8, 8), F(7, 9), F(4, 7), F(8, 4)], 2, 5)
    b.tabs = None
    b.color_page('Color by answer: the apple tree', 'Work out each fact. Find the answer in the key and color the square.',
                 ['.........', '...GGG...', '..GGGGG..', '.GGGRGGG.', '.GGGGGRG.', '.GRGGGGG.', '..GGGGG..', '...GNG...', '....N....', '....N....', 'YYYYNYYYY'],
                 {'.': ('blue', [24, 36]), 'G': ('green', [42, 48]), 'R': ('red', [56]), 'N': ('brown', [54]), 'Y': ('yellow', [63])}, mx=100)

    # show what you know ----------------------------------------------------------------
    b.start('Show what you know', NAVY)
    b.eq_page('Two minute challenge: 2, 5 and 10', 'How many can you solve in two minutes? Try again another day and beat your score.', mixed(rng, [2, 5, 10], 30), 5, 6, compact=True)
    b.eq_page('Two minute challenge: 3, 4 and 6', 'How many can you solve in two minutes? Try again another day and beat your score.', mixed(rng, [3, 4, 6], 30), 5, 6, compact=True)
    b.eq_page('Two minute challenge: 7, 8 and 9', 'How many can you solve in two minutes? Try again another day and beat your score.', mixed(rng, [7, 8, 9], 30), 5, 6, compact=True)
    b.eq_page('Three minute challenge: all the tables', 'Every table is in here. How many can you solve in three minutes?', mixed(rng, [2, 3, 4, 5, 6, 7, 8, 9], 30, lo=3), 5, 6, compact=True)
    b.eq_page('Mixed review', 'Read each one carefully. Some boxes are at the start or in the middle.',
              ['4*6=[24]', '[3]*9=27', '7*[5]=35', '8*3=[24]', '[6]*6=36', '9*[4]=36', '10*7=[70]', '[2]*8=16', '5*[9]=45', '8*7=[56]'], 2, 5)
    b.mtable_page('The whole chart, on your own', 'Fill in the whole chart. Start with the tables you know best. Leave the hard ones for last.', set())

    # certificate
    c.setFillColor(CREAM); c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setStrokeColor(NAVY); c.setLineWidth(2.2); c.roundRect(30, 30, W - 60, H - 60, 18, stroke=1, fill=0)
    c.setStrokeColor(CORAL); c.setLineWidth(0.9); c.roundRect(40, 40, W - 80, H - 80, 12, stroke=1, fill=0)
    for x, y, r, col in [(0.16, 0.86, 10, MUST), (0.84, 0.86, 10, MUST), (0.16, 0.14, 8, TEAL), (0.84, 0.14, 8, CORAL)]:
        b.icon('star', W * x, H * y, r * 2, col)
    b.text(W / 2, H - 122, 'CERTIFICATE', 'InB', 12, TEAL, 'c')
    b.text(W / 2, H - 176, 'I know my times tables!', 'FrM', 36, INK, 'c', maxw=W - 110)
    ts = W * 0.12; gy = H * 0.585; gap = 10; x0 = W / 2 - (5 * ts + 4 * gap) / 2 + ts / 2
    for k, (v, col) in enumerate([(10, CORAL), ('x', NAVY), (10, TEAL), ('=', NAVY), (100, MUST)]):
        cx = x0 + k * (ts + gap)
        if isinstance(v, int): b.tile(cx, gy, ts, v, col, size=ts * (0.5 if v < 100 else 0.40), tcol=WHITE if col != MUST else INK)
        else: b.op(v, cx, gy, ts * 0.36, NAVY)
    y = gy - ts / 2 - 64
    b.text(W / 2, y, 'This certificate goes to', 'FrI', 17, SOFT, 'c'); b.hl(W * 0.24, W * 0.76, y - 54, col=INK, w=1)
    b.text(W / 2, y - 84, 'for learning the times tables from 1 to 10.', 'In', 12, INK, 'c', maxw=W - 110)
    b.hl(W * 0.18, W * 0.44, 96, col=INK, w=0.8); b.text(W * 0.31, 80, 'Date', 'InM', 9.5, SOFT, 'c')
    b.hl(W * 0.56, W * 0.82, 96, col=INK, w=0.8); b.text(W * 0.69, 80, 'Signed', 'InM', 9.5, SOFT, 'c')
    c.showPage(); b.n += 1

    # answer key ---------------------------------------------------------------
    b.start('Answer key', NAVY)
    colw = (b.w - 26) / 2; st = {'col': 0, 'y': 0, 'low': []}; bot = M + 22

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
            if t == 'learn': items = [', '.join(e['data'])]
            lines = []
            for it in items:
                tline = (lines[-1] + '     ' + it) if lines else it
                if not lines or plain or sw(tline, 'In', 10) > colw - 10: lines.append(it)
                else: lines[-1] = tline
            need = 22 + len(lines) * 15 + 2; x = room(need); y = st['y']; yy = y - 23
            for ln in lines: yy -= 11; b.text(x + 6, yy, ln, 'In', 10, INK, maxw=colw - 6); yy -= 4
        b.rbox(x, y - 15, lw_, 17, r=8.5, col=None, fill=TINT); b.text(x + lw_ / 2, y - 10.8, lab_, 'InB', 8.5, INK, 'c')
        b.text(x + lw_ + 8, y - 11, e['title'], 'InM', 10, INK, maxw=colw - lw_ - 8)
        st['y'] -= need + 6; b.hl(x, x + colw, st['y'] + 4, col=HAIR, w=0.6)
    y = min(st['low'] + [st['y']]) if st['col'] == 1 else st['y']
    if y - bot > 106:
        bh = 96; by = bot + 2; b.rbox(M, by, b.w, bh, r=14, col=None, fill=TINT)
        b.icon('star', M + 38, by + bh / 2, 30, MUST); b.icon('star', M + 62, by + bh / 2 + 22, 14, CORAL); b.icon('star', M + 60, by + bh / 2 - 24, 12, TEAL)
        b.text(M + 92, by + bh - 40, 'Well done, table master!', 'FrM', 20, INK)
        b.text(M + 92, by + bh - 62, 'Keep spotting equal groups in real life: egg boxes, windows, wheels, tiles.', 'In', 10.5, SOFT, maxw=b.w - 104)
        b.text(M + 92, by + bh - 80, 'More printables at inkwellandco.gumroad.com', 'InM', 10.5, CORAL)
    elif st['col'] == 1 and st['y'] - bot > 120:
        bh = 100; by = bot + 2; x = M + colw + 26; b.rbox(x, by, colw, bh, r=14, col=None, fill=TINT)
        b.icon('star', x + colw - 24, by + bh - 24, 16, MUST)
        b.text(x + 18, by + bh - 32, 'Well done, table master!', 'FrM', 16, INK, maxw=colw - 62)
        b.text(x + 18, by + bh - 54, 'Keep spotting equal groups in real life:', 'In', 10, SOFT, maxw=colw - 30)
        b.text(x + 18, by + bh - 68, 'egg boxes, windows, wheels, tiles.', 'In', 10, SOFT, maxw=colw - 30)
        b.text(x + 18, by + bh - 86, 'More printables at inkwellandco.gumroad.com', 'InM', 9.5, CORAL, maxw=colw - 30)
    b.foot()
    c.save()
    return b


if __name__ == '__main__':
    import os
    os.makedirs(OUT, exist_ok=True); allw = []
    for size, tag, fn in [(letter, 'US Letter', 'Multiplication_Worksheets_Times_Tables_1_to_10_US_Letter.pdf'), (A4, 'A4', 'Multiplication_Worksheets_Times_Tables_1_to_10_A4.pdf')]:
        b = build(OUT + fn, size, tag)
        toc = dict(b.seen); toc['_pages'] = b.n - 1
        WARN[:] = []
        b = build(OUT + fn, size, tag, toc=toc); allw += WARN
        print(tag, 'pages', b.n - 1, 'sections', b.seen)
        json.dump({'key': b.key, 'marks': b.man, 'pages': b.n - 1}, open(OUT + fn.replace('.pdf', '.json'), 'w'), indent=1)
    for w_ in allw: print('WARN', w_)
    print('WARNINGS', len(allw))
