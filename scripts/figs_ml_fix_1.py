"""Sticker fixes for ML topics 01-03 (cards 50101-50306): each sticker redrawn as the key picture of that card's part of
the Manim lecture (same mango story, same numbers), in the card-sticker frame (240 x 145) and conventions of
scripts/figs_ml_cards.py: ink = currentColor, sweet = pink highlighter var(--fig-a), sour = blue var(--fig-b),
boxes = lavender var(--fig-c), handwriting from the stylesheet, text sizes inline in viewBox units (>= 7).
Run: cd scripts && python3 figs_ml_fix_1.py  ->  ../figs_ml_fix_1.js"""
import json, math, os
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A, B, C, PAPER, INK = 'var(--fig-a)', 'var(--fig-b)', 'var(--fig-c)', 'var(--fig-paper)', 'currentColor'
SW = 1.35   # standard stroke, as figs_ml_cards (card 1.0 x 1.35)


def f(v):
    return f'{v:.1f}'.rstrip('0').rstrip('.') if isinstance(v, float) else str(v)


class Fig:
    def __init__(self, cid):
        self.cid, self.parts = cid, []

    def add(self, s):
        self.parts.append(s)
        return self

    def text(self, x, y, s, size=8, anchor='middle', italic=False):
        st = ' font-style="italic"' if italic else ''
        s = s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
        return self.add(f'<text x="{f(x)}" y="{f(y)}" style="font-size:{size}px" text-anchor="{anchor}"{st} fill="{INK}">{s}</text>')

    def line(self, x1, y1, x2, y2, w=SW, dash=None, arrow=False, color=INK):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        m = f' marker-end="url(#arr-{self.cid})"' if arrow else ''
        return self.add(f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{color}" stroke-width="{w}"{d}{m}/>')

    def path(self, d, fill='none', w=SW, dash=None, arrow=False, op=None):
        da = f' stroke-dasharray="{dash}"' if dash else ''
        m = f' marker-end="url(#arr-{self.cid})"' if arrow else ''
        o = f' fill-opacity="{op}"' if op else ''
        st = f' stroke="{INK}" stroke-width="{w}"' if w else ' stroke="none"'
        return self.add(f'<path d="{d}" fill="{fill}"{o}{st}{da}{m}/>')

    def poly(self, pts, fill='none', w=SW, dash=None, close=False):
        d = 'M ' + ' L '.join(f'{f(x)} {f(y)}' for x, y in pts) + (' Z' if close else '')
        return self.path(d, fill, w, dash)

    def rect(self, x, y, wd, ht, fill='none', w=SW * 0.9, rx=3, dash=None):
        da = f' stroke-dasharray="{dash}"' if dash else ''
        st = f' stroke="{INK}" stroke-width="{w}"' if w else ' stroke="none"'
        return self.add(f'<rect x="{f(x)}" y="{f(y)}" width="{f(wd)}" height="{f(ht)}" rx="{rx}" fill="{fill}"{st}{da}/>')

    def circle(self, x, y, r, fill='none', w=SW, dash=None):
        da = f' stroke-dasharray="{dash}"' if dash else ''
        st = f' stroke="{INK}" stroke-width="{w}"' if w else ' stroke="none"'
        return self.add(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}"{st}{da}/>')

    def dot(self, x, y, r=1.8):
        return self.circle(x, y, r, INK, 0)

    def mango(self, x, y, fill=A, s=0.9):
        w = round(SW / s, 2)
        return self.add(f'<g transform="translate({f(x)} {f(y)}) rotate(-15) scale({s})"><path d="M -6 1 C -6.5 -4 1 -6 5.5 -2.5 C 8 0 6 4.5 0.5 4.6 C -3.5 4.7 -6 3.6 -6 1 Z" fill="{fill}" stroke="{INK}" stroke-width="{w}"/><path d="M -4.6 -2.6 L -6 -4.6" fill="none" stroke="{INK}" stroke-width="{w}"/></g>')

    def axes(self, x0, y0, x1, y1, xl=None, yl=None):
        self.line(x0, y0, x1, y0, arrow=True)
        self.line(x0, y0, x0, y1, arrow=True)
        if xl:
            self.text(x1, y0 + 10, xl, 7.5, 'end')
        if yl:
            self.text(x0 + 4, y1 + 2, yl, 7.5, 'start')

    def svg(self):
        defs = (f'<defs><marker id="arr-{self.cid}" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" '
                f'orient="auto-start-reverse"><path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="currentColor"/></marker></defs>')
        return f'<svg class="card-fig" role="img" viewBox="0 0 240 145">{defs}{"".join(self.parts)}</svg>'


def curve(fn, xs, X, Y):
    return 'M ' + ' L '.join(f'{X(x):.1f} {Y(fn(x)):.1f}' for x in xs)


FIGS = {}


def fig(cid):
    def deco(fn):
        g = Fig(cid)
        fn(g)
        FIGS[cid] = g.svg()
        return fn
    return deco


# ---------------- Topic 01 ----------------
@fig(50101)
def _(g):   # season cloud -> basket -> learner -> h -> judged on a new mango
    g.text(38, 16, 'season P(X, Y)', 8)
    g.add(f'<ellipse cx="38" cy="50" rx="30" ry="24" fill="{C}" stroke="{INK}" stroke-width="{SW}"/>')
    rng = np.random.default_rng(3)
    for _ in range(14):
        while True:
            u = rng.uniform(-1, 1, 2)
            if u @ u < 0.75:
                break
        g.circle(38 + 26 * u[0], 50 + 19 * u[1], 2.2, A if u[0] * 0.9 + u[1] * 0.6 > 0 else B, 0.8)
    g.text(38, 86, 'unknown', 7.5, italic=True)
    g.line(70, 50, 93, 50, arrow=True)
    g.text(81, 33, 'draw n', 7)
    g.text(81, 45, 'i.i.d.', 7)
    g.rect(96, 34, 42, 32, PAPER, rx=4)
    for k, (dx, dy) in enumerate([(-12, -7), (0, -8), (12, -6), (-7, 6), (7, 7)]):
        g.circle(117 + dx, 50 + dy, 2.6, A if k % 2 == 0 else B, 0.8)
    g.text(117, 77, 'basket D', 7.5)
    g.line(140, 50, 158, 50, arrow=True)
    g.rect(160, 34, 74, 32, C, rx=5)
    g.text(197, 47, 'algorithm 𝒜', 8)
    g.text(197, 59, 'searches ℋ', 8)
    g.line(197, 67, 197, 92, arrow=True)
    g.circle(197, 106, 11, PAPER)
    g.text(197, 110, 'h', 10, italic=True)
    g.mango(116, 106, A, 1.1)
    g.text(116, 98, '?', 8)
    g.line(126, 106, 182, 106, arrow=True)
    g.text(116, 124, 'new mango x', 7.5)
    g.text(197, 130, 'is h(x) = y ?', 8)
    g.text(46, 101, 'judged on a', 7.5)
    g.text(46, 114, 'new draw from P', 7.5)


@fig(50102)
def _(g):   # same mango, three questions; dense vs sparse vector
    g.mango(120, 13, A, 1.2)
    for cx, q, cl in [(42, 'sweet?', 'C = {−1, +1}'), (120, 'which variety?', 'C = {1, …, K}'), (198, 'how sweet? °Brix', 'C = ℝ')]:
        g.line(120 + (cx - 120) * 0.12, 20, cx, 30, w=1)
        g.rect(cx - 37, 30, 74, 30, C)
        g.text(cx, 41, q, 7.5)
        g.text(cx, 54, cl, 7.5)
    g.text(14, 74, 'dense:', 8, 'start')
    g.text(48, 74, 'x = (0.82, 0.40, 0.67, 312)', 8, 'start')
    g.text(14, 89, 'sparse:', 8, 'start')
    g.text(48, 89, 'x = (0, 0, 3, 0, …, 0, 1, 0),  d ≈ 10⁵', 8, 'start')
    g.text(14, 104, 'photo:', 8, 'start')
    g.text(48, 104, '1000 × 1000 × 3  →  d = 3 × 10⁶', 8, 'start')
    g.rect(30, 114, 180, 20, PAPER)
    g.text(120, 127, 'y · wᵀx > 0  ⇔  correct   (needs y = ±1)', 8)


@fig(50103)
def _(g):   # loss curves; mean vs median with the outlier 29
    X = lambda e: 62 + 15 * e
    Y = lambda L: 70 - 18 * L
    g.axes(14, 70, 112, 8, None, 'loss')
    g.text(115, 73, 'e', 8, 'start', True)
    g.text(122, 68, 'e = h(x) − y', 7.5, 'start')
    es = np.linspace(-math.sqrt(3.4), math.sqrt(3.4), 41)
    g.path(curve(lambda e: e * e, es, X, Y), w=1.6)
    g.path(curve(abs, np.linspace(-3.2, 3.2, 3), X, Y), w=1.4, dash='4 2.5')
    g.line(X(-3.2), Y(1), X(-0.15), Y(1), w=1.2, dash='1 2')
    g.line(X(0.15), Y(1), X(3.2), Y(1), w=1.2, dash='1 2')
    for x0, sty, lab in [(122, None, 'squared → mean'), (122, '4 2.5', 'absolute → median'), (122, '1 2', '0/1 → mode')]:
        pass
    g.line(122, 20, 138, 20, w=1.6)
    g.text(142, 23, 'squared → mean', 8, 'start')
    g.line(122, 34, 138, 34, w=1.4, dash='4 2.5')
    g.text(142, 37, 'absolute → median', 8, 'start')
    g.line(122, 48, 138, 48, w=1.2, dash='1 2')
    g.text(142, 51, '0/1 → mode', 8, 'start')
    # number line of °Brix
    N = lambda v: 18 + 10.6 * (v - 11)
    g.line(14, 108, 226, 108, w=1)
    for v in (12, 14, 16, 18, 20, 22, 24, 26, 28, 30):
        g.line(N(v), 106, N(v), 110, w=0.8)
        g.text(N(v), 119, str(v), 7)
    for v in (12, 13, 13.5, 14, 14.5, 15, 15.5):
        g.circle(N(v), 104, 2.4, B, 0.8)
    g.circle(N(29), 104, 2.8, A, 1)
    g.text(N(29), 96, 'mis-recorded 29', 7.5, 'end')
    g.text(214, 133, '°Brix', 7.5)
    g.line(N(13.93), 90, N(15.81), 90, w=1.1, arrow=True)
    g.text(N(15.81) + 4, 92, 'mean 13.93 → 15.81', 7.5, 'start')
    g.line(N(14), 127, N(14.25), 127, w=1.1, arrow=True)
    g.text(N(14.25) + 6, 130, 'median 14 → 14.25', 7.5, 'start')
    g.line(N(13.93), 90, N(13.93), 101, w=0.8, dash='1.5 1.5')
    g.line(N(14), 112, N(14), 125, w=0.8, dash='1.5 1.5')


@fig(50104)
def _(g):   # crate of 100: learn / tune / grade once; the loop; the leak
    g.text(120, 14, 'a crate of 100 mangoes', 8)
    g.rect(14, 22, 168, 20, B, rx=2)
    g.rect(182, 22, 21, 20, C, rx=2)
    g.rect(203, 22, 21, 20, A, rx=2)
    g.text(98, 35, 'train 80: learn h', 8)
    g.text(192.5, 35, 'VA', 7.5)
    g.text(213.5, 35, 'TE', 7.5)
    g.path('M 192 44 C 192 62 120 62 100 45', w=1.1, arrow=True)
    g.text(146, 66, 'tune, revise, refit', 7.5)
    g.line(213.5, 44, 213.5, 66, w=1.1, arrow=True)
    g.text(213.5, 76, 'grade once', 7.5)
    g.rect(14, 81, 212, 30, PAPER, dash='3 2')
    g.text(120, 92, 'memoriser: h(x) = yᵢ if x = xᵢ, else 0', 7.5)
    g.text(120, 105, '0 training error, useless on a new mango', 7.5)
    g.text(120, 124, 'time-ordered → split by time;  i.i.d. → at random', 8)
    g.text(120, 138, '10 000 visits, 2 000 patients → split by patient', 8)


@fig(50105)
def _(g):   # running test error settles on epsilon
    X = lambda m: 24 + 132 * math.log10(m) / 3
    Y = lambda e: 104 - 180 * e
    g.axes(24, 104, 160, 12, None, 'test error')
    g.text(92, 126, 'm (test mangoes)', 7.5)
    rng = np.random.default_rng(7)
    l = rng.random(1000) < 0.2
    run = np.cumsum(l) / np.arange(1, 1001)
    ms = sorted(set([int(round(10 ** (k / 40))) for k in range(40, 121)]))
    g.path('M ' + ' L '.join(f'{X(m):.1f} {Y(min(run[m - 1], 0.5)):.1f}' for m in ms), w=1.3)
    g.line(24, Y(0.2), 156, Y(0.2), w=1.1, dash='4 2.5')
    g.text(26, Y(0.2) + 10, 'true ε = 0.2', 7.5, 'start')
    for m in (1, 10, 100, 1000):
        g.line(X(m), 102, X(m), 106, w=0.8)
        g.text(X(m), 114, str(m), 7)
    g.text(200, 20, '|test err − ε| ≤ 0.05', 8)
    g.text(200, 33, 'with prob. 0.95:', 8)
    g.rect(166, 41, 70, 34, C)
    g.text(201, 54, 'Chebyshev 2000', 8)
    g.text(201, 68, 'Hoeffding ≈ 738', 8)
    g.text(201, 92, 'E[test err] = ε', 8)
    g.text(201, 104, 'if test set ⟂ h*', 8)
    g.text(120, 140, 'unbiased, and it settles as m grows', 8)


@fig(50106)
def _(g):   # five points, smooth vs wiggly story
    X = lambda x: 20 + 22 * x
    Y = lambda y: 124 - 17 * y
    g.axes(20, 124, 160, 12, 'x', 'y')
    g.line(X(0.3), Y(0.3), X(6), Y(6), w=1.3, dash='4 2.5')
    a = 0.5
    wig = lambda x: x + a * np.prod([x - k for k in range(1, 6)])
    xs = [x for x in np.linspace(0.62, 5.42, 120)]
    g.path(curve(lambda x: min(max(wig(x), 0.0), 6.3), xs, X, Y), w=1.5)
    for k in range(1, 6):
        g.circle(X(k), Y(k), 2.6, A, 1)
    g.line(X(2.5), Y(0), X(2.5), Y(5.6), w=0.9, dash='1.5 1.5')
    g.text(X(2.5), Y(5.6) - 3, 'x = 2.5 ?', 8)
    g.dot(X(2.5), Y(2.5), 1.6)
    g.dot(X(2.5), Y(wig(2.5)), 1.6)
    g.text(166, 30, 'smooth: y = x', 8, 'start')
    g.text(166, 43, '→ y(2.5) = 2.5', 8, 'start')
    g.text(166, 62, 'wiggly:', 8, 'start')
    g.text(166, 75, 'y = x + a∏(x − k)', 8, 'start')
    g.text(166, 88, '→ 2.5 − 1.406a', 8, 'start')
    g.text(166, 108, 'both fit all five;', 8, 'start')
    g.text(166, 121, 'only an assumption', 8, 'start')
    g.text(166, 134, 'can choose', 8, 'start')


# ---------------- Topic 02 ----------------
T = np.array([0.55, 0.50])
NEAR = [((0.61, 0.45), -1), ((0.44, 0.55), +1), ((0.66, 0.58), +1), ((0.42, 0.38), -1), ((0.70, 0.40), +1)]


def basket(seed=4, n=34):
    rng = np.random.default_rng(seed)
    pts = []
    while len(pts) < n:
        p = rng.uniform(0.04, 0.96, 2)
        if np.linalg.norm(p - T) < 0.27:
            continue
        y = 1 if p[0] + 0.8 * p[1] + rng.normal(0, 0.12) > 0.95 else -1
        pts.append((tuple(p), y))
    return NEAR + pts


@fig(50201)
def _(g):   # the mango plane, new mango, circles for k = 1, 3, 5
    X = lambda u: 22 + 112 * u
    Y = lambda v: 128 - 112 * v
    g.axes(22, 128, 140, 10, 'colour', 'softness')
    for (u, v), y in basket()[:24]:
        g.circle(X(u), Y(v), 2.4, A if y > 0 else B, 0.8)
    for r, k in [(0.10, 1), (0.157, 3), (0.20, 5)]:
        g.circle(X(T[0]), Y(T[1]), 112 * r, w=0.9, dash='2.5 2')
    g.circle(X(T[0]), Y(T[1]), 2.4, PAPER, 1.2)
    g.text(X(T[0]) + 3, Y(T[1]) - 3, 'x', 7.5, 'start', True)
    g.circle(152, 22, 2.4, A, 0.8)
    g.text(158, 25, 'sweet', 8, 'start')
    g.circle(194, 22, 2.4, B, 0.8)
    g.text(200, 25, 'sour', 8, 'start')
    g.text(150, 48, 'k = 1: 0 : 1 → sour', 8, 'start')
    g.text(150, 62, 'k = 3: 2 : 1 → sweet', 8, 'start')
    g.text(150, 76, 'k = 5: 3 : 2 → sweet', 8, 'start')
    g.text(150, 100, 'the vote = mode', 8, 'start')
    g.text(150, 112, 'of the k nearest', 8, 'start')
    g.text(150, 128, 'x = (0.55, 0.50)', 7.5, 'start')


@fig(50202)
def _(g):   # nested unit balls; nearest neighbour depends on p
    cx, cy, u = 58, 72, 42
    g.line(cx - 52, cy, cx + 52, cy, w=0.8)
    g.line(cx, cy + 52, cx, cy - 52, w=0.8)
    g.rect(cx - u, cy - u, 2 * u, 2 * u, w=1.3, rx=0)
    g.circle(cx, cy, u, w=1.5)
    g.poly([(cx + u, cy), (cx, cy - u), (cx - u, cy), (cx, cy + u)], fill=A, w=1.3, close=True)
    ts = np.linspace(0, 2 * math.pi, 161)
    star = [(cx + u * np.sign(math.cos(t)) * abs(math.cos(t)) ** 4, cy - u * np.sign(math.sin(t)) * abs(math.sin(t)) ** 4) for t in ts]
    g.poly(star, w=1.1, dash='2 1.5', close=True)
    g.text(cx + 8, cy - 8, '1', 7.5)
    g.text(cx + 30, cy - 34, '2', 7.5)
    g.text(cx + 47, cy - 42, '∞', 8)
    g.text(cx + 11, cy + 12, '½', 7.5)
    g.text(cx, 136, 'p = ½, 1, 2, ∞ (star dents)', 7.5)
    g.text(cx, 13, 'unit balls', 8)
    g.text(118, 22, 'x = (0,0), a = (3,0), b = (2,2)', 8, 'start')
    g.text(118, 40, 'p = 1:  3  vs  4  → a', 8, 'start')
    g.text(118, 54, 'p = 2:  3  vs  2.83 → b', 8, 'start')
    g.text(118, 68, 'p = ∞:  3  vs  2  → b', 8, 'start')
    g.rect(116, 82, 120, 46, C)
    g.text(176, 95, 'p = ½: (0,0)→(1,1) is 4', 8)
    g.text(176, 108, 'but via (1,0) only 2', 8)
    g.text(176, 121, 'not a metric', 7.5)


@fig(50203)
def _(g):   # two weighted class curves, cut where they cross, overlap = Bayes error
    X = lambda x: 120 + 26 * x
    Y = lambda d: 112 - 380 * d
    pdf = lambda x, m: 0.5 * math.exp(-(x - m) ** 2 / 2) / math.sqrt(2 * math.pi)
    g.line(14, 112, 228, 112, arrow=True)
    g.text(226, 124, 'ripeness x', 7.5, 'end')
    xl = np.linspace(-4, 0, 41)
    xr = np.linspace(0, 4, 41)
    g.path(curve(lambda x: pdf(x, 1), xl, X, Y) + f' L {X(0)} 112 L {X(-4)} 112 Z', fill=A, w=0)
    g.path(curve(lambda x: pdf(x, -1), xr, X, Y) + f' L {X(4)} 112 L {X(0)} 112 Z', fill=B, w=0)
    xs = np.linspace(-4.1, 4.1, 83)
    g.path(curve(lambda x: pdf(x, -1), xs, X, Y), w=1.4, dash='4 2')
    g.path(curve(lambda x: pdf(x, 1), xs, X, Y), w=1.4)
    g.line(X(0), 116, X(0), 22, w=1.1)
    g.text(X(-1.9), 58, 'sour', 8)
    g.text(X(1.9), 58, 'sweet', 8)
    g.text(X(0), 132, 'cut x = 0: Bayes error = 0.1587', 8)
    g.text(X(0) + 5, 26, 'say sweet →', 7.5, 'start')
    g.text(X(0) - 5, 26, '← say sour', 7.5, 'end')
    g.text(14, 12, 'P(sweet | x) = 0.8: say sweet, error 0.2', 8, 'start')


@fig(50204)
def _(g):   # 7 sweet / 3 sour; Brix line with mean and median
    g.rect(22, 112 - 70, 26, 70, A, rx=1)
    g.rect(56, 112 - 30, 26, 30, B, rx=1)
    g.line(14, 112, 92, 112, w=1)
    g.text(35, 37, '7', 8)
    g.text(69, 77, '3', 8)
    g.text(35, 122, 'sweet', 7.5)
    g.text(69, 122, 'sour', 7.5)
    g.text(52, 12, 'always say sweet:', 8)
    g.text(52, 25, 'error 3/10 = 0.30', 8)
    g.text(52, 136, '= k-NN with k = n', 7.5)
    N = lambda v: 106 + 10.6 * (v - 10.5)
    g.line(102, 96, 236, 96, w=1)
    for v in (11, 13, 15, 17, 19, 21):
        g.line(N(v), 94, N(v), 98, w=0.8)
        g.text(N(v), 106, str(v), 7)
    cnt = {}
    for v in (11, 13, 14, 14, 15, 16, 22):
        k = cnt.get(v, 0)
        cnt[v] = k + 1
        g.circle(N(v), 91 - 5.5 * k, 2.4, A, 0.8)
    g.line(N(15), 99, N(15), 66, w=1.3)
    g.text(N(15) + 3, 63, 'mean 15', 8, 'start')
    g.line(N(14), 99, N(14), 52, w=1.3, dash='3 2')
    g.text(N(14) - 3, 49, 'median 14', 8, 'end')
    g.text(170, 118, '°Brix of 7 mangoes', 7.5)
    g.text(170, 134, 'R² = 1 − MSE / Var(y)', 8)
    g.text(170, 16, '1000 test: 950 sweet', 7.5)
    g.text(170, 27, '95 % = the lazy rule', 7.5)


@fig(50205)
def _(g):   # the band eps* <= eps_NN <= 2 eps*(1-eps*) <= 2 eps*
    X = lambda e: 26 + 220 * e
    Y = lambda v: 122 - 105 * v
    g.axes(26, 122, 146, 10, 'ε*', '1-NN error')
    es = np.linspace(0, 0.5, 51)
    band = curve(lambda e: 2 * e * (1 - e), es, X, Y) + ' L ' + ' L '.join(f'{X(e):.1f} {Y(e):.1f}' for e in es[::-1]) + ' Z'
    g.path(band, fill=B, w=0)
    g.path(curve(lambda e: e, es, X, Y), w=1.3)
    g.path(curve(lambda e: 2 * e * (1 - e), es, X, Y), w=1.5)
    g.path(curve(lambda e: 2 * e, np.linspace(0, 0.5, 2), X, Y), w=1.1, dash='3 2')
    g.line(X(0.2), 122, X(0.2), Y(0.4), w=0.8, dash='1.5 1.5')
    g.circle(X(0.2), Y(0.32), 2.4, A, 1)
    g.dot(X(0.2), Y(0.2), 1.6)
    g.dot(X(0.2), Y(0.4), 1.6)
    for e in (0.1, 0.2, 0.3, 0.4):
        g.text(X(e), 131, f'{e:g}', 7)
    g.text(X(0.5) + 3, Y(1.0) + 6, '2ε*', 7.5, 'start')
    g.text(X(0.5) + 3, Y(0.5) + 3, '2ε*(1−ε*)', 7.5, 'start')
    g.text(X(0.5) - 6, Y(0.5) + 16, 'ε*', 7.5, 'start')
    g.text(194, 76, 'ε* = 0.2:', 8)
    g.text(194, 88, '1-NN ≤ 0.32', 8)
    g.text(194, 100, 'loose 2ε* = 0.40', 8)
    g.text(194, 124, 'n → ∞ only', 7.5)


@fig(50206)
def _(g):   # unit square with the 0.1 neighbour square; bars of l against d
    g.rect(14, 26, 80, 80, PAPER, rx=0)
    g.rect(48, 56, 8, 8, A, w=1, rx=0)
    for (u, v) in [(0.2, 0.8), (0.7, 0.2), (0.85, 0.7), (0.3, 0.3), (0.6, 0.85), (0.15, 0.5), (0.9, 0.4)]:
        g.dot(14 + 80 * u, 106 - 80 * v, 1.3)
    g.text(54, 18, 'd = 2: ℓ = 0.1', 8)
    g.text(54, 120, 'k = 10 of n = 1000', 7.5)
    g.text(166, 14, 'ℓ ≈ (k/n)^(1/d)', 8)
    for i, (d, v) in enumerate([(2, 0.1), (10, 0.63), (100, 0.955), (1000, 0.9954)]):
        y = 26 + 19 * i
        g.text(130, y + 8, f'd = {d}', 7.5, 'end')
        g.rect(134, y, 76, 11, 'none', w=0.8, rx=1)
        g.rect(134, y, 76 * v, 11, A, w=0, rx=1)
        g.text(236, y + 8, f'{v:g}', 7, 'end')
    g.text(178, 120, 'stay local: n = k·10ᵈ', 8)
    g.text(178, 134, 'sd/mean ≈ 1.18/√d → 0', 8)


@fig(50207)
def _(g):   # pairwise distance grows, distance to the plane does not
    X = lambda x: 18 + 30 * x
    Y = lambda y: 118 - 30 * y
    g.axes(18, 118, 140, 18)
    g.line(X(0), Y(1), X(4), Y(1), w=1.8)
    g.text(X(4), Y(1) + 11, 'wᵀx + b = 0', 7.5, 'end')
    a, b = (1.0, 2.0), (3.0, 2.4)
    g.line(X(a[0]), Y(a[1]), X(b[0]), Y(b[1]), w=1.2, dash='3 2')
    g.line(X(a[0]), Y(a[1]), X(a[0]), Y(1), w=1.2, dash='1.5 1.5')
    g.line(X(b[0]), Y(b[1]), X(b[0]), Y(1), w=1.2, dash='1.5 1.5')
    g.mango(X(a[0]), Y(a[1]), A, 1.0)
    g.mango(X(b[0]), Y(b[1]), A, 1.0)
    g.text(X(2), Y(2.2) - 9, 'far apart', 7.5)
    g.text(X(1) + 4, Y(1.5) + 3, 'near', 7.5, 'start')
    g.text(190, 14, 'uniform in [0,1]ᵈ', 8)
    g.text(150, 30, 'd', 7.5, 'start')
    g.text(190, 30, 'pair', 7.5)
    g.text(226, 30, 'plane', 7.5)
    g.line(146, 34, 236, 34, w=0.8)
    for i, (d, p, q) in enumerate([(2, 0.52, 0.26), (10, 1.26, 0.24), (100, 4.07, 0.24), (1000, 12.9, 0.25)]):
        y = 45 + 12 * i
        g.text(150, y, str(d), 7.5, 'start')
        g.text(190, y, f'{p:g}', 7.5)
        g.text(226, y, f'{q:g}', 7.5)
    g.text(190, 108, 'nudge: ε‖w‖₁', 8)
    g.text(190, 120, '10⁻³ × 10⁶ = 1000', 8)
    g.text(80, 138, 'far from each other, close to the plane', 7.5)


# ---------------- Topic 03 ----------------
SWEETLINE = lambda x1: (4 - 3 * x1) / 2


@fig(50301)
def _(g):   # sweetness score line, w perpendicular, bias trick
    X = lambda x: 20 + 55 * x
    Y = lambda y: 124 - 44 * y
    g.axes(20, 124, 140, 12, 'yellowness x₁', 'softness x₂')
    g.path(f'M {X(0)} {Y(2)} L {X(1.3333)} {Y(0)} L {X(2.1)} {Y(0)} L {X(2.1)} {Y(2.4)} L {X(0.0)} {Y(2.4)} Z', fill=A, w=0, op=0.45)
    g.line(X(-0.05), Y(SWEETLINE(-0.05)), X(1.36), Y(SWEETLINE(1.36)), w=1.8)
    p0 = (0.6, SWEETLINE(0.6))
    sx, sy = X(p0[0]), Y(p0[1])
    g.line(sx, sy, sx + 0.768 * 30, sy - 0.640 * 30, w=1.5, arrow=True)
    g.text(sx + 26, sy - 24, 'w = (3, 2)', 8, 'start')
    for (u, v) in [(1.75, 1.2), (1.8, 0.4), (1.25, 2.0)]:
        g.mango(X(u), Y(v), A, 0.9)
    for (u, v) in [(0.3, 0.5), (0.6, 0.3), (0.2, 1.2)]:
        g.mango(X(u), Y(v), B, 0.9)
    g.text(X(1.6), Y(2.25), 'sweet side', 7.5)
    g.text(150, 26, 's = 3x₁ + 2x₂ − 4', 8, 'start')
    g.text(150, 38, 'line s = 0, w ⟂ line', 8, 'start')
    g.text(150, 50, 'distance s/‖w‖', 8, 'start')
    g.text(150, 74, 'bias trick: (x, 1)', 8, 'start')
    # 1-d lift: sour at 1, sweet at 3, threshold 2
    Z = lambda x: 152 + 20 * x
    g.line(Z(0), 100, Z(4), 100, w=1)
    for v in (0, 1, 2, 3, 4):
        g.line(Z(v), 98, Z(v), 102, w=0.8)
        g.text(Z(v), 111, str(v), 7)
    g.mango(Z(1), 92, B, 0.9)
    g.mango(Z(3), 92, A, 0.9)
    g.line(Z(2), 84, Z(2), 104, w=1.2, dash='2 1.5')
    g.text(Z(2), 124, 'w̃ = (1, −2): cut at 2', 8)


def mangoline(g, X, Y):
    g.line(X(0), Y(2), X(1.3333), Y(0), w=1.8)


@fig(50302)
def _(g):   # four mangoes, label x score
    X = lambda x: 22 + 52 * x
    Y = lambda y: 124 - 48 * y
    g.axes(22, 124, 140, 14, 'x₁', 'x₂')
    g.line(X(0), Y(2), X(1.3333), Y(0), w=1.8)
    g.text(X(1.36) + 3, Y(0.12), 's = 0', 7.5, 'start')
    pts = [((2, 1.5), 1, '+5'), ((0.4, 0.5), -1, '+1.8'), ((0.8, 0.7), 1, '−0.6'), ((0.15, 2), -1, '−0.45')]
    for (u, v), y, z in pts:
        g.mango(X(u), Y(v), A if y > 0 else B, 1.0)
        if z.startswith('−'):
            g.circle(X(u), Y(v), 9, w=1.1)
    g.text(X(0.15) + 12, Y(2) + 3, 'sour bought', 7.5, 'start')
    g.text(X(0.8) + 11, Y(0.7) + 8, 'sweet missed', 7.5, 'start')
    g.text(190, 18, 'y · s', 8)
    for i, ((u, v), y, z) in enumerate(pts):
        yy = 34 + 14 * i
        g.text(150, yy, f'({u:g}, {v:g})', 7.5, 'start')
        g.text(226, yy, z, 8, 'end')
    g.rect(150, 92, 84, 34, C)
    g.text(192, 105, 'y·wᵀx > 0: right', 8)
    g.text(192, 119, '≤ 0: mistake', 8)


@fig(50303)
def _(g):   # one update drawn geometrically
    O = (60, 76)
    u = 22
    P = lambda x, y: (O[0] + u * x, O[1] - u * y)
    g.line(O[0] - 52, O[1], O[0] + 62, O[1], w=0.8)
    g.line(O[0], O[1] + 58, O[0], O[1] - 66, w=0.8)
    def boundary(w, dash):
        d = np.array([-w[1], w[0]]) / np.hypot(*w) * 2.5
        g.line(*P(*(-d)), *P(*d), w=1.4, dash=dash)
    boundary((1, -1), '3 2')
    boundary((2, 1), None)
    g.line(*P(0, 0), *P(1, -1), w=1.3, arrow=True)
    g.line(*P(0, 0), *P(2, 1), w=1.8, arrow=True)
    g.line(*P(1, -1), *P(2, 1), w=0.9, dash='1.5 1.5')
    g.mango(*P(1, 2), A, 1.1)
    g.text(P(1, 2)[0] + 8, P(1, 2)[1] + 3, 'x = (1, 2)', 7.5, 'start')
    g.text(P(1, -1)[0] + 4, P(1, -1)[1] + 9, 'old w', 7.5, 'start')
    g.text(P(2, 1)[0] + 4, P(2, 1)[1] + 3, 'new w', 7.5, 'start')
    g.text(150, 24, 'y wᵀx = −1 ≤ 0', 8, 'start')
    g.text(150, 38, 'w ← w + y x', 8, 'start')
    g.text(150, 52, '   = (2, 1)', 8, 'start')
    g.text(150, 66, 'y wᵀx = 4 > 0', 8, 'start')
    g.rect(146, 82, 90, 36, C)
    g.text(191, 96, 'one update adds', 8)
    g.text(191, 109, '‖x‖² = 5 to y wᵀx', 8)
    g.text(120, 138, 'dashed: old boundary, solid: new', 7.5)


@fig(50304)
def _(g):   # unit ball, four mangoes, margin 0.566 at 45 degrees
    O, u = (66, 74), 52
    P = lambda x, y: (O[0] + u * x, O[1] - u * y)
    g.circle(*O, u, w=1, dash='2 2')
    g.line(O[0] - 60, O[1], O[0] + 60, O[1], w=0.7)
    g.line(O[0], O[1] + 60, O[0], O[1] - 64, w=0.7)
    s = 1.15
    g.line(*P(-s / math.sqrt(2), s / math.sqrt(2)), *P(s / math.sqrt(2), -s / math.sqrt(2)), w=1.8)
    for off in (0.566, -0.566):
        c = np.array([1, 1]) / math.sqrt(2) * off
        dvec = np.array([-1, 1]) / math.sqrt(2) * 0.95
        g.line(*P(*(c - dvec)), *P(*(c + dvec)), w=1, dash='3 2')
    g.line(*P(0, 0), *P(0.36, 0.36), w=1.5, arrow=True)
    g.text(P(0.36, 0.36)[0] - 4, P(0.36, 0.36)[1] - 3, 'w*', 8, 'end')
    for (x, y), lab in zip([(0.6, 0.6), (0.2, 0.8), (-0.6, -0.2), (-0.1, -0.7)], [1, 1, -1, -1]):
        g.mango(*P(x, y), A if lab > 0 else B, 1.0)
    g.text(O[0], 140, '‖x‖ ≤ 1,  ‖w*‖ = 1', 7.5)
    g.text(178, 18, 'yᵢ xᵢᵀw*', 8)
    for i, v in enumerate(['0.849', '0.707', '0.566', '0.566']):
        g.text(178, 33 + 12 * i, v, 8)
    g.rect(140, 86, 92, 38, C)
    g.text(186, 100, 'γ = min = 0.566', 8)
    g.text(186, 115, '1/γ² ≈ 3.1', 8)


@fig(50305)
def _(g):   # M*gamma vs sqrt(M), crossing at 1/gamma^2
    gam = 0.3
    X = lambda m: 24 + 6 * m
    Y = lambda v: 120 - 16 * v
    g.axes(24, 120, 162, 12, 'M (updates)', '')
    ms = np.linspace(0, 21, 85)
    g.path(curve(lambda m: math.sqrt(m), ms, X, Y), w=1.6)
    g.path(curve(lambda m: gam * m, ms, X, Y), w=1.4, dash='4 2')
    mc = 1 / gam ** 2
    g.line(X(mc), 120, X(mc), Y(math.sqrt(mc)), w=0.9, dash='1.5 1.5')
    g.circle(X(mc), Y(math.sqrt(mc)), 2.4, A, 1)
    g.text(X(mc), 131, '1/γ² ≈ 11', 7.5)
    g.text(X(21) + 2, Y(math.sqrt(21)) + 9, '√M', 8, 'start')
    g.text(X(21) + 2, Y(gam * 21) + 3, 'Mγ', 8, 'start')
    g.text(X(0) + 6, 18, 'γ = 0.3', 7.5, 'start')
    g.text(200, 50, 'Mγ ≤ wᵀw*', 8)
    g.text(200, 62, '≤ ‖w‖ ≤ √M', 8)
    g.rect(170, 74, 62, 22, C)
    g.text(201, 89, 'M ≤ 1/γ²', 9)
    g.text(201, 112, 'hand-run: 5', 7.5)
    g.text(201, 123, 'bound R²/γ² = 30', 7.5)


@fig(50306)
def _(g):   # XOR corners, crossed line, curved fix
    X = lambda x: 30 + 80 * x
    Y = lambda y: 112 - 80 * y
    g.line(X(-0.2), Y(0), X(1.3), Y(0), w=0.8)
    g.line(X(0), Y(-0.2), X(0), Y(1.25), w=0.8)
    g.text(X(1.3), Y(0) + 10, 'x₁', 8, 'end')
    g.text(X(0) + 3, Y(1.25) + 2, 'x₂', 8, 'start')
    xa = np.linspace(-0.15, 0.36, 40)
    g.path(curve(lambda x: (1 - 2 * x) / (2 - 5 * x), xa, X, Y), w=1.4, dash='4 2')
    xb = np.linspace(0.47, 1.25, 40)
    g.path(curve(lambda x: (1 - 2 * x) / (2 - 5 * x), xb, X, Y), w=1.4, dash='4 2')
    g.line(X(-0.15), Y(0.25), X(1.25), Y(0.9), w=1.1)
    g.text(X(0.55), Y(0.62) - 2, '✗', 10)
    for (u, v), y in [((0, 1), 1), ((1, 0), 1), ((0, 0), -1), ((1, 1), -1)]:
        g.mango(X(u), Y(v), A if y > 0 else B, 1.2)
    g.text(X(0) - 4, Y(0) + 11, '(0,0)', 7, 'end')
    g.text(X(1) + 3, Y(1) - 7, '(1,1)', 7, 'start')
    g.text(150, 10, 'x₁ yellow?  x₂ soft?', 7.5, 'start')
    g.text(150, 22, 'b < 0, w₁ + b > 0,', 8, 'start')
    g.text(150, 34, 'w₂ + b > 0, w₁+w₂+b < 0', 7.5, 'start')
    g.text(150, 46, '⇒ w₁+w₂+2b > 0 and < 0', 7.5, 'start')
    g.text(150, 66, 'add x₁x₂: 12 passes', 8, 'start')
    g.rect(146, 74, 92, 24, C)
    g.text(192, 89, '2x₁+2x₂−5x₁x₂−1', 8)
    g.text(192, 112, 'corners: −1, +1, +1, −2', 7.5)
    g.text(192, 128, 'dashed: curved boundary', 7.5)


def main():
    body = ',\n'.join(f'  {k}: {json.dumps(v, ensure_ascii=False)}' for k, v in sorted(FIGS.items()))
    with open(os.path.join(ROOT, 'figs_ml_fix_1.js'), 'w') as fh:
        fh.write('/* sticker fixes for group 1 (topics 01-03), generated by scripts/figs_ml_fix_1.py (overrides figs_ml_cards.js by card id) */\n'
                 f'window.FIGS_ML_CARD = Object.assign(window.FIGS_ML_CARD || {{}}, {{\n{body}\n}});\n')
    print(len(FIGS), 'figures')


if __name__ == '__main__':
    main()
