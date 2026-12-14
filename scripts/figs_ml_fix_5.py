"""Sticker fixes for ML topics 13-14 (group 5), following the Manim lectures topic_13 and topic_14.
Starts from the restyled card drawings (figs_ml_cards.restyle) and either patches them (label spacing, text >= 7) or
redraws them in the same 240 x 145 frame and conventions (pink var(--fig-a) = sweet, var(--fig-paper) = sour,
blue var(--fig-b), lavender var(--fig-c), ink currentColor, text sizes inline).
Run: cd scripts && python3 figs_ml_fix_5.py  ->  ../figs_ml_fix_5.js"""
import json, math, os, re
import numpy as np
from figs_ml_cards import load_cards, restyle

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# ---------- small SVG kit ----------
def svg(cid, body):
    defs = (f'<defs><marker id="arr5-{cid}" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" '
            'orient="auto-start-reverse"><path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="currentColor"/></marker></defs>')
    return f'<svg class="card-fig" role="img" viewBox="0 0 240 145">{defs}{"".join(body)}</svg>'


def T(x, y, s, size=7.6, anchor='start', italic=False):
    st = ' font-style="italic"' if italic else ''
    return (f'<text x="{x:.1f}" y="{y:.1f}" style="font-size:{size}px"{st} text-anchor="{anchor}" '
            f'fill="currentColor">{s}</text>')


def L(x1, y1, x2, y2, w=1.1, dash=None, arrow=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    a = f' marker-end="url(#arr5-{arrow})"' if arrow else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="currentColor" stroke-width="{w}"{d}{a}/>'


def PATH(d, w=1.2, fill='none', dash=None):
    ds = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<path d="{d}" fill="{fill}" stroke="currentColor" stroke-width="{w}"{ds}/>'


def poly(pts):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)


def RECT(x, y, w, h, fill='var(--fig-c)', sw=1.0, rx=3):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="currentColor" stroke-width="{sw}"/>'


def DOT(x, y, r=2.2, fill='currentColor', sw=0.9):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="currentColor" stroke-width="{sw}"/>'


def MANGO(x, y, sweet=True, sc=0.68):
    f = 'var(--fig-a)' if sweet else 'var(--fig-paper)'
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate(-15) scale({sc})">'
            f'<path d="M -6 1 C -6.5 -4 1 -6 5.5 -2.5 C 8 0 6 4.5 0.5 4.6 C -3.5 4.7 -6 3.6 -6 1 Z" fill="{f}" stroke="currentColor" stroke-width="1.62"/>'
            f'<path d="M -4.6 -2.6 L -6 -4.6" fill="none" stroke="currentColor" stroke-width="1.62"/></g>')


def min7(s):
    """every label at least 7 viewBox units"""
    return re.sub(r'font-size:([\d.]+)px', lambda m: f'font-size:{max(7.0, float(m[1])):.2f}px', s)


def move_text(s, text, y):
    """set the y of the single <text> whose content is `text`"""
    pat = re.compile(r'(<text x="[^"]*" y=")([^"]*)("[^>]*>' + re.escape(text) + '</text>)')
    assert len(pat.findall(s)) == 1, text
    return pat.sub(lambda m: f'{m[1]}{y}{m[3]}', s)


# ---------- 51302: weight space, gradient descent stays on the span (T13 part 3) ----------
def f51302():
    cid = 51302
    X = lambda u: 70 + 32 * u
    Y = lambda v: 88 - 32 * v
    b = []
    # span line y = x/2 and the parallel line through the random start
    b.append(PATH(poly([(X(-1.8), Y(-0.9)), (X(2.35), Y(1.175))]), w=2.6, fill='none').replace('stroke="currentColor"', 'stroke="var(--fig-b)"'))
    b.append(T(X(-0.9), Y(-0.45) + 14, 'span{x₁, x₂, x₃}', 7.2))
    c = 1.3  # offset of the parallel line: v = u/2 + 1.3
    b.append(L(X(-1.4), Y(-0.7 + c), X(1.4), Y(0.7 + c), 0.8, '2 2'))
    # the three tasted mangoes (all on one line)
    b.append(L(X(0), Y(0), X(2), Y(1), 1.1, arrow=cid))
    b.append(L(X(0), Y(0), X(-1.5), Y(-0.75), 1.1, arrow=cid))
    b.append(T(X(2) + 3, Y(1) + 3, 'x₁', 7.6))
    b.append(T(X(1) + 2, Y(0.5) + 10, 'x₂', 7.6))
    b.append(DOT(X(1), Y(0.5), 1.6))
    b.append(T(X(-1.5) - 2, Y(-0.75) + 10, 'x₃', 7.6))
    # descent from 0: dots slide along the span to (0.634, 0.317)
    for t in (0, 0.45, 0.72, 0.88, 1.0):
        u = 0.634 * t
        b.append(DOT(X(u), Y(u / 2), 2.3, 'var(--fig-a)'))
    b.append(T(X(0) + 1, Y(0) + 12, 'w₀ = 0', 7.2))
    # random start (-0.6, 1) -> (0.114, 1.357) on the parallel line
    for t in (0, 0.5, 0.8, 1.0):
        u = -0.6 + 0.714 * t
        b.append(DOT(X(u), Y(u / 2 + c), 2.1, 'var(--fig-paper)'))
    b.append(T(X(-0.6) - 4, Y(1) + 3, 'random start', 7.2, 'end'))
    # the perpendicular offset 1.16 between the two end points
    ex, ey = X(0.634), Y(0.317)
    nx, ny = -1 / math.sqrt(5), 2 / math.sqrt(5)          # unit normal (u, v) to the span
    d = 1.163
    b.append(L(ex, ey, X(0.634 + nx * d), Y(0.317 + ny * d), 0.9, '1 1.5'))
    b.append(T(X(0.634 + nx * d / 2) + 4, Y(0.317 + ny * d / 2) + 2, '1.16', 7.4))
    # right column: what it means
    x0 = 158
    b.append(T(x0, 20, 'from w₀ = 0: every step', 7.4))
    b.append(T(x0, 32.5, 'stays on the span', 7.4))
    b.append(T(x0, 45, 'w = (0.634, 0.317)', 7.4))
    b.append(T(x0, 64, 'random start: the', 7.4))
    b.append(T(x0, 76.5, '⊥ offset 1.16 stays', 7.4))
    b.append(T(x0, 95.5, 'new mango z = (0, 1):', 7.4))
    b.append(T(x0, 108, '0.317 vs 1.357', 7.4))
    b.append(T(120, 137, 'w = ∑ αᵢ xᵢ: one number per tasted mango', 7.6, 'middle'))
    return svg(cid, b)


# ---------- 51303: the kernel trick by hand (T13 part 4) ----------
def f51303():
    cid = 51303
    b = ['<rect x="11" y="50" width="30" height="11" rx="2" fill="var(--fig-a)"/>',
         '<rect x="11" y="92" width="86" height="11" rx="2" fill="var(--fig-a)"/>']
    b.append(T(8, 18, 'x = (1, 2, −1),  z = (2, 0.5, 3)', 7.6))
    b.append(T(8, 34, 'long way: 8 subset products', 7.4))
    b.append(T(14, 46, '1 + 2 + 1 − 3 + 2 − 6 − 3 − 6', 7.4))
    b.append(T(14, 58, '= −12', 7.8))
    b.append(T(8, 76, 'kernel: ∏ₖ (1 + xₖzₖ)', 7.4))
    b.append(T(14, 88, '= (1 + 2)(1 + 1)(1 − 3)', 7.4))
    b.append(T(14, 100, '= 3 · 2 · (−2) = −12', 7.8))
    # kernel matrix K for x1 = (1, 1), x2 = (1, -1), x3 = (0, 2)
    K = [[4, 0, 3], [0, 4, -1], [3, -1, 5]]
    x0, y0, s = 160, 30, 22
    for i in range(3):
        for j in range(3):
            f = 'var(--fig-b)' if i == j else 'var(--fig-paper)'
            b.append(f'<rect x="{x0 + j * s}" y="{y0 + i * s}" width="{s}" height="{s}" fill="{f}" stroke="currentColor" stroke-width="1"/>')
            v = K[i][j]
            b.append(T(x0 + j * s + s / 2, y0 + i * s + 15, str(v).replace('-', '−'), 8.2, 'middle'))
    b.append(T(x0 + 1.5 * s, y0 - 8, 'K, Kᵢⱼ = k(xᵢ, xⱼ)', 7.4, 'middle'))
    b.append(T(x0 + 1.5 * s, y0 + 3 * s + 12, 'x = (1,1), (1,−1), (0,2)', 7.2, 'middle'))
    b.append(T(x0 + 1.5 * s, y0 + 3 * s + 24.5, 'symmetric, k(x, x) ≥ 0', 7.2, 'middle'))
    b.append(L(150, 10, 150, 118, 0.6, '2 2'))
    b.append(T(120, 137, 'h(z) = ∑ⱼ αⱼ k(xⱼ, z): φ(x) is never formed', 7.6, 'middle'))
    return svg(cid, b)


# ---------- 51307: RBF kernel SVM on the 16-mango basket, sigma = 1, C = 10 (T13 part 11) ----------
POS = [(0.3, 0.2), (-0.4, 0.4), (0.1, -0.5), (-0.3, -0.2), (0.6, -0.1), (0.0, 0.7), (-0.7, -0.3)]
NEG = [(1.5, 0.3), (1.1, 1.1), (-0.2, 1.5), (-1.2, 1.0), (-1.6, -0.2), (-0.9, -1.2), (0.3, -1.5), (1.3, -0.9), (0.9, 0.2)]


def f51307():
    from sklearn.svm import SVC
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    cid = 51307
    Xd = np.array(POS + NEG)
    yd = np.array([1] * len(POS) + [-1] * len(NEG))
    m = SVC(kernel='rbf', gamma=1.0, C=10, tol=1e-10).fit(Xd, yd)
    sv = set(m.support_.tolist())
    X = lambda u: 72 + 36 * u
    Y = lambda v: 66 - 34 * v
    gx, gy = np.meshgrid(np.linspace(-1.8, 1.8, 241), np.linspace(-1.65, 1.75, 241))
    h = m.decision_function(np.c_[gx.ravel(), gy.ravel()]).reshape(gx.shape)
    cs = plt.contour(gx, gy, h, levels=[-1, 0, 1])
    b = []
    paths = {}
    for lev, segs in zip(cs.levels, cs.allsegs):
        paths[lev] = [poly([(X(u), Y(v)) for u, v in seg]) + (' Z' if np.allclose(seg[0], seg[-1]) else '') for seg in segs if len(seg) > 3]
    plt.close('all')
    for d in paths[0]:   # the sweet region
        b.append(f'<path d="{d}" fill="var(--fig-c)" stroke="none"/>')
    for lev in (-1, 1):
        for d in paths[lev]:
            b.append(PATH(d, 0.8, dash='2.5 2'))
    for d in paths[0]:
        b.append(PATH(d, 1.5))
    # axes
    b.append(L(8, 126, 140, 126, 0.9, arrow=cid))
    b.append(L(8, 126, 8, 6, 0.9, arrow=cid))
    b.append(T(140, 135, 'colour', 7.2, 'end'))
    b.append(T(12, 12, 'softness', 7.2))
    for i, (u, v) in enumerate(Xd):
        if i in sv:
            b.append(f'<circle cx="{X(u):.1f}" cy="{Y(v):.1f}" r="6.4" fill="none" stroke="currentColor" stroke-width="0.9"/>')
        b.append(MANGO(X(u), Y(v), yd[i] > 0, 0.6))
    # the new mango z = (0.2, 0.3)
    zx, zy = X(0.2), Y(0.3)
    b.append(L(zx - 3, zy - 3, zx + 3, zy + 3, 1.3))
    b.append(L(zx - 3, zy + 3, zx + 3, zy - 3, 1.3))
    b.append(T(zx + 4, zy - 4, 'z', 7.4))
    hz = float(m.decision_function([[0.2, 0.3]])[0])
    x0 = 150
    b.append(T(x0, 16, 'RBF, σ = 1, C = 10', 7.4))
    b.append(T(x0, 29, f'{len(sv)} support vectors', 7.4))
    b.append(T(x0, 41.5, '(circled, αᵢ > 0)', 7.4))
    b.append(T(x0, 55, '— boundary h = 0', 7.2))
    b.append(T(x0, 67.5, '- - margins h = ±1', 7.2))
    b.append(T(x0, 82, 'h(x) = ∑ αᵢyᵢ k(xᵢ, x) + b', 7.2))
    b.append(T(x0, 94.5, f'b = {m.intercept_[0]:.3f}'.replace('-', '−'), 7.4))
    b.append(T(x0, 108, f'z = (0.2, 0.3): h = +{hz:.2f}', 7.2))
    b.append(T(x0, 120.5, '→ sweet', 7.4))
    b.append(MANGO(x0 + 4, 136, True, 0.6))
    b.append(T(x0 + 10, 139, 'sweet', 7.2))
    b.append(MANGO(x0 + 46, 136, False, 0.6))
    b.append(T(x0 + 52, 139, 'sour', 7.2))
    return svg(cid, b)


# ---------- 51403: entropy, 2 x Gini and the error tent; gain = curve - chord (T14 parts 3-4) ----------
def f51403():
    cid = 51403
    X = lambda p: 26 + 150 * p
    Y = lambda v: 112 - 88 * v
    H = lambda p: 0.0 if p in (0, 1) else -p * math.log2(p) - (1 - p) * math.log2(1 - p)
    ps = np.linspace(0, 1, 101)
    b = []
    b.append(L(X(0), Y(0), X(1.06), Y(0), 0.9, arrow=cid))
    b.append(L(X(0), Y(0), X(0), Y(1.1), 0.9, arrow=cid))
    for p in (0, 0.5, 1):
        b.append(L(X(p), Y(0), X(p), Y(0) + 3, 0.8))
        b.append(T(X(p), Y(0) + 11, ('0', '½', '1')[[0, 0.5, 1].index(p)], 7.4, 'middle'))
    for v in (0.5, 1):
        b.append(L(X(0) - 3, Y(v), X(0), Y(v), 0.8))
        b.append(T(X(0) - 5, Y(v) + 2.5, ('½', '1')[[0.5, 1].index(v)], 7.4, 'end'))
    b.append(T(X(1.06), Y(0) + 11, 'p', 7.6, 'end', True))
    b.append(PATH(poly([(X(p), Y(H(p))) for p in ps]), 1.5))
    b.append(PATH(poly([(X(p), Y(4 * p * (1 - p))) for p in ps]), 1.1, dash='3 2'))
    b.append(PATH(poly([(X(0), Y(0)), (X(0.5), Y(1)), (X(1), Y(0))]), 0.7, dash='1 1.6'))
    # soft? children p = 1/3 (6 mangoes) and p = 1 (4 mangoes); parent p = 0.6
    a, c = (1 / 3, H(1 / 3)), (1.0, 0.0)
    b.append(L(X(a[0]), Y(a[1]), X(c[0]), Y(c[1]), 1.0))
    b.append(DOT(X(a[0]), Y(a[1]), 2.3, 'var(--fig-b)'))
    b.append(DOT(X(c[0]), Y(c[1]), 2.3, 'var(--fig-b)'))
    b.append(f'<rect x="{X(0.6) - 2.5:.1f}" y="{Y(H(0.6)):.1f}" width="5" height="{(H(0.6) - 0.551) * 88:.1f}" fill="var(--fig-a)" stroke="currentColor" stroke-width="0.8"/>')
    b.append(DOT(X(0.6), Y(H(0.6)), 2.2))
    b.append(DOT(X(0.6), Y(0.551), 2.0, 'var(--fig-paper)'))
    b.append(T(X(0.6) + 7, Y(0.74), 'gain 0.420', 7.4))
    b.append(T(X(0.6) + 7, Y(0.551) + 7, 'chord 0.551', 7.0))
    b.append(T(X(0.6) - 3, Y(H(0.6)) - 4, '0.971', 7.0, 'middle'))
    # legend
    x0 = 186
    b.append(L(x0 - 2, 24, x0 + 10, 24, 1.5))
    b.append(T(x0 + 13, 26.5, 'H(p)', 7.4))
    b.append(L(x0 - 2, 38, x0 + 10, 38, 1.1, '3 2'))
    b.append(T(x0 + 13, 40.5, '2 G(p)', 7.4))
    b.append(L(x0 - 2, 52, x0 + 10, 52, 0.7, '1 1.6'))
    b.append(T(x0 + 13, 54.5, '2 × error', 7.4))
    b.append(T(x0 - 2, 72, '“soft?”:', 7.2))
    b.append(T(x0 - 2, 84.5, 'children', 7.2))
    b.append(T(x0 - 2, 97, 'p = ⅓ and 1', 7.2))
    b.append(T(120, 139, 'H bends down, so the curve lies above every chord: gain ≥ 0', 7.2, 'middle'))
    return svg(cid, b)


# ---------- 51404: ID3 run on the 10-mango table (T14 part 5) ----------
def f51404():
    cid = 51404
    b = []

    def box(cx, cy, text, w, fill='var(--fig-c)', size=7.6):
        b.append(RECT(cx - w / 2, cy - 8, w, 15, fill, 1.0, 4))
        b.append(T(cx, cy + 2.5, text, size, 'middle'))
    b.append(L(110, 26, 52, 56, 1.0))
    b.append(L(110, 26, 168, 56, 1.0))
    b.append(L(168, 70, 128, 100, 1.0))
    b.append(L(168, 70, 208, 100, 1.0))
    box(110, 20, 'soft ?', 46)
    box(52, 63, 'sweet {1, 2, 3, 4}', 82, 'var(--fig-a)')
    box(168, 63, 'yellow ?', 52)
    box(128, 107, 'sweet {5, 6, 7}', 74, 'var(--fig-a)')
    box(208, 107, 'sour {8, 9, 10}', 60, 'var(--fig-b)', 7.2)
    b.append(T(74, 41, 'yes', 7.2, 'end'))
    b.append(T(146, 41, 'no', 7.2))
    b.append(T(142, 86, 'yes', 7.2, 'end'))
    b.append(T(194, 86, 'no', 7.2))
    b.append(T(136, 18, 'gain 0.420', 7.2))
    b.append(T(196, 61, 'gain 0.459', 7.0))
    b.append(T(30, 88, 'stop rule 1: pure', 7.2))
    b.append(T(128, 126, 'identical x, 7 is sour:', 7.2, 'middle'))
    b.append(T(128, 138.5, 'majority leaf (rule 2)', 7.2, 'middle'))
    b.append(T(8, 113, '2 questions', 7.2))
    b.append(T(8, 125.5, '3 leaves', 7.2))
    b.append(T(8, 138, 'train error 1/10', 7.2))
    return svg(cid, b)


# ---------- 51405: XOR, every single cut has gain 0 (T14 part 6) ----------
XPOS = [(4, 1), (5, 2), (1, 4), (2, 5)]
XNEG = [(1, 1), (2, 2), (4, 4), (5, 5)]


def f51405():
    cid = 51405
    X = lambda u: 18 + 18 * u
    Y = lambda v: 117 - 17.5 * v
    b = []
    b.append(f'<rect x="{X(3):.1f}" y="{Y(3):.1f}" width="{X(6) - X(3):.1f}" height="{Y(0) - Y(3):.1f}" fill="var(--fig-c)" stroke="none"/>')
    b.append(f'<rect x="{X(0):.1f}" y="{Y(6):.1f}" width="{X(3) - X(0):.1f}" height="{Y(3) - Y(6):.1f}" fill="var(--fig-c)" stroke="none"/>')
    b.append(L(X(0), Y(0), X(6.2), Y(0), 0.9, arrow=cid))
    b.append(L(X(0), Y(0), X(0), Y(6.2), 0.9, arrow=cid))
    for k in (1, 2, 3, 4, 5):
        b.append(L(X(k), Y(0), X(k), Y(0) + 2.5, 0.7))
        b.append(T(X(k), Y(0) + 10, str(k), 7.0, 'middle'))
        b.append(L(X(0) - 2.5, Y(k), X(0), Y(k), 0.7))
        b.append(T(X(0) - 4, Y(k) + 2.5, str(k), 7.0, 'end'))
    b.append(T(X(6.2), Y(0) + 22, 'yellowness x₁', 7.2, 'end'))
    b.append(T(X(0) + 5, Y(6.2) + 4, 'softness x₂', 7.2))
    b.append(L(X(3), Y(0), X(3), Y(6), 1.2, '3 2'))
    b.append(L(X(0), Y(3), X(6), Y(3), 1.2, '3 2'))
    b.append(L(X(1.5), Y(0), X(1.5), Y(6), 0.6, '1 1.5'))
    b.append(T(X(1.5) + 2, Y(0.3), '1.5', 7.0))
    for u, v in XPOS:
        b.append(MANGO(X(u), Y(v), True))
    for u, v in XNEG:
        b.append(MANGO(X(u), Y(v), False))
    x0 = 140
    lines = [('x₁ < 1.5: (1, 1) | (3, 3)', 20), ('x₁ < 3: (2, 2) | (2, 2)', 32), ('each side 50/50:', 44),
             ('gain 0 for all 6 cuts', 56), ('x₁ < 3, then x₂ < 3:', 78), ('four pure boxes,', 90), ('0 errors of 8', 102)]
    for s, y in lines:
        b.append(T(x0, y, s, 7.3))
    b.append(MANGO(x0 + 4, 120, True))
    b.append(T(x0 + 11, 123, 'sweet', 7.2))
    b.append(MANGO(x0 + 46, 120, False))
    b.append(T(x0 + 53, 123, 'sour', 7.2))
    b.append(T(x0, 139, '(sweet, sour) left | right', 7.0))
    return svg(cid, b)


# ---------- 51406: best squared-error cut on six mangoes (T14 part 7) ----------
def f51406():
    cid = 51406
    xs = [0.10, 0.25, 0.40, 0.55, 0.70, 0.85]
    ys = [9, 10, 11, 15, 16, 18]
    X = lambda u: 30 + 180 * u
    Y = lambda v: 120 - 9.5 * (v - 7.5)
    b = []
    b.append(L(X(0), Y(7.5), X(1.02), Y(7.5), 0.9, arrow=cid))
    b.append(L(X(0), Y(7.5), X(0), Y(19.8), 0.9, arrow=cid))
    for v in (9, 12, 15, 18):
        b.append(L(X(0) - 2.5, Y(v), X(0), Y(v), 0.7))
        b.append(T(X(0) - 4, Y(v) + 2.5, str(v), 7.0, 'end'))
    for u in (0, 0.5, 1):
        b.append(L(X(u), Y(7.5), X(u), Y(7.5) + 2.5, 0.7))
        b.append(T(X(u), Y(7.5) + 10, ('0', '0.5', '1')[[0, 0.5, 1].index(u)], 7.0, 'middle'))
    b.append(T(X(0.95), Y(7.5) + 19, 'yellowness', 7.2, 'end'))
    b.append(T(X(0) + 3, 12, '°Brix', 7.2))
    b.append(L(X(0.475), Y(7.5), X(0.475), Y(19.5), 1.1, '3 2'))
    b.append(T(X(0.475) + 3, Y(19.2), 't* = 0.475', 7.4))
    b.append(f'<rect x="{X(0.05):.1f}" y="{Y(10) - 1.5:.1f}" width="{X(0.475) - X(0.05):.1f}" height="3" fill="var(--fig-a)"/>')
    b.append(L(X(0.05), Y(10), X(0.475), Y(10), 1.6))
    b.append(f'<rect x="{X(0.475):.1f}" y="{Y(16.333) - 1.5:.1f}" width="{X(0.92) - X(0.475):.1f}" height="3" fill="var(--fig-a)"/>')
    b.append(L(X(0.475), Y(16.333), X(0.92), Y(16.333), 1.6))
    for u, v in zip(xs, ys):
        mean = 10 if u < 0.475 else 16.333
        b.append(L(X(u), Y(v), X(u), Y(mean), 0.6, '1 1.2'))
        b.append(DOT(X(u), Y(v), 2.3, 'currentColor'))
    b.append(T(X(0.06), Y(10) - 6, 'ȳ = 10', 7.4))
    b.append(T(X(0.76), Y(16.333) + 13, 'ȳ = 16.33', 7.4))
    b.append(T(X(0.53), Y(11), 'SSE 2 + 4.67 = 6.67', 7.4))
    b.append(T(X(0.53), Y(11) + 12.5, '(was 66.83)', 7.4))
    return svg(cid, b)


def main():
    cards = dict((cid, restyle(cid, s)) for cid, s in load_cards())
    out = {}
    out[51302] = f51302()
    out[51303] = f51303()
    out[51304] = min7(cards[51304])
    out[51305] = min7(cards[51305])
    s = cards[51306]
    s = move_text(s, 'h(z) = ∑ αᵢ k(xᵢ, z)', 21)
    out[51306] = move_text(s, 'one bump per mango (dotted)', 33.5)
    out[51307] = f51307()
    s = min7(cards[51401])
    s = move_text(s, 'split until every', 110)
    out[51401] = move_text(s, 'leaf is pure', 122.5)
    out[51402] = min7(cards[51402])
    out[51403] = f51403()
    out[51404] = f51404()
    out[51405] = f51405()
    out[51406] = f51406()
    for k, v in out.items():
        assert not re.findall(r'#[0-9a-fA-F]{3,6}\b', v.replace(f'#arr5-{k}', '').replace(f'#arr-{k}', '')), k
    body = ',\n'.join(f'  {k}: {json.dumps(v, ensure_ascii=False)}' for k, v in sorted(out.items()))
    with open(os.path.join(ROOT, 'figs_ml_fix_5.js'), 'w') as fh:
        fh.write('/* sticker fixes for group 5, generated by scripts/figs_ml_fix_5.py (overrides figs_ml_cards.js by card id) */\n'
                 f'window.FIGS_ML_CARD = Object.assign(window.FIGS_ML_CARD || {{}}, {{\n{body}\n}});\n')
    print(len(out), 'stickers')


if __name__ == '__main__':
    main()
