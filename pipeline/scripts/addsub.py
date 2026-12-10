# Addition and Subtraction to 20 Worksheets: kids worksheet bundle (rotation C).
# Builds US Letter and A4 PDFs into /home/claude/book/out/addsub/ and a manifest JSON (every equation as shown,
# every object, dot, cross and number line hop as drawn, every answer) that verify_addsub.py checks.
# Must print WARNINGS 0. Reuses the page frame and the 15 icons of numbers_1_20.py, so keep both files.
import sys, re
sys.dont_write_bytecode = True
import numbers_1_20 as nb
from numbers_1_20 import *

NAME = nb.NAME = 'Addition and Subtraction to 20 Worksheets'
OUT = '/home/claude/book/out/addsub/'
MIN = '−'
BLUE = HexColor('#3B6FB6'); GREEN = HexColor('#5B9A68'); PURPLE = HexColor('#7A5BA6'); GREY = HexColor('#BFC3CF')
CRAY = {'red': CORAL, 'blue': BLUE, 'yellow': MUST, 'green': GREEN, 'purple': PURPLE}

JOIN = {'apple': ('in a bowl', 'are put in the bowl'), 'car': ('in the car park', 'drive in'), 'boat': ('on the lake', 'sail in'),
        'balloon': ('at the party', 'are blown up'), 'cupcake': ('on a plate', 'are put on the plate'), 'kite': ('in the sky', 'go up'),
        'star': ('in the sky', 'come out'), 'flower': ('in a vase', 'are added'), 'leaf': ('on the ground', 'fall down'),
        'ball': ('in a box', 'are dropped in'), 'rocket': ('on the launch pad', 'roll out')}
TAKE = {'apple': ('in a bowl', 'are eaten'), 'car': ('in the car park', 'drive away'), 'boat': ('on the lake', 'sail away'),
        'balloon': ('at the party', 'pop'), 'cupcake': ('on a plate', 'are eaten'), 'kite': ('in the sky', 'come down'),
        'flower': ('in a vase', 'are taken out'), 'leaf': ('on a branch', 'blow away'), 'ball': ('in a box', 'roll away'),
        'umbrella': ('by the door', 'are taken outside'), 'rocket': ('on the launch pad', 'blast off')}


def P(s):
    """'3+[4]=7' gives the tokens as shown (None is an empty number box, '?' an empty sign circle) and the hidden values."""
    shown = []; hid = []
    for t in re.findall(r'\[[^\]]+\]|\d+|[+\-=]', s.replace(' ', '')):
        if t[0] == '[':
            v = t[1:-1]
            if v in '+-': shown.append('?'); hid.append('plus' if v == '+' else 'minus')
            else: shown.append(None); hid.append(v)
        elif t.isdigit(): shown.append(int(t))
        else: shown.append(t)
    return shown, hid


def val(s): return eval(s)


class MBook(Book):
    def __init__(self, path, size, tag, toc=None):
        Book.__init__(self, path, size, tag, toc)
        self.c.setSubject('Printable addition and subtraction worksheets for kids. For personal use.')
        self.rng = random.Random(2020); self._lead = None

    def head(self, title, instr, name=True):
        top = Book.head(self, title, instr, name)
        if self._lead:
            h, fn = self._lead; self._lead = None
            self.rbox(self.m, top - h, self.w, h, r=14, col=None, fill=TINT)
            fn(self, self.m, top - h, self.w, h); top -= h + 8
        return top

    def grid(self, top, bot, cols, rows):
        cw = self.w / cols; ch = (top - bot) / rows
        return [(self.m + (i % cols) * cw, top - (i // cols) * ch, cw, ch) for i in range(cols * rows)]

    def mark(self, item, typ, **kw):
        d = {'page': self.n, 'item': item, 'type': typ}; d.update(kw); self.man.append(d)

    # ---------------------------------------------------------------- equations
    def op(self, o, cx, cy, s, col=INK):
        c = self.c; c.setStrokeColor(col); c.setLineWidth(s * 0.19); c.setLineCap(1); h = s * 0.5
        if o == '+': c.line(cx - h, cy, cx + h, cy); c.line(cx, cy - h, cx, cy + h)
        elif o == '-': c.line(cx - h, cy, cx + h, cy)
        elif o == '=': c.line(cx - h, cy + s * 0.24, cx + h, cy + s * 0.24); c.line(cx - h, cy - s * 0.24, cx + h, cy - s * 0.24)
        c.setLineCap(0)

    def eqw(self, toks, size):
        ws = []
        for t in toks:
            if isinstance(t, int): ws.append(sw(str(t), 'InB', size))
            elif t is None: ws.append(size * 1.38)
            elif t == '?': ws.append(size * 0.98)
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
            else: self.op(t, mx, cy, size * 0.46, col)
            x += w + size * 0.30
        return tot

    def track(self, top, hi):
        """A number track from 0 to hi across the page, as a helper. Returns the new top."""
        n = hi + 1; cw = min(30, self.w / n); x0 = self.W / 2 - cw * n / 2; c = self.c
        for i in range(n):
            self.rbox(x0 + i * cw + 1.5, top - 26, cw - 3, 24, r=6, col=None, fill=TINT if i % 5 else CREAM)
            self.text(x0 + i * cw + cw / 2, top - 18.4, str(i), 'InB', 11.5 if hi <= 10 else 10.5, INK if i % 5 else CORAL, 'c')
        return top - 36

    def eq_page(self, title, instr, specs, cols, rows, mx=10, cap=30, track=None, compact=False):
        top = self.head(title, instr)
        if track: top = self.track(top, track)
        top, bot = self.area(top)
        if compact:
            bot += 44
            self.rbox(self.m, bot - 40, self.w, 34, r=12, col=None, fill=TINT)
            self.text(self.m + 18, bot - 27, 'Time', 'InB', 11, INK); self.hl(self.m + 52, self.m + 150, bot - 29, col=INK, w=0.8)
            self.text(self.W - self.m - 150, bot - 27, 'Score', 'InB', 11, INK); self.hl(self.W - self.m - 112, self.W - self.m - 58, bot - 29, col=INK, w=0.8)
            self.text(self.W - self.m - 18, bot - 27, 'out of %d' % len(specs), 'In', 11, INK, 'r')
        items = []; data = []
        par = [[P(s) for s in (sp if isinstance(sp, tuple) else (sp,))] for sp in specs]
        cells = self.grid(top, bot, cols, rows); cw, ch = cells[0][2], cells[0][3]
        nl = max(len(p) for p in par)
        w1 = max(self.eqw(sh, 1.0)[1] for p in par for sh, _ in p)
        size = min(cap, (cw - (26 if compact else 30)) / w1, ch * (0.36 if nl == 1 else 0.24))
        for i, ((x, yt, _, _), p) in enumerate(zip(cells, par)):
            if compact:
                self.text(x + 3, yt - ch / 2 - 2.6, str(i + 1), 'InB', 7, SOFT)
                if i // cols < rows - 1: self.hl(x + 4, x + cw - 4, yt - ch, col=HAIR, w=0.6)
            else:
                self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5)
            cx = x + cw / 2 + (7 if compact else 0)
            for k, (sh, hid) in enumerate(p):
                cy = yt - ch / 2 + (nl - 1) * size * 0.85 - k * size * 1.7 - (0 if compact or nl > 1 else 2)
                self.eq(cx, cy, sh, size)
            items.append([sh for sh, _ in p]); data.append(', '.join(v for _, hid in p for v in hid))
        self.ans('text', data, note={'t': 'eq', 'items': items, 'max': mx})
        self.foot()

    # ---------------------------------------------------------------- pictures
    def rowsof(self, n, per):
        if per == 'pat': return PAT[n] if n in PAT else [5] * (n // 5) + ([n % 5] if n % 5 else [])
        return [per] * (n // per) + ([n % per] if n % per else [])

    def spots(self, cx, cy, n, s, per='pat', pitch=1.12):
        rows = self.rowsof(n, per); out = []; mc = max(rows) if rows else 0
        y0 = cy + (len(rows) - 1) * s * pitch / 2
        for ri, k in enumerate(rows):
            x0 = cx - ((mc if per != 'pat' else k) - 1) * s * pitch / 2
            for j in range(k): out.append((x0 + j * s * pitch, y0 - ri * s * pitch))
        return out

    def empty(self, cx, cy, s):
        self.rbox(cx - s / 2, cy - s / 2, s, s, r=s * 0.25, col=LINE, lw=1, dash=(3, 3))

    def cross(self, cx, cy, s):
        c = self.c; c.setStrokeColor(INK); c.setLineWidth(max(1.6, s * 0.09)); c.setLineCap(1); h = s * 0.46
        c.line(cx - h, cy - h, cx + h, cy + h); c.line(cx - h, cy + h, cx + h, cy - h); c.setLineCap(0)

    def pic_add(self, title, instr, items, cols=2, rows=3, write=False, mx=10):
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []
        for i, ((x, yt, cw, ch), (a, b, kind)) in enumerate(zip(self.grid(top, bot, cols, rows), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5)
            esz = min(27, ch * 0.15); ey = yt - ch + 16 + esz * 0.7; py = (yt - 12 + ey + esz * 0.8) / 2
            gw = cw * 0.33; ph = (yt - 16) - (ey + esz * 0.9)
            for (n, gx, col, tg) in [(a, x + cw * 0.25, CORAL, 'a'), (b, x + cw * 0.75, TEAL, 'b')]:
                if n == 0: self.empty(gx, py, 34); continue
                rws = self.rowsof(n, 'pat'); s = min(30, gw / (max(rws) * 1.12), ph / (len(rws) * 1.12))
                for (px, pyy) in self.spots(gx, py, n, s): self.icon(kind, px, pyy, s, col, False, '%d:%s' % (i + 1, tg))
            self.op('+', x + cw / 2, py, 15, INK)
            toks = [None, '+', None, '=', None] if write else [a, '+', b, '=', None]
            self.eq(x + cw / 2, ey, toks, esz)
            data.append('%d + %d = %d' % (a, b, a + b) if write else str(a + b)); note.append({'shown': toks, 'kind': kind})
        self.ans('text', data, note={'t': 'picadd', 'items': note, 'max': mx, 'write': write})
        self.foot()

    def pic_sub(self, title, instr, items, cols=2, rows=3, cross=True, mx=10):
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []
        for i, ((x, yt, cw, ch), (n, k, kind)) in enumerate(zip(self.grid(top, bot, cols, rows), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5)
            esz = min(27, ch * 0.15); ey = yt - ch + 16 + esz * 0.7; ptop = yt - 16; pbot = ey + esz * 0.9
            if not cross:
                self.text(x + cw / 2 + 8, yt - 26, 'Cross out %d' % k, 'InB', 12, CORAL, 'c'); ptop -= 18
            per = 5 if n <= 10 else 10; rws = self.rowsof(n, per)
            s = min(30, (cw - 56) / (per * 1.12), (ptop - pbot) / (len(rws) * 1.12))
            pts = self.spots(x + cw / 2 + 4, (ptop + pbot) / 2, n, s, per)
            for j, (px, py) in enumerate(pts):
                gone = cross and j >= n - k
                self.icon(kind, px, py, s, GREY if gone else RINGS[i % 5], False, '%d:a' % (i + 1))
                if gone: self.cross(px, py, s); self.mark('%d:x' % (i + 1), 'cross')
            toks = [n, '-', k, '=', None]; self.eq(x + cw / 2, ey, toks, esz)
            data.append(str(n - k)); note.append({'shown': toks, 'kind': kind})
        self.ans('text', data, note={'t': 'picsub', 'items': note, 'max': mx, 'cross': cross})
        self.foot()

    def dots_add(self, title, instr, items, cols=2, rows=4, mx=20):
        """Each addend is one row of dots, so a double shows as two matching rows."""
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []
        for i, ((x, yt, cw, ch), (a, b)) in enumerate(zip(self.grid(top, bot, cols, rows), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5)
            esz = min(24, ch * 0.19); ey = yt - ch + 14 + esz * 0.7; mxn = max(a, b, 1); c = self.c
            d = min(24, (cw - 60) / (max(mxn, 6) * 1.1), ((yt - 14) - (ey + esz * 0.9)) / 2.5)
            py = (yt - 14 + ey + esz * 0.8) / 2; x0 = x + cw / 2 + 4 - (mxn - 1) * d * 1.1 / 2
            if a == 0 and b == 0: self.empty(x + cw / 2 + 4, py + d * 0.62, d); self.empty(x + cw / 2 + 4, py - d * 0.62, d)
            for (n, yy, col, tg) in [(a, py + d * 0.6, CORAL, 'a'), (b, py - d * 0.6, BLUE, 'b')]:
                for j in range(n):
                    c.setFillColor(col); c.circle(x0 + j * d * 1.1, yy, d * 0.44, stroke=0, fill=1); self.mark('%d:%s' % (i + 1, tg), 'dot')
            toks = [a, '+', b, '=', None]; self.eq(x + cw / 2 + 4, ey, toks, esz)
            data.append(str(a + b)); note.append({'shown': toks})
        self.ans('text', data, note={'t': 'dots', 'items': note, 'max': mx})
        self.foot()

    # ---------------------------------------------------------------- ten frames
    def frame2(self, x, y, cell, dots, rec):
        """One ten frame, top left corner (x, y). dots is a list of (colour, tag, crossed), filled along the top row first."""
        c = self.c; c.setFillColor(WHITE); c.setStrokeColor(INK); c.setLineWidth(max(0.8, cell * 0.05))
        c.rect(x, y - 2 * cell, 5 * cell, 2 * cell, stroke=1, fill=1)
        c.setLineWidth(max(0.5, cell * 0.03)); c.line(x, y - cell, x + 5 * cell, y - cell)
        for i in range(1, 5): c.line(x + i * cell, y, x + i * cell, y - 2 * cell)
        for i, (col, tg, gone) in enumerate(dots):
            px = x + (i % 5 + 0.5) * cell; py = y - (i // 5 + 0.5) * cell
            c.setFillColor(GREY if gone else col); c.circle(px, py, cell * 0.33, stroke=0, fill=1); self.mark('%d:%s' % (rec, tg), 'dot')
            if gone: self.cross(px, py, cell * 0.62); self.mark('%d:x' % rec, 'cross')

    def frames2(self, cx, ytop, cell, dots, rec, double=False):
        if not double: self.frame2(cx - 2.5 * cell, ytop, cell, dots, rec); return
        gap = cell * 0.6
        self.frame2(cx - 5 * cell - gap / 2, ytop, cell, dots[:10], rec); self.frame2(cx + gap / 2, ytop, cell, dots[10:], rec)

    def frame_page(self, title, instr, items, mode='add', double=False, cols=2, rows=3, mx=10):
        """mode add: a dots and b dots in two colours. sub: n dots, the last k crossed. make: n dots, how many more to fill the frame.
        ten: a + b shown across two frames, with the sentence a + b = 10 + [ ] = [ ]."""
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []
        for i, ((x, yt, cw, ch), (a, b)) in enumerate(zip(self.grid(top, bot, cols, rows), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5)
            esz = min(26 if mode != 'ten' else 21, ch * 0.15); ey = yt - ch + 16 + esz * 0.7; ptop = yt - 18; pbot = ey + esz * 0.95
            cell = min((cw - 44) / 10.6, (ptop - pbot) / 2, 24) if double else min((cw - 80) / 5, (ptop - pbot) / 2, 31)
            if mode in ('add', 'ten'): dots = [(CORAL, 'a', False)] * a + [(BLUE, 'b', False)] * b
            elif mode == 'sub': dots = [(RINGS[i % 5], 'a', j >= a - b) for j in range(a)]
            else: dots = [(RINGS[i % 5], 'a', False)] * a
            self.frames2(x + cw / 2 + 6, (ptop + pbot) / 2 + cell, cell, dots, i + 1, double)
            if mode == 'add': toks = [a, '+', b, '=', None]; data.append(str(a + b))
            elif mode == 'sub': toks = [a, '-', b, '=', None]; data.append(str(a - b))
            elif mode == 'make': toks = [a, '+', None, '=', b]; data.append(str(b - a))
            else: toks = [a, '+', b, '=', 10, '+', None, '=', None]; data.append('%d, %d' % (a + b - 10, a + b))
            self.eq(x + cw / 2 + (6 if mode != 'ten' else 4), ey, toks, esz)
            note.append({'shown': toks})
        self.ans('text', data, note={'t': 'frame', 'mode': mode, 'items': note, 'max': mx})
        self.foot()

    # ---------------------------------------------------------------- number lines
    def nline(self, x1, x2, y, hi, hop=None, rec=None):
        c = self.c; sp = (x2 - x1) / hi; c.setStrokeColor(INK); c.setLineWidth(1.4); c.setLineCap(1); c.line(x1 - 10, y, x2 + 10, y)
        for i in range(hi + 1):
            big = i % 5 == 0; c.setLineWidth(1.4 if big else 1.0); c.line(x1 + i * sp, y - (6 if big else 4.5), x1 + i * sp, y + (6 if big else 4.5))
            self.text(x1 + i * sp, y - 21, str(i), 'InB' if big else 'InM', 11.5 if hi <= 10 else 10, INK, 'c')
        c.setLineCap(0)
        if hop:
            st, k, d = hop; col = TEAL if d > 0 else CORAL
            for j in range(k):
                a = st + d * j; b = a + d; xa = x1 + a * sp; xb = x1 + b * sp; hh = min(sp * 0.62, 24)
                p = c.beginPath(); p.moveTo(xa, y + 8); p.curveTo(xa, y + 8 + hh * 1.3, xb, y + 8 + hh * 1.3, xb, y + 8)
                c.setStrokeColor(col); c.setLineWidth(1.6); c.drawPath(p, stroke=1, fill=0)
                p = c.beginPath(); p.moveTo(xb, y + 6.5); p.lineTo(xb - 3.6, y + 13.5); p.lineTo(xb + 3.6, y + 13.5); p.close()
                c.setFillColor(col); c.drawPath(p, stroke=0, fill=1)
                self.mark(rec, 'hop', a=a, b=b)
            c.setFillColor(col); c.circle(x1 + st * sp, y, 4.6, stroke=0, fill=1)

    def line_page(self, title, instr, items, hi=10, drawn=True, mx=10):
        top = self.head(title, instr); top, bot = self.area(top); n = len(items); rh = (top - bot) / n; data = []; note = []
        for i, (a, o, b) in enumerate(items):
            yt = top - rh * i
            self.rbox(self.m + 5, yt - rh + 5, self.w - 10, rh - 10, r=14, col=HAIR, lw=1)
            self.badge(self.m + 24, yt - 26, i + 1, col=INK, r=8.5)
            toks = [a, o, b, '=', None]; self.eq(self.m + 46, yt - 27, toks, min(22, rh * 0.2), align='l')
            self.nline(self.m + 36, self.W - self.m - 36, yt - rh + 40, hi, (a, b, 1 if o == '+' else -1) if drawn else None, i + 1)
            data.append(str(a + b if o == '+' else a - b)); note.append({'shown': toks})
        self.ans('text', data, note={'t': 'line', 'items': note, 'hi': hi, 'drawn': drawn, 'max': mx})
        self.foot()

    # ---------------------------------------------------------------- bonds and families
    def bubble(self, cx, cy, r, v, col):
        c = self.c; c.setStrokeColor(INK); c.setLineWidth(1.3); c.setFillColor(WHITE if v is None else col); c.circle(cx, cy, r, stroke=1, fill=1)
        if v is not None: self.text(cx, cy - r * 0.30, str(v), 'InB', r * 0.86, INK, 'c')

    def bond_page(self, title, instr, items, cols=3, rows=3, mx=10):
        """items: (whole, part, part, index of the hidden one: 0 whole, 1 or 2 a part)."""
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []; c = self.c
        for i, ((x, yt, cw, ch), (wh, p1, p2, hd)) in enumerate(zip(self.grid(top, bot, cols, rows), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5)
            r = min(27, ch * 0.165, cw * 0.15); cx = x + cw / 2; ty = yt - ch * 0.30; by = yt - ch * 0.70; dx = min(cw * 0.24, r * 1.9)
            c.setStrokeColor(INK); c.setLineWidth(1.3); c.line(cx, ty, cx - dx, by); c.line(cx, ty, cx + dx, by)
            vals = [wh, p1, p2]; sh = [None if k == hd else v for k, v in enumerate(vals)]
            self.bubble(cx, ty, r * 1.08, sh[0], CREAM); self.bubble(cx - dx, by, r, sh[1], TINT); self.bubble(cx + dx, by, r, sh[2], TINT)
            data.append(str(vals[hd])); note.append({'whole': sh[0], 'parts': [sh[1], sh[2]]})
        self.ans('text', data, note={'t': 'bond', 'items': note, 'max': mx})
        self.foot()

    def family_page(self, title, instr, fams, mx=10):
        top = self.head(title, instr); top, bot = self.area(top); n = len(fams); rh = (top - bot) / n; data = []; note = []; c = self.c
        for i, (wh, p1, p2) in enumerate(fams):
            yt = top - rh * i; x = self.m
            self.rbox(x + 5, yt - rh + 5, self.w - 10, rh - 10, r=14, col=HAIR, lw=1); self.badge(x + 24, yt - 24, i + 1, col=INK, r=8.5)
            hw = min(150, self.w * 0.30); hx = x + 46 + hw / 2; hb = yt - rh + 24; hh = rh - 50          # a house: roof and wall
            col = RINGS[i % 5]
            p = c.beginPath(); p.moveTo(hx - hw / 2 - 8, hb + hh * 0.52); p.lineTo(hx, hb + hh); p.lineTo(hx + hw / 2 + 8, hb + hh * 0.52); p.close()
            c.setFillColor(col); c.setStrokeColor(col); c.setLineJoin(1); c.setLineWidth(6); c.drawPath(p, stroke=1, fill=1); c.setLineJoin(0)
            self.rbox(hx - hw / 2, hb, hw, hh * 0.52, r=4, col=None, fill=TINT)
            r = min(21, hh * 0.15)
            self.bubble(hx, hb + hh * 0.70, r, wh, WHITE); self.bubble(hx - hw * 0.24, hb + hh * 0.26, r, p1, WHITE); self.bubble(hx + hw * 0.24, hb + hh * 0.26, r, p2, WHITE)
            ex = hx + hw / 2 + 30; ew = self.W - self.m - 16 - ex; esz = min(19, ew / 2 / 6.6, rh * 0.12)
            for k, o in enumerate(['+', '+', '-', '-']):
                self.eq(ex + ew * (0.25 + 0.5 * (k % 2)), yt - rh * (0.33 if k < 2 else 0.68), [None, o, None, '=', None], esz)
            data.append('%d + %d = %d,  %d + %d = %d,  %d %s %d = %d,  %d %s %d = %d' % (p1, p2, wh, p2, p1, wh, wh, MIN, p1, p2, wh, MIN, p2, p1))
            note.append([wh, p1, p2])
        self.ans('plain', data, note={'t': 'family', 'items': note, 'max': mx})
        self.foot()

    # ---------------------------------------------------------------- yes or no, compare
    def tf_page(self, title, instr, specs, mx=10):
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []; c = self.c
        for i, ((x, yt, cw, ch), s) in enumerate(zip(self.grid(top, bot, 2, len(specs) // 2), specs)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - ch / 2, i + 1, col=INK, r=8.5)
            toks = P(s)[0]; self.eq(x + 42, yt - ch / 2, toks, min(22, ch * 0.3, (cw - 136) / self.eqw(toks, 1.0)[1]), align='l')
            for k, lab in enumerate(['Yes', 'No']):
                cx = x + cw - 64 + k * 38; c.setStrokeColor(INK); c.setLineWidth(1); c.setFillColor(WHITE); c.circle(cx, yt - ch / 2, 16, stroke=1, fill=1)
                self.text(cx, yt - ch / 2 - 3.4, lab, 'InB', 9.5, INK, 'c')
            l, r = s.split('='); data.append('Yes' if val(l) == val(r) else 'No'); note.append(toks)
        self.ans('text', data, note={'t': 'tf', 'items': note, 'max': mx})
        self.foot()

    def cmp_page(self, title, instr, pairs, mx=10):
        top = self.head(title, instr); top, bot = self.area(top); n = len(pairs); rh = (top - bot) / n; data = []; note = []
        for i, (l, r) in enumerate(pairs):
            yt = top - rh * i; cy = yt - rh / 2; cwd = (self.w - 70) / 2; tl = P(l)[0]; tr = P(r)[0]
            self.badge(self.m + 12, cy, i + 1, col=INK, r=8.5)
            for k, t in enumerate([tl, tr]):
                x = self.m + 34 + k * (cwd + 16)
                self.rbox(x, yt - rh + 7, cwd - 8, rh - 14, r=14, col=INK, lw=1.1, fill=WHITE); self.eq(x + (cwd - 8) / 2, cy, t, min(26, rh * 0.3))
            a, b = val(l), val(r); data.append('%s, %d' % ('left' if a > b else 'right', max(a, b))); note.append([tl, tr])
        self.ans('text', data, note={'t': 'cmp', 'items': note, 'max': mx})
        self.foot()

    # ---------------------------------------------------------------- stories
    def story_page(self, title, instr, stories, mx=10):
        """stories: (type, a, b, kind[, kind2]). join a + b, take a - b, part a in all with b of one colour, compare a against b."""
        top = self.head(title, instr); top, bot = self.area(top); n = len(stories); rh = (top - bot) / n; data = []; note = []
        for i, st in enumerate(stories):
            typ, a, b, kind = st[:4]; yt = top - rh * i; x = self.m; pl = PLURAL[kind]
            self.rbox(x + 5, yt - rh + 5, self.w - 10, rh - 10, r=14, col=HAIR, lw=1); self.badge(x + 24, yt - 24, i + 1, col=INK, r=8.5)
            tw = self.w * 0.50; px = x + 46 + tw + 14; pw = self.W - self.m - 18 - px
            if typ == 'join':
                txt = 'There are %d %s %s. %d more %s. How many %s are there now?' % (a, pl, JOIN[kind][0], b, JOIN[kind][1], pl); o = '+'; res = a + b
            elif typ == 'take':
                txt = 'There are %d %s %s. %d %s. How many %s are left?' % (a, pl, TAKE[kind][0], b, TAKE[kind][1], pl); o = '-'; res = a - b
            elif typ == 'part':
                txt = 'There are %d %s. %d are red and the rest are blue. How many %s are blue?' % (a, pl, b, pl); o = '-'; res = a - b
            else:
                k2 = st[4]; txt = 'There are %d %s and %d %s. How many more %s than %s are there?' % (a, pl, b, PLURAL[k2], pl, PLURAL[k2]); o = '-'; res = a - b
            yy = self.para(x + 46, yt - 30, tw, txt, 'InM', 13, 19, INK)
            self.eq(x + 46, yt - rh + 54, [None, o, None, '=', None], 18, align='l')
            self.text(x + 46, yt - rh + 21, 'Answer', 'InB', 10.5, SOFT)
            self.rbox(x + 92, yt - rh + 12, 34, 25, r=6, col=INK, lw=1, fill=WHITE); self.text(x + 134, yt - rh + 21, pl, 'InM', 12, INK)
            self.rbox(px, yt - rh + 14, pw, rh - 28, r=10, col=None, fill=TINT)
            cx = px + pw / 2; cy = yt - rh / 2; ph = rh - 44
            if typ in ('join', 'cmp'):
                k2 = kind if typ == 'join' else st[4]; per = 5
                ra = self.rowsof(a, per); rb = self.rowsof(b, per); nr = len(ra) + len(rb)
                s = min(24, (pw - 16) / (per * 1.12), (ph - 8) / (nr * 1.12 + 0.3))
                ya = cy + (len(rb) * 1.12 + 0.3) * s / 2; yb = cy - (len(ra) * 1.12 + 0.3) * s / 2
                for (px_, py_) in self.spots(cx, ya, a, s, per): self.icon(kind, px_, py_, s, CORAL, False, '%d:a' % (i + 1))
                for (px_, py_) in self.spots(cx, yb, b, s, per): self.icon(k2, px_, py_, s, TEAL, False, '%d:b' % (i + 1))
            else:
                per = 5; rws = self.rowsof(a, per); s = min(26, (pw - 16) / (per * 1.12), (ph - 4) / (len(rws) * 1.12))
                for j, (px_, py_) in enumerate(self.spots(cx, cy, a, s, per)):
                    self.icon(kind, px_, py_, s, (CORAL if j < b else BLUE) if typ == 'part' else RINGS[(i + 2) % 5], False, '%d:%s' % (i + 1, ('a' if j < b else 'b') if typ == 'part' else 'a'))
            a_, b_ = (a, b)
            data.append('%d %s %d = %d %s' % (a_, '+' if o == '+' else MIN, b_, res, pl)); note.append({'type': typ, 'text': txt, 'kinds': list(st[3:])})
        self.ans('text', data, note={'t': 'story', 'items': note, 'max': mx})
        self.foot()

    # ---------------------------------------------------------------- machines and table
    def machine_page(self, title, instr, machines, mx=10):
        """machines: (op, k, inputs)."""
        top = self.head(title, instr); top, bot = self.area(top); data = []; note = []; c = self.c
        for i, ((x, yt, cw, ch), (o, k, ins)) in enumerate(zip(self.grid(top, bot, 2, 2), machines)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK, r=8.5); col = RINGS[i % 5]
            lab = ('Add %d' if o == '+' else 'Take away %d') % k; lw_ = sw(lab, 'InB', 15) + 36; cx = x + cw / 2
            self.rbox(cx - lw_ / 2, yt - 52, lw_, 30, r=15, col=None, fill=col); self.text(cx, yt - 42, lab, 'InB', 15, WHITE, 'c')
            tw = min(cw - 70, 190); rh = min(40, (ch - 104) / (len(ins) + 1)); ty = yt - 66; x0 = cx - tw / 2
            self.text(x0 + tw * 0.25, ty - rh * 0.62, 'In', 'InB', 11.5, SOFT, 'c'); self.text(x0 + tw * 0.75, ty - rh * 0.62, 'Out', 'InB', 11.5, SOFT, 'c')
            for j, v in enumerate(ins):
                y = ty - rh * (j + 1)
                self.rbox(x0, y - rh + 3, tw * 0.5 - 14, rh - 6, r=8, col=None, fill=TINT); self.text(x0 + tw * 0.25 - 7, y - rh / 2 - 6.5, str(v), 'InB', 18, INK, 'c')
                c.setStrokeColor(col); c.setLineWidth(1.6); c.setLineCap(1); c.line(cx - 8, y - rh / 2, cx + 6, y - rh / 2)
                c.line(cx + 2, y - rh / 2 + 4, cx + 6, y - rh / 2); c.line(cx + 2, y - rh / 2 - 4, cx + 6, y - rh / 2); c.setLineCap(0)
                self.rbox(x0 + tw * 0.5 + 14, y - rh + 3, tw * 0.5 - 14, rh - 6, r=8, col=INK, lw=1, fill=WHITE)
            data.append(', '.join(str(v + k if o == '+' else v - k) for v in ins)); note.append({'rule': lab, 'in': list(ins)})
        self.ans('text', data, note={'t': 'machine', 'items': note, 'max': mx})
        self.foot()

    def table_page(self, title, instr, heads, given):
        top = self.head(title, instr); top, bot = self.area(top); n = len(heads) + 1; c = self.c
        cs = min((self.w - 10) / n, (top - bot - 10) / n); x0 = self.W / 2 - cs * n / 2; y0 = top - (top - bot - cs * n) / 2
        for r in range(n):
            for q in range(n):
                x = x0 + q * cs; y = y0 - (r + 1) * cs; hd = r == 0 or q == 0
                fill = NAVY if (r == 0 and q == 0) else (CORAL if r == 0 else (TEAL if q == 0 else WHITE))
                self.rbox(x + 2, y + 2, cs - 4, cs - 4, r=9, col=None if hd else LINE, lw=1, fill=fill)
                if r == 0 and q == 0: self.op('+', x + cs / 2, y + cs / 2, cs * 0.26, WHITE)
                elif hd: self.text(x + cs / 2, y + cs / 2 - cs * 0.125, str(heads[q - 1] if r == 0 else heads[r - 1]), 'InB', cs * 0.36, WHITE, 'c')
                elif (r - 1, q - 1) in given: self.text(x + cs / 2, y + cs / 2 - cs * 0.115, str(heads[r - 1] + heads[q - 1]), 'InM', cs * 0.33, SOFT, 'c')
        data = ['Row %d: %s' % (h, ', '.join(str(h + g) for g in heads)) for h in heads]
        self.ans('plain', data, note={'t': 'table', 'heads': list(heads)})
        self.foot()

    # ---------------------------------------------------------------- color by answer, path
    def expr_for(self, v, mx, used=None, ops='+-'):
        """A random expression with the value v, numbers up to mx."""
        for _ in range(200):
            if self.rng.choice(ops) == '+':
                a = self.rng.randint(max(0, v - min(v, 10)), min(v, 10)); s = '%d+%d' % (a, v - a)
                if v - a > 10 or (v > 4 and 0 in (a, v - a)): continue
            else:
                b = self.rng.randint(1, min(9, mx - v)) if mx - v >= 1 else 0
                if b == 0: continue
                s = '%d-%d' % (v + b, b)
            if used is None or s not in used: return s
        return s

    def color_page(self, title, instr, pic, key, mx=10, ops='+-'):
        """pic: rows of letters. key: letter gives (colour name, list of answers)."""
        top = self.head(title, instr); top, bot = self.area(top); rows = len(pic); cols = len(pic[0]); c = self.c
        x = self.m; chips = [(v, nm) for L, (nm, vals) in key.items() for v in vals]; chips.sort()
        cwd = self.w / len(chips)
        for k, (v, nm) in enumerate(chips):
            cx = x + cwd * (k + 0.5); wd = min(cwd - 8, 96)
            self.rbox(cx - wd / 2, top - 30, wd, 26, r=13, col=None, fill=CRAY[nm])
            self.text(cx, top - 21.5, '%d  %s' % (v, nm), 'InB', 11, WHITE if nm != 'yellow' else INK, 'c')
        top -= 42
        cs = min(self.w / cols, (top - bot) / rows); x0 = self.W / 2 - cs * cols / 2; y0 = top - (top - bot - cs * rows) / 2; cells = []
        for r in range(rows):
            row = []
            for q in range(cols):
                nm, vals = key[pic[r][q]]; v = self.rng.choice(vals); s = self.expr_for(v, mx, ops=ops); row.append({'e': s, 'col': nm})
                c.setStrokeColor(SOFT); c.setLineWidth(0.8); c.setFillColor(WHITE); c.rect(x0 + q * cs, y0 - (r + 1) * cs, cs, cs, stroke=1, fill=1)
                self.eq(x0 + q * cs + cs / 2, y0 - (r + 0.5) * cs, P(s)[0], cs * (0.30 if mx <= 10 else 0.26))
            cells.append(row)
        c.setStrokeColor(INK); c.setLineWidth(1.6); c.rect(x0, y0 - rows * cs, cs * cols, cs * rows, stroke=1, fill=0)
        self.key.append({'page': self.n, 'title': title, 'kind': 'grid', 'data': [''.join(r) for r in pic],
                         'note': {'t': 'color', 'cells': cells, 'key': {str(v): nm for v, nm in chips}, 'pal': {L: nm for L, (nm, _) in key.items()}, 'max': mx}})
        self.foot()

    def path_page(self, title, instr, target, cols, rows, length, mx=10):
        top = self.head(title, instr); top, bot = self.area(top); rng = self.rng; D = ((1, 0), (-1, 0), (0, 1), (0, -1))
        while True:                                   # a path from the top row to the bottom row that never touches itself
            path = [(rng.randrange(cols), 0)]
            while len(path) < length:
                x, y = path[-1]; nbs = [(x + dx, y + dy) for dx, dy in D]
                nbs = [p for p in nbs if 0 <= p[0] < cols and 0 <= p[1] < rows and p not in path and
                       sum((p[0] + dx, p[1] + dy) in path for dx, dy in D) == 1]
                if not nbs: break
                path.append(rng.choice(nbs))
            if len(path) == length and path[-1][1] == rows - 1: break
        used = set(); grid = {}
        for p in path: grid[p] = self.expr_for(target, mx, used); used.add(grid[p])
        for y in range(rows):
            for x in range(cols):
                if (x, y) not in grid:
                    v = rng.choice([w for w in range(max(2, target - 5), min(mx, target + 5) + 1) if w != target]); grid[(x, y)] = self.expr_for(v, mx)
        cs = min((self.w - 10) / cols, (top - bot - 44) / rows); x0 = self.W / 2 - cs * cols / 2; y0 = top - 22
        for y in range(rows):
            for x in range(cols):
                bx = x0 + x * cs; by = y0 - (y + 1) * cs; st = (x, y) == path[0]; en = (x, y) == path[-1]
                self.rbox(bx + 3, by + 3, cs - 6, cs - 6, r=12, col=CORAL if st else (TEAL if en else LINE), lw=2.4 if st or en else 1, fill=TINT if st or en else None)
                self.eq(bx + cs / 2, by + cs / 2, P(grid[(x, y)])[0], cs * 0.21)
        self.text(x0 + path[0][0] * cs + cs / 2, y0 + 6, 'Start', 'InB', 10.5, CORAL, 'c')
        self.text(x0 + path[-1][0] * cs + cs / 2, y0 - rows * cs - 14, 'Finish', 'InB', 10.5, TEAL, 'c')
        mv = {(1, 0): 'right', (-1, 0): 'left', (0, 1): 'down', (0, -1): 'up'}
        steps = [mv[(q[0] - p[0], q[1] - p[1])] for p, q in zip(path, path[1:])]
        h = (len(steps) + 1) // 2
        self.ans('plain', ['From Start go ' + ', '.join(steps[:h]) + ','] + [', '.join(steps[h:]) + ' to Finish.'],
                 note={'t': 'path', 'grid': [[grid[(x, y)] for x in range(cols)] for y in range(rows)], 'path': [list(p) for p in path], 'target': target, 'steps': steps, 'max': mx})
        self.foot()


# ------------------------------------------------------------------ lead boxes for the two intro pages
def lead_add(b, x, y, w, h):
    cy = y + h - 62; s = 30; gx = x + w * 0.20
    for (px, py) in b.spots(gx, cy, 3, s, 3): b.icon('apple', px, py, s, CORAL)
    b.op('+', x + w * 0.36, cy, 17)
    for (px, py) in b.spots(x + w * 0.47, cy, 2, s, 2): b.icon('apple', px, py, s, TEAL)
    b.op('=', x + w * 0.60, cy, 17)
    for j, (px, py) in enumerate(b.spots(x + w * 0.80, cy, 5, s * 0.86, 5)): b.icon('apple', px, py, s * 0.86, CORAL if j < 3 else TEAL)
    b.eq(x + w * 0.33, y + 46, [3, '+', 2, '=', 5], 34)
    tx = x + w * 0.60
    b.text(tx, y + 62, 'We say: 3 plus 2 equals 5.', 'InB', 12.5, INK, maxw=w * 0.40 - 12)
    b.text(tx, y + 43, 'Adding puts groups together.', 'In', 11.5, SOFT, maxw=w * 0.40 - 12)
    b.text(tx, y + 26, 'The answer is how many in all.', 'In', 11.5, SOFT, maxw=w * 0.40 - 12)


def lead_sub(b, x, y, w, h):
    cy = y + h - 62; s = 30
    for j, (px, py) in enumerate(b.spots(x + w * 0.27, cy, 5, s, 5, pitch=1.25)):
        b.icon('balloon', px, py, s, GREY if j >= 3 else CORAL)
        if j >= 3: b.cross(px, py, s)
    b.op('=', x + w * 0.58, cy, 17)
    for (px, py) in b.spots(x + w * 0.77, cy, 3, s, 3, pitch=1.25): b.icon('balloon', px, py, s, CORAL)
    b.eq(x + w * 0.33, y + 46, [5, '-', 2, '=', 3], 34)
    tx = x + w * 0.60
    b.text(tx, y + 62, 'We say: 5 take away 2 equals 3.', 'InB', 12.5, INK, maxw=w * 0.40 - 12)
    b.text(tx, y + 43, 'Taking away makes a group smaller.', 'In', 11.5, SOFT, maxw=w * 0.40 - 12)
    b.text(tx, y + 26, 'The answer is how many are left.', 'In', 11.5, SOFT, maxw=w * 0.40 - 12)


def lead_ten(b, x, y, w, h):
    cell = 19; cy = y + h / 2
    dots = [(CORAL, 'a', False)] * 8 + [(BLUE, 'b', False)] * 5
    c = b.c; n0 = len(b.man)
    b.frames2(x + w * 0.27, cy + cell, cell, dots, 0, True); del b.man[n0:]
    tx = x + w * 0.53
    b.eq(tx, y + h - 30, [8, '+', 5, '=', 10, '+', 3, '=', 13], 17, align='l')
    b.text(tx, y + h - 60, '8 needs 2 more to make a full ten.', 'In', 11.5, SOFT, maxw=w * 0.47 - 12)
    b.text(tx, y + h - 77, 'Take 2 from the 5. That leaves 3.', 'In', 11.5, SOFT, maxw=w * 0.47 - 12)
    b.text(tx, y + h - 94, 'Ten and 3 more is 13.', 'InB', 11.5, INK, maxw=w * 0.47 - 12)


def uniq(rng, pool, n):
    pool = list(dict.fromkeys(pool)); rng.shuffle(pool); assert len(pool) >= n, (len(pool), n); return pool[:n]


def build(path, size, tag, toc=None):
    b = MBook(path, size, tag, toc); c = b.c; W, H, M = b.W, b.H, b.m; rng = b.rng
    toc = toc or {}
    A = lambda a, b_: '%d+%d=[%d]' % (a, b_, a + b_)
    S = lambda a, b_: '%d-%d=[%d]' % (a, b_, a - b_)

    # 1 cover ------------------------------------------------------------
    c.setFillColor(CREAM); c.rect(0, 0, W, H, stroke=0, fill=1)
    b.text(W / 2, H - 128, 'PRINTABLE WORKSHEETS', 'InB', 11, TEAL, 'c')
    b.text(W / 2, H - 186, 'Addition and', 'FrM', 52, INK, 'c')
    b.text(W / 2, H - 242, 'Subtraction to 20', 'FrM', 52, INK, 'c')
    b.text(W / 2, H - 282, 'See it, draw it, solve it', 'FrI', 24, CORAL, 'c')
    ts = W * 0.215; gy = H * 0.43
    for k, (o, col) in enumerate([('+', CORAL), ('-', TEAL), ('=', MUST)]):
        cx = W / 2 + (k - 1) * (ts + 16); b.rbox(cx - ts / 2, gy - ts / 2, ts, ts, r=ts * 0.2, col=None, fill=col); b.op(o, cx, gy, ts * 0.42, WHITE)
    for kind, x, y, s, col in [('star', 0.11, 0.915, 28, MUST), ('balloon', 0.89, 0.905, 44, CORAL), ('star', 0.20, 0.60, 14, CORAL), ('star', 0.80, 0.61, 12, TEAL),
                               ('apple', 0.15, 0.255, 40, CORAL), ('kite', 0.85, 0.265, 44, TEAL), ('star', 0.30, 0.285, 18, NAVY), ('flower', 0.69, 0.275, 30, SAGE),
                               ('rocket', 0.5, 0.265, 50, NAVY)]:
        b.icon(kind, W * x, H * y, s, col)
    labs = ['Ages 5 to 7', '%d pages' % toc.get('_pages', 0), 'Answer key inside']; ws = [sw(s, 'InB', 11) + 30 for s in labs]; x = W / 2 - (sum(ws) + 20) / 2; cy_ = H * 0.165
    for s, w_, col in zip(labs, ws, [TEAL, NAVY, CORAL]):
        b.rbox(x, cy_ - 8, w_, 27, r=13.5, col=None, fill=col); b.text(x + w_ / 2, cy_ + 1.5, s, 'InB', 11, WHITE, 'c'); x += w_ + 10
    b.text(W / 2, 52, 'Inkwell and Co', 'FrM', 13, INK, 'c')
    c.showPage(); b.n += 1

    # 2 for the grown ups -------------------------------------------------
    b.start('Start here', NAVY)
    top = b.head('For the grown ups', 'A quick guide to getting the most out of these pages.', name=False)
    y = top - 6; colw = b.w * 0.54
    tips = [('Go in order.', 'The pages move from pictures to ten frames to number lines, and only then to plain sums. Each step leans on the one before.'),
            ('Use real things.', 'Buttons, beans or bricks make every page easier. Let your child build the sum before writing it.'),
            ('Say it out loud.', 'Read each sum as a sentence: "4 plus 2 equals 6", "7 take away 3 equals 4".'),
            ('Ten is the anchor.', 'A full ten frame is always ten. From page %d on, sums cross ten, so the pairs that make ten matter most.' % toc.get('Adding to 20', 0)),
            ('Short and often.', 'One or two pages a day is plenty. Stop while it is still fun.'),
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
    for it in ['A pencil and an eraser', 'Red, blue, yellow, green', 'and purple crayons', 'Counters or buttons (optional)']:
        if not it.startswith('and'): c.setFillColor(CORAL); c.circle(x + 22, ty + 3.5, 2.6, stroke=0, fill=1)
        b.text(x + 34, ty, it, 'In', 11.5, INK, maxw=wd - 50); ty -= 22 if not it.startswith('Red') else 17
    b.foot()

    # adding to 10 ---------------------------------------------------------
    b.start('Adding to 10', CORAL)
    b._lead = (176, lead_add)
    b.pic_add('What is adding?', 'Look at the example. Then count each group, and write how many in all.',
              [(2, 1, 'star'), (1, 3, 'car'), (2, 2, 'boat'), (3, 2, 'balloon')], 2, 2, mx=5)
    b.pic_add('Add the pictures', 'Count the first group. Count on through the second group. Write how many in all.',
              [(1, 1, 'kite'), (3, 1, 'apple'), (2, 3, 'leaf'), (4, 1, 'cupcake'), (1, 4, 'flower'), (0, 3, 'heart')], mx=5)
    b.pic_add('Add the pictures to 10', 'Count both groups. Write how many in all.',
              [(4, 2, 'ball'), (3, 4, 'rocket'), (5, 3, 'umbrella'), (6, 2, 'tree'), (4, 5, 'house'), (6, 4, 'star')])
    b.pic_add('Write the whole sum', 'Count each group. Write the two numbers, then how many in all.',
              [(3, 3, 'car'), (5, 2, 'balloon'), (2, 6, 'apple'), (4, 4, 'kite'), (7, 2, 'leaf'), (5, 5, 'heart')], write=True)
    b.frame_page('Ten frame sums', 'Count the red dots. Count the blue dots. Write how many dots in all.',
                 [(3, 2), (4, 3), (5, 1), (2, 6), (5, 4), (7, 3)], 'add')
    b.frame_page('Make 10', 'How many more dots would fill the frame? Count the empty boxes and write the number.',
                 [(9, 10), (5, 10), (7, 10), (8, 10), (4, 10), (6, 10)], 'make')
    b.bond_page('Friends of 10', 'The two numbers at the bottom always add up to 10. Write the missing friend.',
                [(10, 1, 9, 2), (10, 8, 2, 2), (10, 3, 7, 1), (10, 5, 5, 2), (10, 6, 4, 1), (10, 10, 0, 2), (10, 2, 8, 1), (10, 7, 3, 2), (10, 9, 1, 1)])
    b.line_page('Hop along the number line', 'Start at the red dot. Count the hops forward. Write the number you land on.',
                [(2, '+', 3), (5, '+', 2), (4, '+', 4), (6, '+', 3), (3, '+', 7)])
    b.line_page('Draw the hops', 'Put your pencil on the first number. Draw the hops forward yourself. Write where you land.',
                [(1, '+', 4), (6, '+', 2), (3, '+', 5), (7, '+', 3), (4, '+', 5)], drawn=False)
    b.eq_page('Count on from the bigger number', 'Keep the bigger number in your head. Count on 1, 2 or 3 more. The number track can help.',
              [A(5, 1), A(7, 2), A(6, 3), A(8, 1), A(4, 2), A(7, 3), A(2, 6), A(1, 8), A(3, 5), A(2, 7)], 2, 5, track=10)
    b.dots_add('Doubles', 'A double is the same number twice. Count both rows and write the double.',
               [(1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (0, 0)], 2, 3, mx=10)
    b.eq_page('Adding zero and adding one', 'Adding 0 changes nothing. Adding 1 gives the next number.',
              [A(4, 0), A(6, 1), A(0, 7), A(8, 1), A(9, 0), A(1, 5), A(0, 2), A(9, 1), A(3, 0), A(1, 7)], 2, 5)
    b.eq_page('Find the missing number', 'What number goes in the box to make the sum true?',
              ['3+[2]=5', '4+[3]=7', '[5]+1=6', '2+[6]=8', '[4]+5=9', '6+[4]=10', '[3]+3=6', '1+[8]=9', '[7]+2=9', '5+[5]=10'], 2, 5)
    pool = [A(a, b_) for a in range(0, 10) for b_ in range(1, 10) if 4 <= a + b_ <= 10 and a != 0]
    b.eq_page('Adding practice', 'Solve each sum. Use your fingers, counters or the number track.', uniq(rng, pool, 20), 4, 5, track=10)

    # taking away within 10 ---------------------------------------------------
    b.start('Taking away within 10', TEAL)
    b._lead = (176, lead_sub)
    b.pic_sub('What is taking away?', 'Look at the example. Then count the pictures that are not crossed out.',
              [(4, 1, 'apple'), (3, 2, 'car'), (5, 3, 'star'), (5, 1, 'kite')], 2, 2, mx=5)
    b.pic_sub('Count what is left', 'Some pictures are crossed out. Count the ones that are left and write the number.',
              [(6, 2, 'boat'), (7, 3, 'leaf'), (8, 5, 'cupcake'), (9, 4, 'flower'), (10, 3, 'heart'), (8, 8, 'ball')])
    b.pic_sub('Cross out and count', 'Cross out the number of pictures it says. Count what is left.',
              [(5, 2, 'rocket'), (7, 4, 'umbrella'), (6, 5, 'tree'), (9, 2, 'house'), (10, 6, 'balloon'), (8, 3, 'apple')], cross=False)
    b.frame_page('Ten frame take away', 'Count all the dots. Some are crossed out. Write how many are left.',
                 [(5, 2), (7, 1), (8, 4), (6, 6), (9, 5), (10, 2)], 'sub')
    b.frame_page('Take away from 10', 'Every frame starts full with 10. Count the dots that are left.',
                 [(10, 1), (10, 5), (10, 4), (10, 7), (10, 9), (10, 6)], 'sub')
    b.line_page('Hop back on the number line', 'Start at the red dot. Count the hops back. Write the number you land on.',
                [(5, '-', 2), (8, '-', 3), (7, '-', 5), (10, '-', 4), (9, '-', 6)])
    b.line_page('Draw the hops back', 'Put your pencil on the first number. Draw the hops back yourself. Write where you land.',
                [(6, '-', 1), (9, '-', 3), (7, '-', 4), (10, '-', 7), (8, '-', 6)], drawn=False)
    b.eq_page('Count back', 'Start at the first number. Count back 1, 2 or 3. The number track can help.',
              [S(5, 1), S(8, 2), S(6, 3), S(10, 1), S(7, 2), S(9, 3), S(4, 2), S(3, 1), S(10, 3), S(6, 2)], 2, 5, track=10)
    b.eq_page('Take away zero and take away all', 'Taking away 0 changes nothing. Taking away all leaves 0.',
              [S(6, 0), S(4, 4), S(9, 0), S(7, 7), S(3, 0), S(10, 10), S(8, 0), S(5, 5), S(1, 0), S(2, 2)], 2, 5)
    b.eq_page('Find the missing number', 'What number goes in the box to make it true?',
              ['5-[2]=3', '7-[3]=4', '[6]-1=5', '9-[5]=4', '[8]-2=6', '10-[4]=6', '[7]-7=0', '6-[4]=2', '[10]-5=5', '8-[7]=1'], 2, 5)
    pool = [S(a, b_) for a in range(3, 11) for b_ in range(1, 10) if b_ < a]
    b.eq_page('Taking away practice', 'Solve each one. Use your fingers, counters or the number track.', uniq(rng, pool, 20), 4, 5, track=10)

    # add and take away to 10 ----------------------------------------------------
    b.start('Mix it up to 10', MUST)
    b.eq_page('Plus or minus?', 'Which sign makes it true? Write + or %s in the circle.' % MIN,
              ['4[+]2=6', '7[-]3=4', '5[-]1=4', '3[+]5=8', '9[-]6=3', '6[+]4=10', '8[-]2=6', '2[+]7=9', '10[-]5=5', '1[+]6=7'], 2, 5)
    b.family_page('Fact families', 'Three numbers live in each house. Use only those numbers to write two adding facts and two taking away facts.',
                  [(5, 2, 3), (7, 3, 4), (9, 4, 5)])
    b.family_page('More fact families', 'Use the three numbers in each house to write four facts.', [(8, 2, 6), (10, 3, 7), (9, 1, 8)])
    b.bond_page('Number bonds', 'The top number is the whole. The two bottom numbers are its parts. Write the missing number.',
                [(5, 2, 3, 0), (7, 4, 3, 2), (6, 1, 5, 1), (8, 5, 3, 0), (9, 6, 3, 2), (10, 4, 6, 1), (8, 4, 4, 2), (7, 2, 5, 0), (9, 7, 2, 1)])
    b.tf_page('Is it true?', 'Work out each one. Color Yes if it is true. Color No if it is not.',
              ['3+4=7', '5+2=8', '6-2=4', '9-3=5', '4+4=8', '7-7=1', '2+6=8', '10-4=7', '1+8=9', '8-5=3'])
    b.cmp_page('Which is more?', 'Work out both cards. Color the card with the bigger answer.',
               [('3+2', '4+2'), ('5+4', '6+1'), ('8-2', '9-4'), ('2+6', '10-3'), ('7-1', '3+4'), ('10-1', '4+4')])
    b.story_page('Story sums: how many now?', 'Read the story or listen to it. Write the sum, then the answer.',
                 [('join', 4, 3, 'apple'), ('join', 5, 2, 'boat'), ('join', 6, 4, 'star')])
    b.story_page('Story sums: how many are left?', 'Read the story or listen to it. Cross out to help. Write the sum, then the answer.',
                 [('take', 6, 2, 'balloon'), ('take', 8, 3, 'car'), ('take', 9, 5, 'cupcake')])
    b.machine_page('Number machines', 'Each machine has one rule. A number goes in, and the rule changes it. Write the number that comes out.',
                   [('+', 2, [1, 4, 6, 3, 8]), ('-', 1, [5, 9, 2, 7, 10]), ('+', 3, [2, 5, 7, 4, 6]), ('-', 2, [6, 10, 3, 8, 5])])
    b.color_page('Color by answer: in the garden', 'Solve each sum. Find the answer in the key and color the square.',
                 ['.........', '...RRR...', '..RRRRR..', '..RRYRR..', '..RRRRR..', '...RRR...', '....G....', '.GG.G.GG.', '..GGGGG..', '....G....', '....G....'],
                 {'G': ('green', [5, 6]), 'R': ('red', [7, 8]), '.': ('blue', [9]), 'Y': ('yellow', [10])}, ops='+')
    b.path_page('The path of tens', 'Go from Start to Finish. You may only step on boxes that equal 10. Move up, down, left or right.', 10, 5, 6, 12)

    # adding to 20 ------------------------------------------------------------------
    b.start('Adding to 20', CORAL)
    b.frame_page('Ten and some more', 'One frame is full. That is 10. Count on with the blue dots and write the teen number.',
                 [(10, 3), (10, 5), (10, 1), (10, 8), (10, 6), (10, 10)], 'add', double=True, mx=20)
    b.eq_page('Ten plus', 'Adding to 10 is quick: 10 and 4 more is 14. Write each answer.',
              [A(10, 2), A(10, 7), A(10, 4), A(10, 9), A(5, 10), A(10, 0), A(3, 10), A(10, 6), A(8, 10), A(10, 1)], 2, 5, mx=20, track=20)
    b._lead = (124, lead_ten)
    b.frame_page('Make a ten to add', 'The blue dots fill up the first frame, and the rest spill over. Write how many spill over, then the answer.',
                 [(9, 2), (8, 3), (9, 5), (7, 4)], 'ten', double=True, rows=2, mx=20)
    b.frame_page('Make a ten to add', 'Fill the ten first. Write how many spill over, then the answer.',
                 [(8, 6), (9, 7), (7, 6), (6, 5), (8, 8), (9, 9)], 'ten', double=True, mx=20)
    b.dots_add('Doubles to 20', 'Two matching rows make a double. Count them and write the double.',
               [(6, 6), (7, 7), (8, 8), (9, 9), (10, 10), (5, 5)], 2, 3)
    b.dots_add('Doubles and one more', 'The bottom row has one more dot. Think of the double, then add 1.',
               [(3, 4), (5, 6), (6, 7), (4, 5), (7, 8), (8, 9), (2, 3), (9, 10)])
    b.line_page('Number line to 20', 'Start at the red dot. Count the hops forward. Write the number you land on.',
                [(9, '+', 3), (8, '+', 5), (12, '+', 4), (7, '+', 6), (14, '+', 6)], hi=20, mx=20)
    b.eq_page('Add three numbers', 'Look for a pair that makes 10 or a double first. Then add the last number.',
              ['4+6+3=[13]', '2+8+5=[15]', '5+5+7=[17]', '3+3+4=[10]', '7+3+6=[16]', '1+9+8=[18]', '6+2+6=[14]', '4+4+5=[13]', '9+1+9=[19]', '5+2+5=[12]'], 2, 5, mx=20)
    b.eq_page('Find the missing number', 'What number goes in the box to make the sum true? The number track can help.',
              ['9+[3]=12', '8+[6]=14', '[7]+7=14', '10+[5]=15', '[9]+4=13', '6+[5]=11', '[8]+9=17', '7+[9]=16', '[6]+6=12', '11+[9]=20'], 2, 5, mx=20, track=20)
    pool = [A(a, b_) for a in range(2, 10) for b_ in range(2, 10) if 11 <= a + b_ <= 18]
    b.eq_page('Adding practice to 20', 'Solve each sum. Making a ten and using doubles will help.', uniq(rng, pool, 20), 4, 5, mx=20, track=20)

    # taking away within 20 ------------------------------------------------------------
    b.start('Taking away within 20', TEAL)
    b.frame_page('Take away with two frames', 'Count all the dots. Some are crossed out. Write how many are left.',
                 [(13, 3), (15, 5), (12, 4), (16, 7), (14, 6), (18, 9)], 'sub', double=True, mx=20)
    b.pic_sub('Cross out and count to 20', 'Cross out the number of pictures it says. Count what is left.',
              [(12, 5, 'star'), (15, 7, 'apple'), (11, 3, 'leaf'), (17, 8, 'heart'), (14, 9, 'ball'), (20, 6, 'flower')],
              cross=False, mx=20)
    b.eq_page('Back to ten', 'Take away the ones to land on 10, or take away 10 to leave the ones.',
              [S(14, 4), S(17, 7), S(12, 10), S(19, 9), S(15, 10), S(11, 1), S(18, 10), S(16, 6), S(13, 10), S(20, 10)], 2, 5, mx=20, track=20)
    b.line_page('Hop back from the teens', 'Start at the red dot. Count the hops back. Write the number you land on.',
                [(12, '-', 3), (15, '-', 6), (11, '-', 4), (17, '-', 8), (20, '-', 5)], hi=20, mx=20)
    b.eq_page('Think of adding', 'Taking away is adding backwards. Fill in the adding fact first. The same number answers the second line.',
              [('8+[5]=13', '13-8=[5]'), ('9+[6]=15', '15-9=[6]'), ('7+[4]=11', '11-7=[4]'), ('6+[8]=14', '14-6=[8]'),
               ('9+[3]=12', '12-9=[3]'), ('8+[9]=17', '17-8=[9]'), ('7+[9]=16', '16-7=[9]'), ('5+[7]=12', '12-5=[7]')], 2, 4, mx=20, cap=24)
    b.eq_page('Find the missing number', 'What number goes in the box to make it true? The number track can help.',
              ['12-[4]=8', '15-[5]=10', '[13]-3=10', '17-[9]=8', '[16]-8=8', '11-[6]=5', '[14]-7=7', '20-[8]=12', '[18]-9=9', '13-[7]=6'], 2, 5, mx=20, track=20)
    pool = [S(a, b_) for a in range(11, 19) for b_ in range(2, 10) if a - b_ <= 9 and a - b_ >= 2]
    b.eq_page('Taking away practice to 20', 'Solve each one. Think of the adding fact that matches.', uniq(rng, pool, 20), 4, 5, mx=20, track=20)

    # mix it up to 20 --------------------------------------------------------------------
    b.start('Mix it up to 20', MUST)
    b.family_page('Fact families to 20', 'Use the three numbers in each house to write two adding facts and two taking away facts.',
                  [(13, 5, 8), (15, 6, 9), (17, 8, 9)], mx=20)
    b.bond_page('Number bonds to 20', 'The top number is the whole. The two bottom numbers are its parts. Write the missing number.',
                [(12, 7, 5, 0), (14, 6, 8, 2), (11, 2, 9, 1), (20, 10, 10, 0), (16, 9, 7, 2), (13, 4, 9, 1), (18, 9, 9, 2), (15, 7, 8, 0), (17, 9, 8, 1)], mx=20)
    b.eq_page('Plus or minus?', 'Which sign makes it true? Write + or %s in the circle.' % MIN,
              ['8[+]5=13', '14[-]6=8', '12[-]3=9', '7[+]9=16', '17[-]8=9', '6[+]6=12', '20[-]10=10', '9[+]9=18', '15[-]7=8', '4[+]7=11'], 2, 5, mx=20)
    b.eq_page('Both sides the same', 'The = sign means "the same as". Write the number that makes both sides equal.',
              ['3+4=[2]+5', '6+2=4+[4]', '5+5=[7]+3', '2+7=[8]+1', '8+2=6+[4]', '4+4=[5]+3', '9+1=5+[5]', '6+3=[7]+2'], 2, 4, mx=20, cap=24)
    b.tf_page('Is it true?', 'Work out each one. Color Yes if it is true. Color No if it is not.',
              ['9+4=13', '8+7=16', '15-6=9', '12-5=8', '6+6=12', '17-9=7', '7+8=15', '20-4=15', '9+9=18', '14-7=7'], mx=20)
    b.story_page('Story sums to 20', 'Read the story or listen to it. Write the sum, then the answer.',
                 [('join', 8, 5, 'flower'), ('take', 14, 6, 'leaf'), ('join', 9, 9, 'ball')], mx=20)
    b.story_page('Story sums: parts and differences', 'Read the story or listen to it. Write the sum, then the answer.',
                 [('part', 12, 7, 'balloon'), ('cmp', 9, 5, 'star', 'heart'), ('part', 15, 9, 'car')], mx=20)
    b.machine_page('Number machines to 20', 'Each machine has one rule. Write the number that comes out.',
                   [('+', 5, [6, 9, 12, 7, 15]), ('-', 4, [13, 20, 11, 16, 9]), ('+', 9, [3, 8, 5, 11, 6]), ('-', 8, [17, 12, 15, 20, 10])], mx=20)
    b.table_page('Adding table', 'Pick a number at the side and a number at the top. Add them and write the answer where they meet. A few are done for you.',
                 [1, 2, 3, 4, 5, 6], {(0, 0), (0, 1), (1, 0), (2, 2), (5, 5)})
    b.color_page('Color by answer: lift off', 'Solve each one. Find the answer in the key and color the square.',
                 ['....R....', '...RRR...', '...BBB...', '..BBBBB..', '..BYYYB..', '..BYYYB..', '..BBBBB..', '..BBBBB..', '.RRBBBRR.', '.R.BBB.R.', '...YYY...', '....Y....'],
                 {'R': ('red', [11, 12]), 'B': ('blue', [13, 14]), 'Y': ('yellow', [15]), '.': ('purple', [16, 17])}, mx=20)
    b.path_page('The path of fifteens', 'Go from Start to Finish. You may only step on boxes that equal 15. Move up, down, left or right.', 15, 5, 6, 12, mx=20)

    # show what you know -----------------------------------------------------------------
    b.start('Show what you know', NAVY)
    pool = [A(a, b_) for a in range(1, 10) for b_ in range(1, 10) if a + b_ <= 10] + [S(a, b_) for a in range(2, 11) for b_ in range(1, 10) if b_ < a]
    b.eq_page('One minute challenge to 10', 'How many can you solve in one minute? Try again another day and beat your score.', uniq(rng, pool, 30), 5, 6, compact=True)
    pool = [A(a, b_) for a in range(2, 10) for b_ in range(2, 10) if a + b_ >= 11] + [S(a, b_) for a in range(11, 19) for b_ in range(2, 10) if 2 <= a - b_ <= 9]
    b.eq_page('Two minute challenge to 20', 'How many can you solve in two minutes? Try again another day and beat your score.', uniq(rng, pool, 30), 5, 6, mx=20, compact=True)
    b.eq_page('Mixed review', 'Read each sign carefully. Some boxes are at the start or in the middle.',
              ['6+3=[9]', '10-4=[6]', '[5]+5=10', '9-[2]=7', '8+6=[14]', '13-5=[8]', '7+[7]=14', '[16]-9=7', '9+8=[17]', '20-7=[13]'], 2, 5, mx=20)
    b.story_page('Story review', 'Read the story or listen to it. Write the sum, then the answer.',
                 [('join', 7, 6, 'kite'), ('take', 13, 4, 'boat'), ('cmp', 12, 8, 'apple', 'cupcake')], mx=20)

    # certificate
    c.setFillColor(CREAM); c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setStrokeColor(NAVY); c.setLineWidth(2.2); c.roundRect(30, 30, W - 60, H - 60, 18, stroke=1, fill=0)
    c.setStrokeColor(CORAL); c.setLineWidth(0.9); c.roundRect(40, 40, W - 80, H - 80, 12, stroke=1, fill=0)
    for x, y, r, col in [(0.16, 0.86, 10, MUST), (0.84, 0.86, 10, MUST), (0.16, 0.14, 8, TEAL), (0.84, 0.14, 8, CORAL)]:
        b.icon('star', W * x, H * y, r * 2, col)
    b.text(W / 2, H - 122, 'CERTIFICATE', 'InB', 12, TEAL, 'c')
    b.text(W / 2, H - 176, 'I can add and take away!', 'FrM', 36, INK, 'c', maxw=W - 110)
    ts = W * 0.17
    for k, (o, col) in enumerate([('+', CORAL), ('-', TEAL), ('=', MUST)]):
        cx = W / 2 + (k - 1) * (ts + 14); b.rbox(cx - ts / 2, H * 0.585 - ts / 2, ts, ts, r=ts * 0.2, col=None, fill=col); b.op(o, cx, H * 0.585, ts * 0.42, WHITE)
    y = H * 0.585 - ts / 2 - 64
    b.text(W / 2, y, 'This certificate goes to', 'FrI', 17, SOFT, 'c'); b.hl(W * 0.24, W * 0.76, y - 54, col=INK, w=1)
    b.text(W / 2, y - 84, 'for learning to add and take away with numbers up to 20.', 'In', 12, INK, 'c', maxw=W - 110)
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
            single = len(e['data']) == 1; plain = e['kind'] == 'plain'
            items = [a_ if single or plain else '%d.  %s' % (i + 1, a_) for i, a_ in enumerate(e['data'])]
            lines = []
            for it in ([p_ for it in items for p_ in it.split(',  ')] if plain and e['note']['t'] == 'family' else items):
                tline = (lines[-1] + '     ' + it) if lines else it
                if not lines or sw(tline, 'In', 10) > colw - 10 or (plain and e['note']['t'] != 'family'): lines.append(it)
                else: lines[-1] = tline
            if plain and e['note']['t'] == 'family':
                per = 2; parts = [p_ for it in items for p_ in it.split(',  ')]
                lines = [',   '.join(parts[k:k + per]) for k in range(0, len(parts), per)]
            need = 22 + len(lines) * 15 + 2; x = room(need); y = st['y']; yy = y - 23
            for ln in lines: yy -= 11; b.text(x + 6, yy, ln, 'In', 10, INK, maxw=colw - 6); yy -= 4
        b.rbox(x, y - 15, lw_, 17, r=8.5, col=None, fill=TINT); b.text(x + lw_ / 2, y - 10.8, lab_, 'InB', 8.5, INK, 'c')
        b.text(x + lw_ + 8, y - 11, e['title'], 'InM', 10, INK, maxw=colw - lw_ - 8)
        st['y'] -= need + 6; b.hl(x, x + colw, st['y'] + 4, col=HAIR, w=0.6)
    y = min(st['low'] + [st['y']]) if st['col'] == 1 else st['y']
    if y - bot > 106:
        bh = 96; by = bot + 2; b.rbox(M, by, b.w, bh, r=14, col=None, fill=TINT)
        b.icon('star', M + 38, by + bh / 2, 30, MUST); b.icon('star', M + 62, by + bh / 2 + 22, 14, CORAL); b.icon('star', M + 60, by + bh / 2 - 24, 12, TEAL)
        b.text(M + 92, by + bh - 40, 'Well done, sum solver!', 'FrM', 20, INK)
        b.text(M + 92, by + bh - 62, 'Keep adding and taking away with real things: steps, spoons, coins, bricks.', 'In', 10.5, SOFT, maxw=b.w - 104)
        b.text(M + 92, by + bh - 80, 'More printables at inkwellandco.gumroad.com', 'InM', 10.5, CORAL)
    elif st['col'] == 1 and st['y'] - bot > 120:
        bh = 100; by = bot + 2; x = M + colw + 26; b.rbox(x, by, colw, bh, r=14, col=None, fill=TINT)
        b.icon('star', x + colw - 24, by + bh - 24, 16, MUST)
        b.text(x + 18, by + bh - 32, 'Well done, sum solver!', 'FrM', 16, INK, maxw=colw - 62)
        b.text(x + 18, by + bh - 54, 'Keep adding and taking away with real', 'In', 10, SOFT, maxw=colw - 30)
        b.text(x + 18, by + bh - 68, 'things: steps, spoons, coins, bricks.', 'In', 10, SOFT, maxw=colw - 30)
        b.text(x + 18, by + bh - 86, 'More printables at inkwellandco.gumroad.com', 'InM', 9.5, CORAL, maxw=colw - 30)
    b.foot()
    c.save()
    return b


if __name__ == '__main__':
    import os
    os.makedirs(OUT, exist_ok=True)
    for size, tag, fn in [(letter, 'US Letter', 'Addition_and_Subtraction_to_20_Worksheets_US_Letter.pdf'), (A4, 'A4', 'Addition_and_Subtraction_to_20_Worksheets_A4.pdf')]:
        b = build(OUT + fn, size, tag)
        toc = dict(b.seen); toc['_pages'] = b.n - 1
        WARN[:] = []
        b = build(OUT + fn, size, tag, toc=toc)
        print(tag, 'pages', b.n - 1, 'sections', b.seen)
        json.dump({'key': b.key, 'marks': b.man, 'pages': b.n - 1}, open(OUT + fn.replace('.pdf', '.json'), 'w'), indent=1)
    for w_ in WARN: print('WARN', w_)
    print('WARNINGS', len(WARN))
