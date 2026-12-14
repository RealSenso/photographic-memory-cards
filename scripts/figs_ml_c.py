"""Sticker drawings for ML notebook topics 13-17 -> figs_ml_c.js"""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from figs_lib import *

F = {}
def lin(a0, a1, b0, b1):
    return lambda v: b0 + (v - a0) * (b1 - b0) / (a1 - a0)
def hl2(fn, x0, x1, X, Y, hcls):
    """a curve drawn with a highlighter stroke under the ink"""
    return curve(fn, x0, x1, X, Y, hcls) + curve(fn, x0, x1, X, Y)
def box(cx, cy, label, cls='hl', size=13, w=None):
    """a highlighted word box (a token, a tree node)"""
    w = w or 8 + 6.4 * len(label)
    return hrect(cx - w / 2, cy - 11, w, 20, cls) + text(cx, cy + 4, label, anchor='middle', size=size)
def bez(pts, cls='ink', n=24, head=True):
    """quadratic or cubic Bezier through control points, with an arrowhead at the end"""
    def b(t):
        if len(pts) == 3:
            (a, c, e) = pts
            return tuple((1 - t) ** 2 * a[i] + 2 * (1 - t) * t * c[i] + t * t * e[i] for i in (0, 1))
        (a, c, d, e) = pts
        return tuple((1 - t) ** 3 * a[i] + 3 * (1 - t) ** 2 * t * c[i] + 3 * (1 - t) * t * t * d[i] + t ** 3 * e[i] for i in (0, 1))
    ps = [b(i / n) for i in range(n + 1)]
    s = path(ps, cls, wobble=0.3)
    if head:
        (x1, y1), (x2, y2) = ps[-3], ps[-1]
        a = math.atan2(y2 - y1, x2 - x1)
        s += path([(x2 - 7 * math.cos(a - 0.4), y2 - 7 * math.sin(a - 0.4)), (x2, y2), (x2 - 7 * math.cos(a + 0.4), y2 - 7 * math.sin(a + 0.4))], 'ink', wobble=0.2)
    return s
def tick(x, y):
    return path([(x - 6, y), (x - 2, y + 5), (x + 7, y - 6)], 'ink', wobble=0.3)

# ---- topic 13: kernels
X, Y = (lambda v: 130 + 50 * v), (lambda v: 92 - 50 * v)
F[51301] = hrect(130, 22, 75, 70, 'hp') + hrect(55, 92, 75, 70, 'hp') + arrow(45, 92, 222, 92) + arrow(130, 167, 130, 14) \
    + text(222, 110, 'x₁', anchor='end') + text(124, 24, 'x₂', anchor='end') \
    + path([(X(1), Y(1)), (X(1), Y(-1)), (X(-1), Y(-1)), (X(-1), Y(1))], 'dash', close=True) \
    + plus(X(1), Y(1), 6) + plus(X(-1), Y(-1), 6) + minus(X(1), Y(-1), 6) + minus(X(-1), Y(1), 6) \
    + text(X(1) + 10, Y(1) - 6, 'sweet', size=12) + text(X(1) + 10, Y(-1) + 4, 'sour', size=12) \
    + text(106, 125, 'x₁x₂ > 0', anchor='middle', size=12)
O = (40, 150); S = 110
P = lambda a, b: (O[0] + S * a, O[1] - S * b)
w2 = P(1.16, 0.92); mid = P(0.24, 0)
F[51302] = line(20, 150, 240, 150, 'thin') + arrow(*O, *P(1, 0)) + arrow(*O, *P(1, 1)) \
    + line(*O, *w2, 'shl') + arrow(*O, *w2) + path([O, mid, w2], 'dash') \
    + text(P(1, 0)[0], 168, '𝐱₁', anchor='middle') + text(P(1, 1)[0] - 8, P(1, 1)[1] - 4, '𝐱₂', anchor='end') \
    + text(w2[0] + 7, w2[1] + 2, '𝐰₂') + text(184, 100, '= 0.24𝐱₁', size=13) + text(190, 118, '+ 0.92𝐱₂', size=13)
gx, gy, c = 82, 38, 34
cells = {(0, 1): 'a', (1, 0): 'a', (0, 2): 'b', (2, 0): 'b', (1, 2): 'c', (2, 1): 'c'}
F[51303] = ''.join(hrect(gx + c * i + 1, gy + c * i + 1, c - 2, c - 2, 'hl') for i in range(3)) \
    + ''.join(rect(gx + c * i, gy + c * k, c, c, 'thin') for i in range(3) for k in range(3)) + rect(gx, gy, 3 * c, 3 * c) \
    + ''.join(text(gx + c * i + c / 2, gy + c * k + c / 2 + 5, v, anchor='middle', size=14) for (k, i), v in cells.items()) \
    + text(gx - 10, gy + 1.5 * c + 5, 'K =', anchor='end', cls='') + line(gx - 8, gy - 8, gx + 3 * c + 10, gy + 3 * c + 10, 'dash') \
    + text(gx - 10, gy - 10, 'mirror', anchor='end', size=12) + text(130, 168, 'Kᵢⱼ = Kⱼᵢ', anchor='middle', size=13)
X, Y = lin(0, 4, 28, 240), lin(0, 1.1, 150, 25)
k1, k2 = (lambda d: math.exp(-d * d)), (lambda d: math.exp(-d * d / 4))
r2 = math.sqrt(2)
F[51304] = axes(xl='distance', yl='k') + hl2(k1, 0, 4, X, Y, 'shp') + hl2(k2, 0, 4, X, Y, 'shb') \
    + line(X(r2), 150, X(r2), Y(k2(r2)), 'dash') + dot(X(r2), Y(k1(r2))) + dot(X(r2), Y(k2(r2))) \
    + text(X(r2), 166, '√2', anchor='middle', size=13) + text(X(r2) + 5, Y(k2(r2)) - 5, '0.607', size=12) + text(X(r2) + 5, Y(k1(r2)) - 4, '0.135', size=12) \
    + line(170, 38, 188, 38, 'shp') + text(194, 42, 'σ = 1', size=13) + line(170, 60, 188, 60, 'shb') + text(194, 64, 'σ = 2', size=13)
X, Y = lin(-1.3, 1.3, 122, 248), lin(-3, 0.5, 160, 40)
q = lambda t: -2 * t * t
F[51305] = path([(40, 62), (34, 62), (34, 122), (40, 122)]) + path([(86, 62), (92, 62), (92, 122), (86, 122)]) \
    + text(51, 86, '0', anchor='middle') + text(75, 86, '1', anchor='middle') + text(51, 112, '1', anchor='middle') + text(75, 112, '0', anchor='middle') \
    + text(63, 50, 'K', anchor='middle', cls='m', size=16) + text(63, 146, '(x − z)²', anchor='middle', size=12) \
    + area(q, -1.2, 1.2, X, Y, 0, 'hp') + line(X(-1.3), Y(0), X(1.3), Y(0), 'thin') + curve(q, -1.2, 1.2, X, Y) \
    + dot(X(1), Y(-2)) + text(X(1) - 7, Y(-2) + 4, '−2', anchor='end', size=13) + text(X(0), Y(0) - 8, '𝐜ᵀK𝐜', anchor='middle', size=13) \
    + text(X(0), 26, 'along (1, −1)', anchor='middle', size=12)
X, Y = lin(0, 2.6, 28, 240), lin(0, 3.4, 150, 20)
F[51306] = axes(xl='x') + line(X(2), 150, X(2), Y(3), 'thin') + curve(lambda z: 1 + z, 0, 2, X, Y, 'shl') + curve(lambda z: 1 + z, 0, 2, X, Y) \
    + curve(lambda z: 0.8 + 0.6 * z, 0, 2, X, Y, 'dash') + dot(X(0), Y(1), 3.5) + dot(X(1), Y(2), 3.5) \
    + text(X(2) + 6, Y(3) + 4, 'exact 3', size=13) + text(X(2) + 6, Y(2) + 5, 'ridge 2', size=13) + text(X(2), 166, '2', anchor='middle', size=13) \
    + text(X(0) + 8, Y(1) + 17, '(0, 1)', size=12) + text(X(1) - 6, Y(2) - 8, '(1, 2)', anchor='end', size=12)
X = lin(-2.2, 2.2, 20, 240)
F[51307] = arrow(14, 100, 246, 100) + line(X(0), 38, X(0), 152) + line(X(-1), 48, X(-1), 150, 'dash') + line(X(1), 48, X(1), 150, 'dash') \
    + circle(X(1), 100, 12, 'shl') + plus(X(1), 100, 6) + circle(X(-1), 100, 12, 'shl') + minus(X(-1), 100, 6) \
    + ''.join(text(X(v), 168, s, anchor='middle', size=13) for v, s in [(-1, '−1'), (0, '0'), (1, '1')]) \
    + text(X(-1), 38, 'α = 0.5', anchor='middle', size=13) + text(X(1), 38, 'α = 0.5', anchor='middle', size=13) + text(X(0), 30, 'b = 0', anchor='middle', size=13)

# ---- topic 14: decision trees
def tree(cx, root, sub):
    """root question: no -> sour leaf, yes -> sub question: no -> sour, yes -> sweet"""
    a, b = (cx - 38, 86), (cx + 18, 86)
    return line(cx, 43, a[0], a[1] - 11, 'thin') + line(cx, 43, b[0], b[1] - 11, 'thin') \
        + line(b[0], 97, cx - 6, 129, 'thin') + line(b[0], 97, cx + 42, 129, 'thin') \
        + box(cx, 32, root, 'hl') + box(*a, 'sour', 'hb', 12) + box(*b, sub, 'hl') + box(cx - 6, 140, 'sour', 'hb', 12) + box(cx + 42, 140, 'sweet', 'hp', 12)
F[51401] = tree(64, 'yellow?', 'soft?') + tree(192, 'soft?', 'yellow?') + line(128, 20, 128, 150, 'dash') \
    + text(130, 172, 'left = no, right = yes', anchor='middle', size=12)
X, Y = lin(0, 1, 30, 235), lin(0, 0.6, 150, 25)
G = lambda p: 2 * p * (1 - p)
F[51402] = axes(xl='p') + area(G, 0, 1, X, Y, 0, 'hl') + curve(G, 0, 1, X, Y) + line(X(.5), 150, X(.5), Y(.5), 'dash') \
    + text(X(.5), 166, '½', anchor='middle') + text(X(.5), Y(.5) - 7, '½', anchor='middle', size=14) \
    + dot(X(2 / 3), Y(G(2 / 3))) + text(X(2 / 3) + 7, Y(G(2 / 3)) - 4, '4/9', size=13) + dot(X(1), Y(0)) + text(X(1), 166, '1', anchor='middle', size=13) \
    + text(X(2 / 3), 166, '⅔', anchor='middle', size=13)
X, Y = lin(0, 1, 30, 235), lin(0, 1.1, 150, 25)
Hb = lambda p: 0 if p in (0, 1) else -p * math.log2(p) - (1 - p) * math.log2(1 - p)
F[51403] = axes(xl='p') + hl2(Hb, 0, 1, X, Y, 'shl') + hl2(G, 0, 1, X, Y, 'shp') \
    + text(X(.5), Y(1) - 7, '1 bit', anchor='middle', size=13) + text(X(.5), Y(.32), 'Gini', anchor='middle', size=13) \
    + text(X(.88), Y(.78), 'H(p)', size=13)
X = lin(0, 1, 25, 235)
F[51404] = hrect(X(0), 76, X(.4) - X(0), 38, 'hb') + hrect(X(.4), 76, X(.8) - X(.4), 38, 'hp') + hrect(X(.8), 76, X(1) - X(.8), 38, 'hb') \
    + arrow(X(0), 95, 245, 95) + line(X(.4), 52, X(.4), 140) + line(X(.8), 52, X(.8), 140) \
    + ''.join(dot(X(v), 95, 3.5) + text(X(v), 128, str(v), anchor='middle', size=12) for v in (.1, .3, .5, .7, .9)) \
    + text(X(.2), 66, 'sour', anchor='middle', size=14) + text(X(.6), 66, 'sweet', anchor='middle', size=14) + text(X(.9), 66, 'sour', anchor='middle', size=14) \
    + text(X(.4), 156, '0.4', anchor='middle', size=13) + text(X(.8), 156, '0.8', anchor='middle', size=13) + text(130, 30, 'colour score', anchor='middle', size=13)
gx, gy, c = 88, 28, 58
lab = {(0, 0): 'sweet', (1, 1): 'sweet', (0, 1): 'sour', (1, 0): 'sour'}  # (row from top, col)
F[51405] = ''.join(hrect(gx + c * i + 2, gy + c * k + 2, c - 4, c - 4, 'hp' if v == 'sweet' else 'hb') + text(gx + c * i + c / 2, gy + c * k + c / 2 + 5, v, anchor='middle', size=13) for (k, i), v in lab.items()) \
    + rect(gx, gy, 2 * c, 2 * c) + line(gx + c, gy - 6, gx + c, gy + 2 * c + 6, 'shl') + line(gx + c, gy - 6, gx + c, gy + 2 * c + 6) \
    + line(gx - 6, gy + c, gx + 2 * c + 6, gy + c, 'shl') + line(gx - 6, gy + c, gx + 2 * c + 6, gy + c) \
    + text(gx + c / 2, 162, '50/50', anchor='middle', size=13) + text(gx + 1.5 * c, 162, '50/50', anchor='middle', size=13) \
    + text(gx - 10, gy + c / 2 + 5, '50/50', anchor='end', size=13) + text(gx - 10, gy + 1.5 * c + 5, '50/50', anchor='end', size=13) \
    + text(gx + 2 * c + 8, gy + 2 * c + 4, 'yellow', size=12) + text(gx + 2 * c + 8, gy + 10, 'soft', size=12)
X, Y = lin(0, 4.8, 28, 240), lin(0, 26, 150, 22)
F[51406] = axes(xl='colour') + text(34, 22, '°Brix', size=13) \
    + line(X(.5), Y(11), X(2.5), Y(11), 'shl') + line(X(2.5), Y(21), X(4.5), Y(21), 'shl') \
    + line(X(.5), Y(11), X(2.5), Y(11)) + line(X(2.5), Y(11), X(2.5), Y(21), 'dash') + line(X(2.5), Y(21), X(4.5), Y(21)) \
    + ''.join(dot(X(a), Y(b), 3.5) for a, b in [(1, 10), (2, 12), (3, 20), (4, 22)]) \
    + text(X(.5) - 4, Y(11) + 5, '11', anchor='end', size=13) + text(X(4.5) + 4, Y(21) + 5, '21', size=13) \
    + line(X(2.5), 150, X(2.5), 144) + text(X(2.5), 166, '2.5', anchor='middle', size=13)

# ---- topic 15: bagging and forests
X, Y = lin(-6, 6, 28, 240), lin(0, 1.1, 150, 25)
pdf = lambda s: (lambda x: math.exp(-0.5 * (x / s) ** 2) / (s * math.sqrt(2 * math.pi)))
F[51501] = axes(xl='prediction') + area(pdf(2), -6, 6, X, Y, 0, 'hb') + curve(pdf(2), -6, 6, X, Y) + area(pdf(.4), -2, 2, X, Y, 0, 'hp') + curve(pdf(.4), -2, 2, X, Y) \
    + line(X(0), 150, X(0), 24, 'dash') + text(X(0), 166, 'h̄', anchor='middle') \
    + text(X(.6), Y(.85), 'average of 25', size=13) + text(X(2.4), Y(.23), 'one tree', size=13)
def basket(x, y, w, letters, hi=()):
    s = rect(x, y, w, 30)
    sp = w / len(letters)
    for i, L in enumerate(letters):
        cx = x + sp * (i + .5)
        s += circle(cx, y + 15, 7.5, 'hp' if i in hi else 'hl') + circle(cx, y + 15, 7.5, 'thin') + text(cx, y + 19.5, L, anchor='middle', size=12)
    return s
F[51502] = basket(65, 18, 130, 'ABCDE') + basket(12, 112, 74, 'BDBAE', hi=(0, 2)) + basket(93, 112, 74, 'AACED') + basket(174, 112, 74, 'CDEBE') \
    + arrow(105, 52, 55, 106) + arrow(130, 52, 130, 106) + arrow(155, 52, 205, 106) + text(49, 162, 'C left out', anchor='middle', size=12)
X, Y = lin(0, 20, 28, 240), lin(0, 0.45, 150, 25)
lo = lambda n: (1 - 1 / n) ** n
F[51503] = axes(xl='n') + line(X(0), Y(1 / math.e), X(20), Y(1 / math.e), 'dash') + hl2(lo, 1, 20, X, Y, 'shl') \
    + text(240, Y(1 / math.e) - 7, '1/e ≈ 0.368', anchor='end', size=13) \
    + ''.join(dot(X(n), Y(lo(n))) for n in (5, 10)) + text(X(5) + 4, Y(lo(5)) + 18, '0.328', size=12) + text(X(10), Y(lo(10)) + 18, '0.349', size=12) \
    + text(X(5), 166, '5', anchor='middle', size=12) + text(X(10), 166, '10', anchor='middle', size=12)
bags = [{1, 2}, {2, 3}, {1, 3}, {1, 2}]
gx, gy, cw, ch = 70, 42, 42, 32
F[51504] = ''.join(text(gx + cw * (b + .5), gy - 8, f'bag {b + 1}', anchor='middle', size=12) for b in range(4)) \
    + ''.join(text(gx - 6, gy + ch * (m + .5) + 4, f'mango {m + 1}', anchor='end', size=12) for m in range(3)) \
    + ''.join(rect(gx + cw * b, gy + ch * m, cw, ch, 'thin') for b in range(4) for m in range(3)) + rect(gx, gy, 4 * cw, 3 * ch) \
    + ''.join(tick(gx + cw * (b + .5), gy + ch * (m + .5)) if m + 1 in bags[b] else circle(gx + cw * (b + .5), gy + ch * (m + .5), 11, 'shp')
              for b in range(4) for m in range(3)) \
    + text(gx + 2 * cw, 162, 'circled: out of bag', anchor='middle', size=12)
def mini(cx, feat, hi=False):
    s = line(cx, 62, cx - 24, 100, 'thin') + line(cx, 62, cx + 24, 100, 'thin') \
        + ''.join(line(x, 100, x + d, 134, 'thin') for x in (cx - 24, cx + 24) for d in (-12, 12)) \
        + box(cx, 52, feat, 'hl') + circle(cx - 24, 100, 7, 'hb') + circle(cx + 24, 100, 7, 'hb') \
        + ''.join(dot(x + d, 136, 3) for x in (cx - 24, cx + 24) for d in (-12, 12))
    if hi: s += path([(cx + 31 * math.cos(a * math.pi / 18), 52 + 16 * math.sin(a * math.pi / 18)) for a in range(37)], 'shp', wobble=0.3)
    return s
F[51505] = mini(46, 'colour', True) + mini(130, 'size') + mini(214, 'smell') + text(130, 166, '4 of 16 features per split', anchor='middle', size=12)

# ---- topic 16: boosting
X = lin(.5, 5.5, 52, 242)
def band(y, h, segs):
    return ''.join(hrect(X(a), y, X(b) - X(a), h, 'hp' if s == 'sweet' else 'hb') for a, b, s in segs) + rect(X(.5), y, X(5.5) - X(.5), h, 'thin')
F[51601] = band(22, 14, [(.5, 2.5, 'sweet'), (2.5, 5.5, 'sour')]) + line(X(2.5), 18, X(2.5), 40) \
    + band(44, 14, [(.5, 4.5, 'sour'), (4.5, 5.5, 'sweet')]) + line(X(4.5), 40, X(4.5), 62) \
    + band(66, 14, [(.5, 5.5, 'sweet')]) \
    + text(46, 34, 'h₁', anchor='end', size=13) + text(46, 56, 'h₂', anchor='end', size=13) + text(46, 78, '½h₃', anchor='end', size=13) \
    + arrow(X(.5), 100, 248, 100) + ''.join(dot(X(v), 100, 3.2) + text(X(v), 118, str(v), anchor='middle', size=12) for v in range(1, 6)) \
    + band(128, 22, [(.5, 2.5, 'sweet'), (2.5, 4.5, 'sour'), (4.5, 5.5, 'sweet')]) + text(46, 144, 'sum', anchor='end', size=13) \
    + text(X(1.5), 144, 'sweet', anchor='middle', size=13) + text(X(3.5), 144, 'sour', anchor='middle', size=13) + text(X(5), 144, 'sweet', anchor='middle', size=12)
def arrows(x0, vals, cls):
    s = line(x0 - 14, 96, x0 + 64, 96, 'thin')
    for i, v in enumerate(vals):
        x = x0 + 25 * i
        s += line(x, 96, x, 96 - 20 * v, cls) + arrow(x, 96, x, 96 - 20 * v) \
            + text(x, 96 - 20 * v - 6 if v > 0 else 96 - 20 * v + 16, ('−' if v < 0 else '') + str(abs(v)), anchor='middle', size=12)
    return s
F[51602] = arrows(42, [2, -1, 3], 'shl') + arrows(160, [1, -1, 1], 'shb') \
    + text(67, 148, '−r', anchor='middle', size=14) + text(185, 148, 'hₐ', anchor='middle', size=14) \
    + text(126, 100, '≈', anchor='middle', size=18) + text(130, 168, 'same signs', anchor='middle', size=12)
X, Y = lin(0, 5, 28, 240), lin(0, 13, 150, 22)
F[51603] = axes(xl='colour') + text(34, 22, '°Brix', size=13) + line(X(.4), Y(7), X(4.6), Y(7)) + text(X(4.6) + 4, Y(7) + 5, '7', size=13) \
    + ''.join(line(X(a), Y(b), X(a), Y(7), 'shp' if b < 7 else 'shb') + line(X(a), Y(b), X(a), Y(7), 'thin') + dot(X(a), Y(b), 3.5)
              + text(X(a) + 7, (Y(b) + Y(7)) / 2 + 5, f'{"+" if b > 7 else "−"}{abs(b - 7)}', size=12) for a, b in [(1, 3), (2, 5), (3, 9), (4, 11)])
ws = [0.067, 0.067, 0.183, 0.498, 0.183]
xs = [30, 62, 105, 160, 218]
F[51604] = ''.join(circle(x, 88, 40 * math.sqrt(w), 'hp' if i == 3 else 'hl') + circle(x, 88, 40 * math.sqrt(w), 'thin')
                   + text(x, 40, str(i + 1), anchor='middle', size=14) + text(x, 140, f'{w:.2f}', anchor='middle', size=12) for i, (x, w) in enumerate(zip(xs, ws))) \
    + text(130, 166, 'margins 1, 1, 0, −1, 0', anchor='middle', size=12)
def pan(cx, y):
    return line(cx, 58, cx - 34, y) + line(cx, 58, cx + 34, y) + curve(lambda t: y + 8 * (1 - t * t), -1, 1, lambda t: cx + 34 * t, lambda v: v, 'ink', 20)
F[51605] = line(46, 58, 214, 58) + line(130, 58, 130, 150) + line(104, 150, 156, 150) + path([(122, 70), (130, 56), (138, 70)], 'ink') \
    + pan(60, 118) + pan(200, 118) + ''.join(hrect(37 + 12 * i, 106, 10, 12, 'hb') + rect(37 + 12 * i, 106, 10, 12, 'thin') for i in range(4)) \
    + hrect(188, 94, 24, 24, 'hp') + rect(188, 94, 24, 24, 'thin') \
    + text(60, 46, 'correct', anchor='middle', size=13) + text(200, 46, 'wrong', anchor='middle', size=13) \
    + text(60, 146, '4 × 0.125', anchor='middle', size=13) + text(200, 146, '0.5', anchor='middle', size=13) + text(130, 26, 'level: both 0.5', anchor='middle', size=12)
X, Y = lin(0, 300, 40, 240), lin(-1, 2.2, 150, 22)
bnd = lambda T: math.log10(100 * 0.96 ** (T / 2))
Tstar = 2 * math.log(100) / -math.log(0.96)
F[51606] = axes(x0=40, xl='T') + line(X(0), Y(0), X(300), Y(0), 'dash') + hl2(bnd, 0, 300, X, Y, 'shl') \
    + ''.join(line(36, Y(v), 44, Y(v)) + text(32, Y(v) + 4, s, anchor='end', size=12) for v, s in [(2, '100'), (1, '10'), (0, '1'), (-1, '0.1')]) \
    + line(X(Tstar), Y(0), X(Tstar), 150, 'thin') + dot(X(Tstar), Y(0)) + text(X(Tstar), 166, '226', anchor='middle', size=13) \
    + text(X(150), Y(bnd(150)) - 12, '100 · 0.96^(T/2)', size=12)

# ---- topic 17: neural networks and transformers
F[51701] = ''.join(line(72, yi, 118, yh, 'thin') for yi in (55, 125) for yh in (55, 125)) \
    + line(162, 55, 206, 88, 'shp') + line(162, 55, 206, 88) + line(162, 125, 206, 92, 'shb') + line(162, 125, 206, 92) \
    + circle(60, 55, 12, 'hl') + circle(60, 55, 12, 'thin') + circle(60, 125, 12, 'hl') + circle(60, 125, 12, 'thin') \
    + text(42, 60, '“not”', anchor='end', size=13) + text(42, 130, '“good”', anchor='end', size=13) \
    + box(140, 55, 'ReLU', 'hb', 12, 44) + box(140, 125, 'ReLU', 'hb', 12, 44) + circle(218, 90, 13, 'hp') + circle(218, 90, 13, 'thin') \
    + text(218, 95, 'h', cls='m', anchor='middle') + text(188, 62, '1', anchor='middle', size=13) + text(190, 128, '−2', anchor='middle', size=13) \
    + text(140, 30, 'x₁ + x₂', anchor='middle', size=12) + text(140, 157, 'x₁ + x₂ − 1', anchor='middle', size=12)
xs = [24, 78, 132, 186, 234]
labs = ['x', 'a₁', 'z₁', 'a₂', 'loss']
F[51702] = ''.join(box(x, 90, L, 'hl' if i < 4 else 'hp', 14, 30 if i < 4 else 36) for i, (x, L) in enumerate(zip(xs, labs))) \
    + ''.join(arrow(xs[i] + 17, 66, xs[i + 1] - 17, 66) for i in range(4)) \
    + ''.join(line(xs[i + 1] - 17, 116, xs[i] + 17, 116, 'shb') + arrow(xs[i + 1] - 17, 116, xs[i] + 17, 116, 'ink') for i in range(1, 4)) \
    + ''.join(text((xs[i] + xs[i + 1]) / 2, 56, t, anchor='middle', size=12) for i, t in enumerate(['·w₁', 'ReLU', '·w₂', ''])) \
    + text((xs[3] + xs[4]) / 2, 136, 'δ₂', anchor='middle', size=13) + text((xs[2] + xs[3]) / 2, 136, '·w₂', anchor='middle', size=12) \
    + text((xs[1] + xs[2]) / 2, 136, 'δ₁', anchor='middle', size=13) \
    + text(130, 28, 'forward', anchor='middle', size=13) + text(130, 164, 'backward', anchor='middle', size=13)
toks = ['the', 'food', 'was', 'great', 'today']
tx = [17 + 21 + 46 * i for i in range(5)]
F[51703] = ''.join(box(x, 107, t, 'hp' if t == 'great' else 'hl', 13, 42) for x, t in zip(tx, toks)) \
    + rect(tx[1] - 24, 91, 138, 34, 'dash') + rect(tx[2] - 25, 89, 140, 38, 'shl') + rect(tx[2] - 25, 89, 140, 38, 'thin') \
    + ''.join(text(x, 82, w, anchor='middle', size=12) for x, w in zip(tx[2:], ['−1', '2', '−1'])) \
    + ''.join(text(x, 144, s, anchor='middle', size=12) for x, s in zip(tx, '00030')) \
    + ''.join(box(x, 40, v, 'hp' if v == '6' else 'hb', 13, 26) for x, v in zip(tx[1:4], '006')) + text(tx[0], 44, 'map', anchor='middle', size=12) \
    + arrow(tx[3], 72, tx[3], 54) + arrow(70, 160, 130, 160) + text(138, 164, 'slide', size=12)
F[51704] = text(20, 100, 'x', cls='m', size=16) + arrow(32, 95, 88, 95) + hrect(90, 75, 60, 40, 'hl') + rect(90, 75, 60, 40) + text(120, 101, 'f', cls='m', anchor='middle', size=18) \
    + arrow(152, 95, 184, 95) + circle(195, 95, 11) + plus(195, 95, 6) + path([(50, 95), (50, 38), (195, 38)], 'shb') + path([(50, 95), (50, 38), (195, 38)]) + arrow(195, 38, 195, 82) \
    + text(122, 30, 'skip', anchor='middle', size=13) + arrow(206, 95, 245, 95) + text(225, 125, 'x + f(x)', anchor='middle', size=12)
def tokvec(cx, word, e, p, k):
    o = (cx - 28, 142); s = 56
    tip = (o[0] + s * e[0], o[1] - s * e[1]); end = (tip[0] + s * p[0], tip[1] - s * p[1])
    out = box(cx, 32, word, 'hl', 13, 46) + dot(*o, 2.2) + line(*o, *tip, 'shb') + arrow(*o, *tip)
    out += (line(*tip, *end, 'shp') + arrow(*tip, *end)) if p != (0, 0) else dot(*tip, 3.5)
    return out + text(cx, 166, f'+ 𝐩{k}', anchor='middle', size=12)
F[51705] = tokvec(46, 'dogs', (1, 0), (0, 0), '₁') + tokvec(130, 'chase', (0, 1), (.5, 0), '₂') + tokvec(214, 'cats', (1, 1), (0, .5), '₃') \
    + line(88, 22, 88, 150, 'dash') + line(172, 22, 172, 150, 'dash')
F[51706] = box(50, 112, 'cats', 'hl', 14, 56) + box(125, 112, 'chase', 'hl', 14, 56) + box(205, 112, 'mice', 'hp', 14, 56) \
    + bez([(50, 99), (125, 22), (192, 99)]) + bez([(125, 125), (160, 172), (195, 125)]) \
    + bez([(210, 99), (200, 40), (250, 40), (230, 99)], 'shp', head=False) + bez([(210, 99), (200, 40), (250, 40), (230, 99)]) \
    + text(122, 52, '0.25', anchor='middle', size=13) + text(118, 160, '0.25', anchor='middle', size=13) + text(226, 40, '0.50', anchor='middle', size=13)
X, Y = lin(0, 1, 0, 1), lin(0, .6, 150, 28)
ps = [('mat', .549), ('sofa', .247), ('floor', .122), ('moon', .082)]
F[51707] = line(26, 150, 240, 150) + ''.join(hrect(34 + 50 * i, Y(v), 36, 150 - Y(v), 'hp' if i < 2 else 'hb') + rect(34 + 50 * i, Y(v), 36, 150 - Y(v), 'thin')
                                              + text(52 + 50 * i, Y(v) - 5, f'{v:.2f}', anchor='middle', size=12) + text(52 + 50 * i, 166, w, anchor='middle', size=13) for i, (w, v) in enumerate(ps)) \
    + line(127, 40, 127, 156, 'dash') + text(133, 56, 'top-p 0.75', size=12) + text(246, 24, 'the cat sat on the …', anchor='end', size=12)

write_js(os.path.join(os.path.dirname(__file__), '..', 'figs_ml_c.js'), 'figs_ml_c', F)
print(len(F), 'figures')
