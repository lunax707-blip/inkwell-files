# Alphabet Worksheets A to Z: kids worksheet bundle (rotation C).
# Builds US Letter and A4 PDFs into /home/claude/book/out/alphabet/ and a manifest JSON (every picture as drawn,
# every row of letters as shown, every answer) that verify_alphabet.py checks. Must print WARNINGS 0.
# Reuses the page frame (head, foot, cells, key) and the 15 icons of numbers_1_20.py, and the single stroke
# letters of alphabet_glyphs.py, so keep all three files.
import sys
sys.dont_write_bytecode = True
import numbers_1_20 as nb
from numbers_1_20 import *
from alphabet_glyphs import GL, GW, GAP, wordw

NAME = nb.NAME = 'Alphabet Worksheets A to Z'
OUT = '/home/claude/book/out/alphabet/'
PURPLE = HexColor('#7A5BA6'); GREEN = HexColor('#5B9A68'); WOOD = HexColor('#EBCFA4'); SKY = HexColor('#BFDDE3'); GREY = HexColor('#C9CDD8')
ABC = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
WORD = {'A': 'apple', 'B': 'ball', 'C': 'car', 'D': 'drum', 'E': 'envelope', 'F': 'flower', 'G': 'grapes', 'H': 'house', 'I': 'igloo',
        'J': 'jar', 'K': 'kite', 'L': 'leaf', 'M': 'moon', 'N': 'necklace', 'O': 'orange', 'P': 'pencil', 'Q': 'quilt', 'R': 'rocket',
        'S': 'sun', 'T': 'tree', 'U': 'umbrella', 'V': 'volcano', 'W': 'watermelon', 'X': 'xylophone', 'Y': 'yoyo', 'Z': 'zipper'}
SHOW = {'yoyo': 'yo-yo'}                                     # printed name where it differs from the icon key
ICOL = {'apple': CORAL, 'ball': TEAL, 'car': CORAL, 'drum': CORAL, 'envelope': MUST, 'flower': CORAL, 'grapes': PURPLE, 'house': CORAL,
        'igloo': SKY, 'jar': TEAL, 'kite': TEAL, 'leaf': GREEN, 'moon': MUST, 'necklace': CORAL, 'orange': ORANGE, 'pencil': MUST,
        'quilt': TEAL, 'rocket': NAVY, 'sun': MUST, 'tree': GREEN, 'umbrella': CORAL, 'volcano': BROWN, 'watermelon': CORAL,
        'xylophone': TEAL, 'yoyo': CORAL, 'zipper': NAVY, 'balloon': CORAL, 'bell': MUST, 'bus': MUST, 'box': WOOD, 'cupcake': CORAL,
        'cup': TEAL, 'hat': NAVY, 'heart': CORAL, 'key': MUST, 'lamp': MUST, 'pear': GREEN, 'star': MUST, 'sock': CORAL, 'boat': CORAL}
OLD = set(nb.KINDS)
name = lambda k: SHOW.get(k, k)
SIM = {'C': 'KSQ', 'K': 'CQX', 'Q': 'CK', 'S': 'CZX', 'Z': 'SX', 'X': 'ZSK', 'G': 'J', 'J': 'G', 'E': 'I', 'I': 'EY', 'Y': 'IU', 'U': 'Y'}
CONF = {'a': 'eo', 'b': 'dp', 'c': 'eo', 'd': 'bq', 'e': 'ac', 'f': 'tk', 'g': 'qy', 'h': 'nk', 'i': 'lj', 'j': 'iy', 'k': 'hx', 'l': 'it',
        'm': 'nw', 'n': 'hm', 'o': 'ac', 'p': 'qb', 'q': 'pg', 'r': 'nv', 's': 'zc', 't': 'fl', 'u': 'nv', 'v': 'wy', 'w': 'vm', 'x': 'kz',
        'y': 'vg', 'z': 'sx'}
CONFU = {'A': 'VH', 'B': 'DP', 'C': 'GO', 'D': 'BO', 'E': 'FL', 'F': 'EP', 'G': 'CQ', 'H': 'NK', 'I': 'LT', 'J': 'LU', 'K': 'XH', 'L': 'IT',
         'M': 'NW', 'N': 'MH', 'O': 'QC', 'P': 'RB', 'Q': 'OG', 'R': 'PK', 'S': 'ZC', 'T': 'IF', 'U': 'VJ', 'V': 'UY', 'W': 'MV', 'X': 'KY',
         'Y': 'VX', 'Z': 'SN'}


class ABook(Book):
    def __init__(self, path, size, tag, toc=None):
        Book.__init__(self, path, size, tag, toc)
        self.c.setSubject('Printable alphabet worksheets for kids. For personal use.')
        self.rng = random.Random(2612)

    # ---------------------------------------------------------------- letters
    def letter(self, x, y, h, ch, mode='ink', col=INK, lw=None, nums=False):
        """One single stroke letter, left edge x, baseline y, capital height h. Returns its width."""
        c = self.c; c.setLineCap(1); c.setLineJoin(1)
        for st in GL[ch]:
            p = c.beginPath(); p.moveTo(x + st[0][0] * h, y + st[0][1] * h)
            for sg in st[1:]:
                if sg[0] == 'L': p.lineTo(x + sg[1] * h, y + sg[2] * h)
                elif sg[0] == 'M': p.moveTo(x + sg[1] * h, y + sg[2] * h)
                else: p.curveTo(x + sg[1] * h, y + sg[2] * h, x + sg[3] * h, y + sg[4] * h, x + sg[5] * h, y + sg[6] * h)
            if mode == 'dash': c.setStrokeColor(DOT); c.setLineWidth(lw or h * 0.055); c.setDash([0.01, (lw or h * 0.055) * 2.1])
            elif mode == 'solid': c.setStrokeColor(INK); c.setLineWidth(lw or h * 0.07)
            else: c.setStrokeColor(col); c.setLineWidth(lw or h * 0.085)
            c.drawPath(p, stroke=1, fill=0); c.setDash()
        if mode in ('dash', 'solid'):
            for k, st in enumerate(GL[ch]):
                if mode == 'solid' or k == 0:
                    r = h * (0.08 if nums else (0.06 if mode == 'solid' else 0.05)); sx, sy = x + st[0][0] * h, y + st[0][1] * h
                    c.setFillColor(CORAL); c.circle(sx, sy, r, stroke=0, fill=1)
                    if nums: self.text(sx, sy - r * 0.60, str(k + 1), 'InB', r * 1.7, WHITE, 'c')
        c.setLineCap(0); c.setLineJoin(0)
        return GW[ch] * h

    def word(self, x, y, h, s, mode='ink', col=INK, lw=None):
        for ch in s: x += self.letter(x, y, h, ch, mode, col, lw) + GAP * h
        return wordw(s, h)

    def lt(self, cx, cy, h, s, col=INK, lw=None, mode='ink'):
        """Letters centred on cx. Capitals sit centred on cy; lowercase keeps one shared baseline so b, d, p and q stay different."""
        up = any(ch.isupper() for ch in s)
        base = cy - h * ((0.29 if any(ch in 'gjpqy' for ch in s) else 0.5) if up else 0.30)
        self.word(cx - wordw(s, h) / 2, base, h, s, mode, col, lw)

    def ltile(self, cx, cy, s, t, col, tcol=WHITE, h=None):
        self.rbox(cx - s / 2, cy - s / 2, s, s, r=s * 0.2, col=None, fill=col)
        h = h or min(s * 0.52, (s - 14) / (wordw(t, 1.0)))
        self.lt(cx, cy, h, t, tcol)

    def lcirc(self, cx, cy, r, t, h=None):
        self.c.setStrokeColor(LINE); self.c.setLineWidth(1); self.c.setFillColor(WHITE); self.c.circle(cx, cy, r, stroke=1, fill=1)
        self.lt(cx, cy, h or r * 1.15, t, INK)

    # ---------------------------------------------------------------- icons
    def icon(self, kind, cx, cy, s, col=None, outline=False, rec=None):
        col = col or ICOL.get(kind, CORAL)
        if kind in OLD: return Book.icon(self, kind, cx, cy, s, col, outline, rec)
        c = self.c; u = s / 2.0; lw = max(0.9, s * 0.04)
        X = lambda x: cx + x * u
        Y = lambda y: cy + y * u
        c.setLineJoin(1); c.setLineCap(1)

        def paint(p, colr):
            if outline: c.setStrokeColor(INK); c.setLineWidth(lw); c.setFillColor(WHITE); c.drawPath(p, stroke=1, fill=1)
            else: c.setFillColor(colr); c.drawPath(p, stroke=0, fill=1)

        def poly(pts, colr):
            p = c.beginPath(); p.moveTo(X(pts[0][0]), Y(pts[0][1]))
            for x, y in pts[1:]: p.lineTo(X(x), Y(y))
            p.close(); paint(p, colr)

        def curve(start, segs, colr):
            p = c.beginPath(); p.moveTo(X(start[0]), Y(start[1]))
            for sg in segs:
                if len(sg) == 2: p.lineTo(X(sg[0]), Y(sg[1]))
                else: p.curveTo(X(sg[0]), Y(sg[1]), X(sg[2]), Y(sg[3]), X(sg[4]), Y(sg[5]))
            p.close(); paint(p, colr)

        def ell(x, y, rx, ry, colr):
            p = c.beginPath(); p.ellipse(X(x - rx), Y(y - ry), 2 * rx * u, 2 * ry * u); paint(p, colr)

        def circ(x, y, r, colr): ell(x, y, r, r, colr)

        def rr(x, y, w, h, r, colr):
            p = c.beginPath(); p.roundRect(X(x), Y(y), w * u, h * u, r * u); paint(p, colr)

        def stroke(pts, colr, wd, bez=None):
            c.setStrokeColor(INK if outline else colr); c.setLineWidth(lw if outline else wd * u)
            p = c.beginPath(); p.moveTo(X(pts[0][0]), Y(pts[0][1]))
            if bez: p.curveTo(X(bez[0]), Y(bez[1]), X(bez[2]), Y(bez[3]), X(bez[4]), Y(bez[5]))
            else:
                for x, y in pts[1:]: p.lineTo(X(x), Y(y))
            c.drawPath(p, stroke=1, fill=0)

        def shine(x, y, r):
            if not outline: c.setFillColor(WHITE); c.setFillAlpha(0.45); c.circle(X(x), Y(y), r * u, stroke=0, fill=1); c.setFillAlpha(1)

        if kind == 'bell':
            circ(0, -0.74, 0.17, BROWN); circ(0, 0.86, 0.13, col)
            curve((-0.9, -0.58), [(-0.5, -0.4, -0.62, 0.4, -0.32, 0.66), (-0.16, 0.82, 0.16, 0.82, 0.32, 0.66), (0.62, 0.4, 0.5, -0.4, 0.9, -0.58)], col)
            shine(-0.26, 0.3, 0.1)
        elif kind == 'box':
            poly([(-0.78, -0.9), (0.78, -0.9), (0.78, 0.2), (-0.78, 0.2)], col)
            poly([(-0.78, 0.2), (-1.0, 0.66), (-0.2, 0.66), (0, 0.2)], BROWN); poly([(0.78, 0.2), (1.0, 0.66), (0.2, 0.66), (0, 0.2)], BROWN)
            if not outline: rr(-0.1, -0.9, 0.2, 1.1, 0.02, MUST)
        elif kind == 'bus':
            rr(-1, -0.5, 2, 1.2, 0.2, col)
            if not outline:
                for x in (-0.82, -0.3, 0.22): rr(x, 0.08, 0.42, 0.42, 0.06, WHITE)
                rr(0.72, 0.08, 0.22, 0.42, 0.06, WHITE); rr(-1, -0.22, 2, 0.1, 0.0, NAVY)
            else:
                for x in (-0.82, -0.3, 0.22): rr(x, 0.08, 0.42, 0.42, 0.06, WHITE)
            for x in (-0.55, 0.55):
                circ(x, -0.5, 0.26, INK)
                if not outline: c.setFillColor(WHITE); c.circle(X(x), Y(-0.5), 0.1 * u, stroke=0, fill=1)
        elif kind == 'cup':
            stroke([(0.4, 0.3)], col, 0.16, bez=(1.05, 0.3, 1.05, -0.45, 0.4, -0.45))
            curve((-0.75, 0.7), [(0.55, 0.7), (0.5, -0.5, 0.3, -0.85, 0.1, -0.85), (-0.3, -0.85), (-0.5, -0.85, -0.7, -0.5, -0.75, 0.7)], col)
            if not outline: rr(-0.72, 0.36, 1.25, 0.12, 0.0, WHITE)
        elif kind == 'drum':
            for x in (-1, 1):
                stroke([(x * 0.2, 0.42), (x * 0.86, 0.98)], BROWN, 0.1); circ(x * 0.2, 0.42, 0.1, BROWN)
            curve((-0.82, 0.22), [(-0.82, -0.62), (-0.82, -0.98, 0.82, -0.98, 0.82, -0.62), (0.82, 0.22)], col)
            if not outline:
                c.setStrokeColor(WHITE); c.setLineWidth(0.07 * u); p = c.beginPath(); p.moveTo(X(-0.78), Y(-0.02))
                for k in range(1, 9): p.lineTo(X(-0.78 + k * 0.195), Y(-0.66 if k % 2 else -0.02))
                c.drawPath(p, stroke=1, fill=0)
            ell(0, 0.22, 0.82, 0.28, MUST if col != MUST else TEAL)
            if not outline: ell(0, 0.22, 0.66, 0.2, CREAM)
        elif kind == 'envelope':
            rr(-1, -0.66, 2, 1.32, 0.1, col)
            stroke([(-0.94, 0.6), (0, -0.1), (0.94, 0.6)], WHITE, 0.09)
            if not outline: circ(0, -0.1, 0.13, CORAL if col != CORAL else NAVY)
        elif kind == 'grapes':
            stroke([(0, 0.48), (0.06, 0.96)], BROWN, 0.1)
            curve((0.08, 0.62), [(0.2, 0.96, 0.56, 0.98, 0.78, 0.84), (0.62, 0.56, 0.3, 0.5, 0.08, 0.62)], GREEN)
            if not outline: poly([(-0.56, 0.3), (0.56, 0.3), (0, -0.66)], col)
            for x, y in [(-0.56, 0.3), (0, 0.3), (0.56, 0.3), (-0.28, -0.18), (0.28, -0.18), (0, -0.66)]:
                circ(x, y, 0.3, col); shine(x - 0.1, y + 0.1, 0.07)
        elif kind == 'hat':
            rr(-0.56, -0.42, 1.12, 1.3, 0.12, col); rr(-1, -0.66, 2, 0.3, 0.14, col)
            if not outline: rr(-0.56, -0.34, 1.12, 0.26, 0.0, CORAL if col != CORAL else MUST)
        elif kind == 'igloo':
            R = 0.98; cy0 = -0.72
            curve((-R, cy0), [(-R, cy0 + R * 1.33, R, cy0 + R * 1.33, R, cy0)], col)
            for yy in (-0.38, -0.02):
                hw = (R * R * 0.94 - (yy - cy0) ** 2) ** 0.5 * (0.92 if yy > -0.2 else 0.98)
                stroke([(-hw, yy), (hw, yy)], WHITE, 0.06)
            for x0, ya, yb in [(-0.6, -0.72, -0.38), (0.6, -0.72, -0.38), (-0.3, -0.38, -0.02), (0.3, -0.38, -0.02), (0, -0.02, 0.26)]:
                stroke([(x0, ya), (x0, yb)], WHITE, 0.06)
            curve((-0.3, cy0), [(-0.3, -0.36), (-0.3, -0.12, 0.3, -0.12, 0.3, -0.36), (0.3, cy0)], NAVY)
        elif kind == 'jar':
            rr(-0.66, -0.95, 1.32, 1.5, 0.26, col); rr(-0.52, 0.5, 1.04, 0.36, 0.08, MUST if col != MUST else CORAL)
            if not outline: rr(-0.42, -0.6, 0.84, 0.62, 0.08, WHITE)
        elif kind == 'key':
            rr(-0.1, -0.96, 0.2, 1.3, 0.04, col); rr(0.08, -0.94, 0.34, 0.2, 0.03, col); rr(0.08, -0.6, 0.26, 0.18, 0.03, col)
            circ(0, 0.52, 0.46, col)
            if outline: circ(0, 0.52, 0.18, WHITE)
            else: c.setFillColor(WHITE); c.circle(X(0), Y(0.52), 0.18 * u, stroke=0, fill=1)
        elif kind == 'lamp':
            rr(-0.07, -0.8, 0.14, 1.0, 0.0, BROWN); rr(-0.5, -0.96, 1.0, 0.24, 0.1, BROWN)
            poly([(-0.42, 0.96), (0.42, 0.96), (0.78, 0.12), (-0.78, 0.12)], col)
        elif kind == 'moon':
            curve((0.5, 0.9), [(-1.15, 1.1, -1.15, -1.1, 0.5, -0.9), (-0.22, -0.5, -0.22, 0.5, 0.5, 0.9)], col)
        elif kind == 'necklace':
            a, b_, d_, e_ = (-0.82, 0.92), (-0.82, -0.86), (0.82, -0.86), (0.82, 0.92)
            bz = lambda t: tuple((1 - t) ** 3 * a[i] + 3 * (1 - t) ** 2 * t * b_[i] + 3 * (1 - t) * t * t * d_[i] + t ** 3 * e_[i] for i in (0, 1))
            stroke([a], SOFT, 0.04, bez=b_ + d_ + e_)
            for k in range(1, 12):
                if k == 6: continue
                x, y = bz(k / 12.0); circ(x, y, 0.12, col if k % 2 else (MUST if col != MUST else TEAL))
            x, y = bz(0.5); poly([(x, y + 0.2), (x - 0.24, y - 0.12), (x, y - 0.5), (x + 0.24, y - 0.12)], TEAL if col != TEAL else CORAL)
        elif kind == 'orange':
            circ(0, -0.1, 0.86, col)
            curve((0.04, 0.72), [(0.16, 1.02, 0.56, 1.02, 0.74, 0.86), (0.6, 0.6, 0.28, 0.58, 0.04, 0.72)], GREEN)
            circ(0, 0.7, 0.09, BROWN); shine(-0.36, 0.26, 0.13)
            if outline:
                for x, y in [(-0.3, -0.2), (0.25, -0.35), (0.05, 0.1), (-0.1, -0.6), (0.45, 0.05)]: c.setFillColor(INK); c.circle(X(x), Y(y), 0.025 * u, stroke=0, fill=1)
        elif kind == 'pencil':
            c.saveState(); c.translate(cx, cy); c.rotate(-38); c.translate(-cx, -cy)
            rr(-0.24, -0.42, 0.48, 1.06, 0.0, col); rr(-0.24, 0.72, 0.48, 0.26, 0.1, CORAL); rr(-0.24, 0.6, 0.48, 0.14, 0.0, GREY)
            poly([(-0.24, -0.42), (0.24, -0.42), (0, -0.98)], WOOD); poly([(-0.085, -0.78), (0.085, -0.78), (0, -0.98)], INK)
            c.restoreState(); c.setLineJoin(1); c.setLineCap(1)
        elif kind == 'pear':
            stroke([(0, 0.66), (0.1, 0.98)], BROWN, 0.1)
            curve((0, 0.72), [(-0.36, 0.72, -0.3, 0.3, -0.5, 0.02), (-0.98, -0.55, -0.5, -0.98, 0, -0.95), (0.5, -0.98, 0.98, -0.55, 0.5, 0.02), (0.3, 0.3, 0.36, 0.72, 0, 0.72)], col)
            shine(-0.3, -0.3, 0.12)
        elif kind == 'quilt':
            cols3 = [col, MUST if col != MUST else CORAL, CORAL if col != CORAL else NAVY]
            for i in range(3):
                for j in range(3):
                    x0 = -0.9 + i * 0.6; y0 = -0.9 + j * 0.6
                    poly([(x0, y0), (x0 + 0.6, y0), (x0 + 0.6, y0 + 0.6), (x0, y0 + 0.6)], cols3[(i + j) % 3])
                    if (i + j) % 3 == 0 and not outline: poly([(x0 + 0.3, y0 + 0.48), (x0 + 0.12, y0 + 0.3), (x0 + 0.3, y0 + 0.12), (x0 + 0.48, y0 + 0.3)], CREAM)
            if not outline:
                c.setStrokeColor(WHITE); c.setLineWidth(0.035 * u)
                for k in (1, 2): c.line(X(-0.9 + k * 0.6), Y(-0.9), X(-0.9 + k * 0.6), Y(0.9)); c.line(X(-0.9), Y(-0.9 + k * 0.6), X(0.9), Y(-0.9 + k * 0.6))
        elif kind == 'sun':
            for k in range(8):
                a = math.radians(k * 45); stroke([(0.7 * math.cos(a), 0.7 * math.sin(a)), (0.96 * math.cos(a), 0.96 * math.sin(a))], col, 0.13)
            circ(0, 0, 0.52, col)
        elif kind == 'sock':
            curve((-0.42, 0.95), [(0.24, 0.95), (0.24, 0.02), (0.3, -0.16, 0.96, -0.3, 0.96, -0.62), (0.96, -0.9, 0.66, -0.98, 0.36, -0.95),
                                  (0.0, -0.95, -0.42, -1.0, -0.42, -0.5)], col)
            if not outline: rr(-0.42, 0.62, 0.66, 0.12, 0.0, WHITE); rr(-0.42, 0.4, 0.66, 0.1, 0.0, WHITE)
            else: stroke([(-0.42, 0.6), (0.24, 0.6)], INK, 0.05)
        elif kind == 'volcano':
            for x, y, r_ in [(0, 0.8, 0.15), (-0.32, 0.9, 0.09), (0.34, 0.92, 0.1), (0.14, 1.0, 0.06)]: circ(x, y, r_, ORANGE)
            poly([(-1, -0.92), (-0.32, 0.5), (0.32, 0.5), (1, -0.92)], col)
            curve((-0.32, 0.5), [(0.32, 0.5), (0.42, 0.3), (0.34, 0.14, 0.26, 0.2, 0.24, 0.3), (0.2, -0.1, 0.06, -0.14, 0.04, 0.22),
                                 (0.0, 0.34, -0.1, 0.34, -0.12, 0.2), (-0.16, 0.0, -0.3, 0.02, -0.3, 0.26), (-0.42, 0.3)], CORAL)
        elif kind == 'watermelon':
            def half(r, colr):
                curve((-r, 0.42), [(r, 0.42), (r, 0.42 - r * 1.33, -r, 0.42 - r * 1.33, -r, 0.42)], colr)
            half(1.0, GREEN); half(0.84, WHITE if not outline else WHITE); half(0.74, col)
            for x, y in [(-0.36, 0.14), (0, 0.14), (0.36, 0.14), (-0.18, -0.16), (0.18, -0.16)]:
                c.setFillColor(INK); c.saveState(); c.translate(X(x), Y(y)); c.scale(0.7, 1.2); c.circle(0, 0, 0.06 * u, stroke=0, fill=1); c.restoreState()
        elif kind == 'xylophone':
            bars = [CORAL, ORANGE, MUST, GREEN, TEAL, PURPLE]
            for k, bc in enumerate(bars):
                hh = 1.5 - k * 0.14; rr(-0.96 + k * 0.33, -0.3 - hh / 2, 0.27, hh, 0.06, bc)
                if not outline:
                    for yy in (hh / 2 - 0.16, -hh / 2 + 0.16): c.setFillColor(WHITE); c.circle(X(-0.96 + k * 0.33 + 0.135), Y(-0.3 + yy), 0.045 * u, stroke=0, fill=1)
            stroke([(0.1, 0.62), (0.86, 0.96)], BROWN, 0.08); circ(0.1, 0.62, 0.13, CORAL)
        elif kind == 'yoyo':
            stroke([(0, 0.4), (0, 0.84)], SOFT, 0.05)
            c.setStrokeColor(INK if outline else SOFT); c.setLineWidth(lw if outline else 0.05 * u); c.circle(X(0), Y(0.9), 0.08 * u, stroke=1, fill=0)
            circ(0, -0.28, 0.7, col); circ(0, -0.28, 0.42, WHITE if not outline else WHITE); circ(0, -0.28, 0.26, MUST if col != MUST else TEAL)
        elif kind == 'zipper':
            rr(-0.52, -0.96, 0.44, 1.92, 0.06, col); rr(0.08, -0.96, 0.44, 1.92, 0.06, col)
            for k in range(9):
                y0 = -0.9 + k * 0.16
                c.setFillColor(GREY if not outline else INK); c.rect(X(-0.14 if k % 2 else -0.02), Y(y0), 0.16 * u, 0.08 * u, stroke=0, fill=1)
            poly([(-0.2, 0.52), (0.2, 0.52), (0.26, 0.86), (-0.26, 0.86)], MUST); rr(-0.1, 0.08, 0.2, 0.5, 0.06, MUST)
        c.setLineCap(0); c.setLineJoin(0)
        if rec is not None: self.man.append({'page': self.n, 'item': rec, 'type': 'obj', 'kind': kind})

    def glabel(self, x, y, parts):
        """A small caps label with single stroke letters inside it, so uppercase and lowercase stay visible."""
        for kind, s in parts:
            if kind == 't': self.label(x, y, s); x += sw(s.upper(), 'InB', 8.2) + 1.0 * len(s) + 5
            else: x += self.word(x, y - 0.6, 10.5, s, 'ink', INK, 1.5) + 6

    # ---------------------------------------------------------------- letter pages
    def letter_page(self, L, col):
        l = L.lower(); kind = WORD[L]; wd = name(kind)
        top = self.head('The letter %s' % L, 'Say the letter and its sound. Trace it with a finger first, then with a pencil. Start at dot 1.')
        top, bot = self.area(top); m = self.m; W = self.W
        hero = 150; th = 54; blk = th + 24; findh = 50
        gap = (top - bot - hero - 3 * blk - findh) / 4.0
        if gap < 0.44 * th + 6: WARN.append('letter page %s too tight (%s) gap %.1f' % (L, self.tag, gap))
        y = top - hero
        self.rbox(m, y, hero, hero, r=hero * 0.2, col=None, fill=col)
        hh = min(80, (hero - 24) / wordw(L + l, 1.0)); self.lt(m + hero / 2, y + hero / 2, hh, L + l, WHITE)
        pw = 150; mx = m + hero + 20; mw = self.w - hero - 20 - pw - 12
        self.text(mx, top - 15, '%s is for' % L, 'InM', 11.5, SOFT)
        fs = 29 if len(wd) < 9 else 25
        w1 = self.text(mx, top - 44, wd[0], 'FrM', fs, CORAL); self.text(mx + w1, top - 44, wd[1:], 'FrM', fs, INK, maxw=mw - w1 + 8)
        gh = 52; gy = y + 26
        self.guides(mx, mx + mw, gy, gh)
        x = mx + 8; x += self.letter(x, gy, gh, L, 'solid', nums=True) + 26; self.letter(x, gy, gh, l, 'solid', nums=True)
        px = W - m - pw
        self.rbox(px, y, pw, hero, r=16, col=None, fill=TINT); self.icon(kind, px + pw / 2, y + hero / 2, 98, rec='hero')
        y = top - hero - gap
        for bi, (lab, t) in enumerate([([('t', 'Trace the uppercase'), ('g', L)], L), ([('t', 'Trace the lowercase'), ('g', l)], l),
                                       ([('t', 'Now write'), ('g', L), ('t', 'and'), ('g', l), ('t', 'on your own')], L + l)]):
            self.glabel(m, y - 8, lab); by = y - 19 - th
            self.guides(m, W - m, by, th)
            slots = 7; sw_ = self.w / slots
            for k in range(slots):
                x = m + sw_ * k + (sw_ - wordw(t, th)) / 2
                if bi < 2: self.letter(x, by, th, t, 'solid' if k == 0 else 'dash')
                elif k == 0: self.word(m + 8, by, th, t, 'dash')
                elif k > 1: self.c.setFillColor(HAIR); self.c.circle(m + sw_ * k + sw_ / 2, by + th / 2, 1.6, stroke=0, fill=1)
            y -= blk + gap
        self.glabel(m, y - 8, [('t', 'Circle every'), ('g', L), ('t', 'and every'), ('g', l)])
        reps = self.rng.choice([4, 5]); others = [ch for ch in ABC if ch != L and ch not in {'I': 'L', 'L': 'I'}.get(L, '')]
        row = [L, l] + [self.rng.choice([L, l]) for _ in range(reps - 2)]
        for _ in range(10 - reps):
            o = self.rng.choice(others); row.append(o if self.rng.random() < 0.5 else o.lower())
        while True:
            self.rng.shuffle(row)
            if all(not (row[i].upper() == L and row[i + 1].upper() == L and row[i + 2].upper() == L) for i in range(8)): break
        cw = self.w / 10.0
        for k, v in enumerate(row): self.word(m + cw * (k + 0.5) - wordw(v, 25) / 2, y - 44, 25, v, 'ink', INK, 2.3)
        self.finds.append({'L': L, 'row': row, 'count': reps, 'page': self.n})
        self.foot()

    def chart_page(self, title, instr):
        top = self.head(title, instr, name=False)
        cells = self.cells(top, 4, 7)
        for i, (x, yt, cw, ch) in enumerate(cells):
            if i >= 26:
                self.icon('star', x + cw / 2, yt - ch / 2, 30 if i == 26 else 22, MUST if i == 26 else CORAL); continue
            L = ABC[i]; kind = WORD[L]
            self.panel(x, yt, cw, ch, pad=3.5, fill=TINT if (i // 4 + i % 4) % 2 == 0 else None)
            h = min(27, 50 / wordw(L + L.lower(), 1.0)); self.word(x + 14, yt - ch / 2 - 4, h, L + L.lower(), 'ink', RINGS[i % 5] if RINGS[i % 5] != MUST else ORANGE, 2.6)
            self.icon(kind, x + cw - 34, yt - ch / 2 + 7, min(42, ch - 38), rec='chart%s' % L)
            self.text(x + cw - 34, yt - ch + 13, name(kind), 'InM', 9.6, INK, 'c', maxw=64)
        self.foot()

    # ---------------------------------------------------------------- tracing
    def trace_grid(self, title, instr, letters, cheer):
        top = self.head(title, instr)
        for i, (x, yt, cw, ch) in enumerate(self.cells(top, 2, 7)):
            if i >= len(letters):
                self.rbox(x + 5, yt - ch + 5, cw - 10, ch - 10, r=14, col=None, fill=TINT)
                self.icon('star', x + 38, yt - ch / 2, 30, MUST); self.text(x + 64, yt - ch / 2 - 6, cheer, 'FrM', 17, INK, maxw=cw - 76); continue
            t = letters[i]; th = min(40, ch - 42); by = yt - ch + (ch - th) / 2 + (5 if t.islower() else 0)
            self.guides(x + 10, x + cw - 10, by, th); sl = (cw - 20) / 5.0
            for k in range(4):
                self.letter(x + 10 + sl * k + (sl - GW[t] * th) / 2, by, th, t, 'solid' if k == 0 else 'dash')
        self.foot()

    def lines_page(self, title, instr, blocks):
        top = self.head(title, instr); top, bot = self.area(top); m = self.m
        h = 12.5; y = top - 8
        for row in (ABC[:13], ABC[13:]):
            cw = self.w / 13.0
            for k, L in enumerate(row):
                self.rbox(m + cw * k + 2, y - 30, cw - 4, 30, r=7, col=None, fill=TINT)
                self.lt(m + cw * (k + 0.5), y - 15 + 1, h, L + L.lower(), INK, 1.4)
            y -= 35
        n = sum(k for _, k in blocks); th = 40; free = y - bot - 6 - len(blocks) * 20; step = free / n
        if step < th + 0.44 * th + 4: WARN.append('lines page too tight %s' % self.tag)
        for lab, k in blocks:
            y -= 20; self.label(m, y + 3, lab)
            for _ in range(k):
                self.guides(m, self.W - m, y - step + 0.44 * th + 3, th); y -= step
        self.foot()

    # ---------------------------------------------------------------- uppercase and lowercase
    def match_case(self, title, instr, blocks):
        top = self.head(title, instr); top, bot = self.area(top); m = self.m; bwid = (self.w - 20) / len(blocks); allr = []; res = []
        for bi, ls in enumerate(blocks):
            x = m + bi * (bwid + 20); n = len(ls); rh = (top - bot) / n
            self.rbox(x, bot + 4, bwid, top - bot - 8, r=16, col=HAIR, lw=1)
            order = list(range(n))
            while any(order[i] == i for i in range(n)): self.rng.shuffle(order)
            for i, L in enumerate(ls):
                cy = top - rh * (i + 0.5)
                self.ltile(x + 42, cy, min(52, rh - 22), L, RINGS[(i + bi) % 5])
                self.c.setFillColor(INK); self.c.circle(x + 82, cy, 3.2, stroke=0, fill=1)
                wv = ls[order[i]].lower(); wx = x + bwid - 16
                self.c.circle(wx - 72, cy, 3.2, stroke=0, fill=1)
                self.rbox(wx - 60, cy - 26, 60, 52, r=14, col=None, fill=TINT); self.lt(wx - 30, cy, 30, wv, INK, 2.8)
                allr.append([L, wv])
            res += ['%s %s' % (L, L.lower()) for L in ls]
        self.ans('shown', ['   '.join(res)], note={'case': allr, 'blocks': [list(b_) for b_ in blocks]})
        self.foot()

    def partner_page(self, title, instr, letters, to='lower'):
        top = self.head(title, instr); res = []; shown = []
        for i, ((x, yt, cw, ch), L) in enumerate(zip(self.cells(top, 2, 4), letters)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK)
            cy = yt - ch / 2 - 4
            if to == 'lower': q = L; a = L.lower(); opts = [a] + list(CONF[a])
            else: q = L.lower(); a = L; opts = [a] + list(CONFU[a])
            self.rng.shuffle(opts)
            self.ltile(x + 66, cy, 54, q, RINGS[i % 5])
            for k, o in enumerate(opts): self.lcirc(x + cw - 30 - (2 - k) * 47, cy, 20, o, 24)
            res.append(a); shown.append([q, opts])
        self.ans('text', res, note={'partner': shown, 'to': to})
        self.foot()

    def sort_page(self, title, instr, letters):
        top = self.head(title, instr); top, bot = self.area(top); m = self.m
        cols = 6; rows = len(letters) // cols; ah = 74
        s = min(self.w / cols, (top - bot - ah) / rows); x0 = self.W / 2 - s * cols / 2
        for i, t in enumerate(letters):
            bx = x0 + (i % cols) * s; by = top - (i // cols + 1) * s
            self.rbox(bx + 4, by + 4, s - 8, s - 8, r=12, col=INK, lw=1.1); self.lt(bx + s / 2, by + s / 2, s * 0.42, t, INK)
        y = max(bot + 14, top - rows * s - 62)
        for k, lab in enumerate(['How many uppercase letters?', 'How many lowercase letters?']):
            x = m + k * self.w / 2
            self.text(x + 4, y + 12, lab, 'InM', 12, INK, maxw=self.w / 2 - 66); self.wbox(x + self.w / 2 - 34, y, w=46, h=38)
        up = sum(1 for t in letters if t.isupper())
        self.ans('text', ['%d uppercase' % up, '%d lowercase' % (len(letters) - up)], note={'sort': letters})
        self.foot()

    def partner_write(self, title, instr, letters):
        top = self.head(title, instr); res = []
        for i, ((x, yt, cw, ch), t) in enumerate(zip(self.cells(top, 3, 4), letters)):
            self.panel(x, yt, cw, ch, pad=4); self.badge(x + 20, yt - 20, i + 1, col=INK, r=8.5)
            th = 36; by = yt - ch / 2 - th / 2 - 2 + 5
            self.ltile(x + 50, by + th / 2, 46, t, RINGS[i % 5])
            self.guides(x + 86, x + cw - 14, by, th)
            res.append(t.lower() if t.isupper() else t.upper())
        self.ans('text', res, note={'pwrite': list(letters)})
        self.foot()

    # ---------------------------------------------------------------- abc order
    def lseq_page(self, title, instr, rows, note='lmissing'):
        top = self.head(title, instr); top, bot = self.area(top); m = self.m; res = []
        rh = (top - bot) / len(rows); mx = max(len(s) for s, _ in rows); bw = min(48, (self.w - 34) / mx - 6); st = bw + 6
        for i, (seq, hid) in enumerate(rows):
            cy = top - rh * (i + 0.5); self.badge(m + 10, cy, i + 1, col=INK)
            x0 = m + 34 + (self.w - 34 - st * len(seq) + 6) / 2
            self.hl(x0 + bw / 2, x0 + st * (len(seq) - 1) + bw / 2, cy, col=LINE, w=1.6)
            col = RINGS[i % 5]
            for k, v in enumerate(seq):
                x = x0 + st * k
                if k in hid: self.rbox(x, cy - bw / 2, bw, bw, r=9, col=INK, lw=1.1, fill=WHITE)
                else: self.rbox(x, cy - bw / 2, bw, bw, r=9, col=None, fill=col); self.lt(x + bw / 2, cy, bw * 0.46, v, WHITE)
            res.append(', '.join(seq[k] for k in sorted(hid)))
        self.ans('text', res, note={note: [[list(s), sorted(h)] for s, h in rows]})
        self.foot()

    def lneighbors(self, title, instr, items):
        top = self.head(title, instr); res = []; lab = {'after': 'What comes after?', 'before': 'What comes before?', 'both': 'Before and after', 'between': 'What comes between?'}
        for i, ((x, yt, cw, ch), (L, mode)) in enumerate(zip(self.cells(top, 2, 4), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK)
            self.text(x + 40, yt - 26, lab[mode], 'InM', 11, SOFT)
            bw = min(50, ch - 62); cy = yt - ch / 2 - 10; cx = x + cw / 2; col = RINGS[i % 5]
            k0 = ABC.index(L); trio = [ABC[k0 - 1], L, ABC[k0 + 1]]; blank = {'after': [2], 'before': [0], 'both': [0, 2], 'between': [1]}[mode]
            show = [1] if mode in ('after', 'before') else [k for k in range(3) if k not in blank]
            cx += {'after': -1, 'before': 1}.get(mode, 0) * (bw + 12) / 2
            self.hl(cx - bw - 10, cx + bw + 10, cy, col=LINE, w=1.6)
            for k in range(3):
                bx = cx + (k - 1) * (bw + 12) - bw / 2
                if k in blank: self.rbox(bx, cy - bw / 2, bw, bw, r=9, col=INK, lw=1.1, fill=WHITE)
                elif k in show: self.rbox(bx, cy - bw / 2, bw, bw, r=9, col=None, fill=col); self.lt(bx + bw / 2, cy, bw * 0.46, trio[k], WHITE)
                else: self.c.setFillColor(WHITE); self.c.rect(bx - 7, cy - 3, bw + 14, 6, stroke=0, fill=1)
            res.append(' and '.join(trio[k] for k in blank))
        self.ans('text', res, note={'lneighbors': [[L, md] for L, md in items]})
        self.foot()

    def ldots_page(self, title, instr, pts, answer, extra=None, ldir=None):
        top = self.head(title, instr); top, bot = self.area(top); c = self.c
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]; bw = self.w - 120; bh = top - bot - 96
        sc = min(bw / (max(xs) - min(xs)), bh / (max(ys) - min(ys)))
        ox = self.W / 2 - (max(xs) + min(xs)) / 2 * sc; oy = (top + bot) / 2 + 18 - (max(ys) + min(ys)) / 2 * sc
        P = [(ox + x * sc, oy + y * sc) for x, y in pts]; gx = sum(p[0] for p in P) / len(P); gy = sum(p[1] for p in P) / len(P)
        if extra: extra(self, ox, oy, sc)
        for i, (x, y) in enumerate(P):
            c.setFillColor(CORAL if i == 0 else INK); c.circle(x, y, 3.4 if i else 4.6, stroke=0, fill=1)
            d = math.hypot(x - gx, y - gy) or 1; ux, uy = (ldir or {}).get(i, ((x - gx) / d, (y - gy) / d))
            self.text(x + ux * 17, y + uy * 17 - 4.5, ABC[i], 'InB', 13, INK, 'c')
        self.text(self.m, bot + 18, 'What did you draw?', 'InM', 12.5, INK); self.hl(self.m + 124, self.m + 330, bot + 16, col=INK, w=0.9)
        self.ans('text', [answer], note={'ldots': len(pts)})
        self.foot()

    def lmaze_page(self, title, instr, cols, rows):
        top = self.head(title, instr); top, bot = self.area(top); rng = self.rng; length = 26
        while True:                                   # a path that never touches itself
            path = [(rng.randrange(cols), 0)]
            while len(path) < length:
                x, y = path[-1]; nbs = [(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))]
                nbs = [p for p in nbs if 0 <= p[0] < cols and 0 <= p[1] < rows and p not in path]
                if not nbs: break
                path.append(rng.choice(nbs))
            if len(path) == length and path[-1][1] == rows - 1: break
        grid = {p: i for i, p in enumerate(path)}
        for y in range(rows):
            for x in range(cols):
                if (x, y) in grid: continue
                bad = set()
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    q = (x + dx, y + dy)
                    if q in grid and q in path: bad.update([grid[q] + 1, grid[q] - 1, grid[q]])
                grid[(x, y)] = rng.choice([v for v in range(2, length - 1) if v not in bad])
        cs = min((self.w - 20) / cols, (top - bot - 40) / rows); x0 = self.W / 2 - cs * cols / 2; y0 = top - 22
        for y in range(rows):
            for x in range(cols):
                v = grid[(x, y)]; bx = x0 + x * cs; by = y0 - (y + 1) * cs
                st = (x, y) == path[0]; en = (x, y) == path[-1]
                self.rbox(bx + 3, by + 3, cs - 6, cs - 6, r=12, col=CORAL if st else (TEAL if en else LINE), lw=2.4 if st or en else 1, fill=TINT if st or en else None)
                self.lt(bx + cs / 2, by + cs / 2, cs * 0.36, ABC[v], INK)
        sx = x0 + path[0][0] * cs + cs / 2; ex = x0 + path[-1][0] * cs + cs / 2
        self.text(sx, y0 + 6, 'Start', 'InB', 10.5, CORAL, 'c'); self.text(ex, y0 - rows * cs - 14, 'Finish', 'InB', 10.5, TEAL, 'c')
        mv = {(1, 0): 'right', (-1, 0): 'left', (0, 1): 'down', (0, -1): 'up'}
        steps = [mv[(b_[0] - a[0], b_[1] - a[1])] for a, b_ in zip(path, path[1:])]
        self.ans('plain', ['From A go ' + ', '.join(steps[:8]) + ','] + [', '.join(steps[8:17]) + ','] + [', '.join(steps[17:]) + ' to Z.'],
                 note={'lmaze': [[ABC[grid[(x, y)]] for x in range(cols)] for y in range(rows)], 'path': [list(p) for p in path]})
        self.foot()

    # ---------------------------------------------------------------- beginning sounds
    def sound_choose(self, title, instr, kinds, case='upper'):
        top = self.head(title, instr); res = []; shown = []
        for i, ((x, yt, cw, ch), kind) in enumerate(zip(self.cells(top, 2, 3), kinds)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK)
            self.icon(kind, x + cw / 2, yt - (ch - 62) / 2 - 4, min(92, ch - 96), rec=i + 1)
            a = name(kind)[0].upper(); pool = [L for L in ABC if L != a and L not in SIM.get(a, '')]
            opts = [a] + self.rng.sample(pool, 2); self.rng.shuffle(opts)
            if case == 'lower': opts = [o.lower() for o in opts]; a = a.lower()
            for k, o in enumerate(opts): self.lcirc(x + cw / 2 + (k - 1) * 58, yt - ch + 36, 21, o, 25)
            res.append('%s (%s)' % (a, name(kind))); shown.append([kind, opts, a])
        self.ans('text', res, note={'schoose': shown})
        self.foot()

    def sound_match(self, title, instr, kinds):
        top = self.head(title, instr); top, bot = self.area(top); m = self.m
        n = len(kinds); rh = (top - bot) / n; order = list(range(n))
        while any(order[i] == i for i in range(n)): self.rng.shuffle(order)
        pw = self.w * 0.40; shown = []
        for i, kind in enumerate(kinds):
            yt = top - rh * i; cy = yt - rh / 2
            self.badge(m + 10, cy, i + 1, col=INK)
            self.rbox(m + 28, yt - rh + 6, pw, rh - 12, r=14, col=HAIR, lw=1)
            self.icon(kind, m + 28 + pw / 2, cy, min(76, rh - 30), rec=i + 1)
            self.c.setFillColor(INK); self.c.circle(m + 28 + pw + 18, cy, 3.2, stroke=0, fill=1)
            L = name(kinds[order[i]])[0].upper(); xr = self.W - m - 44
            self.c.circle(xr - 50, cy, 3.2, stroke=0, fill=1)
            self.ltile(xr, cy, min(60, rh - 24), L + L.lower(), RINGS[i % 5])
            shown.append(L)
        self.ans('text', ['%s (%s)' % (name(k)[0].upper(), name(k)) for k in kinds], note={'smatch': [list(kinds), shown]})
        self.foot()

    def sound_circle(self, title, instr, rows):
        top = self.head(title, instr); top, bot = self.area(top); m = self.m; rh = (top - bot) / len(rows); res = []; shown = []
        for i, (L, ks) in enumerate(rows):
            yt = top - rh * i; cy = yt - rh / 2; ks = list(ks); self.rng.shuffle(ks)
            self.ltile(m + 36, cy, min(64, rh - 26), L + L.lower(), RINGS[i % 5])
            cw = (self.w - 84) / 4.0
            for k, kind in enumerate(ks):
                x = m + 84 + cw * k
                self.rbox(x + 4, yt - rh + 8, cw - 8, rh - 16, r=14, col=HAIR, lw=1)
                self.icon(kind, x + cw / 2, cy, min(64, rh - 40, cw - 30), rec='%d.%d' % (i + 1, k + 1))
            res.append(' and '.join(name(k) for k in ks if name(k)[0].upper() == L)); shown.append([L, ks])
        self.ans('text', res, note={'scircle': shown})
        self.foot()

    def first_letter(self, title, instr, kinds):
        top = self.head(title, instr); res = []
        for i, ((x, yt, cw, ch), kind) in enumerate(zip(self.cells(top, 2, 4), kinds)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK)
            cy = yt - ch / 2 - 2; wd = name(kind); h = 34
            self.icon(kind, x + 70, cy, min(70, ch - 44), rec=i + 1)
            tw = 34 + 8 + wordw(wd[1:], h); x0 = x + 112 + (cw - 124 - tw) / 2; by = cy - h * 0.3
            self.rbox(x0, by - 8, 34, h * 0.5 + 34, r=8, col=INK, lw=1.1)
            self.word(x0 + 42, by, h, wd[1:], 'ink', INK, 3)
            res.append('%s (%s)' % (wd[0], wd))
        self.ans('text', res, note={'first': list(kinds)})
        self.foot()

    # ---------------------------------------------------------------- look closely
    def hunt_page(self, title, instr, panels):
        top = self.head(title, instr); top, bot = self.area(top); m = self.m; ph = (top - bot) / len(panels); res = []; shown = []
        for i, (t, pool, cnt) in enumerate(panels):
            yt = top - ph * i; cols = 8; rows = 3; tot = cols * rows
            self.rbox(m, yt - ph + 6, self.w, ph - 12, r=18, col=None, fill=TINT)
            self.ltile(m + 44, yt - 44, 50, t, RINGS[i % 5])
            self.text(m + 82, yt - 40, 'Circle every', 'InM', 13, INK); self.lt(m + 172, yt - 44 + 4, 22, t, CORAL, 2.6)
            self.text(self.W - m - 84, yt - 40, 'How many?', 'InM', 12, INK, 'r'); self.rbox(self.W - m - 70, yt - 62, 48, 38, r=8, col=INK, lw=1.1, fill=WHITE)
            ls = [t] * cnt + [self.rng.choice(pool) for _ in range(tot - cnt)]
            while True:
                self.rng.shuffle(ls)
                if all(not (ls[k] == ls[k + 1] == ls[k + 2]) for k in range(tot - 2)): break
            gh = (ph - 96) / rows; cw = (self.w - 36) / cols; h = min(30, gh * 0.5)
            for k, v in enumerate(ls):
                cx = m + 18 + cw * (k % cols + 0.5); base = yt - 76 - gh * (k // cols) - gh * 0.62
                if k % cols == 0: self.hl(m + 22, self.W - m - 22, base, col=LINE, w=0.6)
                self.word(cx - wordw(v, h) / 2, base, h, v, 'ink', INK, 2.6)
            res.append('%d' % cnt); shown.append([t, ls])
        self.ans('text', res, note={'hunt': shown})
        self.foot()

    def vowels_page(self, title, instr, rows):
        top = self.head(title, instr); top, bot = self.area(top); m = self.m
        bh = 92; self.rbox(m, top - bh, self.w, bh, r=18, col=None, fill=TINT)
        self.text(m + 20, top - 30, 'The five vowels', 'FrM', 18, INK); self.text(m + 20, top - 50, 'You can find them in', 'In', 11, SOFT); self.text(m + 20, top - 65, 'almost every word.', 'In', 11, SOFT)
        for k, v in enumerate('AEIOU'):
            self.ltile(self.W - m - 44 - (4 - k) * 66, top - bh / 2, 58, v + v.lower(), RINGS[k % 5])
        rh = (top - bh - 10 - bot) / len(rows); res = []
        for i, row in enumerate(rows):
            cy = top - bh - 10 - rh * (i + 0.5); self.badge(m + 10, cy, i + 1, col=INK)
            self.rbox(m + 28, cy - rh / 2 + 5, self.w - 28, rh - 10, r=14, col=HAIR, lw=1)
            cw = (self.w - 44) / len(row); h = min(30, rh * 0.42)
            for k, v in enumerate(row): self.word(m + 36 + cw * (k + 0.5) - wordw(v, h) / 2, cy - h * (0.5 if row[0].isupper() else 0.3), h, v, 'ink', INK, 2.7)
            res.append(' '.join(v for v in row if v.lower() in 'aeiou'))
        self.ans('text', res, note={'vowels': [list(r) for r in rows]})
        self.foot()

    def lquilt_page(self, title, instr):
        top = self.head(title, instr); top, bot = self.area(top); c = self.c; m = self.m
        key = [('A', 'red', CORAL), ('B', 'blue', NAVY), ('C', 'yellow', MUST), ('D', 'green', SAGE)]
        kw = self.w / 4
        for i, (n, nm, col) in enumerate(key):
            x = m + kw * i; self.rbox(x + 4, top - 40, kw - 8, 34, r=10, col=None, fill=TINT)
            self.lt(x + 22, top - 23, 15, n, INK, 1.8); c.setFillColor(col); c.circle(x + 46, top - 23, 9, stroke=0, fill=1)
            self.text(x + 62, top - 27.5, nm, 'InM', 12.5, INK)
        cols = 4; rows = 5; s = min((self.w - 10) / cols, (top - 56 - bot) / rows); x0 = self.W / 2 - s * cols / 2; y0 = top - 52 - ((top - 56 - bot) - s * rows) / 2
        c.setStrokeColor(INK); c.setLineJoin(1)
        for j in range(rows):
            for i in range(cols):
                x = x0 + i * s; y = y0 - (j + 1) * s; cx = x + s / 2; cy = y + s / 2
                a, b_ = ('A', 'B') if (i + j) % 2 == 0 else ('C', 'D')
                c.setStrokeColor(INK); c.setLineWidth(1.1); c.line(x, y, x + s, y + s); c.line(x, y + s, x + s, y)
                c.setFillColor(WHITE); c.rect(cx - s * 0.16, cy - s * 0.16, s * 0.32, s * 0.32, stroke=1, fill=1)
                for dx, dy, v in [(0, 0.33, a), (0, -0.33, a), (-0.33, 0, b_), (0.33, 0, b_), (0, 0, 'D' if a == 'A' else 'B')]:
                    self.lt(cx + dx * s, cy + dy * s, 11, v, SOFT, 1.3)
        c.setStrokeColor(INK); c.setLineWidth(2); c.rect(x0, y0 - rows * s, cols * s, rows * s, stroke=1, fill=0)
        c.setLineWidth(1.1)
        for i in range(1, cols): c.line(x0 + i * s, y0, x0 + i * s, y0 - rows * s)
        for j in range(1, rows): c.line(x0, y0 - j * s, x0 + cols * s, y0 - j * s)
        c.setLineJoin(0)
        self.foot()

    # ---------------------------------------------------------------- first words
    def word_trace(self, title, instr, kinds):
        top = self.head(title, instr); top, bot = self.area(top); m = self.m; rh = (top - bot) / len(kinds)
        for i, kind in enumerate(kinds):
            yt = top - rh * i; wd = name(kind); h = 34
            self.rbox(m, yt - rh + 6, self.w, rh - 12, r=16, col=HAIR, lw=1)
            self.rbox(m + 10, yt - rh + 16, 92, rh - 32, r=12, col=None, fill=TINT); self.icon(kind, m + 56, yt - rh / 2, min(66, rh - 52), rec=i + 1)
            x1 = m + 116; x2 = self.W - m - 14; step = (rh - 30) / 2.0; b1 = yt - 20 - h; b2 = b1 - step
            if step < h * 1.5: WARN.append('word trace rows too tight %s' % self.tag)
            self.guides(x1, x2, b1, h); self.guides(x1, x2, b2, h)
            ww = wordw(wd, h); sl = (x2 - x1 - 12) / 3.0
            for k in range(3): self.word(x1 + 8 + sl * k + (sl - ww) / 2 * (0 if k == 0 else 1) , b1, h, wd, 'solid' if k == 0 else 'dash')
            self.word(x1 + 8, b2, h, wd, 'dash')
        self.ans('shown', [name(k) for k in kinds], note={'wtrace': list(kinds)})
        self.foot()

    def word_match(self, title, instr, kinds):
        top = self.head(title, instr); top, bot = self.area(top); m = self.m
        n = len(kinds); rh = (top - bot) / n; order = list(range(n))
        while any(order[i] == i for i in range(n)): self.rng.shuffle(order)
        pw = self.w * 0.34; shown = []
        for i, kind in enumerate(kinds):
            yt = top - rh * i; cy = yt - rh / 2
            self.badge(m + 10, cy, i + 1, col=INK)
            self.rbox(m + 28, yt - rh + 6, pw, rh - 12, r=14, col=HAIR, lw=1)
            self.icon(kind, m + 28 + pw / 2, cy, min(76, rh - 30), rec=i + 1)
            self.c.setFillColor(INK); self.c.circle(m + 28 + pw + 18, cy, 3.2, stroke=0, fill=1)
            wd = name(kinds[order[i]]); bwid = 150; xr = self.W - m - bwid
            self.c.circle(xr - 16, cy, 3.2, stroke=0, fill=1)
            self.rbox(xr, cy - 27, bwid, 54, r=16, col=None, fill=TINT)
            h = min(30, (bwid - 24) / wordw(wd, 1.0)); self.lt(xr + bwid / 2, cy + 1, h, wd, INK, 2.5)
            shown.append(wd)
        self.ans('text', [name(k) for k in kinds], note={'wmatch': [list(kinds), shown]})
        self.foot()

    def review_write(self, title, instr, kinds):
        top = self.head(title, instr); res = []
        for i, ((x, yt, cw, ch), kind) in enumerate(zip(self.cells(top, 3, 3), kinds)):
            self.panel(x, yt, cw, ch, pad=4); self.badge(x + 20, yt - 20, i + 1, col=INK, r=8.5)
            self.icon(kind, x + cw / 2, yt - (ch - 60) / 2 - 2, min(80, ch - 96), rec=i + 1)
            self.guides(x + cw / 2 - 30, x + cw / 2 + 30, yt - ch + 18, 34)
            res.append('%s (%s)' % (name(kind)[0], name(kind)))
        self.ans('text', res, note={'rwrite': list(kinds)})
        self.foot()

    def abc_write(self, title, instr, given):
        top = self.head(title, instr); top, bot = self.area(top)
        cols = 6; rows = 5; s = min(self.w / cols, (top - bot - 8) / rows); x0 = self.W / 2 - s * cols / 2
        for i in range(26):
            bx = x0 + (i % cols) * s; by = top - 4 - (i // cols + 1) * s; L = ABC[i]
            if L in given: self.rbox(bx + 4, by + 4, s - 8, s - 8, r=12, col=None, fill=RINGS[given.index(L) % 5]); self.lt(bx + s / 2, by + s / 2, s * 0.4, L, WHITE)
            else: self.rbox(bx + 4, by + 4, s - 8, s - 8, r=12, col=INK, lw=1.1)
        for k, (kind, col) in enumerate([('star', MUST), ('star', CORAL), ('star', TEAL), ('star', NAVY)]):
            self.icon(kind, x0 + (2 + k + 0.5) * s, top - 4 - 4.5 * s, s * (0.42 if k % 2 == 0 else 0.3), col)
        y = top - 4 - rows * s - 6; th = 34; k = 2; step = (y - bot - 20) / k
        if step < th * 1.44 + 4: WARN.append('abc write lines too tight %s' % self.tag)
        self.label(self.m, y - 12, 'Now write the lowercase alphabet')
        for j in range(k): self.guides(self.m, self.W - self.m, y - 20 - step * (j + 1) + 0.44 * th + 3, th)
        self.ans('plain', [' '.join(L for L in ABC if L not in given)], note={'abc': list(given)})
        self.foot()

    def cards_page(self, title, instr, letters):
        top = self.head(title, instr, name=False); c = self.c
        for i, (x, yt, cw, ch) in enumerate(self.cells(top, 3, 3)):
            c.setStrokeColor(SOFT); c.setLineWidth(0.9); c.setDash(4, 3); c.roundRect(x + 4, yt - ch + 4, cw - 8, ch - 8, 10, stroke=1, fill=0); c.setDash()
            if i >= len(letters):
                self.icon('star', x + cw / 2, yt - ch / 2 + 16, 54, MUST); self.text(x + cw / 2, yt - ch + 34, 'My ABC cards', 'FrM', 16, INK, 'c'); continue
            L = letters[i]; kind = WORD[L]; col = RINGS[ABC.index(L) % 5]
            h = min(52, (cw - 40) / wordw(L + L.lower(), 1.0)); self.lt(x + cw / 2, yt - 22 - 26, h, L + L.lower(), col if col != MUST else ORANGE, h * 0.09)
            self.icon(kind, x + cw / 2, yt - ch / 2 - 22, min(66, ch - 150), rec='card%s' % L)
            self.text(x + cw / 2, yt - ch + 24, name(kind), 'FrM', 15, INK, 'c', maxw=cw - 20)
        self.foot()


# ---------------------------------------------------------------- content
HOUSE = [(0, 0), (0, 1.5), (0, 3), (0, 4.5), (0, 6), (-1.2, 6), (0.35, 7.375), (1.9, 8.75), (3.45, 10.125), (5, 11.5), (6, 10.61), (7, 9.73),
         (7, 11.2), (8.4, 11.2), (8.4, 8.48), (9.8, 7.24), (11.2, 6), (10, 6), (10, 4), (10, 2), (10, 0), (8.4, 0), (6.7, 0), (5, 0), (3.3, 0), (1.6, 0)]


def house_extra(b, ox, oy, sc):
    c = b.c; c.setStrokeColor(LINE); c.setLineWidth(1.6); c.setFillColor(WHITE)
    c.roundRect(ox + 4.1 * sc, oy, 1.8 * sc, 3.4 * sc, 4, stroke=1, fill=0); c.circle(ox + 5.55 * sc, oy + 1.6 * sc, 2.2, stroke=1, fill=0)
    for x in (1.3, 7.1):
        c.rect(ox + x * sc, oy + 2.6 * sc, 1.7 * sc, 1.7 * sc, stroke=1, fill=0)
        c.line(ox + (x + 0.85) * sc, oy + 2.6 * sc, ox + (x + 0.85) * sc, oy + 4.3 * sc); c.line(ox + x * sc, oy + 3.45 * sc, ox + (x + 1.7) * sc, oy + 3.45 * sc)
    b.icon('sun', ox - 0.6 * sc, oy + 10.6 * sc, 40, MUST); b.icon('tree', ox + 12.1 * sc, oy + 1.5 * sc, 3.0 * sc, GREEN)


def build(path, size, tag, toc=None):
    b = ABook(path, size, tag, toc); c = b.c; W, H, M = b.W, b.H, b.m; rng = b.rng; b.finds = []
    toc = toc or {}

    # 1 cover ------------------------------------------------------------
    c.setFillColor(CREAM); c.rect(0, 0, W, H, stroke=0, fill=1)
    b.text(W / 2, H - 132, 'PRINTABLE WORKSHEETS', 'InB', 11, TEAL, 'c')
    b.text(W / 2, H - 196, 'Alphabet A to Z', 'FrM', 58, INK, 'c')
    b.text(W / 2, H - 238, 'Trace, write, match and say the sounds', 'FrI', 23, CORAL, 'c')
    ts = W * 0.235; gy = H * 0.455
    for k, (L, col) in enumerate([('A', CORAL), ('B', TEAL), ('C', MUST)]):
        b.ltile(W / 2 + (k - 1) * (ts + 16), gy, ts, L + L.lower(), col)
    for kind, x, y, s in [('star', 0.12, 0.905, 30), ('balloon', 0.885, 0.90, 46), ('kite', 0.115, 0.635, 44), ('sun', 0.885, 0.64, 40),
                          ('apple', 0.15, 0.255, 42), ('pencil', 0.85, 0.26, 50), ('grapes', 0.31, 0.27, 38), ('umbrella', 0.69, 0.27, 40), ('rocket', 0.5, 0.265, 50)]:
        b.icon(kind, W * x, H * y, s)
    for x, y, s, col in [(0.27, 0.615, 14, CORAL), (0.74, 0.625, 12, MUST)]: b.icon('star', W * x, H * y, s, col)
    labs = ['Ages 3 to 6', '%d pages' % toc.get('_pages', 0), 'Answer key inside']; ws = [sw(s, 'InB', 11) + 30 for s in labs]; x = W / 2 - (sum(ws) + 20) / 2; cy_ = H * 0.165
    for s, w_, col in zip(labs, ws, [TEAL, NAVY, CORAL]):
        b.rbox(x, cy_ - 8, w_, 27, r=13.5, col=None, fill=col); b.text(x + w_ / 2, cy_ + 1.5, s, 'InB', 11, WHITE, 'c'); x += w_ + 10
    b.text(W / 2, 52, 'Inkwell and Co', 'FrM', 13, INK, 'c')
    c.showPage(); b.n += 1

    # 2 for grown ups + contents ----------------------------------------------
    b.start('Start here', NAVY)
    top = b.head('For the grown ups', 'A quick guide to getting the most out of these pages.', name=False)
    y = top - 6; colw = b.w * 0.54
    tips = [('One letter at a time.', 'A letter page a day is plenty. You can go from A to Z, or start with the letters in your child\'s name.'),
            ('Say the sound.', 'Say the name of the letter and the sound it makes at the start of the picture word: "A, a, apple".'),
            ('Finger first.', 'Trace the big letters with a finger before picking up a pencil. Start at dot 1 and follow the numbers.'),
            ('Name the pictures.', 'Before a sounds page, name every picture out loud together. The chart on page 3 shows all the names.'),
            ('Short and often.', 'Ten minutes is enough. Stop while it is still fun, and print a page again for more practice.'),
            ('Check together.', 'The answer key starts on page %d.' % toc.get('Answer key', 0))]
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
        b.hl(x + 18, x + wd - 18, ty - 9, col=LINE, w=0.5, dash=(1, 2)); ty -= 26.5
    ty -= 14
    b.text(x + 18, ty, 'You will need', 'FrM', 17, INK); ty -= 27
    for it in ['A pencil and an eraser', 'Crayons or colored pencils', 'Scissors for the letter cards']:
        c.setFillColor(CORAL); c.circle(x + 22, ty + 3.5, 2.6, stroke=0, fill=1)
        b.text(x + 34, ty, it, 'In', 11.5, INK, maxw=wd - 50); ty -= 21
    b.foot()

    # meet the letters ---------------------------------------------------------
    b.start('Meet the letters', CORAL)
    b.chart_page('The alphabet at a glance', 'Point to each box and say it out loud: the letter, then the picture word.')
    first = b.n
    for i, L in enumerate(ABC): b.letter_page(L, RINGS[i % 5])
    half = len(b.finds) // 2
    for part in (b.finds[:half], b.finds[half:]):
        b.ans('plain', ['%s: circle %d' % (f['L'], f['count']) for f in part], note={'lfinds': part[:]}, page='%d to %d' % (part[0]['page'], part[-1]['page']),
              title='Letter pages %s to %s: how many to circle in the last row' % (part[0]['L'], part[-1]['L']))

    # trace and write ------------------------------------------------------------
    b.start('Trace and write', TEAL)
    b.trace_grid('Uppercase A to M', 'Trace each letter three times. Then write it once on your own.', ABC[:13], 'Halfway there!')
    b.trace_grid('Uppercase N to Z', 'Trace each letter three times. Then write it once on your own.', ABC[13:], 'A to Z, done!')
    b.trace_grid('Lowercase a to m', 'Trace each letter three times. Then write it once on your own.', ABC[:13].lower(), 'Halfway there!')
    b.trace_grid('Lowercase n to z', 'Trace each letter three times. Then write it once on your own.', ABC[13:].lower(), 'a to z, done!')
    b.lines_page('My own writing', 'Use the alphabet strip to help you. Tall letters touch the top line. Small letters stop at the dotted line.',
                 [('Write your name', 2), ('Write the uppercase letters you know', 2), ('Write the lowercase letters you know', 2)])

    # big and small letters -------------------------------------------------------
    b.start('Uppercase and lowercase', MUST)
    b.match_case('Match the partners: A to M', 'Every uppercase letter has a lowercase partner. Draw a line to match them.', [list('ABCDEFG'), list('HIJKLM')])
    b.match_case('Match the partners: N to Z', 'Draw a line from each uppercase letter to its lowercase partner.', [list('NOPQRST'), list('UVWXYZ')])
    b.partner_page('Find the lowercase partner', 'Look at the uppercase letter. Color the circle with its lowercase partner.', list('BDGHNQRT'))
    b.partner_page('Find the uppercase partner', 'Look at the lowercase letter. Color the circle with its uppercase partner.', list('AEFIJLMY'), to='upper')
    sl = list('ABDEGHMNQRT') + list('abdeghmnqrt') + list('ADEGRT') + list('bn'); rng.shuffle(sl)
    b.sort_page('Uppercase or lowercase?', 'Color the boxes with uppercase letters yellow. Color the boxes with lowercase letters blue. Then count them.', sl)
    b.partner_write('Write the partner', 'Write the missing partner next to each letter. Uppercase gets lowercase, and lowercase gets uppercase.', list('AbEfGhMnQrTd'))

    # abc order -----------------------------------------------------------------
    b.start('ABC order', NAVY)
    b.lseq_page('Missing letters', 'Some letters are missing. Say the alphabet along each row and write them in.',
                [(ABC[0:9], {2, 5, 7}), (ABC[9:18], {1, 4, 6}), (ABC[17:26], {0, 3, 6, 8}), (ABC[3:12], {1, 2, 5, 7}), (ABC[12:21], {0, 2, 4, 5, 8})])
    b.lseq_page('Missing letters', 'Now the lowercase letters. Write in the ones that are missing.',
                [(ABC[0:9].lower(), {1, 4, 6}), (ABC[9:18].lower(), {2, 3, 7}), (ABC[17:26].lower(), {1, 4, 5, 7}), (ABC[5:14].lower(), {0, 3, 4, 8}), (ABC[14:23].lower(), {1, 2, 5, 6, 8})])
    b.lneighbors('Before and after', 'Which letter comes just before? Which comes just after? Write it in the empty box.',
                 [('C', 'after'), ('M', 'after'), ('F', 'before'), ('T', 'before'), ('H', 'both'), ('P', 'both'), ('K', 'between'), ('W', 'between')])
    b.ldots_page('Dot to dot: A to Z', 'Start at the red dot. Join the dots in ABC order from A to Z, then back to A.', HOUSE, 'A house', house_extra,
                 ldir={4: (0.75, -0.66), 17: (-0.75, -0.66), 11: (-0.9, 0.2), 14: (0.95, 0.1)})
    b.lmaze_page('Letter path', 'Start at A. Move up, down, left or right to the next letter of the alphabet each time. Color the path all the way to Z.', 6, 7)

    # beginning sounds -----------------------------------------------------------
    b.start('Beginning sounds', GREEN)
    b.sound_choose('What does it start with?', 'Say the name of the picture. Color the letter it starts with.', ['apple', 'ball', 'car', 'drum', 'flower', 'sun'])
    b.sound_choose('What does it start with?', 'Say the name of the picture. Color the letter it starts with.', ['house', 'kite', 'leaf', 'moon', 'pencil', 'rocket'])
    b.sound_choose('What does it start with?', 'These letters are lowercase. Say the picture and color the letter it starts with.', ['tree', 'umbrella', 'grapes', 'jar', 'watermelon', 'zipper'], case='lower')
    b.sound_match('Match picture and letter', 'Say each picture. Draw a line to the letter it starts with.', ['bell', 'envelope', 'igloo', 'necklace', 'orange'])
    b.sound_match('Match picture and letter', 'Say each picture. Draw a line to the letter it starts with.', ['quilt', 'volcano', 'xylophone', 'yoyo', 'hat'])
    b.sound_circle('Same sound', 'Look at the letter. Circle the two pictures in the row that start with it.',
                   [('B', ['ball', 'bus', 'tree', 'moon']), ('C', ['car', 'cupcake', 'sun', 'leaf']), ('H', ['house', 'hat', 'apple', 'drum']),
                    ('S', ['star', 'sock', 'kite', 'pear']), ('P', ['pencil', 'pear', 'flower', 'jar'])])
    b.sound_circle('Same sound', 'Look at the letter. Circle the two pictures in the row that start with it.',
                   [('K', ['kite', 'key', 'orange', 'rocket']), ('L', ['leaf', 'lamp', 'grapes', 'bus']), ('B', ['bell', 'balloon', 'zipper', 'igloo']),
                    ('S', ['sun', 'star', 'hat', 'volcano']), ('H', ['heart', 'house', 'umbrella', 'pencil'])])
    b.first_letter('Write the first letter', 'Say the picture. The first letter of its word is missing. Write it in the box.', ['sun', 'car', 'bus', 'hat', 'key', 'jar', 'box', 'bell'])
    b.first_letter('Write the first letter', 'Say the picture. The first letter of its word is missing. Write it in the box.', ['moon', 'tree', 'kite', 'leaf', 'drum', 'star', 'lamp', 'pear'])

    # look closely -----------------------------------------------------------------
    b.start('Look closely', CORAL)
    b.hunt_page('Letter hunt: b and d', 'These letters look alike. Look at which side the round part is on.', [('b', 'dpqh', 9), ('d', 'bqpa', 8)])
    b.hunt_page('Letter hunt: p and q', 'These letters look alike. Look at which side the round part is on.', [('p', 'qbdg', 7), ('q', 'pdgb', 10)])
    b.hunt_page('Letter hunt: m, n and u', 'Count the humps. Is the opening at the top or at the bottom?', [('n', 'muhr', 8), ('u', 'nvmw', 9)])
    b.vowels_page('Find the vowels', 'The vowels are a, e, i, o and u. Circle every vowel you can find in each row.',
                  [list('bamtosie'), list('ruklepan'), list('GIHOTUDA'), list('wecioyfu'), list('NEBAZOMI')])
    b.lquilt_page('Color by letter', 'Look at the letter in each shape. Use the key to pick the color.')

    # first words -----------------------------------------------------------------
    b.start('First words', TEAL)
    b.word_trace('Trace the word', 'Say the picture. Trace the word, then write it on the empty line.', ['sun', 'car', 'bus', 'hat'])
    b.word_trace('Trace the word', 'Say the picture. Trace the word, then write it on the empty line.', ['key', 'jar', 'box', 'cup'])
    b.word_trace('Trace the word', 'These words have four letters. Trace each one, then write it on the empty line.', ['moon', 'tree', 'kite', 'leaf'])
    b.word_trace('Trace the word', 'These words have four letters. Trace each one, then write it on the empty line.', ['drum', 'star', 'bell', 'sock'])
    b.word_match('Match picture and word', 'Look at the first letter of each word. Draw a line from the picture to its word.', ['apple', 'house', 'rocket', 'flower', 'igloo'])
    b.word_match('Match picture and word', 'Look at the first letter of each word. Draw a line from the picture to its word.', ['grapes', 'orange', 'pencil', 'zipper', 'quilt'])

    # review -----------------------------------------------------------------
    b.start('Show what you know', NAVY)
    b.review_write('Mixed review: first letters', 'Say each picture. Write the letter it starts with on the lines.', ['apple', 'drum', 'grapes', 'moon', 'necklace', 'rocket', 'tree', 'volcano', 'zipper'])
    b.lseq_page('Mixed review: ABC order', 'Fill in every missing letter.',
                [(ABC[0:9], {1, 3, 5, 7}), (ABC[8:17].lower(), {0, 2, 4, 6, 8}), (ABC[17:26], {1, 2, 4, 6, 7}), (ABC[4:13].lower(), {0, 1, 3, 5, 6, 8})])
    b.abc_write('Write the whole alphabet', 'Some letters are already here. Write all the others in ABC order.', list('AEIMQUY'))

    # letter cards ---------------------------------------------------------------
    b.start('Letter cards', MUST)
    ins = 'Cut along the dotted lines. Use the cards to play memory, put them in ABC order or spell short words.'
    b.cards_page('Letter cards: A to I', ins, ABC[0:9]); b.cards_page('Letter cards: J to R', ins, ABC[9:18]); b.cards_page('Letter cards: S to Z', ins, ABC[18:26])

    # certificate
    c.setFillColor(CREAM); c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setStrokeColor(NAVY); c.setLineWidth(2.2); c.roundRect(30, 30, W - 60, H - 60, 18, stroke=1, fill=0)
    c.setStrokeColor(CORAL); c.setLineWidth(0.9); c.roundRect(40, 40, W - 80, H - 80, 12, stroke=1, fill=0)
    for x, y, r, col in [(0.16, 0.86, 10, MUST), (0.84, 0.86, 10, MUST), (0.16, 0.14, 8, TEAL), (0.84, 0.14, 8, CORAL)]:
        b.icon('star', W * x, H * y, r * 2, col)
    b.text(W / 2, H - 122, 'CERTIFICATE', 'InB', 12, TEAL, 'c')
    b.text(W / 2, H - 176, 'I know my ABCs!', 'FrM', 40, INK, 'c')
    ts = W * 0.17
    for k, (L, col) in enumerate([('A', CORAL), ('B', TEAL), ('C', MUST)]): b.ltile(W / 2 + (k - 1) * (ts + 14), H * 0.585, ts, L, col)
    for kind, x in [('balloon', 0.14), ('rocket', 0.86)]: b.icon(kind, W * x, H * 0.585, 44)
    y = H * 0.585 - ts / 2 - 64
    b.text(W / 2, y, 'This certificate goes to', 'FrI', 17, SOFT, 'c')
    b.hl(W * 0.24, W * 0.76, y - 54, col=INK, w=1)
    b.text(W / 2, y - 84, 'for learning to read and write the letters A to Z.', 'In', 12, INK, 'c', maxw=W - 110)
    b.hl(W * 0.18, W * 0.44, 96, col=INK, w=0.8); b.text(W * 0.31, 80, 'Date', 'InM', 9.5, SOFT, 'c')
    b.hl(W * 0.56, W * 0.82, 96, col=INK, w=0.8); b.text(W * 0.69, 80, 'Signed', 'InM', 9.5, SOFT, 'c')
    c.showPage(); b.n += 1

    # answer key -------------------------------------------------------------
    b.start('Answer key', NAVY)
    entries = [e for e in b.key if e['kind'] != 'shown']
    def khead(): return b.head('Answer key', 'Answers are listed in the same order as the numbers on each page.', name=False) - 4
    y = khead(); bot = M + 22
    for e in entries:
        single = len(e['data']) == 1
        items = [a if single or e['kind'] == 'plain' else '%d.  %s' % (i + 1, a) for i, a in enumerate(e['data'])]
        lines = []; line = ''
        for it in items:
            tline = (line + '      ' + it) if line else it
            if sw(tline, 'In', 10.5) > b.w - 12: lines.append(line); line = it
            else: line = tline
        if line: lines.append(line)
        need = 22 + len(lines) * 16 + 2
        if y - need < bot: b.foot(); y = khead()
        lab = 'Page %s' % e['page'] if isinstance(e['page'], int) else 'Pages %s' % e['page']
        lw_ = sw(lab, 'InB', 8.5) + 18
        b.rbox(M, y - 15, lw_, 17, r=8.5, col=None, fill=TINT); b.text(M + lw_ / 2, y - 10.8, lab, 'InB', 8.5, INK, 'c')
        b.text(M + lw_ + 10, y - 11, e['title'], 'InM', 10.5, INK, maxw=b.w - lw_ - 10)
        yy = y - 24
        for ln in lines:
            yy -= 12; b.text(M + 6, yy, ln, 'In', 10.5, INK, maxw=b.w - 6); yy -= 4
        y -= need + 6
        b.hl(M, W - M, y + 4, col=HAIR, w=0.6)
    if y - bot > 106:
        bh = 96; by = bot + 2
        b.rbox(M, by, b.w, bh, r=14, col=None, fill=TINT)
        b.icon('star', M + 38, by + bh / 2, 30, MUST); b.icon('star', M + 62, by + bh / 2 + 22, 14, CORAL); b.icon('star', M + 60, by + bh / 2 - 24, 12, TEAL)
        b.text(M + 92, by + bh - 40, 'Well done, alphabet expert!', 'FrM', 20, INK)
        b.text(M + 92, by + bh - 62, 'Keep spotting letters around you: on signs, books, boxes and doors.', 'In', 10.5, SOFT, maxw=b.w - 104)
        b.text(M + 92, by + bh - 80, 'More printables at inkwellandco.gumroad.com', 'InM', 10.5, CORAL)
    b.foot()
    c.save()
    return b


if __name__ == '__main__':
    import os
    os.makedirs(OUT, exist_ok=True)
    for size, tag, fn in [(letter, 'US Letter', 'Alphabet_Worksheets_A_to_Z_US_Letter.pdf'), (A4, 'A4', 'Alphabet_Worksheets_A_to_Z_A4.pdf')]:
        b = build(OUT + fn, size, tag)                                  # pass 1 collects page numbers
        toc = dict(b.seen); toc['_pages'] = b.n - 1
        WARN[:] = []
        b = build(OUT + fn, size, tag, toc=toc)
        print(tag, 'pages', b.n - 1, 'sections', b.seen)
        json.dump({'key': b.key, 'marks': b.man, 'pages': b.n - 1}, open(OUT + fn.replace('.pdf', '.json'), 'w'), indent=1)
    for w_ in WARN: print('WARN', w_)
    print('WARNINGS', len(WARN))
