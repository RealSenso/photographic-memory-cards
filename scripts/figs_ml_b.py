"""Sticker drawings for ML notebook topics 7-12 -> figs_ml_b.js"""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from figs_lib import *

F = {}
def lin(a0, a1, b0, b1):
    return lambda v: b0 + (v - a0) * (b1 - b0) / (a1 - a0)
def gauss(m, s):
    return lambda x: math.exp(-0.5 * ((x - m) / s) ** 2)
def ell(cx, cy, a, b, rot=0.0, cls='ink', n=48):
    c, s = math.cos(rot), math.sin(rot)
    pts = [(cx + a * math.cos(t) * c - b * math.sin(t) * s, cy + a * math.cos(t) * s + b * math.sin(t) * c)
           for t in (2 * math.pi * i / n for i in range(n + 1))]
    return path(pts, cls, wobble=0.35)
def poly(pts, cls='ink'):
    return path(pts, cls, wobble=0.25)
def hl(fn, x0, x1, X, Y, hc, cls='ink'):
    """a computed curve drawn with a highlighter stroke under the ink"""
    return curve(fn, x0, x1, X, Y, hc) + curve(fn, x0, x1, X, Y, cls)

# ---- topic 7: optimisation
X, Y = lin(0.2, 1.55, 38, 235), lin(0, 5.4, 150, 22)
q4 = lambda w: w ** 4
F[50701] = axes(xl='w') + curve(q4, 0.2, 1.52, X, Y) \
    + curve(lambda w: 1 + 4 * (w - 1), 0.78, 1.5, X, Y, 'dash') \
    + hl(lambda w: 1 + 4 * (w - 1) + 6 * (w - 1) ** 2, 0.42, 1.43, X, Y, 'shb', 'thin') \
    + dot(X(1), Y(1), 3.5) + line(X(1), 150, X(1), Y(1), 'thin') + text(X(1), 166, 'w = 1', anchor='middle', size=13) \
    + text(X(1.5) - 2, Y(5.06) + 2, 'w⁴', anchor='end', size=14) + text(X(1.22) + 6, Y(1.6) + 8, 'tangent', size=12) \
    + text(X(0.45) - 4, Y(1.7) - 6, 'parabola', size=12)

X, Y = lin(-0.3, 6.3, 34, 240), lin(0, 10, 150, 22)
sq3 = lambda w: (w - 3) ** 2
ws = [0, 1.5, 2.25, 2.625, 2.8125]
F[50702] = axes(xl='w') + hl(sq3, -0.25, 6.25, X, Y, 'shl') \
    + ''.join(arrow(X(a), Y(sq3(a)) - 4, X(b) - 1, Y(sq3(b)) - 5, 'thin', 5) for a, b in zip(ws, ws[1:3])) \
    + ''.join(dot(X(w), Y(sq3(w)), 3.4 - 0.4 * i) for i, w in enumerate(ws)) \
    + text(X(0) + 8, Y(9) + 4, '9', size=13) + text(X(1.5) + 9, Y(2.25) - 2, '2.25', size=12) \
    + ''.join(line(X(w), 146, X(w), 154, 'ink', 1) for w in ws[:3]) \
    + text(X(0), 166, '0', anchor='middle', size=12) + text(X(1.5), 166, '1.5', anchor='middle', size=12) + text(X(2.25) + 4, 166, '2.25', anchor='start', size=12) \
    + text(240, 40, 'α = 0.25', anchor='end', size=14)

def panel703(ox, ws, label, sub):
    X, Y = lin(-2.4, 2.4, ox, ox + 74), lin(0, 5.8, 132, 36)
    pts = [(X(w), Y(w * w)) for w in ws]
    s = curve(lambda w: w * w, -2.4, 2.4, X, Y) + poly(pts, 'shp') + poly(pts, 'thin') + ''.join(dot(x, y, 2.6) for x, y in pts)
    return s + text(ox + 37, 152, label, anchor='middle', size=13) + text(ox + 37, 168, sub, anchor='middle', size=12)
X3 = lin(-2.4, 2.4, 172, 246)
F[50703] = panel703(10, [1, 0.8, 0.64, 0.512], 'α = 0.1', 'creeps') + panel703(92, [1, 0], 'α = 0.5', 'one jump') \
    + panel703(174, [1, -2], 'α = 1.5', 'blows up') + arrow(X3(-2), lin(0, 5.8, 132, 36)(4), 244, 22, 'thin', 6)

zz = [(36, 80), (52, 112), (70, 78), (88, 109), (106, 82), (122, 102), (136, 87), (146, 96), (150, 92)]
F[50704] = ell(150, 92, 100, 34, 0, 'thin') + ell(150, 92, 68, 23, 0, 'thin') + ell(150, 92, 36, 12, 0, 'thin') + dot(150, 92, 2.4) \
    + poly(zz, 'shp') + poly(zz, 'ink') + arrow(36, 80, 147, 92, 'shb', 9) + line(36, 80, 147, 92, 'ink') + dot(36, 80, 3.4) \
    + hrect(40, 150, 18, 10, 'hp') + text(62, 160, 'plain', size=13) + hrect(140, 150, 18, 10, 'hb') + text(162, 160, 'Adagrad', size=13) \
    + text(20, 40, 'long, narrow valley', size=13)

X, Y = lin(0.25, 1.85, 38, 235), lin(0.95, 1.75, 150, 25)
nl = lambda w: w - math.log(w)
qm = lambda w: nl(0.5) - (w - 0.5) + 2 * (w - 0.5) ** 2
F[50705] = axes(xl='w') + curve(nl, 0.28, 1.83, X, Y) + hl(qm, 0.27, 1.12, X, Y, 'shb', 'thin') \
    + dot(X(.5), Y(nl(.5)), 3.4) + dot(X(.75), Y(qm(.75)), 3.4) + arrow(X(.5) + 3, Y(nl(.5)) + 3, X(.75) - 4, Y(qm(.75)) - 2, 'ink', 6) \
    + line(X(.5), 146, X(.5), 154, 'ink', 1) + line(X(.75), 146, X(.75), 154, 'ink', 1) \
    + text(X(.5), 167, '0.5', anchor='middle', size=12) + text(X(.75), 167, '0.75', anchor='middle', size=12) \
    + text(X(1.8), Y(nl(1.8)) - 8, 'w − ln w', anchor='end', size=13) + text(X(1.12) + 4, Y(qm(1.12)) + 4, 'model', size=12)

# ---- topic 8: linear regression
X, Y = lin(0, 5, 38, 235), lin(3, 17, 150, 22)
noise = [(0.4, 1.1), (0.8, -1.2), (1.3, 0.6), (1.7, -0.5), (2.2, 1.3), (2.6, -0.9), (3.4, 0.4), (3.8, -1.4), (4.3, 0.9), (4.7, -0.3)]
bell = gauss(11, 1)
F[50801] = axes(xl='x', yl='y') + hl(lambda x: 2 * x + 5, 0.1, 4.9, X, Y, 'shl') \
    + ''.join(dot(X(x), Y(2 * x + 5 + e), 2.6) for x, e in noise) \
    + line(X(3), Y(7.6), X(3), Y(14.4), 'thin') \
    + path([(X(3), Y(7.6))] + [(X(3) + 34 * bell(7.6 + 6.8 * i / 40), Y(7.6 + 6.8 * i / 40)) for i in range(41)] + [(X(3), Y(14.4))], 'hb', close=True, wobble=0.15) \
    + poly([(X(3) + 34 * bell(7.6 + 6.8 * i / 40), Y(7.6 + 6.8 * i / 40)) for i in range(41)], 'ink') \
    + line(X(3), 146, X(3), 154, 'ink', 1) + text(X(3), 167, '3', anchor='middle', size=12) \
    + text(X(3) + 38, Y(11) + 5, '11', size=13) + text(X(1.6), Y(2 * 1.6 + 5) - 30, 'y = 2x + 5', anchor='middle', size=13)

X, Y = lin(0, 3.6, 38, 235), lin(0, 3.6, 150, 25)
D3 = [(1, 1), (2, 3), (3, 2)]
F[50802] = axes(xl='x', yl='y') + curve(lambda x: x, 0, 3.5, X, Y) \
    + ''.join(line(X(x), Y(y), X(x), Y(x), 'shp', 1) + line(X(x), Y(y), X(x), Y(x), 'dash', 1) for x, y in D3 if x != 1) \
    + ''.join(dot(X(x), Y(y), 3.4) for x, y in D3) \
    + text(X(2) + 6, Y(2.5) + 4, '1', size=13) + text(X(3) - 7, Y(2.5) + 4, '1', anchor='end', size=13) + text(X(1) + 6, Y(1) + 14, '0', size=13) \
    + text(X(3.5), Y(3.5) + 18, 'w = 1', anchor='end', size=13) + text(X(0.15), 30, 'Σ squares = 2', size=13)

def grid(x, y, rows, cols, vals, fill, c=24):
    s = hrect(x, y, cols * c, rows * c, fill) + rect(x, y, cols * c, rows * c)
    s += ''.join(line(x + c * k, y, x + c * k, y + rows * c, 'thin', 1) for k in range(1, cols))
    s += ''.join(line(x, y + c * k, x + cols * c, y + c * k, 'thin', 1) for k in range(1, rows))
    return s + ''.join(text(x + c * (k + .5), y + c * (r + .5) + 5, str(vals[r][k]), anchor='middle', size=13) for r in range(rows) for k in range(cols))
F[50803] = grid(12, 66, 2, 3, [[1, 2, 3], [1, 1, 1]], 'hl') \
    + text(94, 96, '×', anchor='middle', size=16) + grid(106, 54, 3, 2, [[1, 1], [2, 1], [3, 1]], 'hb') \
    + text(168, 96, '=', anchor='middle', size=16) + grid(182, 66, 2, 2, [[14, 6], [6, 3]], 'hp', 28) \
    + text(48, 56, 'X', anchor='middle', size=15) + text(130, 44, 'Xᵀ', anchor='middle', size=15) + text(210, 56, 'XXᵀ', anchor='middle', size=15) \
    + text(48, 140, 'd × n', anchor='middle', size=13) + text(130, 150, 'n × d', anchor='middle', size=13) + text(210, 140, 'd × d', anchor='middle', size=13)

X, Y = lin(-1.3, 1.9, 30, 238), lin(0, 1.15, 150, 38)
pri, lik = gauss(0, 0.5), gauss(13 / 14, 1 / math.sqrt(14))
F[50804] = arrow(22, 150, 246, 150) + area(pri, -1.3, 1.6, X, Y, 0, 'hb') + curve(pri, -1.3, 1.6, X, Y) \
    + area(lik, 0.1, 1.85, X, Y, 0, 'hp') + curve(lik, 0.1, 1.85, X, Y) \
    + line(X(13 / 18), 150, X(13 / 18), 34, 'dash') + dot(X(13 / 18), 150, 3.6) + text(X(13 / 18), 27, 'MAP 0.722', anchor='middle', size=13) \
    + line(X(0), 146, X(0), 154, 'ink', 1) + text(X(0), 167, '0', anchor='middle', size=12) \
    + line(X(13 / 14), 146, X(13 / 14), 154, 'ink', 1) + text(X(13 / 14) - 3, 167, 'OLS 0.929', size=12) \
    + text(X(-0.55), 70, 'prior', anchor='end', size=13) + text(X(1.37), 92, 'likelihood', size=12)

X, Y = lin(0, 3.6, 38, 235), lin(0, 3.6, 150, 25)
F[50805] = axes(xl='x', yl='y') + hl(lambda x: 13 / 14 * x, 0, 3.4, X, Y, 'shp') + hl(lambda x: 13 / 18 * x, 0, 3.4, X, Y, 'shb') \
    + ''.join(dot(X(x), Y(y), 3.4) for x, y in D3) \
    + text(X(3.4) + 2, Y(13 / 14 * 3.4) - 6, 'OLS', anchor='end', size=13) + text(X(3.4) + 6, Y(13 / 18 * 3.4) + 22, 'ridge', anchor='end', size=13) \
    + text(X(0.15), 32, 'ridge is flatter', size=13)

# ---- topic 9: SVM
P = lambda a, b: (25 + (a + 0.6) * 40, 165 - (b + 1.2) * 40)
foot, pt = P(1.56, 0.08), P(3, 2)
u, nv = (0.8, 0.6), (0.6, -0.8)
corner = [(foot[0] + 8 * u[0], foot[1] + 8 * u[1]), (foot[0] + 8 * u[0] + 8 * nv[0], foot[1] + 8 * u[1] + 8 * nv[1]), (foot[0] + 8 * nv[0], foot[1] + 8 * nv[1])]
w0 = P(0.2, 1.1)
F[50901] = line(*P(-0.3, 1.475), *P(3.1, -1.075)) + line(*foot, *pt, 'shl', 1) + line(*foot, *pt, 'dash', 1) + poly(corner, 'thin') \
    + dot(*pt, 3.6) + dot(*foot, 3) + arrow(*w0, w0[0] + 24, w0[1] - 32, 'ink') \
    + text(w0[0] + 26, w0[1] - 34, '𝐰', size=16) + text(pt[0] + 7, pt[1] - 2, '𝐱', size=16) + text(foot[0] - 6, foot[1] + 20, '𝐱ᴾ', anchor='end', size=15) \
    + text(147, 84, 'd = 2.4', size=13) + text(250, 150, '3x₁ + 4x₂ = 5', anchor='end', size=12)

S = lambda a, b: (50 + 26 * a, 155 - 26 * b)
def diag(c, a0, a1, cls):
    return line(*S(a0, c - a0), *S(a1, c - a1), cls)
negs, poss = [(1, 1), (0, 2), (0.3, 0.6), (-0.4, 1.2)], [(3, 2), (4, 4), (4.5, 2.8), (3.6, 4.6)]
m0, m1 = S(1.75, 1.75), S(2.5, 2.5)
F[50902] = diag(2, -0.9, 2.5, 'dash') + diag(5, 0.2, 5.5, 'dash') + diag(3.5, -0.9, 4, 'ink') \
    + ''.join(circle(*S(a, b), 9, 'shl') for a, b in [(1, 1), (0, 2), (3, 2)]) \
    + ''.join(minus(*S(a, b)) for a, b in negs) + ''.join(plus(*S(a, b)) for a, b in poss) \
    + darrow(*m0, *m1, 'ink') + text(14, 28, 'margin 0.707 → 1.06', size=12)

X = lin(-0.5, 4.5, 20, 240)
F[50903] = hrect(X(1), 64, X(3) - X(1), 82, 'hl') + line(X(2), 64, X(2), 146) + line(X(1), 64, X(1), 146, 'dash') + line(X(3), 64, X(3), 146, 'dash') \
    + ''.join(minus(X(v), 112) for v in (0, 1)) + ''.join(plus(X(v), 112) for v in (3, 4)) \
    + darrow(X(1) + 2, 50, X(3) - 2, 50, 'ink') + text(X(2), 38, '2/‖𝐰‖ = 2', anchor='middle', size=14) \
    + text(X(1), 164, '−1', anchor='middle', size=13) + text(X(2), 164, '0', anchor='middle', size=13) + text(X(3), 164, '+1', anchor='middle', size=13)

X, Y = lin(-0.6, 4.6, 22, 238), lin(0, 4, 150, 30)
negs4, poss4 = [(0, 2), (1, 2.4), (0.4, 3.4), (-0.2, 1)], [(3, 1.4), (4, 2.2), (3.6, 3.3), (4.3, 0.8)]
F[50904] = line(X(2), 30, X(2), 150) + line(X(1), 30, X(1), 150, 'dash') + line(X(3), 30, X(3), 150, 'dash') \
    + circle(X(1), Y(2.4), 10, 'shp') + circle(X(3), Y(1.4), 10, 'shp') \
    + ''.join(minus(X(a), Y(b)) for a, b in negs4) + ''.join(plus(X(a), Y(b)) for a, b in poss4) \
    + text(X(2), 168, 'support vectors', anchor='middle', size=13) + arrow(X(1.5), 158, X(1) + 3, Y(2.4) + 11, 'thin', 6) \
    + arrow(X(2.5), 158, X(3) - 2, Y(1.4) + 11, 'thin', 6)

X = lin(-0.5, 4.5, 20, 240)
F[50905] = hrect(X(1), 36, X(3) - X(1), 112, 'hl') + line(X(2), 36, X(2), 148) + line(X(1), 36, X(1), 148, 'dash') + line(X(3), 36, X(3), 148, 'dash') \
    + ''.join(minus(X(v), 92) for v in (0, 1)) + ''.join(plus(X(v), 92) for v in (3, 4)) \
    + plus(X(2.4), 62) + arrow(X(2.4) + 6, 62, X(3) - 1, 62, 'ink', 5) + text(X(3) + 6, 58, 'ξ = 0.6', size=13) \
    + minus(X(2.5), 124) + arrow(X(2.5) - 7, 124, X(1) + 1, 124, 'ink', 5) + text(X(1.5), 142, 'ξ = 1.5', anchor='middle', size=13) \
    + text(X(1), 166, '−1', anchor='middle', size=12) + text(X(3), 166, '+1', anchor='middle', size=12)

X, Y = lin(-2.2, 3.2, 30, 240), lin(0, 3.4, 150, 25)
hinge = lambda z: max(0.0, 1 - z)
F[50906] = arrow(22, 150, 246, 150) + arrow(X(0), 158, X(0), 18) + text(242, 166, 'margin z', anchor='end', size=13) \
    + curve(hinge, -2.1, 3.1, X, Y, 'shp', 120) + curve(hinge, -2.1, 3.1, X, Y, 'ink', 120) \
    + line(X(1), 145, X(1), 155, 'ink', 1) + text(X(1), 168, '1', anchor='middle', size=13) + text(X(0) - 5, 168, '0', anchor='end', size=12) \
    + text(X(-1.4) + 10, Y(2.4) - 2, '1 − z', size=13) + text(X(2.1), 138, 'zero', anchor='middle', size=12) + text(X(0) + 6, 28, 'loss', size=13)

def panel907(ox, lines, lab):
    X, Y = lin(-0.4, 4.4, ox + 4, ox + 110), lin(0, 4, 140, 30)
    a, m, b = lines
    s = hrect(X(a), 36, X(b) - X(a), 104, 'hl') + line(X(m), 36, X(m), 140) + line(X(a), 36, X(a), 140, 'dash') + line(X(b), 36, X(b), 140, 'dash')
    s += ''.join(minus(X(p), Y(q), 4) for p, q in [(0, 2.6), (1, 1.4), (2.8, 3)]) + ''.join(plus(X(p), Y(q), 4) for p, q in [(3, 1.2), (4, 2.4)])
    return s + text(ox + 57, 160, lab, anchor='middle', size=13)
F[50907] = panel907(12, (1, 2, 3), 'small C: wide') + panel907(136, (2.8, 2.9, 3.0), 'large C: thin') \
    + circle(lin(-0.4, 4.4, 140, 246)(2.8), lin(0, 4, 140, 30)(3), 6, 'thin') + text(lin(-0.4, 4.4, 140, 246)(2.8) - 8, 30, 'outlier', anchor='end', size=12)

# ---- topic 10: ERM
def pan(x, y, cls):
    pts = [(x - 32 + 64 * i / 16, y + 16 * math.sin(math.pi * i / 16)) for i in range(17)]
    return path(pts, cls, close=True, wobble=0.2) + path(pts, 'ink', close=True, wobble=0.3)
F[51001] = line(30, 66, 230, 66) + path([(130, 66), (114, 128), (146, 128)], 'hl', close=True) + path([(130, 66), (114, 128), (146, 128)], 'ink', close=True) \
    + line(100, 128, 160, 128) + dot(130, 66, 3.4) \
    + line(50, 66, 28, 104, 'thin') + line(50, 66, 72, 104, 'thin') + line(210, 66, 188, 104, 'thin') + line(210, 66, 232, 104, 'thin') \
    + pan(50, 104, 'hb') + pan(210, 104, 'hp') \
    + text(50, 148, 'average loss', anchor='middle', size=13) + text(210, 148, 'λ · r(𝐰)', anchor='middle', size=14) \
    + text(50, 166, 'fit', anchor='middle', size=12) + text(210, 166, 'simplicity', anchor='middle', size=12)

X, Y = lin(-1.45, 2.6, 30, 240), lin(0, 4.4, 150, 22)
F[51002] = axes(xl='z') + line(X(0), 145, X(0), 155, 'ink', 1) + text(X(0), 167, '0', anchor='middle', size=12) \
    + hl(lambda z: math.exp(-z), -1.45, 2.55, X, Y, 'shl') + hl(lambda z: max(0.0, 1 - z), -1.45, 2.55, X, Y, 'shp') \
    + hl(lambda z: math.log(1 + math.exp(-z)), -1.45, 2.55, X, Y, 'shb') \
    + line(X(-1.45), Y(1), X(0), Y(1), 'ink', 3) + line(X(0), Y(1), X(0), Y(0), 'dash', 2) + line(X(0), Y(0), X(2.55), Y(0), 'ink', 3) \
    + ''.join(hrect(162, 24 + 18 * i, 18, 9, c) + text(186, 33 + 18 * i, t, size=13) for i, (c, t) in enumerate([('hl', 'exp'), ('hp', 'hinge'), ('hb', 'log')])) \
    + line(162, 82, 180, 82, 'ink', 1) + text(186, 87, '0/1', size=13)

X, Y = lin(-3.1, 3.1, 20, 240), lin(0, 3.3, 152, 22)
hub = lambda z: 0.5 * z * z if abs(z) < 1 else abs(z) - 0.5
F[51003] = arrow(14, 152, 248, 152) + arrow(X(0), 160, X(0), 14) + text(246, 168, 'z', cls='m', anchor='end') \
    + curve(lambda z: z * z, -1.8, 1.8, X, Y) + curve(abs, -3.05, 3.05, X, Y, 'dash') + hl(hub, -3.05, 3.05, X, Y, 'shb', 'ink') \
    + text(X(1.8) + 4, Y(3.24) + 6, 'z²', size=14) + text(X(-3) - 2, Y(3) - 6, '|z|', size=14) + text(X(2.0), Y(0.9), 'Huber', size=13) \
    + line(X(1), 148, X(1), 156, 'ink', 1) + line(X(-1), 148, X(-1), 156, 'ink', 1) + text(X(1), 170, 'δ', cls='m', anchor='middle') + text(X(-1), 170, '−δ', cls='m', anchor='middle')

# 51004: rotated loss ellipse whose level set first meets the l1 diamond at its top corner
O, R = (80, 130), 34
K = (O[0], O[1] - R)
def qform(c, a, b, rot):
    cs, sn = math.cos(rot), math.sin(rot)
    def Q(p):
        dx, dy = p[0] - c[0], p[1] - c[1]
        return ((dx * cs + dy * sn) / a) ** 2 + ((-dx * sn + dy * cs) / b) ** 2
    return Q
def diamond_pts(n=400):
    vs = [(O[0] + R, O[1]), (O[0], O[1] - R), (O[0] - R, O[1]), (O[0], O[1] + R), (O[0] + R, O[1])]
    return [(vs[k][0] + (vs[k + 1][0] - vs[k][0]) * t / n, vs[k][1] + (vs[k + 1][1] - vs[k][1]) * t / n) for k in range(4) for t in range(n)]
def pick_ellipse():
    for c, rot, ratio in ((c, r * math.pi / 180, q) for c in [(150, 60), (156, 64), (145, 58), (160, 70)]
                          for r in range(-14, -40, -2) for q in (2.6, 3.0, 2.2)):
        if True:
            Q = qform(c, ratio, 1.0, rot)
            if min(diamond_pts(), key=Q) != K:
                continue
            s = math.sqrt(Q(K))
            a, b = ratio * s, s
            ext_x, ext_y = math.hypot(a * math.cos(rot), b * math.sin(rot)), math.hypot(a * math.sin(rot), b * math.cos(rot))
            if c[0] + ext_x < 248 and c[1] - ext_y > 12:
                return c, a, b, rot
    raise SystemExit('no ellipse fits for 51004')
c4, a4, b4, r4 = pick_ellipse()
dia = [(O[0] + R, O[1]), (O[0], O[1] - R), (O[0] - R, O[1]), (O[0], O[1] + R)]
F[51004] = arrow(30, O[1], 160, O[1], 'thin', 6) + arrow(O[0], 172, O[0], 22, 'thin', 6) \
    + path(dia, 'hp', close=True, wobble=0.2) + path(dia, 'ink', close=True) + circle(*O, R, 'dash') \
    + ''.join(ell(*c4, a4 * k, b4 * k, r4, 'shb' if k == 1 else 'thin') for k in (1, 0.62, 0.28)) + ell(*c4, a4, b4, r4, 'ink') + dot(*c4, 2.4) \
    + dot(*K, 3.8) + text(12, 30, 'w₁ = 0', size=13) + arrow(30, 36, K[0] - 4, K[1] - 4, 'thin', 6) \
    + text(O[0] + R + 4, O[1] + 26, 'ℓ1', size=14) + text(O[0] - R - 2, O[1] + 34, 'ℓ2', anchor='end', size=14) + text(c4[0] + 30, c4[1] + 8, 'loss', size=13)

# 51005: disk r(w) <= B and loss ellipses centred outside; first touch found numerically
O5, R5 = (80, 112), 42
c5, a5, b5, r5 = (180, 52), 1.7, 1.0, -0.3
Q5 = qform(c5, a5, b5, r5)
ring = [(O5[0] + R5 * math.cos(2 * math.pi * i / 720), O5[1] + R5 * math.sin(2 * math.pi * i / 720)) for i in range(720)]
T5 = min(ring, key=Q5)
s5 = math.sqrt(Q5(T5))
F[51005] = circle(*O5, R5, 'hb') + circle(*O5, R5, 'ink') + text(O5[0] - 4, O5[1] + 12, 'r(𝐰) ≤ B', anchor='middle', size=13) \
    + ''.join(ell(*c5, a5 * s5 * k, b5 * s5 * k, r5, 'thin') for k in (0.66, 0.33)) + ell(*c5, a5 * s5, b5 * s5, r5, 'shl') + ell(*c5, a5 * s5, b5 * s5, r5, 'ink') \
    + dot(*c5, 2.6) + text(c5[0], c5[1] - 8, 'loss min', anchor='middle', size=12) \
    + dot(*T5, 4) + circle(*T5, 8, 'thin') + text(150, 150, 'first touch', size=13) + arrow(170, 138, T5[0] + 7, T5[1] + 6, 'thin', 6)

L6 = [('squared', 46), ('log', 100), ('hinge', 154)]
R6 = [('none', 46), ('ℓ1', 100), ('ℓ2', 154)]
def box6(x, y, t, fill):
    return hrect(x, y - 13, 62, 26, fill) + rect(x, y - 13, 62, 26) + text(x + 31, y + 5, t, anchor='middle', size=13)
def arr6(y0, y1, lab, t, dx=0, dy=-5):
    x0, x1 = 80, 182
    return arrow(x0, y0, x1, y1, 'thin', 6) + text(x0 + (x1 - x0) * t + dx, y0 + (y1 - y0) * t + dy, lab, anchor='middle', size=12)
F[51006] = ''.join(box6(16, y, t, 'hb') for t, y in L6) + ''.join(box6(184, y, t, 'hl') for t, y in R6) \
    + text(47, 22, 'loss', anchor='middle', size=13) + text(215, 22, 'regularizer', anchor='middle', size=13) \
    + arr6(46, 46, 'OLS', 0.5) + arr6(46, 100, 'lasso', 0.45, 14, -2) + arr6(46, 154, 'ridge', 0.3, -16, 6) \
    + arr6(100, 154, 'LR', 0.3, 10, -3) + arr6(154, 154, 'SVM', 0.5, 0, -6)

# ---- topic 11: bias and variance
X, Y = lin(0, 6.2, 30, 240), lin(0, 3.3, 150, 22)
yb = lambda x: 1.5 + math.sin(x)
hs = [lambda x: 1.25 + 0.75 * math.sin(x - 0.35) + 0.06 * x, lambda x: 2.05 + 0.6 * math.sin(x + 0.45) - 0.03 * x,
      lambda x: 1.45 + 1.05 * math.sin(x - 0.1) + 0.02 * x]
hbar = lambda x: sum(h(x) for h in hs) / 3
F[51101] = axes(xl='x') + hl(yb, 0, 6.1, X, Y, 'shl') + ''.join(curve(h, 0, 6.1, X, Y, 'thin') for h in hs) + curve(hbar, 0, 6.1, X, Y, 'dash') \
    + text(X(1.57), Y(yb(1.57)) - 12, 'ȳ(x)', anchor='middle', size=14) + text(X(6.1) + 2, Y(hbar(6.1)) - 8, 'h̄', anchor='end', size=15) \
    + text(X(4.7), Y(0.25) + 2, 'three fits', anchor='middle', size=12)

def target(cx, cy):
    return circle(cx, cy, 44, 'thin') + circle(cx, cy, 29, 'thin') + circle(cx, cy, 14, 'hp') + circle(cx, cy, 14, 'thin') + dot(cx, cy, 1.6)
tight = [(22, -18), (26, -13), (19, -14), (24, -22), (29, -17), (21, -10)]
wide = [(-24, 12), (18, -27), (30, 16), (-10, -32), (5, 34), (-33, -8), (36, -2)]
F[51102] = target(68, 82) + target(192, 82) + ''.join(dot(68 + x, 82 + y, 3) for x, y in tight) + ''.join(dot(192 + x, 82 + y, 3) for x, y in wide) \
    + text(68, 150, 'bias', anchor='middle', size=14) + text(68, 166, 'tight, off centre', anchor='middle', size=12) \
    + text(192, 150, 'variance', anchor='middle', size=14) + text(192, 166, 'scattered round it', anchor='middle', size=12)

def strike(x0, x1, y):
    return line(x0, y - 1, x1, y - 9, 'ink', 2)
F[51103] = text(12, 30, '(h − y)² = (h − h̄)² + (h̄ − y)²', size=14) \
    + text(28, 58, '+ 2(h − h̄)(h̄ − y)', size=14) + strike(38, 150, 58) + hrect(158, 46, 66, 16, 'hp') + text(162, 58, 'mean zero', size=13) \
    + text(12, 104, '(h̄ − y)² = (h̄ − ȳ)² + (ȳ − y)²', size=14) \
    + text(28, 132, '+ 2(h̄ − ȳ)(ȳ − y)', size=14) + strike(38, 150, 132) + hrect(158, 120, 66, 16, 'hp') + text(162, 132, 'mean zero', size=13) \
    + arrow(195, 66, 195, 88, 'thin', 5) + text(130, 166, 'variance + bias² + noise', anchor='middle', size=13)

X, Y = lin(0, 10, 30, 240), lin(0, 1.6, 150, 22)
b2, var = lambda c: 1.25 * math.exp(-0.45 * c), lambda c: 0.012 * c * c
tot = lambda c: b2(c) + var(c)
cs = min((i / 100 for i in range(1001)), key=tot)
F[51104] = axes(xl='complexity', yl='') + hl(tot, 0.2, 9.7, X, Y, 'shl') + curve(b2, 0.2, 9.7, X, Y, 'thin') + curve(var, 0.2, 9.7, X, Y, 'dash') \
    + dot(X(cs), Y(tot(cs)), 3.8) + line(X(cs), 150, X(cs), Y(tot(cs)), 'thin') + text(X(cs), 166, 'best', anchor='middle', size=13) \
    + text(X(0.7) + 2, Y(b2(0.7)) - 6, 'bias²', size=13) + text(X(9.7), Y(var(9.7)) + 18, 'variance', anchor='end', size=13) \
    + text(X(9.7), Y(tot(9.7)) - 10, 'sum', anchor='end', size=13)

def panel1105(ox, tr, te, lab):
    X, Y = lin(0.3, 5, ox + 6, ox + 112), lin(0, 0.3, 140, 28)
    s = arrow(ox + 4, 140, ox + 116, 140, 'ink', 5) + arrow(ox + 4, 140, ox + 4, 24, 'ink', 5)
    s += line(X(0.3), Y(0.05), X(5), Y(0.05), 'dash') + text(ox + 112, Y(0.05) - 4, 'ε', cls='m', anchor='end', size=13)
    s += hl(te, 0.3, 5, X, Y, 'shp', 'ink') + hl(tr, 0.3, 5, X, Y, 'shb', 'ink')
    return s + text(ox + 60, 158, lab, anchor='middle', size=13)
F[51105] = panel1105(10, lambda n: 0.01 * (1 - math.exp(-0.9 * n)) + 0.002, lambda n: 0.118 + 0.15 * math.exp(-0.8 * n), 'high variance') \
    + panel1105(134, lambda n: 0.15 * (1 - 0.55 * math.exp(-0.8 * n)), lambda n: 0.16 + 0.11 * math.exp(-0.8 * n), 'high bias') \
    + text(60, 22, 'test', anchor='middle', size=12) + text(98, 133, 'train', anchor='middle', size=12) + text(208, 54, 'test, train', anchor='middle', size=12)

# ---- topic 12: model selection
# one-weight ridge on (1,1),(2,3),(3,2): w = 13/(14 + λ); validation point (4, 3); errors per point
X, Y = lin(-1, 1.25, 34, 240), lin(0, 2.4, 150, 30)
wl = lambda g: 13 / (14 + 10 ** g)
tre = lambda g: (14 * wl(g) ** 2 - 26 * wl(g) + 14) / 3
vae = lambda g: (4 * wl(g) - 3) ** 2
gs = math.log10(10 / 3)
F[51201] = axes(xl='log λ', yl='') + hl(tre, -1, 1.2, X, Y, 'shb') + hl(vae, -1, 1.2, X, Y, 'shp') \
    + line(X(gs), 150, X(gs), 30, 'dash') + dot(X(gs), Y(0), 3.6) + text(X(gs), 167, 'λ*', cls='m', anchor='middle') \
    + hrect(44, 26, 18, 9, 'hb') + text(68, 35, 'training', size=13) + hrect(44, 44, 18, 9, 'hp') + text(68, 53, 'validation', size=13)

F[51202] = ''.join(rect(40 + 38 * k, 24 + 26 * r, 38, 20, 'thin') for r in range(5) for k in range(5)) \
    + ''.join(hrect(41 + 38 * r, 25 + 26 * r, 36, 18, 'hl') for r in range(5)) \
    + ''.join(rect(40, 24 + 26 * r, 190, 20) for r in range(5)) \
    + ''.join(text(30, 39 + 26 * r, str(r + 1), anchor='end', size=13) for r in range(5)) \
    + hrect(54, 156, 18, 10, 'hl') + text(78, 166, 'validate, train on rest', size=13)

XL = lambda e: 30 + (e + 5) * 28
XF = lin(0, 20, 30, 230)
F[51203] = arrow(18, 50, 246, 50) + ''.join(line(XL(e), 44, XL(e), 56, 'ink', 1) for e in range(-5, 3)) \
    + ''.join(text(XL(e), 74, '10' + {-5: '⁻⁵', -4: '⁻⁴', -3: '⁻³', -2: '⁻²', -1: '⁻¹', 0: '⁰', 1: '¹', 2: '²'}[e], anchor='middle', size=12) for e in range(-5, 3)) \
    + circle(XL(1), 50, 10, 'shp') + circle(XL(1), 50, 10, 'thin') + text(XL(1) - 4, 28, 'best 10', anchor='middle', size=13) \
    + line(XL(1) - 10, 56, XF(2), 128, 'dash') + line(XL(1) + 10, 56, XF(18), 128, 'dash') \
    + arrow(18, 138, 246, 138) + ''.join(line(XF(v), 132, XF(v), 144, 'ink', 1) for v in range(2, 19, 2)) \
    + ''.join(text(XF(v), 160, str(v), anchor='middle', size=12) for v in (2, 6, 10, 14, 18)) \
    + circle(XF(12), 138, 7, 'shb') + dot(XF(12), 138, 3) + text(XF(12), 122, 'λ* = 12', anchor='middle', size=13) \
    + text(14, 26, 'coarse', size=12) + text(14, 118, 'fine', size=12)

def panel1204(ox, pts, lab):
    X, Y = lin(0, 1, ox, ox + 104), lin(0, 1, 128, 32)
    s = hrect(X(0.62), 32, X(0.72) - X(0.62), 96, 'hp') + rect(ox, 32, 104, 96, 'thin') + arrow(ox, 150, ox + 110, 150, 'ink', 5)
    s += ''.join(line(X(a), Y(b), X(a), 147, 'dash', 2) + line(X(a), 145, X(a), 155, 'ink', 1) + dot(X(a), Y(b), 3) for a, b in pts)
    return s + text(ox + 52, 24, lab, anchor='middle', size=13)
g3 = [1 / 6, 1 / 2, 5 / 6]
rnd = [(.08, .7), (.21, .25), (.33, .88), (.45, .52), (.57, .14), (.66, .62), (.79, .38), (.88, .82), (.95, .2)]
F[51204] = panel1204(16, [(a, b) for a in g3 for b in g3], 'grid: 3 values') + panel1204(140, rnd, 'random: 9 values') \
    + text(130, 172, 'pink band: the good 10 %', anchor='middle', size=12)

X, Y = lin(0, 8, 34, 236), lambda v: 150 - (math.log10(v) + 4) * 25.6
wM = lambda M: 3 * (1 - 0.5 ** M)
trn = [(M, (wM(M) - 3) ** 2) for M in range(9)]
val = [(M, (wM(M) - 2.5) ** 2) for M in range(9)]
F[51205] = axes(xl='steps M') + text(36, 22, 'loss (log scale)', size=12) \
    + poly([(X(M), Y(v)) for M, v in trn], 'shb') + poly([(X(M), Y(v)) for M, v in trn], 'ink') \
    + poly([(X(M), Y(v)) for M, v in val], 'shp') + poly([(X(M), Y(v)) for M, v in val], 'ink') \
    + ''.join(dot(X(M), Y(v), 2.2) for M, v in trn + val) \
    + line(X(3), 150, X(3), 32, 'dash') + text(X(3), 167, 'M* = 3', anchor='middle', size=13) \
    + text(X(8), Y(trn[8][1]) - 8, 'training', anchor='end', size=13) + text(X(8), Y(val[8][1]) - 10, 'validation', anchor='end', size=13)

write_js(os.path.join(os.path.dirname(__file__), '..', 'figs_ml_b.js'), 'figs_ml_b', F)
print(len(F), 'figures')
