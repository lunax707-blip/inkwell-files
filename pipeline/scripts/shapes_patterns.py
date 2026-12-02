# Shapes and Patterns Worksheets: kids worksheet bundle (rotation C).
# Builds US Letter and A4 PDFs into /home/claude/book/out/shapes/ and a manifest JSON (every shape as drawn,
# every pattern row as shown, every answer) that verify_shapes_patterns.py checks. Must print WARNINGS 0.
# Reuses the page frame (head, foot, cells, key) of numbers_1_20.py, so keep both files.
import sys
sys.dont_write_bytecode = True
import numbers_1_20 as nb
from numbers_1_20 import *

NAME = nb.NAME = 'Shapes and Patterns Worksheets'
OUT = '/home/claude/book/out/shapes/'
PURPLE = HexColor('#7A5BA6'); GREEN = HexColor('#5B9A68'); GREY = HexColor('#D5D8E0'); PAPER = HexColor('#FBF3E4')
COLS = {'red': CORAL, 'blue': NAVY, 'yellow': MUST, 'green': GREEN, 'orange': ORANGE, 'purple': PURPLE, 'teal': TEAL,
        'cream': PAPER, 'brown': BROWN, 'grey': GREY, 'ink': INK, 'white': WHITE}
SCOL = {'circle': 'red', 'square': 'blue', 'triangle': 'yellow', 'rectangle': 'teal', 'oval': 'orange', 'diamond': 'green', 'star': 'yellow',
        'heart': 'red', 'pentagon': 'purple', 'hexagon': 'teal', 'octagon': 'red', 'trapezoid': 'blue', 'semicircle': 'green',
        'crescent': 'yellow', 'arrow': 'blue'}
TEN = ['circle', 'square', 'triangle', 'rectangle', 'oval', 'diamond', 'star', 'heart', 'pentagon', 'hexagon']
PLUR = {k: k + 's' for k in SCOL}
FACT = {'circle': 'Perfectly round. No corners at all.', 'square': '4 sides that are all the same length, and 4 corners.',
        'triangle': '3 sides and 3 corners.', 'rectangle': '4 sides and 4 corners. 2 sides are long and 2 are short.',
        'oval': 'Like a stretched circle. No corners.', 'diamond': '4 sides of the same length. It stands on a point.',
        'star': '5 points that reach out.', 'heart': '2 round bumps on top and 1 point below.',
        'pentagon': '5 sides and 5 corners.', 'hexagon': '6 sides and 6 corners.'}
SIDES = {'triangle': 3, 'square': 4, 'rectangle': 4, 'diamond': 4, 'pentagon': 5, 'hexagon': 6, 'octagon': 8, 'trapezoid': 4}
ORD = ['1st', '2nd', '3rd', '4th', '5th', '6th', '7th', '8th', '9th', '10th']
DIR = {0: 'up', 90: 'left', 180: 'down', 270: 'right'}
cos = lambda a: math.cos(math.radians(a))
sin = lambda a: math.sin(math.radians(a))


def ell(rx, ry):
    return [(0, ry), ('C', -rx * K, ry, -rx, ry * K, -rx, 0), ('C', -rx, -ry * K, -rx * K, -ry, 0, -ry),
            ('C', rx * K, -ry, rx, -ry * K, rx, 0), ('C', rx, ry * K, rx * K, ry, 0, ry)]


def poly(pts): return [pts[0]] + [('L', x, y) for x, y in pts[1:]]


def reg(n, R, a0, dy=0): return poly([(R * cos(a0 + 360.0 / n * i), R * sin(a0 + 360.0 / n * i) + dy) for i in range(n)])


GEO = {
    'circle': ell(0.92, 0.92), 'oval': ell(1.0, 0.64),
    'square': poly([(-0.82, 0.82), (-0.82, -0.82), (0.82, -0.82), (0.82, 0.82)]),
    'rectangle': poly([(-1, 0.6), (-1, -0.6), (1, -0.6), (1, 0.6)]),
    'triangle': poly([(0, 0.84), (-0.95, -0.84), (0.95, -0.84)]),
    'diamond': poly([(0, 1), (-0.68, 0), (0, -1), (0.68, 0)]),
    'pentagon': reg(5, 0.98, 90, -0.09), 'hexagon': reg(6, 0.96, 0), 'octagon': reg(8, 0.98, 22.5),
    'star': poly([((1.0 if i % 2 == 0 else 0.44) * cos(90 + i * 36), (1.0 if i % 2 == 0 else 0.44) * sin(90 + i * 36) - 0.06) for i in range(10)]),
    'trapezoid': poly([(-0.55, 0.6), (-1, -0.6), (1, -0.6), (0.55, 0.6)]),
    'heart': [(0, 0.45), ('C', -0.3, 1.05, -1.1, 0.8, -1.0, 0.15), ('C', -0.95, -0.35, -0.3, -0.6, 0, -0.92),
              ('C', 0.3, -0.6, 0.95, -0.35, 1.0, 0.15), ('C', 1.1, 0.8, 0.3, 1.05, 0, 0.45)],
    'semicircle': [(-0.95, -0.475), ('L', 0.95, -0.475), ('C', 0.95, -0.475 + 0.95 * K, 0.95 * K, 0.475, 0, 0.475),
                   ('C', -0.95 * K, 0.475, -0.95, -0.475 + 0.95 * K, -0.95, -0.475)],
    'crescent': [(0.35, 0.9), ('C', -1.0, 1.0, -1.0, -1.0, 0.35, -0.9), ('C', -0.3, -0.5, -0.3, 0.5, 0.35, 0.9)],
    'arrow': poly([(0, 1), (-0.62, 0.28), (-0.24, 0.28), (-0.24, -1), (0.24, -1), (0.24, 0.28), (0.62, 0.28)]),
}
EXT = {'circle': (0.92, 0.92), 'square': (0.82, 0.82), 'triangle': (0.95, 0.84), 'rectangle': (1, 0.6), 'oval': (1, 0.64),
       'diamond': (0.68, 1), 'star': (0.95, 0.95), 'semicircle': (0.95, 0.475)}
VAR = {'circle': [(0, 1, 1)] * 4, 'square': [(0, 1, 1), (14, 1, 1), (0, 1, 1), (-18, 1, 1)],
       'triangle': [(0, 1, 1), (0, 0.6, 1.15), (180, 1.1, 0.62), (28, 0.9, 0.9)], 'rectangle': [(0, 1, 1), (90, 1, 1), (0, 1.1, 0.5), (18, 0.9, 1.2)],
       'oval': [(0, 1, 1), (90, 1, 1), (30, 1, 0.8), (0, 0.85, 1.25)], 'diamond': [(0, 1, 1), (0, 1.35, 0.7), (0, 0.8, 1), (0, 1, 1)],
       'star': [(0, 1, 1), (36, 1, 1), (14, 1, 1), (-12, 1, 1)], 'heart': [(0, 1, 1), (-14, 1, 1), (12, 1, 1), (0, 1, 1)],
       'pentagon': [(0, 1, 1), (36, 1, 1), (18, 1, 1), (0, 1, 1)], 'hexagon': [(0, 1, 1), (30, 1, 1), (12, 1, 1), (0, 1, 1)]}


def mix(c1, c2, t): return Color(c1.red + (c2.red - c1.red) * t, c1.green + (c2.green - c1.green) * t, c1.blue + (c2.blue - c1.blue) * t)


from reportlab.lib.colors import Color


def lab(unit, t):
    """Name of a pattern piece, using only the features that change inside its row."""
    kinds = {u[0] for u in unit}; scs = sorted({u[2] for u in unit}); rots = {u[3] for u in unit}; cols = {u[1] for u in unit}
    parts = []
    if len(scs) > 1: parts.append('big' if t[2] == scs[-1] else ('small' if t[2] == scs[0] else 'medium'))
    if len(cols) > 1 and len({(u[0], u[2], u[3]) for u in unit}) < len(set(unit)): parts.append(t[1])
    parts.append(t[0])
    if len(rots) > 1: parts.append('pointing ' + DIR[t[3]])
    return ' '.join(parts)


class SBook(Book):
    def __init__(self, path, size, tag, toc=None):
        Book.__init__(self, path, size, tag, toc)
        self.c.setSubject('Printable shapes and patterns worksheets for kids. For personal use.')
        self.rng = random.Random(212)

    # ---------------------------------------------------------------- shapes
    def tf(self, cx, cy, s, rot=0, sx=1, sy=1):
        u = s / 2.0; ca, sa = cos(rot), sin(rot)
        return lambda x, y: (cx + u * (x * sx * ca - y * sy * sa), cy + u * (x * sx * sa + y * sy * ca))

    def spath(self, kind, T):
        g = GEO[kind]; p = self.c.beginPath(); p.moveTo(*T(*g[0]))
        for sg in g[1:]:
            if sg[0] == 'L': p.lineTo(*T(sg[1], sg[2]))
            else: p.curveTo(*(T(sg[1], sg[2]) + T(sg[3], sg[4]) + T(sg[5], sg[6])))
        p.close(); return p

    def shp(self, kind, cx, cy, s, col=None, mode='fill', rot=0, sx=1, sy=1, rec=None, lw=None):
        c = self.c; cn = col or SCOL[kind]; colr = COLS[cn] if isinstance(cn, str) else cn
        T = self.tf(cx, cy, s, rot, sx, sy); p = self.spath(kind, T)
        c.setLineJoin(1); c.setLineCap(1)
        if mode == 'fill': c.setFillColor(colr); c.drawPath(p, stroke=0, fill=1)
        elif mode == 'out': c.setStrokeColor(INK); c.setLineWidth(lw or max(1.15, s * 0.034)); c.setFillColor(WHITE); c.drawPath(p, stroke=1, fill=1)
        elif mode == 'both': c.setStrokeColor(INK); c.setLineWidth(lw or 1.1); c.setFillColor(colr); c.drawPath(p, stroke=1, fill=1)
        elif mode == 'dash':
            w_ = lw or max(1.8, s * 0.036); c.setStrokeColor(DOT); c.setLineWidth(w_); c.setDash([0.01, w_ * 2.3]); c.drawPath(p, stroke=1, fill=0); c.setDash()
        elif mode == 'faint':
            w_ = lw or 2.6; c.setStrokeColor(LINE); c.setLineWidth(w_); c.setDash([0.01, w_ * 4.2]); c.drawPath(p, stroke=1, fill=0); c.setDash()
        elif mode == 'solid':
            c.setStrokeColor(INK); c.setLineWidth(lw or max(2.2, s * 0.045)); c.drawPath(p, stroke=1, fill=0)
            x0, y0 = T(*GEO[kind][0]); c.setFillColor(CORAL); c.circle(x0, y0, max(3.2, s * 0.05), stroke=0, fill=1)
        elif mode == 'pts':
            for sg in GEO[kind]:
                x0, y0 = T(*(sg if len(sg) == 2 else sg[1:3])); c.setFillColor(INK); c.circle(x0, y0, 2.6, stroke=0, fill=1)
        c.setLineCap(0); c.setLineJoin(0)
        if rec is not None:
            self.man.append({'page': self.n, 'item': rec, 'type': 'shape', 'kind': kind, 'col': cn if isinstance(cn, str) else '', 'size': round(s * max(sx, sy), 1),
                             'rot': rot, 'nv': sum(1 for sg in GEO[kind] if len(sg) == 2 or sg[0] == 'L') if kind in SIDES else 0})

    def prim(self, pr, x0, y0, sc, rec=None):
        kind, x, y, w, h, col = pr[:6]; rot = pr[6] if len(pr) > 6 else 0; ex, ey = EXT[kind]
        self.shp(kind, x0 + x * sc, y0 + y * sc, 2 * sc, col, 'both', rot, (w / 2.0) / ex, (h / 2.0) / ey, rec=rec, lw=1.0)

    # ---------------------------------------------------------------- solids
    def solid(self, kind, cx, cy, s, col='red', rec=None):
        c = self.c; u = s / 2.0; colr = COLS[col] if isinstance(col, str) else col
        lt = mix(colr, WHITE, 0.42); dk = mix(colr, INK, 0.38)
        X = lambda x: cx + x * u
        Y = lambda y: cy + y * u

        def pg(pts, f):
            p = c.beginPath(); p.moveTo(X(pts[0][0]), Y(pts[0][1]))
            for x, y in pts[1:]: p.lineTo(X(x), Y(y))
            p.close(); c.setFillColor(f); c.drawPath(p, stroke=0, fill=1)

        def el(x, y, rx, ry, f): c.setFillColor(f); c.ellipse(X(x - rx), Y(y - ry), X(x + rx), Y(y + ry), stroke=0, fill=1)
        if kind == 'sphere':
            el(0, 0, 0.9, 0.9, dk); el(-0.08, 0.08, 0.78, 0.78, colr)
            c.setFillColor(WHITE); c.setFillAlpha(0.55); c.circle(X(-0.36), Y(0.4), 0.17 * u, stroke=0, fill=1); c.setFillAlpha(1)
        elif kind == 'cube':
            pg([(-0.85, -0.85), (0.4, -0.85), (0.4, 0.4), (-0.85, 0.4)], colr); pg([(-0.85, 0.4), (0.4, 0.4), (0.85, 0.82), (-0.4, 0.82)], lt)
            pg([(0.4, -0.85), (0.85, -0.43), (0.85, 0.82), (0.4, 0.4)], dk)
        elif kind == 'prism':
            pg([(-0.98, -0.62), (0.56, -0.62), (0.56, 0.2), (-0.98, 0.2)], colr); pg([(-0.98, 0.2), (0.56, 0.2), (0.98, 0.6), (-0.56, 0.6)], lt)
            pg([(0.56, -0.62), (0.98, -0.22), (0.98, 0.6), (0.56, 0.2)], dk)
        elif kind == 'cylinder':
            el(0, -0.66, 0.62, 0.22, colr); pg([(-0.62, -0.66), (0.62, -0.66), (0.62, 0.62), (-0.62, 0.62)], colr)
            pg([(0.24, -0.86), (0.62, -0.66), (0.62, 0.62), (0.24, 0.62)], dk); el(0.31, -0.66, 0.31, 0.2, dk); el(0, 0.62, 0.62, 0.22, lt)
        elif kind == 'cone':
            el(0, -0.66, 0.7, 0.22, dk); pg([(0, 0.95), (-0.7, -0.66), (0.7, -0.66)], dk)
            p = c.beginPath(); p.moveTo(X(0), Y(0.95)); p.lineTo(X(-0.7), Y(-0.66)); p.curveTo(X(-0.7), Y(-0.66 - 0.22 * K), X(-0.7 * K), Y(-0.88), X(0), Y(-0.88))
            p.lineTo(X(0.18), Y(-0.87)); p.close(); c.setFillColor(colr); c.drawPath(p, stroke=0, fill=1)
        elif kind == 'pyramid':
            pg([(0, 0.9), (-0.9, -0.55), (0.18, -0.88)], colr); pg([(0, 0.9), (0.18, -0.88), (0.9, -0.42)], dk)
        if rec is not None: self.man.append({'page': self.n, 'item': rec, 'type': 'solid', 'kind': kind})

    # ---------------------------------------------------------------- everyday objects (no living things)
    def obj(self, kind, cx, cy, s, rec=None):
        c = self.c; u = s / 2.0
        X = lambda x: cx + x * u
        Y = lambda y: cy + y * u

        def rc(x1, y1, x2, y2, f, r=0):
            c.setFillColor(f); c.roundRect(X(x1), Y(y1), (x2 - x1) * u, (y2 - y1) * u, r * u, stroke=0, fill=1)

        def ci(x, y, r, f): c.setFillColor(f); c.circle(X(x), Y(y), r * u, stroke=0, fill=1)

        def ln(pts, col, w):
            c.setStrokeColor(col); c.setLineWidth(w * u); c.setLineCap(1); c.setLineJoin(1); p = c.beginPath(); p.moveTo(X(pts[0][0]), Y(pts[0][1]))
            for x, y in pts[1:]: p.lineTo(X(x), Y(y))
            c.drawPath(p, stroke=1, fill=0); c.setLineCap(0); c.setLineJoin(0)
        if kind in ('ball', 'kite', 'house'): self.icon(kind, cx, cy, s, {'ball': CORAL, 'kite': GREEN, 'house': CORAL}[kind])
        elif kind == 'window':
            rc(-0.86, -0.86, 0.86, 0.86, NAVY, 0.06)
            for x in (-0.72, 0.06):
                for y in (-0.72, 0.06): rc(x, y, x + 0.66, y + 0.66, HexColor('#CFE3EA'))
        elif kind == 'pizza':
            self.shp('triangle', cx, cy, s, MUST, rot=180, sx=0.86, sy=1.08); ln([(-0.8, 0.9), (0.8, 0.9)], BROWN, 0.17)
            for x, y, r in [(-0.3, 0.42, 0.15), (0.28, 0.5, 0.13), (0.02, -0.02, 0.14), (0.0, -0.5, 0.09)]: ci(x, y, r, CORAL)
        elif kind == 'door':
            rc(-0.56, -0.96, 0.56, 0.96, TEAL, 0.05); rc(-0.36, 0.1, 0.36, 0.76, mix(TEAL, WHITE, 0.25)); rc(-0.36, -0.78, 0.36, -0.06, mix(TEAL, WHITE, 0.25)); ci(0.4, 0.02, 0.08, MUST)
        elif kind == 'egg':
            p = c.beginPath(); p.moveTo(X(0), Y(0.95)); p.curveTo(X(-0.45), Y(0.95), X(-0.72), Y(0.2), X(-0.72), Y(-0.25))
            p.curveTo(X(-0.72), Y(-0.68), X(-0.4), Y(-0.95), X(0), Y(-0.95)); p.curveTo(X(0.4), Y(-0.95), X(0.72), Y(-0.68), X(0.72), Y(-0.25))
            p.curveTo(X(0.72), Y(0.2), X(0.45), Y(0.95), X(0), Y(0.95)); c.setFillColor(HexColor('#F3E2C7')); c.setStrokeColor(BROWN); c.setLineWidth(1.1); c.drawPath(p, stroke=1, fill=1)
        elif kind == 'mirror':
            self.shp('oval', cx, cy, s, MUST, rot=90, sx=0.95, sy=1.05); self.shp('oval', cx, cy, s * 0.82, HexColor('#CFE3EA'), rot=90, sx=0.95, sy=1.05)
            ln([(-0.18, 0.2), (0.08, 0.5)], WHITE, 0.07)
        elif kind == 'clock':
            ci(0, 0, 0.94, NAVY); ci(0, 0, 0.76, WHITE)
            for k in range(12): ln([(0.6 * cos(k * 30), 0.6 * sin(k * 30)), (0.68 * cos(k * 30), 0.68 * sin(k * 30))], INK, 0.05)
            ln([(0, 0), (0, 0.5)], INK, 0.08); ln([(0, 0), (0.32, -0.2)], INK, 0.1); ci(0, 0, 0.07, CORAL)
        elif kind == 'envelope':
            c.setFillColor(HexColor('#F3E2C7')); c.setStrokeColor(BROWN); c.setLineWidth(1.1); c.rect(X(-0.96), Y(-0.6), 1.92 * u, 1.2 * u, stroke=1, fill=1)
            ln([(-0.96, 0.6), (0, -0.08), (0.96, 0.6)], BROWN, 0.045); ci(0, -0.1, 0.12, CORAL)
        elif kind == 'gift':
            rc(-0.8, -0.9, 0.8, 0.5, CORAL, 0.03); rc(-0.14, -0.9, 0.14, 0.5, MUST)
            self.shp('oval', X(-0.3), Y(0.68), 0.5 * u, MUST, rot=-25); self.shp('oval', X(0.3), Y(0.68), 0.5 * u, MUST, rot=25); ci(0, 0.6, 0.12, ORANGE)
        elif kind == 'hat':
            self.shp('triangle', cx, cy - 0.08 * u, s, TEAL, sx=0.8, sy=1.0); ci(0, 0.8, 0.17, CORAL)
            for x, y in [(0, 0.3), (-0.22, -0.2), (0.24, -0.25), (-0.44, -0.66), (0.02, -0.68), (0.46, -0.66)]: ci(x, y, 0.085, MUST)
        elif kind == 'nut':
            self.shp('hexagon', cx, cy, s, SOFT); ci(0, 0, 0.42, WHITE); c.setStrokeColor(LINE); c.setLineWidth(1); c.circle(X(0), Y(0), 0.42 * u, stroke=1, fill=0)
        elif kind == 'sign':
            rc(-0.07, -0.98, 0.07, -0.2, SOFT); self.shp('diamond', cx, cy + 0.22 * u, s * 0.8, INK, sx=1.3, sy=0.9); self.shp('diamond', cx, cy + 0.22 * u, s * 0.68, MUST, sx=1.3, sy=0.9)
            self.shp('arrow', cx, cy + 0.22 * u, s * 0.32, INK)
        elif kind == 'dice':
            self.solid('cube', cx, cy, s, 'blue')
            for x, y in [(-0.58, -0.58), (-0.22, -0.22), (0.14, 0.14)]: ci(x, y, 0.1, WHITE)
            for x, y in [(-0.05, 0.6), (0.36, 0.62)]: c.setFillColor(NAVY); c.ellipse(X(x - 0.11), Y(y - 0.06), X(x + 0.11), Y(y + 0.06), stroke=0, fill=1)
        elif kind == 'can':
            self.solid('cylinder', cx, cy, s, 'red'); c.setFillColor(WHITE); c.setFillAlpha(0.8); c.rect(X(-0.62), Y(-0.38), 1.24 * u, 0.7 * u, stroke=0, fill=1); c.setFillAlpha(1)
            self.shp('circle', X(-0.08), Y(-0.03), 0.42 * u, MUST)
        elif kind == 'tent':
            self.solid('pyramid', cx, cy, s, 'orange')
            p = c.beginPath(); p.moveTo(X(-0.36), Y(-0.71)); p.lineTo(X(-0.18), Y(0.02)); p.lineTo(X(0.0), Y(-0.82)); p.close(); c.setFillColor(mix(BROWN, INK, 0.3)); c.drawPath(p, stroke=0, fill=1)
        elif kind == 'parcel':
            self.solid('prism', cx, cy, s, HexColor('#C99A6B'))
            p = c.beginPath()
            for i, (x, y) in enumerate([(-0.32, -0.62), (-0.14, -0.62), (-0.14, 0.2), (0.28, 0.6), (0.1, 0.6), (-0.32, 0.2)]): (p.moveTo if i == 0 else p.lineTo)(X(x), Y(y))
            p.close(); c.setFillColor(HexColor('#F3E2C7')); c.drawPath(p, stroke=0, fill=1)
        elif kind == 'partyhat':
            self.solid('cone', cx, cy - 0.06 * u, s, 'teal'); ci(0, 0.9, 0.15, CORAL)
            for x, y in [(-0.1, 0.3), (-0.3, -0.2), (0.12, -0.18), (-0.42, -0.62), (0.0, -0.6), (0.38, -0.58)]: ci(x, y, 0.07, MUST)
        elif kind in ('sphere', 'cube', 'cone', 'cylinder', 'pyramid', 'prism'):
            self.solid(kind, cx, cy, s, {'sphere': 'red', 'cube': 'blue', 'cone': 'teal', 'cylinder': 'yellow', 'pyramid': 'orange', 'prism': 'green'}[kind])
        if rec is not None: self.man.append({'page': self.n, 'item': rec, 'type': 'obj', 'kind': kind})

    # ---------------------------------------------------------------- helpers
    def pill(self, x, y, s, col, size=10):
        w_ = sw(s, 'InB', size) + 22; self.rbox(x, y - 6.5, w_, size + 12, r=(size + 12) / 2.0, col=None, fill=col)
        self.text(x + w_ / 2, y, s, 'InB', size, WHITE, 'c'); return w_

    def slot(self, cx, cy, s):
        self.rbox(cx - s / 2, cy - s / 2, s, s, r=8, col=LINE, lw=1.1, dash=(3, 3))

    def scatter(self, x, y, w, h, sizes, pad=1.12):
        placed = []
        for s in sizes:
            for _ in range(8000):
                px = x + s / 2 + 6 + self.rng.random() * (w - s - 12); py = y + s / 2 + 6 + self.rng.random() * (h - s - 12)
                if all(math.hypot(px - qx, py - qy) > (s + qs) / 2 * pad + 3 for qx, qy, qs in placed): break
            else: WARN.append('scatter failed p%d %s' % (self.n, self.tag))
            placed.append((px, py, s))
        return placed

    def ring(self, cx, cy, r): self.c.setStrokeColor(LINE); self.c.setLineWidth(1); self.c.setFillColor(WHITE); self.c.circle(cx, cy, r, stroke=1, fill=1)

    # ---------------------------------------------------------------- meet the shapes
    def chart(self, title, instr):
        top = self.head(title, instr, name=False); top, bot = self.area(top); m = self.m; rh = (top - bot) / 10.0
        for i, k in enumerate(TEN):
            yt = top - rh * i; cy = yt - rh / 2
            if i % 2 == 0: self.rbox(m, yt - rh + 2, self.w, rh - 4, r=12, col=None, fill=TINT)
            self.shp(k, m + 38, cy, rh - 18, rec='chart')
            self.text(m + 78, cy - 6.5, k if k != 'diamond' else 'diamond', 'FrM', 19, INK)
            self.text(m + 186, cy - 4, FACT[k], 'In', 11.5, SOFT, maxw=self.w - 196)
        self.ans('shown', TEN[:])
        self.foot()

    def shape_page(self, kind):
        col = COLS[SCOL[kind]]; top = self.head(kind.capitalize(), 'Say its name. Trace the shape with your finger first, then with a pencil.')
        top, bot = self.area(top); m = self.m; W = self.W; hero = 156; colh = 70
        ts = min(92, (top - bot - hero - colh - 2 * 22 - 3 * 24) / 2.0, self.w / 5.0 - 8); gap = (top - bot - hero - colh - 2 * (ts + 22)) / 3.0
        if gap < 12: WARN.append('shape page %s tight (%s)' % (kind, self.tag))
        y = top - hero
        self.rbox(m, y, hero, hero, r=hero * 0.18, col=None, fill=col); self.shp(kind, m + hero / 2, y + hero / 2, hero * 0.62, WHITE, rec='hero')
        pw = 164; mx = m + hero + 22; mw = self.w - hero - 22 - pw - 16
        self.text(mx, top - 36, kind, 'FrM', 31, INK, maxw=mw + 8)
        yy = self.para(mx, top - 62, mw, FACT[kind], 'In', 12.5, 17.5, SOFT)
        if kind in SIDES:
            w1 = self.pill(mx, yy - 14, '%d sides' % SIDES[kind], TEAL); self.pill(mx + w1 + 8, yy - 14, '%d corners' % SIDES[kind], NAVY)
        else: self.pill(mx, yy - 14, 'no straight sides' if kind in ('circle', 'oval') else ('5 points' if kind == 'star' else '2 bumps, 1 point'), TEAL)
        px = W - m - pw; self.rbox(px, y, pw, hero, r=16, col=None, fill=TINT)
        self.text(px + pw / 2, top - 24, 'All of these are %s' % PLUR[kind], 'InB', 9.2, SOFT, 'c', maxw=pw - 10)
        for k, ((rot, sx, sy), s) in enumerate(zip(VAR[kind], [46, 30, 36, 24])):
            cxv = px + pw * (0.28 if k % 2 == 0 else 0.72); cyv = y + (hero - 34) * (0.72 if k < 2 else 0.26)
            self.shp(kind, cxv, cyv, s, [col, TEAL if col != TEAL else NAVY, MUST if col != MUST else CORAL, NAVY if col != NAVY else CORAL][k], rot=rot, sx=sx, sy=sy)
        y = top - hero - gap; sl = self.w / 5.0
        self.label(m, y - 9, 'Trace each %s. Start at the red dot.' % kind); cy = y - 22 - ts / 2
        tw_ = min(ts, (sl - 22) / {'rectangle': 1.0, 'oval': 1.0, 'heart': 1.05, 'star': 0.95, 'hexagon': 0.96, 'triangle': 0.95}.get(kind, 0.9))
        for k in range(5): self.shp(kind, m + sl * (k + 0.5), cy, tw_, mode='solid' if k == 0 else 'dash')
        y -= ts + 22 + gap; polyk = kind in SIDES
        self.label(m, y - 9, ('Join the dots to make a %s. Then draw two on your own.' if polyk else 'Follow the dots. Then draw two on your own.') % (kind if polyk else ()) if polyk else 'Follow the dots. Then draw two on your own.')
        cy = y - 22 - ts / 2
        for k in range(3):
            self.rbox(m + sl * k + 6, cy - ts / 2, sl - 12, ts, r=12, col=None, fill=TINT)
            self.shp(kind, m + sl * (k + 0.5), cy, min(tw_, ts) * 0.76, mode='pts' if polyk else 'faint')
        for k in (3, 4): self.rbox(m + sl * k + 6, cy - ts / 2, sl - 12, ts, r=12, col=LINE, lw=1, dash=(3, 3))
        y -= ts + 22 + gap
        self.label(m, y - 9, 'Color every %s. How many did you color?' % kind)
        others = [k for k in TEN if k != kind]; reps = self.rng.choice([3, 4, 5]); row = [kind] * reps + [self.rng.choice(others) for _ in range(9 - reps)]
        while True:
            self.rng.shuffle(row)
            if all(not (row[i] == kind and row[i + 1] == kind and row[i + 2] == kind) for i in range(7)): break
        cw = (self.w - 64) / 9.0
        for k, v in enumerate(row): self.shp(v, m + cw * (k + 0.5), y - 44, min(38, cw - 8), mode='out', rec='color')
        self.wbox(W - m - 25, y - 63, w=50, h=38)
        self.finds.append({'kind': kind, 'row': row, 'count': reps, 'page': self.n})
        self.foot()

    def more_shapes(self, title, instr, items):
        top = self.head(title, instr)
        for i, ((x, yt, cw, ch), (kind, fact)) in enumerate(zip(self.cells(top, 2, 2), items)):
            self.panel(x, yt, cw, ch); col = COLS[SCOL[kind]]
            self.shp(kind, x + cw / 2, yt - 78, 96, rec=i + 1)
            self.text(x + cw / 2, yt - 158, kind, 'FrM', 23, INK, 'c')
            yy = yt - 180
            for ln in fact: self.text(x + cw / 2, yy, ln, 'In', 11.5, SOFT, 'c', maxw=cw - 30); yy -= 16
            s = min(72, (yt - ch + 22 + (yy - (yt - ch) - 22)) - (yt - ch) - 30)
            cyy = (yy + (yt - ch) + 14) / 2
            self.shp(kind, x + cw * 0.3, cyy, s, mode='solid'); self.shp(kind, x + cw * 0.7, cyy, s, mode='dash')
        self.foot()

    # ---------------------------------------------------------------- know your shapes
    def name_match(self, title, instr, blocks):
        top = self.head(title, instr); top, bot = self.area(top); m = self.m; bwid = (self.w - 20) / 2.0; allr = []
        for bi, kinds in enumerate(blocks):
            x = m + bi * (bwid + 20); n = len(kinds); rh = (top - bot) / n
            self.rbox(x, bot + 4, bwid, top - bot - 8, r=16, col=HAIR, lw=1); order = list(range(n))
            while any(order[i] == i for i in range(n)): self.rng.shuffle(order)
            for i, k in enumerate(kinds):
                cy = top - rh * (i + 0.5); self.shp(k, x + 44, cy, min(54, rh - 26), rec='b%d' % bi)
                self.c.setFillColor(INK); self.c.circle(x + 84, cy, 3.2, stroke=0, fill=1); wv = kinds[order[i]]; wx = x + bwid - 14
                self.c.circle(wx - 110, cy, 3.2, stroke=0, fill=1); self.rbox(wx - 100, cy - 16, 100, 32, r=16, col=None, fill=TINT)
                self.text(wx - 50, cy - 4.8, wv, 'InM', 14, INK, 'c', maxw=92); allr.append([k, wv, bi])
        self.ans('plain', ['Each shape joins to its own name. Left box, top to bottom: ' + ', '.join(blocks[0]) + '.', 'Right box, top to bottom: ' + ', '.join(blocks[1]) + '.'], note={'names': allr})
        self.foot()

    def color_by_shape(self, title, instr, key, counts, extra):
        top = self.head(title, instr); top, bot = self.area(top); m = self.m; kw = self.w / len(key)
        for i, (k, cn) in enumerate(key):
            x = m + kw * i; self.rbox(x + 4, top - 42, kw - 8, 38, r=12, col=None, fill=TINT)
            self.shp(k, x + 26, top - 23, 24, mode='out'); self.c.setFillColor(COLS[cn]); self.c.circle(x + 52, top - 23, 9, stroke=0, fill=1)
            self.text(x + 68, top - 27.5, cn, 'InM', 12.5, INK, maxw=kw - 74)
        self.rbox(m, bot + 4, self.w, top - 54 - bot - 4, r=18, col=HAIR, lw=1)
        todo = [k for k, n in list(counts.items()) + list(extra.items()) for _ in range(n)]; self.rng.shuffle(todo)
        sizes = [self.rng.choice([40, 46, 52, 58]) for _ in todo]; order = sorted(range(len(todo)), key=lambda i: -sizes[i])
        pos = self.scatter(m + 6, bot + 10, self.w - 12, top - 66 - bot - 8, [sizes[i] for i in order])
        for i, (px, py, s) in zip(order, pos):
            k = todo[i]; rot = self.rng.choice({'square': [0, 0, 12, -14], 'triangle': [0, 180, 20, -25], 'rectangle': [0, 90, 0, 15]}.get(k, [0, 15, -15]))
            self.shp(k, px, py, s * 0.92, mode='out', rot=rot, rec='field')
        self.ans('text', ['%d %s %s' % (n, PLUR[k], cn) for (k, cn), n in zip(key, [counts[k] for k, _ in key])] + ['%d shapes stay white' % sum(extra.values())],
                 note={'colorby': [[k, cn] for k, cn in key]})
        self.foot()

    def count_shapes(self, title, instr, items, mode='fill', vary=False, solids=False):
        top = self.head(title, instr); top, bot = self.area(top); m = self.m; ah = 132; sy = bot + ah + 10; sh = top - sy - 4
        self.rbox(m, sy, self.w, sh, r=18, col=None, fill=TINT if mode == 'fill' else None)
        if mode != 'fill': self.rbox(m, sy, self.w, sh, r=18, col=HAIR, lw=1)
        todo = [k for cnt, k in items for _ in range(cnt)]; self.rng.shuffle(todo)
        sizes = [self.rng.choice([28, 36, 44, 52]) if vary else (50 if solids else 36) for _ in todo]; order = sorted(range(len(todo)), key=lambda i: -sizes[i])
        pos = self.scatter(m + 8, sy + 8, self.w - 16, sh - 16, [sizes[i] for i in order], pad=1.16 if not solids else 1.2)
        for i, (px, py, s) in zip(order, pos):
            k = todo[i]
            if solids: self.obj(k, px, py, s, rec='field')
            else: self.shp(k, px, py, s, mode=mode, rot=self.rng.choice({'square': [0, 12, -12], 'diamond': [0, 90]}.get(k, [0, 20, -20, 45, 90])) if vary and k not in ('circle', 'star', 'heart') else 0, rec='field')
        cw = self.w / len(items)
        for i, (cnt, k) in enumerate(items):
            x = m + cw * i; self.rbox(x + 4, bot + 4, cw - 8, ah - 4, r=14, col=HAIR, lw=1)
            if solids: self.obj(k, x + cw / 2, bot + ah - 32, 38)
            else: self.shp(k, x + cw / 2, bot + ah - 32, 34, mode=mode)
            self.text(x + cw / 2, bot + ah - 66, PLUR.get(k, k + 's'), 'InM', 11, INK, 'c', maxw=cw - 10)
            self.wbox(x + cw / 2, bot + 14, w=min(52, cw - 24), h=38)
        self.ans('text', ['%d %s' % (cnt, PLUR.get(k, k + 's')) for cnt, k in items], note={'spy': [[cnt, k] for cnt, k in items]})
        self.foot()

    def sides_page(self, title, instr, items, word='sides'):
        top = self.head(title, instr); res = []
        for i, ((x, yt, cw, ch), (kind, rot)) in enumerate(zip(self.cells(top, 2, 3), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK)
            s = min(ch - 40, cw * 0.44, 118); self.shp(kind, x + cw * 0.30 + 8, yt - ch / 2, s, mode='both', col=RINGS[i % 5], rot=rot, rec=i + 1)
            bx = x + cw - 62
            for j, lb in enumerate([word, 'corners']):
                yy = yt - ch / 2 + (12 if j == 0 else -52)
                self.wbox(bx, yy, w=46, h=36); self.text(bx, yy - 13, lb, 'InM', 9.5, SOFT, 'c', maxw=cw * 0.36)
            n = SIDES.get(kind, 0); res.append('%d %s, %d corners' % (n, 'sides' if word == 'sides' else 'straight sides', n))
        self.ans('text', res, note={'sides': [k for k, _ in items]})
        self.foot()

    def odd_page(self, title, instr, rows):
        """rows: (main kind, odd kind, color, vary)"""
        top = self.head(title, instr); top, bot = self.area(top); m = self.m; rh = (top - bot) / len(rows); res = []; note = []
        for i, (main, odd, col, vary) in enumerate(rows):
            yt = top - rh * i; cy = yt - rh / 2; self.badge(m + 10, cy, i + 1, col=INK)
            self.rbox(m + 28, yt - rh + 6, self.w - 28, rh - 12, r=14, col=HAIR, lw=1)
            pos = self.rng.randrange(5); sl = (self.w - 40) / 5.0
            for k in range(5):
                kd = odd if k == pos else main; s = min(rh - 34, sl - 22, 62) * (self.rng.choice([1, 0.78, 0.9]) if vary else 1)
                rot = self.rng.choice([0, 15, -20, 90]) if vary and kd not in ('circle', 'oval', 'star', 'heart') else (90 if vary and kd == 'oval' and self.rng.random() < 0.4 else 0)
                self.shp(kd, m + 34 + sl * (k + 0.5), cy, s, col, rot=rot, rec=i + 1)
            res.append('%s shape (%s)' % (ORD[pos], odd)); note.append([main, odd, pos])
        self.ans('text', res, note={'odd': note})
        self.foot()

    def same_page(self, title, instr, rows):
        """rows: (target kind, number of matches, other kinds)"""
        top = self.head(title, instr); top, bot = self.area(top); m = self.m; rh = (top - bot) / len(rows); res = []; note = []
        for i, (kind, nmatch, others) in enumerate(rows):
            yt = top - rh * i; cy = yt - rh / 2; self.badge(m + 10, cy, i + 1, col=INK)
            ts = min(rh - 18, 78); self.rbox(m + 28, cy - ts / 2, ts, ts, r=14, col=None, fill=TINT); self.shp(kind, m + 28 + ts / 2, cy, ts * 0.62, rec='t%d' % (i + 1))
            x0 = m + 28 + ts + 14; self.rbox(x0, yt - rh + 6, self.W - m - x0, rh - 12, r=14, col=HAIR, lw=1)
            row = [kind] * nmatch + [self.rng.choice(others) for _ in range(6 - nmatch)]; self.rng.shuffle(row); sl = (self.W - m - x0 - 12) / 6.0
            for k, kd in enumerate(row):
                s = min(rh - 34, sl - 12, 54) * self.rng.choice([1, 0.74, 0.86])
                rot = self.rng.choice([0, 15, -20, 90, 180]) if kd not in ('circle', 'star', 'heart') else 0
                self.shp(kd, x0 + 6 + sl * (k + 0.5), cy, s, self.rng.choice(['red', 'blue', 'yellow', 'teal', 'green', 'orange']), rot=rot, rec=i + 1)
            hit = [ORD[k] for k, kd in enumerate(row) if kd == kind]
            res.append(', '.join(hit[:-1]) + ' and ' + hit[-1]); note.append([kind, row])
        self.ans('text', res, note={'same': note})
        self.foot()

    def size_page(self, title, instr, kinds):
        top = self.head(title, instr); res = []; note = []
        for i, ((x, yt, cw, ch), kind) in enumerate(zip(self.cells(top, 2, 3), kinds)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK)
            big = min(ch - 54, (cw - 40) * 0.42, 96); sizes = [big, big * 0.68, big * 0.42]; self.rng.shuffle(sizes); xx = x + 22; tot = sum(sizes) + 2 * 16; xx = x + (cw - tot) / 2
            for s in sizes:
                self.shp(kind, xx + s / 2, yt - ch / 2 - 8, s, mode='out', rec=i + 1); xx += s + 16
            res.append('biggest %s, smallest %s' % (ORD[sizes.index(max(sizes))], ORD[sizes.index(min(sizes))])); note.append([round(s, 1) for s in sizes])
        self.ans('text', res, note={'sizes': note})
        self.foot()

    def obj_match(self, title, instr, pairs, solid=False):
        top = self.head(title, instr); top, bot = self.area(top); m = self.m; n = len(pairs); rh = (top - bot) / n; order = list(range(n))
        while any(order[i] == i for i in range(n)): self.rng.shuffle(order)
        res = []; note = []
        for i, (ob, kind, name) in enumerate(pairs):
            yt = top - rh * i; cy = yt - rh / 2; s = min(rh - 26, 74)
            self.badge(m + 10, cy, i + 1, col=INK); self.rbox(m + 28, yt - rh + 6, 196, rh - 12, r=14, col=HAIR, lw=1)
            if solid: self.solid(ob, m + 28 + 50, cy, s * 0.92, ['red', 'blue', 'teal', 'yellow', 'orange', 'green'][i], rec='l%d' % i)
            else: self.obj(ob, m + 28 + 50, cy, s * 0.92, rec='l%d' % i)
            self.text(m + 28 + 142, cy - 4, name, 'InM', 11.5, INK, 'c', maxw=100)
            self.c.setFillColor(INK); self.c.circle(m + 28 + 196 + 16, cy, 3.2, stroke=0, fill=1)
            j = order[i]; L = 'ABCDEFGH'[i]; xr = self.W - m - 28 - 66; self.c.circle(xr - 58, cy, 3.2, stroke=0, fill=1)
            self.rbox(xr - 44, yt - rh + 6, 110, rh - 12, r=14, col=None, fill=TINT)
            if solid: self.obj(pairs[j][1], xr + 11, cy, s * 0.86, rec='r%d' % i)
            else: self.shp(pairs[j][1], xr + 11, cy, s * 0.78, mode='out', rec='r%d' % i)
            self.badge(self.W - m - 10, cy, L, col=self.ac); note.append([ob, kind, L, pairs[j][1]])
        for i, (ob, kind, name) in enumerate(pairs):
            L = 'ABCDEFGH'[order.index(i)]; res.append('%s (%s)' % (L, kind if not solid else name))
        self.ans('text', res, note={'objmatch': note, 'solid': solid})
        self.foot()

    def choose_shape(self, title, instr, items, solid=False):
        """items: (object, right flat shape, two wrong flat shapes)"""
        top = self.head(title, instr); res = []; note = []
        for i, ((x, yt, cw, ch), (ob, right, wrong)) in enumerate(zip(self.cells(top, 2, 3), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK)
            s = min(ch - 96, 92); self.obj(ob, x + cw / 2 + 4, yt - 18 - (ch - 84) / 2, s, rec=i + 1)
            opts = [right] + list(wrong); self.rng.shuffle(opts)
            for k, o in enumerate(opts):
                cx = x + cw / 2 + (k - 1) * 62; self.ring(cx, yt - ch + 38, 24); self.shp(o, cx, yt - ch + 38, 27, mode='out', rec='o%d' % (i + 1), lw=1.2)
            res.append(right); note.append([ob, opts])
        self.ans('text', res, note={'chooseshape': note})
        self.foot()

    def scene_page(self, title, instr, scenes):
        top = self.head(title, instr); top, bot = self.area(top); m = self.m; rh = (top - bot) / len(scenes); res = []; note = []
        for i, (nm, prims, kinds, extra) in enumerate(scenes):
            yt = top - rh * i; self.rbox(m, yt - rh + 6, self.w, rh - 12, r=16, col=HAIR, lw=1); self.badge(m + 22, yt - 26, i + 1, col=INK)
            tw = 166; aw = self.w - tw - 40; ahh = rh - 40; sc = min(aw / 100.0, ahh / 82.0); x0 = m + 24 + (aw - 100 * sc) / 2; y0 = yt - rh + 18 + (ahh - 82 * sc) / 2
            if extra: extra(self, x0, y0, sc)
            for pr in prims: self.prim(pr, x0, y0, sc, rec='s%d' % (i + 1))
            tx = self.W - m - tw - 8; n = len(kinds); th = min(46, (rh - 36) / n); ty = yt - rh / 2 + th * n / 2
            for j, k in enumerate(kinds):
                cy = ty - th * (j + 0.5); self.shp(k, tx + 20, cy, min(30, th - 12), mode='both', col='cream' if k != 'star' else 'yellow', lw=1.1)
                self.text(tx + 44, cy - 4, PLUR[k], 'InM', 11, INK, maxw=58); self.wbox(tx + tw - 26, cy - min(34, th - 8) / 2, w=44, h=min(34, th - 8))
            cnt = {k: sum(1 for p in prims if p[0] == k) for k in kinds}
            res.append(nm + ': ' + ', '.join('%d %s' % (cnt[k], PLUR[k] if cnt[k] != 1 else k) for k in kinds)); note.append([nm, kinds])
        self.ans('text', res, note={'scenes': note})
        self.foot()

    def grid(self, x, y, cols, rows, sp):
        for i in range(cols):
            for j in range(rows): self.c.setFillColor(LINE); self.c.circle(x + i * sp, y + j * sp, 1.5, stroke=0, fill=1)

    def gline(self, x, y, sp, pts, close=False, col=INK):
        c = self.c; c.setStrokeColor(col); c.setLineWidth(2.2); c.setLineCap(1); c.setLineJoin(1); p = c.beginPath(); p.moveTo(x + pts[0][0] * sp, y + pts[0][1] * sp)
        for a, b_ in pts[1:]: p.lineTo(x + a * sp, y + b_ * sp)
        if close: p.close()
        c.drawPath(p, stroke=1, fill=0); c.setLineCap(0); c.setLineJoin(0)

    def half_page(self, title, instr, items):
        top = self.head(title, instr); res = []
        for i, ((x, yt, cw, ch), (nm, pts)) in enumerate(zip(self.cells(top, 2, 3), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK)
            sp = min((cw - 70) / 6.0, (ch - 44) / 5.0, 30); gx = x + cw / 2 - 3 * sp + 6; gy = yt - ch / 2 - 2.5 * sp
            self.grid(gx, gy, 7, 6, sp); self.c.setStrokeColor(CORAL); self.c.setLineWidth(1.2); self.c.setDash(4, 3); self.c.line(gx + 3 * sp, gy - 8, gx + 3 * sp, gy + 5 * sp + 8); self.c.setDash()
            self.gline(gx, gy, sp, pts); res.append(nm)
        self.ans('text', res, note={'halves': [[nm, pts] for nm, pts in items]})
        self.foot()

    def copy_page(self, title, instr, items):
        top = self.head(title, instr)
        for i, ((x, yt, cw, ch), pts) in enumerate(zip(self.cells(top, 2, 3), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK)
            sp = min((cw - 76) / 9.0, (ch - 50) / 4.0, 26); gy = yt - ch / 2 - 2 * sp - 4; gx = x + cw / 2 - 4.5 * sp + 6
            self.grid(gx, gy, 5, 5, sp); self.grid(gx + 5 * sp, gy, 5, 5, sp); self.gline(gx, gy, sp, pts, close=True, col=RINGS[i % 5])
            self.c.setStrokeColor(HAIR); self.c.setLineWidth(1); self.c.line(gx + 4.5 * sp, gy - 6, gx + 4.5 * sp, gy + 4 * sp + 6)
        self.foot()

    # ---------------------------------------------------------------- patterns
    def tok(self, t, cx, cy, s, mode='fill'): self.shp(t[0], cx, cy, s * t[2], t[1], mode, t[3])

    def pat_page(self, title, instr, rows, mode='draw', blanks=2, intro=None):
        """rows: (unit, shown) plus, for missing: list of hidden places; mistake: (place, wrong piece); choose: a third piece."""
        top = self.head(title, instr); top, bot = self.area(top); m = self.m; res = []; note = []
        if intro: top = intro(self, top)
        rh = (top - bot) / len(rows)
        for i, row in enumerate(rows):
            unit, shown = row[0], row[1]; ex = row[2] if len(row) > 2 else None
            yt = top - rh * i; cy = yt - rh / 2; self.badge(m + 10, cy, i + 1, col=INK)
            self.rbox(m + 28, yt - rh + 6, self.w - 28, rh - 12, r=14, col=HAIR, lw=1)
            seq = [unit[k % len(unit)] for k in range(shown + blanks)]; nb_ = blanks if mode in ('draw', 'color') else 0
            nsl = shown + nb_ + (4.9 if mode == 'choose' else 0); st = min(52, (self.w - 44) / nsl, rh - 20); s = st * 0.80
            x0 = m + 36 + ((self.w - 44) - st * nsl) / 2; disp = []
            for k in range(shown):
                cx = x0 + st * (k + 0.5); t = seq[k]
                if mode == 'missing' and k in ex: self.slot(cx, cy, st - 8); disp.append(None); continue
                if mode == 'mistake' and k == ex[0]: t = ex[1]
                if mode == 'core':
                    pass
                self.tok(t, cx, cy + (6 if mode == 'color' else 0), s)
                if mode == 'color': self.text(cx, cy - s / 2 - 5, t[1], 'InM', 8.2, SOFT, 'c')
                disp.append(lab(unit + ([ex[1]] if mode == 'mistake' else []), t) if mode != 'mistake' else lab(unit + [ex[1]], t))
            if mode == 'draw':
                for k in range(shown, shown + blanks): self.slot(x0 + st * (k + 0.5), cy, st - 8)
                res.append(', '.join(lab(unit, t) for t in seq[shown:]))
            elif mode == 'color':
                for k in range(shown, shown + blanks): self.shp(seq[k][0], x0 + st * (k + 0.5), cy + 6, s * seq[k][2], mode='out', rot=seq[k][3])
                res.append(', '.join(t[1] for t in seq[shown:]))
            elif mode == 'choose':
                cx = x0 + st * (shown + 0.5); self.slot(cx, cy, st - 8); self.text(cx, cy - 6, '?', 'InB', 17, CORAL, 'c')
                allu = unit + ([ex] if ex else []); opts = list(dict.fromkeys(allu))[:3]
                self.rng.shuffle(opts); ox = x0 + st * (shown + 1.5)
                for k, o in enumerate(opts):
                    ccx = ox + st * 1.12 * (k + 0.5) + 4; self.ring(ccx, cy, st * 0.5); self.tok(o, ccx, cy, s * 0.72)
                res.append(lab(allu, seq[shown])); disp = [lab(allu, t) for t in seq[:shown]]; note.append({'shown': disp, 'opts': [lab(allu, o) for o in opts]}); continue
            elif mode == 'missing': res.append(', '.join(lab(unit, seq[k]) for k in sorted(ex)))
            elif mode == 'mistake': res.append('%s shape should be a %s' % (ORD[ex[0]], lab(unit + [ex[1]], seq[ex[0]])))
            elif mode == 'core': res.append('the first %d shapes (%s)' % (len(unit), ', '.join(lab(unit, t) for t in unit)))
            note.append({'shown': disp, 'blanks': blanks})
        self.ans('text', res, note={'pattern': mode, 'rows': note})
        self.foot()

    def grow_page(self, title, instr, rows):
        """rows: (kind, color, counts shown, answer)"""
        top = self.head(title, instr); top, bot = self.area(top); m = self.m; rh = (top - bot) / len(rows); res = []; note = []
        for i, (kind, col, cnts, nxt) in enumerate(rows):
            yt = top - rh * i; self.badge(m + 10, yt - rh / 2, i + 1, col=INK); self.rbox(m + 28, yt - rh + 6, self.w - 28, rh - 12, r=14, col=HAIR, lw=1)
            n = len(cnts) + 1; sl = (self.w - 44) / n; mx = max(cnts + [nxt]); s = min((rh - 40) / mx, 30, sl - 24); base = yt - rh + 20
            for k, cn in enumerate(cnts):
                cx = m + 36 + sl * (k + 0.5)
                for j in range(cn): self.shp(kind, cx, base + s * (j + 0.5), s * 0.9, col, rec='r%dg%d' % (i + 1, k))
                self.hl(cx - s * 0.8, cx + s * 0.8, base - 3, col=LINE, w=1)
            cx = m + 36 + sl * (n - 0.5); self.rbox(cx - sl / 2 + 10, base - 6, sl - 20, rh - 34, r=10, col=LINE, lw=1.1, dash=(3, 3))
            res.append('%d %s' % (nxt, PLUR[kind] if nxt != 1 else kind)); note.append(cnts)
        self.ans('text', res, note={'grow': note})
        self.foot()

    def gridpat_page(self, title, instr, grids):
        """grids: (palette, a, b, rows shown) with the color of cell (i, j) = palette[(a * i + b * j) % len]"""
        top = self.head(title, instr); res = []; note = []
        for i, ((x, yt, cw, ch), (pal, a, b_, shown)) in enumerate(zip(self.cells(top, 2, 2), grids)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK); n = 6
            cs = min((cw - 60) / n, (ch - 60) / n); gx = x + cw / 2 - cs * n / 2 + 4; gy = yt - 30 - (ch - 44 - cs * n) / 2; c = self.c; cells = []
            for r in range(n):
                rowc = []
                for q in range(n):
                    cn = pal[(a * q + b_ * r) % len(pal)]; rowc.append(cn)
                    c.setStrokeColor(INK); c.setLineWidth(0.9); c.setFillColor(COLS[cn] if r < shown else WHITE); c.rect(gx + q * cs, gy - (r + 1) * cs, cs, cs, stroke=1, fill=1)
                    if r < shown and cs > 20: self.text(gx + q * cs + cs / 2, gy - (r + 1) * cs + cs / 2 - 3.2, cn[0].upper(), 'InB', 9, WHITE if cn != 'yellow' else INK, 'c')
                cells.append(rowc)
            c.setLineWidth(1.8); c.rect(gx, gy - n * cs, n * cs, n * cs, stroke=1, fill=0)
            res.append(';  '.join('row %d: %s' % (r + 1, ' '.join(cn[0].upper() for cn in cells[r])) for r in range(shown, n))); note.append({'cells': cells, 'shown': shown})
        self.ans('text', res, note={'gridpat': note})
        self.foot()

    def own_page(self, title, instr, prompts):
        top = self.head(title, instr); top, bot = self.area(top); m = self.m; rh = (top - bot) / len(prompts)
        for i, (txt, starter) in enumerate(prompts):
            yt = top - rh * i; self.badge(m + 10, yt - 22, i + 1, col=INK); self.text(m + 30, yt - 26, txt, 'InM', 12, INK, maxw=self.w - 34)
            st = min((self.w - 8) / 10.0, rh - 48)
            for k in range(10):
                cx = m + 4 + (self.w - 8) / 10.0 * (k + 0.5); cy = yt - 36 - (rh - 44) / 2
                if k < len(starter): self.tok(starter[k], cx, cy, st * 0.8)
                else: self.slot(cx, cy, st - 8)
        self.foot()

    # ---------------------------------------------------------------- 3D
    def solids_chart(self, title, instr, rows):
        top = self.head(title, instr, name=False); top, bot = self.area(top); m = self.m; rh = (top - bot) / len(rows)
        for i, (kind, name, fact, ob, obn, col) in enumerate(rows):
            yt = top - rh * i; cy = yt - rh / 2
            if i % 2 == 0: self.rbox(m, yt - rh + 2, self.w, rh - 4, r=14, col=None, fill=TINT)
            s = min(rh - 22, 76); self.solid(kind, m + 52, cy, s, col, rec='chart')
            self.text(m + 108, cy + 8, name, 'FrM', 20, INK, maxw=self.w - 108 - 120); self.para(m + 108, cy - 12, self.w - 108 - 128, fact, 'In', 11.5, 15.5, SOFT)
            self.obj(ob, self.W - m - 62, cy + 6, s * 0.78); self.text(self.W - m - 62, cy - s * 0.39 - 8, obn, 'InM', 9.5, SOFT, 'c')
        self.foot()

    def flat_solid(self, title, instr, rows):
        top = self.head(title, instr); top, bot = self.area(top); m = self.m; rh = (top - bot) / len(rows); res = []; note = []
        for i, row in enumerate(rows):
            yt = top - rh * i; cy = yt - rh / 2; self.badge(m + 10, cy, i + 1, col=INK); self.rbox(m + 28, yt - rh + 6, self.w - 28, rh - 12, r=14, col=HAIR, lw=1)
            row = row[:]; self.rng.shuffle(row); sl = (self.w - 40) / len(row); s = min(rh - 36, sl - 20, 70); cols = ['red', 'blue', 'teal', 'yellow', 'orange', 'green']
            for k, (tp, kd) in enumerate(row):
                cx = m + 34 + sl * (k + 0.5); cn = cols[(i * 2 + k) % 6]
                if tp == 's': self.solid(kd, cx, cy, s, cn, rec=i + 1)
                else: self.shp(kd, cx, cy, s * 0.86, cn, rec=i + 1)
            hit = [ORD[k] for k, (tp, _) in enumerate(row) if tp == 's']; res.append(' and '.join([', '.join(hit[:-1]), hit[-1]]) if len(hit) > 1 else hit[0]); note.append([tp for tp, _ in row])
        self.ans('text', res, note={'flatsolid': note})
        self.foot()

    def roll_page(self, title, instr, items):
        top = self.head(title, instr); res = []
        for i, ((x, yt, cw, ch), (ob, yes)) in enumerate(zip(self.cells(top, 2, 4), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK)
            s = min(ch - 36, 84); self.obj(ob, x + cw * 0.36, yt - ch / 2, s, rec=i + 1)
            for k, wd in enumerate(['yes', 'no']):
                cy = yt - ch / 2 + (19 if k == 0 else -19); self.rbox(x + cw - 86, cy - 14, 60, 28, r=14, col=LINE, lw=1.1); self.text(x + cw - 56, cy - 4.5, wd, 'InM', 12.5, INK, 'c')
            res.append('yes' if yes else 'no')
        self.ans('text', res, note={'roll': [ob for ob, _ in items]})
        self.foot()

    # ---------------------------------------------------------------- fun
    def quilt_shapes(self, title, instr, key):
        top = self.head(title, instr); top, bot = self.area(top); c = self.c; m = self.m; kw = self.w / 4
        for i, (k, cn) in enumerate(key):
            x = m + kw * i; self.rbox(x + 4, top - 40, kw - 8, 34, r=10, col=None, fill=TINT)
            self.shp(k, x + 24, top - 23, 20, mode='out', lw=1.1); c.setFillColor(COLS[cn]); c.circle(x + 48, top - 23, 9, stroke=0, fill=1); self.text(x + 64, top - 27.5, cn, 'InM', 12.5, INK)
        cols = 4; rows = 5; s = min((self.w - 10) / cols, (top - 56 - bot) / rows); x0 = self.W / 2 - s * cols / 2; y0 = top - 52 - ((top - 56 - bot) - s * rows) / 2
        c.setStrokeColor(INK); c.setLineJoin(1); K_ = [k for k, _ in key]
        for j in range(rows):
            for i in range(cols):
                x = x0 + i * s; y = y0 - (j + 1) * s; cx = x + s / 2; cy = y + s / 2; a, b_ = (0, 1) if (i + j) % 2 == 0 else (2, 3)
                c.setStrokeColor(INK); c.setLineWidth(1.1); c.line(x, y, x + s, y + s); c.line(x, y + s, x + s, y)
                c.setFillColor(WHITE); c.rect(cx - s * 0.17, cy - s * 0.17, s * 0.34, s * 0.34, stroke=1, fill=1)
                for dx, dy, v in [(0, 0.34, a), (0, -0.34, a), (-0.34, 0, b_), (0.34, 0, b_), (0, 0, 3 if a == 0 else 1)]:
                    self.shp(K_[v], cx + dx * s, cy + dy * s, s * 0.15, mode='out', lw=0.9, rec='quilt')
        c.setStrokeColor(INK); c.setLineWidth(2); c.rect(x0, y0 - rows * s, cols * s, rows * s, stroke=1, fill=0); c.setLineWidth(1.1)
        for i in range(1, cols): c.line(x0 + i * s, y0, x0 + i * s, y0 - rows * s)
        for j in range(1, rows): c.line(x0, y0 - j * s, x0 + cols * s, y0 - j * s)
        c.setLineJoin(0)
        self.foot()

    def path_page(self, title, instr, cols, rows, length, kind, others):
        top = self.head(title, instr); top, bot = self.area(top); rng = self.rng
        while True:
            path = [(rng.randrange(cols), 0)]
            while len(path) < length:
                x, y = path[-1]; nb_ = [(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))]
                nb_ = [p for p in nb_ if 0 <= p[0] < cols and 0 <= p[1] < rows and p not in path and sum(1 for q in path if abs(q[0] - p[0]) + abs(q[1] - p[1]) == 1) == 1]
                if not nb_: break
                path.append(rng.choice(nb_))
            if len(path) == length and path[-1][1] == rows - 1: break
        cs = min((self.w - 20) / cols, (top - bot - 40) / rows); x0 = self.W / 2 - cs * cols / 2; y0 = top - 22; gridk = []
        for y in range(rows):
            rowk = []
            for x in range(cols):
                on = (x, y) in path; kd = kind if on else rng.choice(others); rowk.append(kd); bx = x0 + x * cs; by = y0 - (y + 1) * cs
                st = (x, y) == path[0]; en = (x, y) == path[-1]
                self.rbox(bx + 3, by + 3, cs - 6, cs - 6, r=12, col=CORAL if st else (TEAL if en else LINE), lw=2.4 if st or en else 1, fill=TINT if st or en else None)
                self.shp(kd, bx + cs / 2, by + cs / 2, cs * 0.5, mode='out', rec='path')
            gridk.append(rowk)
        sx = x0 + path[0][0] * cs + cs / 2; exx = x0 + path[-1][0] * cs + cs / 2
        self.text(sx, y0 + 6, 'Start', 'InB', 10.5, CORAL, 'c'); self.text(exx, y0 - rows * cs - 14, 'Finish', 'InB', 10.5, TEAL, 'c')
        mv = {(1, 0): 'right', (-1, 0): 'left', (0, 1): 'down', (0, -1): 'up'}; steps = [mv[(b_[0] - a[0], b_[1] - a[1])] for a, b_ in zip(path, path[1:])]
        half = len(steps) // 2
        self.ans('plain', ['From Start go ' + ', '.join(steps[:half]) + ','] + [', '.join(steps[half:]) + ' to Finish. %d %s in all.' % (length, PLUR[kind])], note={'pathgrid': gridk, 'path': [list(p) for p in path], 'kind': kind})
        self.foot()

    def finish_page(self, title, instr, items):
        top = self.head(title, instr)
        for i, ((x, yt, cw, ch), (kind, txt, rot)) in enumerate(zip(self.cells(top, 2, 3), items)):
            self.panel(x, yt, cw, ch); self.badge(x + 22, yt - 22, i + 1, col=INK); self.text(x + 40, yt - 26, txt, 'InM', 11.5, INK, maxw=cw - 52)
            self.shp(kind, x + cw / 2, yt - ch / 2 - 12, min(ch - 80, cw * 0.4, 96), mode='out', rot=rot, lw=1.6)
        self.foot()

    def cut_page(self, title, instr, pieces):
        top = self.head(title, instr, name=False); top, bot = self.area(top); c = self.c
        for kind, x, y, w, h, col in pieces:
            ex, ey = EXT[kind]; cx = self.m + x * self.w; cy = bot + y * (top - bot)
            self.shp(kind, cx, cy, 2, col, sx=(w / 2.0) / ex, sy=(h / 2.0) / ey, rec='cut')
            c.setStrokeColor(INK); c.setLineWidth(0.9); c.setDash(4, 3); p = self.spath(kind, self.tf(cx, cy, 2, 0, (w / 2.0 + 3) / ex, (h / 2.0 + 3) / ey)); c.drawPath(p, stroke=1, fill=0); c.setDash()
        self.foot()

    def build_page(self, title, instr, ideas):
        top = self.head(title, instr); cells = self.cells(top, 2, 3)
        for i, ((x, yt, cw, ch), idea) in enumerate(zip(cells, ideas + [None, None])):
            if i == 4:
                x, yt, cw, ch = cells[4][0], cells[4][1], cells[4][2] * 2, cells[4][3]
                self.rbox(x + 5, yt - ch + 5, cw - 10, ch - 10, r=14, col=LINE, lw=1.1, dash=(4, 3)); self.text(x + 22, yt - 28, 'My own picture. Lay out your shapes here, then glue them down.', 'InM', 11.5, SOFT, maxw=cw - 40); break
            nm, prims = idea; self.panel(x, yt, cw, ch, fill=TINT); self.text(x + 22, yt - 28, nm, 'FrM', 16, INK)
            sc = min((cw - 40) / 100.0, (ch - 50) / 80.0); x0 = x + cw / 2 - 50 * sc; y0 = yt - ch + 14
            for pr in prims: self.prim(pr, x0, y0, sc)
        self.foot()

    def hunt_page(self, title, instr, kinds):
        top = self.head(title, instr); top, bot = self.area(top); m = self.m; rh = (top - bot - 44) / len(kinds)
        for i, k in enumerate(kinds):
            yt = top - rh * i; cy = yt - rh / 2
            if i % 2 == 0: self.rbox(m, yt - rh + 2, self.w, rh - 4, r=12, col=None, fill=TINT)
            self.shp(k, m + 40, cy, min(rh - 20, 50)); self.text(m + 80, cy - 5, 'I found a', 'InM', 12, INK); self.hl(m + 136, self.W - m - 150, cy - 7, col=INK, w=0.9)
            self.text(self.W - m - 138, cy - 5, 'It was in the', 'InM', 10.5, SOFT); self.hl(self.W - m - 70, self.W - m - 12, cy - 7, col=INK, w=0.9)
        self.text(m, bot + 16, 'My favorite shape is the', 'InM', 12.5, INK); self.hl(m + 150, m + 340, bot + 14, col=INK, w=0.9)
        self.foot()

    def cards_page(self, title, instr, cards):
        top = self.head(title, instr, name=False); c = self.c
        for i, ((x, yt, cw, ch), (tp, kind, name)) in enumerate(zip(self.cells(top, 2, 4), cards)):
            c.setStrokeColor(SOFT); c.setLineWidth(0.9); c.setDash(4, 3); c.roundRect(x + 5, yt - ch + 5, cw - 10, ch - 10, 10, stroke=1, fill=0); c.setDash()
            s = min(ch - 34, 88)
            if tp == 's': self.obj(kind, x + cw * 0.28, yt - ch / 2, s)
            else: self.shp(kind, x + cw * 0.28, yt - ch / 2, s)
            if ' ' in name:
                a, b_ = name.split(' '); self.text(x + cw * 0.70, yt - ch / 2 + 5, a, 'FrM', 19, INK, 'c', maxw=cw * 0.5); self.text(x + cw * 0.70, yt - ch / 2 - 18, b_, 'FrM', 19, INK, 'c')
            else: self.text(x + cw * 0.70, yt - ch / 2 - 7, name, 'FrM', 21, INK, 'c', maxw=cw * 0.52)
        self.foot()


# ---------------------------------------------------------------- content
HOUSE = [('circle', 14, 68, 14, 14, 'yellow'), ('rectangle', 68, 62, 7, 16, 'teal'), ('triangle', 50, 60, 62, 26, 'blue'), ('square', 50, 27, 40, 40, 'red'),
         ('rectangle', 50, 17, 11, 20, 'yellow'), ('square', 37, 35, 9, 9, 'cream'), ('square', 63, 35, 9, 9, 'cream'), ('circle', 50, 57, 8, 8, 'cream'),
         ('rectangle', 88, 17, 5, 20, 'brown'), ('circle', 88, 36, 20, 20, 'green')]
ROCKET = [('circle', 84, 66, 15, 15, 'cream'), ('star', 14, 62, 10, 10, 'yellow'), ('star', 24, 30, 8, 8, 'yellow'), ('star', 80, 30, 9, 9, 'yellow'), ('star', 68, 76, 7, 7, 'yellow'),
          ('triangle', 37, 23, 14, 20, 'blue'), ('triangle', 63, 23, 14, 20, 'blue'), ('triangle', 50, 12, 12, 12, 'yellow', 180), ('rectangle', 50, 38, 22, 40, 'red'),
          ('triangle', 50, 66, 22, 16, 'blue'), ('circle', 50, 46, 10, 10, 'cream'), ('circle', 50, 32, 8, 8, 'cream')]
TRAIN = [('circle', 34, 63, 7, 7, 'grey'), ('circle', 43, 70, 9, 9, 'grey'), ('rectangle', 26, 44, 7, 12, 'blue'),
         ('triangle', 26, 53, 13, 6, 'yellow', 180), ('rectangle', 38, 28, 40, 20, 'teal'), ('square', 70, 31, 26, 26, 'red'), ('square', 70, 35, 11, 11, 'cream'),
         ('circle', 28, 14, 14, 14, 'blue'), ('circle', 46, 14, 14, 14, 'blue'), ('circle', 70, 14, 14, 14, 'blue')]
BOAT = [('oval', 20, 68, 24, 10, 'grey'), ('oval', 62, 75, 18, 8, 'grey'), ('circle', 86, 62, 14, 14, 'yellow'), ('rectangle', 50, 43, 2.6, 46, 'brown'),
        ('triangle', 37, 43, 20, 34, 'red'), ('triangle', 61, 39, 16, 26, 'yellow'), ('triangle', 54.4, 62, 8, 6, 'teal', 270), ('rectangle', 50, 17, 58, 12, 'blue'),
        ('circle', 36, 17, 6, 6, 'cream'), ('circle', 50, 17, 6, 6, 'cream'), ('circle', 64, 17, 6, 6, 'cream')]
TRUCK = [('circle', 88, 68, 13, 13, 'yellow'), ('rectangle', 38, 33, 50, 26, 'teal'), ('square', 28, 33, 13, 13, 'yellow'),
         ('square', 47, 33, 13, 13, 'orange'), ('square', 76, 31, 22, 22, 'red'), ('square', 79, 34, 9, 9, 'cream'), ('circle', 26, 14, 14, 14, 'ink'),
         ('circle', 50, 14, 14, 14, 'ink'), ('circle', 76, 14, 14, 14, 'ink')]
TREATS = [('triangle', 28, 22, 22, 32, 'yellow', 180), ('circle', 28, 46, 22, 22, 'red'), ('circle', 28, 60, 16, 16, 'cream'), ('circle', 28, 70, 6, 6, 'red'),
          ('square', 72, 24, 32, 32, 'teal'), ('rectangle', 72, 43, 38, 6, 'blue'), ('triangle', 66.5, 51, 9, 8, 'red', 270), ('triangle', 77.5, 51, 9, 8, 'red', 90),
          ('circle', 72, 51, 5, 5, 'yellow')]


def ground(b, x0, y0, sc):
    c = b.c; c.setStrokeColor(BROWN); c.setLineWidth(2.4); c.setLineCap(1); c.line(x0 + 3 * sc, y0 + 6.2 * sc, x0 + 97 * sc, y0 + 6.2 * sc); c.setLineCap(0)


def wave(b, x0, y0, sc):
    c = b.c; c.setStrokeColor(TEAL); c.setLineWidth(1.4); p = c.beginPath(); p.moveTo(x0 + 4 * sc, y0 + 9 * sc)
    for k in range(12): p.curveTo(x0 + (4 + k * 8 + 2) * sc, y0 + 11.5 * sc, x0 + (4 + k * 8 + 6) * sc, y0 + 6.5 * sc, x0 + (12 + k * 8) * sc, y0 + 9 * sc)
    c.drawPath(p, stroke=1, fill=0)


# pieces for the cut and build pages: (kind, x, y, width, height, color); x and y are fractions of the page area
PIECES = [('square', 0.17, 0.84, 120, 120, 'red'), ('square', 0.50, 0.84, 120, 120, 'teal'), ('triangle', 0.84, 0.845, 130, 96, 'blue'),
          ('rectangle', 0.21, 0.58, 160, 62, 'orange'), ('rectangle', 0.61, 0.58, 160, 62, 'green'), ('circle', 0.905, 0.60, 62, 62, 'ink'),
          ('triangle', 0.15, 0.36, 110, 84, 'yellow'), ('triangle', 0.42, 0.36, 110, 84, 'blue'), ('semicircle', 0.72, 0.37, 150, 75, 'blue'), ('circle', 0.935, 0.40, 50, 50, 'yellow'),
          ('rectangle', 0.22, 0.165, 170, 24, 'brown'), ('circle', 0.50, 0.17, 62, 62, 'ink'), ('square', 0.66, 0.17, 56, 56, 'cream'), ('square', 0.80, 0.17, 56, 56, 'yellow'), ('circle', 0.935, 0.17, 50, 50, 'red'),
          ('rectangle', 0.22, 0.045, 170, 24, 'teal')]
IDEAS = [('A house', [('square', 50, 26, 40, 40, 'red'), ('triangle', 50, 59, 44, 32, 'blue'), ('square', 50, 28, 18, 18, 'cream'), ('circle', 86, 66, 17, 17, 'yellow')]),
         ('A rocket', [('triangle', 33, 18, 28, 22, 'yellow'), ('triangle', 67, 18, 28, 22, 'blue'), ('rectangle', 50, 36, 21, 54, 'orange'), ('triangle', 50, 71, 30, 22, 'blue'), ('circle', 50, 42, 15, 15, 'yellow')]),
         ('A truck', [('rectangle', 40, 34, 54, 21, 'green'), ('square', 80, 31, 30, 30, 'teal'), ('square', 82, 35, 14, 14, 'cream'), ('circle', 28, 14, 20, 20, 'ink'), ('circle', 78, 14, 20, 20, 'ink')]),
         ('A boat', [('semicircle', 50, 18, 50, 25, 'blue', 180), ('rectangle', 50, 50, 8, 56, 'brown'), ('triangle', 70, 50, 30, 36, 'yellow'), ('circle', 16, 66, 17, 17, 'red')])]


def build(path, size, tag, toc=None):
    b = SBook(path, size, tag, toc); c = b.c; W, H, M = b.W, b.H, b.m; rng = b.rng; b.finds = []
    toc = toc or {}
    T = lambda kind, col=None, sc=1, rot=0: (kind, col or SCOL[kind], sc, rot)

    # 1 cover ------------------------------------------------------------
    c.setFillColor(CREAM); c.rect(0, 0, W, H, stroke=0, fill=1)
    b.text(W / 2, H - 132, 'PRINTABLE WORKSHEETS', 'InB', 11, TEAL, 'c')
    b.text(W / 2, H - 192, 'Shapes and Patterns', 'FrM', 50, INK, 'c', maxw=W - 60)
    b.text(W / 2, H - 232, 'Name, trace, count and continue', 'FrI', 24, CORAL, 'c')
    ts = W * 0.235; gy = H * 0.49
    for k, (kd, col) in enumerate([('circle', CORAL), ('triangle', TEAL), ('square', MUST)]):
        cx = W / 2 + (k - 1) * (ts + 16); b.rbox(cx - ts / 2, gy - ts / 2, ts, ts, r=ts * 0.2, col=None, fill=col); b.shp(kd, cx, gy, ts * 0.6, WHITE)
    strip = [T('circle'), T('square'), T('triangle', 'teal')] * 3; st = 40; x0 = W / 2 - st * 4.5; py = gy - ts / 2 - 58
    for k, t in enumerate(strip): b.tok(t, x0 + st * (k + 0.5), py, 28)
    for kd, x, y, s, col in [('star', 0.12, 0.905, 30, 'yellow'), ('heart', 0.885, 0.90, 34, 'red'), ('diamond', 0.115, 0.67, 34, 'green'), ('hexagon', 0.885, 0.67, 30, 'teal'),
                             ('pentagon', 0.2, 0.255, 26, 'purple'), ('oval', 0.8, 0.255, 34, 'orange'), ('star', 0.5, 0.25, 20, 'blue')]:
        b.shp(kd, W * x, H * y, s, col)
    labs = ['Ages 3 to 6', '%d pages' % toc.get('_pages', 0), 'Answer key inside']; ws = [sw(s, 'InB', 11) + 30 for s in labs]; x = W / 2 - (sum(ws) + 20) / 2; cy_ = H * 0.165
    for s, w_, col in zip(labs, ws, [TEAL, NAVY, CORAL]):
        b.rbox(x, cy_ - 8, w_, 27, r=13.5, col=None, fill=col); b.text(x + w_ / 2, cy_ + 1.5, s, 'InB', 11, WHITE, 'c'); x += w_ + 10
    b.text(W / 2, 52, 'Inkwell and Co', 'FrM', 13, INK, 'c')
    c.showPage(); b.n += 1

    # 2 for grown ups ------------------------------------------------------
    b.start('Start here', NAVY)
    top = b.head('For the grown ups', 'A quick guide to getting the most out of these pages.', name=False)
    y = top - 6; colw = b.w * 0.54
    tips = [('Go in order.', 'Meet the ten flat shapes first. The pattern pages and the solid shapes build on them.'),
            ('Finger first.', 'On each shape page, trace the big shape with a finger before picking up a pencil. Start at the red dot.'),
            ('Talk about it.', 'Count the sides and corners out loud together. Ask "how do you know it is a triangle?"'),
            ('Say patterns aloud.', '"Circle, square, circle, square." Hearing the rhythm helps your child find what comes next.'),
            ('Short and often.', 'One or two pages a day is plenty. Stop while it is still fun.'),
            ('Check together.', 'The answer key starts on page %d. Print any page again for more practice.' % toc.get('Answer key', 0))]
    for k, (hd, tx) in enumerate(tips):
        b.badge(M + 11, y - 5, k + 1, col=RINGS[k % 5], r=11); b.text(M + 34, y - 9, hd, 'InB', 13, INK)
        y = b.para(M + 34, y - 28, colw - 46, tx, 'In', 11.5, 17, SOFT) - 14
    x = M + colw + 10; wd = b.w - colw - 10; yy = top - 2
    b.rbox(x, M + 30, wd, yy - M - 30, r=14, col=None, fill=TINT); b.text(x + 18, yy - 32, "What's inside", 'FrM', 17, INK); ty = yy - 60
    for s_, p in [t for t in toc.items() if not t[0].startswith('_') and t[0] != 'Start here']:
        b.text(x + 18, ty, s_, 'InM', 11.5, INK, maxw=wd - 60); b.text(x + wd - 18, ty, str(p), 'InB', 11.5, CORAL, 'r')
        b.hl(x + 18, x + wd - 18, ty - 9, col=LINE, w=0.5, dash=(1, 2)); ty -= 27
    ty -= 14; b.text(x + 18, ty, 'You will need', 'FrM', 17, INK); ty -= 26
    for it in ['A pencil and an eraser', 'Crayons or colored pencils', 'Safety scissors and glue', 'Print single sided']:
        c.setFillColor(CORAL); c.circle(x + 22, ty + 3.5, 2.6, stroke=0, fill=1); b.text(x + 34, ty, it, 'In', 11.5, INK, maxw=wd - 50); ty -= 21
    b.foot()

    # meet the shapes --------------------------------------------------------
    b.start('Meet the shapes', CORAL)
    b.chart('Ten shapes at a glance', 'Point to each shape and say its name out loud.')
    first = b.n
    for k in TEN: b.shape_page(k)
    b.ans('plain', ['%s: color %d' % (f['kind'], f['count']) for f in b.finds], note={'finds': b.finds[:]}, page='%d to %d' % (first, b.n - 1), title='Shape pages: how many to color in the last row')
    b.more_shapes('Four more shapes to know', 'Say each name. Trace the first one with your finger, then trace the dotted one with a pencil.',
                  [('octagon', ['8 sides and 8 corners.']), ('trapezoid', ['4 sides. The top is shorter', 'than the bottom.']),
                   ('semicircle', ['Half of a circle.', '1 straight side and 1 curved side.']), ('crescent', ['Like the moon', 'when it is thin.'])])

    # know your shapes -----------------------------------------------------
    b.start('Know your shapes', TEAL)
    b.name_match('Match the name', 'Draw a line from each shape to its name.', [TEN[:5], TEN[5:]])
    b.color_by_shape('Color by shape', 'Use the key. Leave every other shape white.', [('circle', 'red'), ('square', 'blue'), ('triangle', 'yellow'), ('rectangle', 'green')],
                     {'circle': 6, 'square': 5, 'triangle': 7, 'rectangle': 4}, {'star': 2, 'heart': 2, 'oval': 1})
    b.count_shapes('Count the shapes', 'How many of each shape can you find? Write the numbers in the boxes.', [(7, 'circle'), (5, 'square'), (8, 'triangle'), (4, 'star'), (6, 'heart'), (3, 'rectangle')])
    b.count_shapes('Count the shapes: look closely', 'These shapes are turned and come in different sizes. Count each kind.', [(6, 'oval'), (4, 'diamond'), (7, 'triangle'), (5, 'pentagon'), (3, 'hexagon'), (6, 'square')], mode='out', vary=True)
    b.sides_page('Sides and corners', 'Count the sides of each shape, then count its corners. Write both numbers.', [('triangle', 0), ('square', 0), ('pentagon', 0), ('rectangle', 0), ('hexagon', 0), ('diamond', 0)])
    b.sides_page('Sides and corners: tricky ones', 'Count the straight sides and the corners. Careful, one shape has none!', [('octagon', 0), ('trapezoid', 0), ('triangle', 205), ('circle', 0), ('pentagon', 36), ('rectangle', 60)], word='straight sides')
    b.odd_page('Odd one out', 'One shape in each row does not belong. Circle it.',
               [('circle', 'square', 'red', False), ('triangle', 'star', 'yellow', False), ('square', 'rectangle', 'blue', False), ('circle', 'oval', 'teal', True), ('pentagon', 'hexagon', 'purple', True), ('triangle', 'diamond', 'green', True)])
    b.same_page('Find the same shape', 'Look at the shape in the box. Circle every shape in the row that has the same name, even if it is turned or a different size.',
                [('triangle', 3, ['square', 'circle', 'diamond']), ('rectangle', 2, ['diamond', 'oval', 'triangle']), ('circle', 3, ['oval', 'hexagon', 'heart']),
                 ('star', 2, ['pentagon', 'diamond', 'heart']), ('hexagon', 3, ['pentagon', 'circle', 'diamond'])])
    b.size_page('Big and small', 'Color the biggest shape in each box. Put a cross on the smallest one.', ['circle', 'star', 'square', 'heart', 'triangle', 'hexagon'])
    b.obj_match('Shapes all around us', 'What shape is each thing? Draw a line to the matching shape.',
                [('ball', 'circle', 'ball'), ('window', 'square', 'window'), ('pizza', 'triangle', 'pizza slice'), ('door', 'rectangle', 'door'), ('mirror', 'oval', 'mirror'), ('kite', 'diamond', 'kite')])
    b.choose_shape('What shape is it?', 'Look at each thing. Color the shape that matches it.',
                   [('clock', 'circle', ['square', 'triangle']), ('envelope', 'rectangle', ['circle', 'diamond']), ('gift', 'square', ['oval', 'triangle']),
                    ('hat', 'triangle', ['circle', 'rectangle']), ('nut', 'hexagon', ['square', 'star']), ('sign', 'diamond', ['oval', 'hexagon'])])
    b.scene_page('Shape pictures', 'These pictures are made of shapes. Count each kind and write the number.',
                 [('House', HOUSE, ['circle', 'square', 'triangle', 'rectangle'], ground), ('Rocket', ROCKET, ['circle', 'triangle', 'rectangle', 'star'], None)])
    b.scene_page('More shape pictures', 'Count each kind of shape in the picture and write the number.',
                 [('Train', TRAIN, ['circle', 'square', 'triangle', 'rectangle'], ground), ('Boat', BOAT, ['circle', 'triangle', 'rectangle', 'oval'], wave)])
    b.scene_page('Shape pictures: last ones', 'Count each kind of shape in the picture and write the number.',
                 [('Truck', TRUCK, ['circle', 'square', 'rectangle'], ground), ('Treats', TREATS, ['circle', 'square', 'triangle', 'rectangle'], None)])
    b.half_page('Draw the other half', 'Each shape is only half finished. Draw the other half so both sides of the red line match.',
                [('a triangle', [(3, 5), (1, 1), (3, 1)]), ('a square', [(3, 5), (1, 5), (1, 1), (3, 1)]), ('a diamond', [(3, 5), (1, 3), (3, 1)]),
                 ('a house shape', [(3, 5), (1, 3), (1, 0), (3, 0)]), ('an arrow', [(3, 5), (1, 3), (2, 3), (2, 0), (3, 0)]), ('a hexagon', [(3, 5), (2, 5), (1, 3), (2, 1), (3, 1)])])
    b.copy_page('Copy the shape', 'Look at the shape on the left. Draw the same shape on the dots beside it.',
                [[(0, 0), (3, 0), (3, 3), (0, 3)], [(0, 0), (4, 0), (2, 3)], [(0, 1), (4, 1), (4, 3), (0, 3)], [(2, 0), (4, 2), (2, 4), (0, 2)], [(0, 0), (4, 0), (3, 2), (1, 2)], [(0, 0), (4, 0), (4, 2), (2, 4), (0, 2)]])

    # patterns --------------------------------------------------------------
    b.start('Patterns', MUST)
    ci, sq, tr, re, ov, di, st_, he, pe, hx = [T(k) for k in TEN]

    def intro(bk, top):
        m = bk.m; h = 104; bk.rbox(m, top - h, bk.w, h, r=16, col=None, fill=TINT)
        bk.text(m + 18, top - 24, 'A pattern repeats. This one goes circle, square, circle, square.', 'InM', 11.5, INK, maxw=bk.w - 30)
        s = 34; x0 = m + 22
        for k in range(8):
            cx = x0 + (s + 10) * k + s / 2; bk.tok([ci, sq][k % 2], cx, top - 60, s)
            if k % 2 == 0: bk.c.setStrokeColor(CORAL); bk.c.setLineWidth(1.4); bk.c.line(cx - s / 2, top - 86, cx + s * 1.5 + 10, top - 86); bk.c.line(cx - s / 2, top - 86, cx - s / 2, top - 81); bk.c.line(cx + s * 1.5 + 10, top - 86, cx + s * 1.5 + 10, top - 81)
        bk.text(x0 + (s + 10) * 8 + 8, top - 64, 'The part that', 'In', 10.5, SOFT); bk.text(x0 + (s + 10) * 8 + 8, top - 78, 'repeats is marked.', 'In', 10.5, SOFT)
        return top - h - 8
    b.pat_page('What is a pattern?', 'Say each row out loud. Color the circle around the shape that comes next.',
               [([ci, sq], 6, tr), ([tr, he], 6, st_), ([st_, di], 7, ci), ([sq, ov], 7, re)], mode='choose', intro=intro)
    b.pat_page('What comes next?', 'Say the pattern out loud. Draw the next two shapes in the empty boxes.',
               [([ci, tr], 6), ([sq, he], 6), ([st_, ci], 7), ([di, sq], 6), ([tr, ov], 7), ([he, re], 6)])
    b.pat_page('Two of the same', 'These patterns have a shape that comes twice. Draw the next two shapes.',
               [([ci, ci, sq], 6), ([tr, st_, st_], 6), ([he, he, di], 7), ([sq, tr, tr], 7), ([ov, ov, ci], 8), ([st_, sq, sq], 8)])
    b.pat_page('Three shape patterns', 'Three shapes take turns. Draw the next two shapes.',
               [([ci, sq, tr], 6), ([he, st_, di], 6), ([tr, ci, re], 7), ([sq, ov, st_], 7), ([di, tr, he], 8), ([pe, ci, sq], 8)])
    b.pat_page('Longer patterns', 'Look for the part that repeats. Draw the next two shapes.',
               [([ci, ci, sq, sq], 8), ([tr, tr, he, he], 8), ([ci, sq, tr, st_], 8), ([he, di, ov, sq], 8), ([st_, st_, ci, tr], 8), ([sq, ci, ci, tr], 8)])
    b.pat_page('Pick the next shape', 'Say the pattern out loud. Color the circle around the shape that comes next.',
               [([ci, tr, tr], 7, sq), ([sq, he, st_], 7), ([di, di, ov], 8, ci), ([tr, sq, ci], 8), ([st_, he, he], 6, tr), ([ov, tr, re], 7)], mode='choose')
    big, sm = 1, 0.55
    b.pat_page('Big and small patterns', 'Here the size changes. Draw the next two shapes, big or small.',
               [([T('circle', None, big), T('circle', None, sm)], 6), ([T('square', None, sm), T('square', None, big)], 6), ([T('star', None, big), T('star', None, big), T('star', None, sm)], 6),
                ([T('heart', None, sm), T('heart', None, sm), T('heart', None, big)], 7), ([T('triangle', None, big), T('triangle', None, 0.76), T('triangle', None, sm)], 6), ([T('diamond', None, big), T('diamond', None, sm), T('diamond', None, sm)], 7)])
    b.pat_page('Turning patterns', 'The arrows and triangles turn. Draw the next two, pointing the right way.',
               [([T('arrow', 'blue', 1, 0), T('arrow', 'blue', 1, 180)], 6), ([T('arrow', 'red', 1, 270), T('arrow', 'red', 1, 90)], 6), ([T('triangle', 'teal', 1, 0), T('triangle', 'teal', 1, 180)], 7),
                ([T('arrow', 'green', 1, 0), T('arrow', 'green', 1, 270), T('arrow', 'green', 1, 180), T('arrow', 'green', 1, 90)], 8), ([T('arrow', 'orange', 1, 0), T('arrow', 'orange', 1, 0), T('arrow', 'orange', 1, 270)], 6),
                ([T('triangle', 'purple', 1, 270), T('triangle', 'purple', 1, 90), T('triangle', 'purple', 1, 90)], 7)])
    b.pat_page('Color patterns', 'Read the color words. Color the last two shapes to carry on the pattern.',
               [([T('circle', 'red'), T('circle', 'blue')], 6), ([T('square', 'yellow'), T('square', 'green')], 6), ([T('heart', 'red'), T('heart', 'red'), T('heart', 'yellow')], 6),
                ([T('star', 'blue'), T('star', 'green'), T('star', 'orange')], 6), ([T('triangle', 'purple'), T('triangle', 'yellow'), T('triangle', 'yellow')], 7), ([T('diamond', 'orange'), T('diamond', 'blue'), T('diamond', 'red')], 7)], mode='color')
    b.pat_page('What is missing?', 'A shape has gone missing from each pattern. Draw it in the empty box.',
               [([ci, sq], 8, [4]), ([tr, he], 8, [3]), ([st_, st_, di], 9, [5]), ([sq, ci, tr], 9, [4]), ([he, ov, ov], 9, [2, 7]), ([ci, tr, sq, st_], 10, [5, 8])], mode='missing')
    b.pat_page('Spot the mistake', 'One shape in each pattern is wrong. Cross it out.',
               [([ci, sq], 10, (5, ci)), ([tr, st_], 10, (4, he)), ([he, he, di], 9, (4, di)), ([sq, tr, ci], 9, (6, tr)), ([st_, ov], 10, (4, ov)), ([di, ci, ci], 9, (7, di))], mode='mistake')
    b.pat_page('Circle the part that repeats', 'Find the group of shapes that repeats again and again. Draw a ring around the first group.',
               [([ci, tr], 8), ([sq, sq, he], 9), ([st_, di, ov], 9), ([tr, ci, ci], 9), ([he, sq, tr, st_], 8), ([di, di, ci, ci], 8)], mode='core')
    b.grow_page('Growing patterns', 'These patterns grow or shrink by the same amount each time. Draw the next tower in the empty box.',
                [('square', 'red', [1, 2, 3, 4], 5), ('circle', 'teal', [2, 3, 4, 5], 6), ('triangle', 'yellow', [5, 4, 3, 2], 1), ('square', 'blue', [1, 3, 5], 7)])
    b.gridpat_page('Pattern squares', 'Each grid follows a color pattern. The letters show the colors. Color the empty squares to finish it.',
                   [(['red', 'blue'], 1, 1, 4), (['yellow', 'green'], 1, 0, 4), (['red', 'yellow', 'blue'], 1, 1, 4), (['orange', 'purple', 'green'], 1, 2, 4)])
    b.own_page('Make your own patterns', 'Now it is your turn. Draw and color a pattern in each row.',
               [('Carry on this pattern to the end of the row.', [ci, tr, ci, tr]), ('Carry on this pattern to the end of the row.', [sq, sq, he, sq, sq, he]),
                ('Make a pattern with circles and squares.', []), ('Make a pattern with three different shapes.', []), ('Make a pattern with big and small shapes.', []), ('Make any pattern you like. Ask someone to guess what comes next.', [])])

    # solid shapes ------------------------------------------------------------
    b.start('Solid shapes', NAVY)
    SOL = [('sphere', 'sphere', 'Round all over, like a ball. No flat faces.', 'ball', 'ball', 'red'), ('cube', 'cube', '6 square faces, all the same size.', 'dice', 'dice', 'blue'),
           ('cone', 'cone', 'A circle at the bottom and a point at the top.', 'partyhat', 'party hat', 'teal'), ('cylinder', 'cylinder', '2 circle faces and a curved side.', 'can', 'can', 'yellow'),
           ('pyramid', 'pyramid', 'Triangle faces that meet at a point.', 'tent', 'tent', 'orange'), ('prism', 'rectangular prism', 'A box shape with 6 rectangle faces. Also called a cuboid.', 'parcel', 'parcel', 'green')]
    b.solids_chart('Meet the solid shapes', 'Flat shapes lie on the page. Solid shapes are ones you can hold. Say each name out loud.', SOL)
    b.obj_match('Solid shapes all around us', 'Draw a line from each solid shape to the thing that has the same shape.',
                [('sphere', 'ball', 'sphere'), ('cube', 'dice', 'cube'), ('cone', 'partyhat', 'cone'), ('cylinder', 'can', 'cylinder'), ('pyramid', 'tent', 'pyramid'), ('prism', 'parcel', 'rectangular prism')], solid=True)
    b.count_shapes('Count the solid shapes', 'How many of each solid shape can you find? Write the numbers in the boxes.', [(5, 'sphere'), (4, 'cube'), (6, 'cone'), (3, 'cylinder'), (4, 'pyramid')], solids=True)
    b.flat_solid('Flat or solid?', 'Some of these shapes are flat and some are solid. Circle the solid shapes.',
                 [[('f', 'circle'), ('s', 'sphere'), ('f', 'square'), ('s', 'cube'), ('f', 'triangle')], [('s', 'cone'), ('f', 'triangle'), ('f', 'rectangle'), ('s', 'prism'), ('f', 'oval')],
                  [('s', 'cylinder'), ('f', 'circle'), ('s', 'pyramid'), ('f', 'diamond'), ('f', 'square')], [('f', 'hexagon'), ('s', 'cube'), ('s', 'sphere'), ('f', 'star'), ('s', 'cone')]])
    b.choose_shape('Find the flat face', 'Which flat shape can you find on each solid shape? Color the circle around it.',
                   [('cube', 'square', ['circle', 'triangle']), ('cylinder', 'circle', ['triangle', 'diamond']), ('pyramid', 'triangle', ['circle', 'oval']),
                    ('prism', 'rectangle', ['circle', 'triangle']), ('cone', 'circle', ['square', 'pentagon']), ('can', 'circle', ['triangle', 'hexagon'])])
    b.roll_page('Will it roll?', 'Things with a curved side can roll. Things with only flat faces cannot. Circle yes or no.',
                [('sphere', True), ('cube', False), ('cylinder', True), ('prism', False), ('cone', True), ('pyramid', False), ('can', True), ('dice', False)])

    # shape fun ---------------------------------------------------------------
    b.start('Shape fun', GREEN)
    b.quilt_shapes('Color by shape quilt', 'Look at the little shape in each piece. Use the key to pick the color.', [('circle', 'red'), ('square', 'blue'), ('triangle', 'yellow'), ('star', 'green')])
    b.path_page('Follow the stars', 'Start at the top. Move up, down, left or right from star to star. Color the path all the way to the finish.', 5, 6, 14, 'star', ['circle', 'square', 'triangle', 'heart', 'diamond'])
    b.finish_page('Finish the picture', 'Turn each shape into a picture. Add lines, colors and anything else you like.',
                  [('circle', 'Turn the circle into a sun.', 0), ('square', 'Turn the square into a window.', 0), ('triangle', 'Turn the triangle into a mountain.', 0),
                   ('rectangle', 'Turn the rectangle into a door.', 90), ('oval', 'Turn the oval into a balloon.', 90), ('diamond', 'Turn the diamond into a kite.', 0)])
    b.cut_page('Cut and build: the pieces', 'Print this page on its own sheet. Color is optional. Cut along the dotted lines and keep the pieces for the next page.', PIECES)
    b.build_page('Cut and build: the pictures', 'Use your cut out shapes to build these pictures, one at a time. Then make up your own.', IDEAS)
    b.hunt_page('Shape hunt at home', 'Walk around your home. Find one thing for each shape and write or draw what it was.', ['circle', 'square', 'triangle', 'rectangle', 'oval', 'star', 'heart'])
    b.cards_page('Shape cards: flat shapes', 'Cut out the cards. Use them to play memory, to sort, or to quiz each other.',
                 [('f', k, k) for k in TEN[:8]])
    b.cards_page('Shape cards: more shapes', 'Cut out the cards. Mix them with the first set.',
                 [('f', 'pentagon', 'pentagon'), ('f', 'hexagon', 'hexagon')] + [('s', s[0], s[1]) for s in SOL])

    # review ------------------------------------------------------------------
    b.start('Show what you know', CORAL)
    b.count_shapes('Mixed review: count the shapes', 'Count each kind of shape and write the number.', [(5, 'triangle'), (8, 'circle'), (4, 'rectangle'), (6, 'diamond'), (3, 'hexagon'), (7, 'star')], mode='out', vary=True)
    b.pat_page('Mixed review: patterns', 'Draw the next two shapes in each pattern.',
               [([sq, tr], 6), ([he, ci, ci], 7), ([st_, di, tr], 7), ([T('circle', None, big), T('circle', None, sm), T('circle', None, sm)], 7),
                ([T('arrow', 'teal', 1, 0), T('arrow', 'teal', 1, 270), T('arrow', 'teal', 1, 180), T('arrow', 'teal', 1, 90)], 8), ([ov, ov, sq, sq], 8)])
    b.sides_page('Mixed review: sides and corners', 'Write how many straight sides and how many corners each shape has.', [('hexagon', 30), ('square', 20), ('triangle', 180), ('oval', 0), ('octagon', 0), ('diamond', 0)], word='straight sides')

    # certificate
    c.setFillColor(CREAM); c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setStrokeColor(NAVY); c.setLineWidth(2.2); c.roundRect(30, 30, W - 60, H - 60, 18, stroke=1, fill=0)
    c.setStrokeColor(CORAL); c.setLineWidth(0.9); c.roundRect(40, 40, W - 80, H - 80, 12, stroke=1, fill=0)
    for kd, x, y, s, col in [('star', 0.16, 0.86, 22, 'yellow'), ('star', 0.84, 0.86, 22, 'yellow'), ('diamond', 0.16, 0.14, 20, 'teal'), ('heart', 0.84, 0.14, 20, 'red')]: b.shp(kd, W * x, H * y, s, col)
    b.text(W / 2, H - 122, 'CERTIFICATE', 'InB', 12, TEAL, 'c')
    b.text(W / 2, H - 176, 'I know my shapes!', 'FrM', 40, INK, 'c')
    ts = W * 0.17
    for k, (kd, col) in enumerate([('circle', CORAL), ('square', TEAL), ('triangle', MUST), ('star', NAVY)]):
        cx = W / 2 + (k - 1.5) * (ts + 12); b.rbox(cx - ts / 2, H * 0.585 - ts / 2, ts, ts, r=ts * 0.2, col=None, fill=col); b.shp(kd, cx, H * 0.585, ts * 0.6, WHITE)
    y = H * 0.585 - ts / 2 - 64
    b.text(W / 2, y, 'This certificate goes to', 'FrI', 17, SOFT, 'c'); b.hl(W * 0.24, W * 0.76, y - 54, col=INK, w=1)
    b.text(W / 2, y - 84, 'for learning the names of shapes and how patterns grow and repeat.', 'In', 12, INK, 'c', maxw=W - 110)
    b.hl(W * 0.18, W * 0.44, 96, col=INK, w=0.8); b.text(W * 0.31, 80, 'Date', 'InM', 9.5, SOFT, 'c')
    b.hl(W * 0.56, W * 0.82, 96, col=INK, w=0.8); b.text(W * 0.69, 80, 'Signed', 'InM', 9.5, SOFT, 'c')
    c.showPage(); b.n += 1

    # answer key ---------------------------------------------------------------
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
            if sw(tline, 'In', 10.5) > b.w - 12 or (e['kind'] == 'plain' and line): lines.append(line); line = it
            else: line = tline
        if line: lines.append(line)
        need = 22 + len(lines) * 16 + 2
        if y - need < bot: b.foot(); y = khead()
        lab_ = 'Page %s' % e['page'] if isinstance(e['page'], int) else 'Pages %s' % e['page']; lw_ = sw(lab_, 'InB', 8.5) + 18
        b.rbox(M, y - 15, lw_, 17, r=8.5, col=None, fill=TINT); b.text(M + lw_ / 2, y - 10.8, lab_, 'InB', 8.5, INK, 'c')
        b.text(M + lw_ + 10, y - 11, e['title'], 'InM', 10.5, INK, maxw=b.w - lw_ - 10); yy = y - 24
        for ln in lines: yy -= 12; b.text(M + 6, yy, ln, 'In', 10.5, INK, maxw=b.w - 6); yy -= 4
        y -= need + 6; b.hl(M, W - M, y + 4, col=HAIR, w=0.6)
    if y - bot > 106:
        bh = 96; by = bot + 2; b.rbox(M, by, b.w, bh, r=14, col=None, fill=TINT)
        b.shp('star', M + 38, by + bh / 2, 30, 'yellow'); b.shp('circle', M + 64, by + bh / 2 + 22, 13, 'red'); b.shp('triangle', M + 62, by + bh / 2 - 24, 13, 'teal')
        b.text(M + 92, by + bh - 40, 'Well done, shape spotter!', 'FrM', 20, INK)
        b.text(M + 92, by + bh - 62, 'Keep looking for shapes and patterns around you: tiles, windows, wheels, signs.', 'In', 10.5, SOFT, maxw=b.w - 104)
        b.text(M + 92, by + bh - 80, 'More printables at inkwellandco.gumroad.com', 'InM', 10.5, CORAL)
    b.foot()
    c.save()
    return b


if __name__ == '__main__':
    import os
    os.makedirs(OUT, exist_ok=True)
    for size, tag, fn in [(letter, 'US Letter', 'Shapes_and_Patterns_Worksheets_US_Letter.pdf'), (A4, 'A4', 'Shapes_and_Patterns_Worksheets_A4.pdf')]:
        b = build(OUT + fn, size, tag)
        toc = dict(b.seen); toc['_pages'] = b.n - 1
        WARN[:] = []
        b = build(OUT + fn, size, tag, toc=toc)
        print(tag, 'pages', b.n - 1, 'sections', b.seen)
        json.dump({'key': b.key, 'marks': b.man, 'pages': b.n - 1}, open(OUT + fn.replace('.pdf', '.json'), 'w'), indent=1)
    for w_ in WARN: print('WARN', w_)
    print('WARNINGS', len(WARN))
