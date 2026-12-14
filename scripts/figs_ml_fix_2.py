"""Sticker fixes for ML notebook group 2 (topics 04, 05, 06; cards 50401-50407, 50501-50506, 50601-50605).
Each sticker is redrawn in the cards' 240 x 145 frame to show the Manim lecture's key visual for that card, with the
lecture's own numbers. Conventions as scripts/figs_ml_cards.py: ink = currentColor, fills var(--fig-a) pink (sweet),
var(--fig-b) blue (sour), var(--fig-c) faint lavender, var(--fig-paper); text sizes inline in viewBox units (>= 7).
Run: cd scripts && python3 figs_ml_fix_2.py  ->  ../figs_ml_fix_2.js"""
import json, math, os, random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A, B, C, PAPER, INK = 'var(--fig-a)', 'var(--fig-b)', 'var(--fig-c)', 'var(--fig-paper)', 'currentColor'
SW = 1.35          # base stroke width (cards x 1.35)
FS = 8.0           # default label size


def sig(z):
    return 1 / (1 + math.exp(-z))


def beta_pdf(t, a, b):
    if t <= 0 or t >= 1:
        return 0.0
    lb = math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b)
    return math.exp((a - 1) * math.log(t) + (b - 1) * math.log(1 - t) - lb)


def gauss(x, m, v):
    return math.exp(-(x - m) ** 2 / (2 * v)) / math.sqrt(2 * math.pi * v)


class Fig:
    def __init__(self, cid):
        self.cid, self.el = cid, []

    # ---- primitives
    def add(self, s):
        self.el.append(s)

    def line(self, x1, y1, x2, y2, w=SW, dash=None, arrow=False, op=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        a = f' marker-end="url(#arr-{self.cid})"' if arrow else ''
        o = f' opacity="{op}"' if op else ''
        self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="{w:.2f}"{d}{a}{o}/>')

    def path(self, pts, w=1.62, dash=None, fill='none', close=False, op=None):
        d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + (' Z' if close else '')
        ds = f' stroke-dasharray="{dash}"' if dash else ''
        o = f' fill-opacity="{op}"' if op else ''
        st = f' stroke="{INK}" stroke-width="{w:.2f}"' if w else ' stroke="none"'
        self.add(f'<path d="{d}" fill="{fill}"{o}{st}{ds}/>')

    def rect(self, x, y, w, h, fill=C, sw=SW, rx=0, dash=None):
        ds = f' stroke-dasharray="{dash}"' if dash else ''
        st = f' stroke="{INK}" stroke-width="{sw:.2f}"' if sw else ' stroke="none"'
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}"{st}{ds}/>')

    def circle(self, x, y, r, fill=PAPER, sw=SW, dash=None):
        ds = f' stroke-dasharray="{dash}"' if dash else ''
        st = f' stroke="{INK}" stroke-width="{sw:.2f}"' if sw else ' stroke="none"'
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}"{st}{ds}/>')

    def ellipse(self, x, y, rx, ry, fill=C, sw=SW, op=None):
        o = f' fill-opacity="{op}"' if op else ''
        self.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}"{o} stroke="{INK}" stroke-width="{sw:.2f}"/>')

    def text(self, x, y, s, size=FS, anchor='start'):
        s = s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" style="font-size:{size:.2f}px" text-anchor="{anchor}" fill="{INK}">{s}</text>')

    def mango(self, x, y, fill=A, s=0.8):
        self.add(f'<g transform="translate({x:.1f} {y:.1f}) rotate(-15) scale({s})"><path d="M -6 1 C -6.5 -4 1 -6 5.5 -2.5 C 8 0 6 4.5 0.5 4.6 C -3.5 4.7 -6 3.6 -6 1 Z" fill="{fill}" stroke="{INK}" stroke-width="{SW:.2f}"/><path d="M -4.6 -2.6 L -6 -4.6" fill="none" stroke="{INK}" stroke-width="{SW:.2f}"/></g>')

    # ---- plotting
    def axes(self, x0, y0, x1, y1, xr, yr):
        """plot box (x0,y1 top-left .. x1,y0 bottom-right in px) for data ranges xr, yr; draws the two axes"""
        self.box = (x0, y0, x1, y1, xr, yr)
        self.line(x0, y0, x1 + 4, y0, arrow=True)
        self.line(x0, y0, x0, y1 - 4, arrow=True)

    def X(self, v):
        x0, y0, x1, y1, xr, yr = self.box
        return x0 + (v - xr[0]) / (xr[1] - xr[0]) * (x1 - x0)

    def Y(self, v):
        x0, y0, x1, y1, xr, yr = self.box
        return y0 - (v - yr[0]) / (yr[1] - yr[0]) * (y0 - y1)

    def curve(self, f, a, b, n=120, **kw):
        pts = [(self.X(a + (b - a) * k / n), self.Y(f(a + (b - a) * k / n))) for k in range(n + 1)]
        self.path(pts, **kw)
        return pts

    def area(self, f, a, b, fill, n=120):
        pts = [(self.X(a), self.Y(0))] + [(self.X(a + (b - a) * k / n), self.Y(f(a + (b - a) * k / n))) for k in range(n + 1)] + [(self.X(b), self.Y(0))]
        self.path(pts, w=0, fill=fill, close=True)

    def xtick(self, v, lab=None, size=7.2):
        x, y = self.X(v), self.box[1]
        self.line(x, y - 2, x, y + 2)
        self.text(x, y + 9, lab if lab is not None else f'{v:g}', size, 'middle')

    def ytick(self, v, lab=None, size=7.2):
        x, y = self.box[0], self.Y(v)
        self.line(x - 2, y, x + 2, y)
        self.text(x - 4, y + 2.5, lab if lab is not None else f'{v:g}', size, 'end')

    def svg(self):
        m = (f'<defs><marker id="arr-{self.cid}" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" '
             f'orient="auto-start-reverse"><path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="currentColor"/></marker></defs>')
        return f'<svg class="card-fig" role="img" viewBox="0 0 240 145">{m}{"".join(self.el)}</svg>'


F = {}


def fig(cid):
    def deco(fn):
        f = Fig(cid)
        fn(f)
        F[cid] = f.svg()
        return fn
    return deco


# ======================= Topic 04 =======================
@fig(50401)
def _(f):
    MU0, MU1, V = -1.0, 1.2, 0.64
    xb = (MU0 + MU1) / 2
    f.text(62, 11, 'generative: P(x | y) P(y)', 7.6, 'middle')
    f.axes(12, 100, 112, 22, (-3.2, 3.2), (0, 0.55))
    f.area(lambda x: 0.5 * gauss(x, MU0, V), -3.2, 3.2, B)
    f.area(lambda x: 0.5 * gauss(x, MU1, V), -3.2, 3.2, A)
    f.curve(lambda x: 0.5 * gauss(x, MU0, V), -3.2, 3.2, w=1.3)
    f.curve(lambda x: 0.5 * gauss(x, MU1, V), -3.2, 3.2, w=1.3)
    f.text(f.X(MU0) - 6, f.Y(0.3) - 2, 'sour', 7.4, 'end')
    f.text(f.X(MU1) + 8, f.Y(0.3) - 2, 'sweet', 7.4, 'start')
    rnd = random.Random(4)
    for k in range(10):
        sw = k % 2 == 0
        v = max(-3, min(3, rnd.gauss(MU1 if sw else MU0, 0.8)))
        f.circle(f.X(v), 96, 2.1, A if sw else B, 1.0)
    f.line(f.X(xb), 100, f.X(xb), 24, w=1.1, dash='3 2')
    f.text(62, 112, 'x = softness', 7.2, 'middle')
    f.text(178, 11, 'discriminative: P(y | x)', 7.6, 'middle')
    f.axes(132, 100, 230, 22, (-3.2, 3.2), (0, 1))
    post = lambda x: 1 / (1 + math.exp(-((MU1 - MU0) / V * x + (MU0 ** 2 - MU1 ** 2) / (2 * V))))
    f.curve(post, -3.2, 3.2, w=1.8)
    f.ytick(1, '1'); f.ytick(0.5, '½')
    f.line(f.X(xb), 100, f.X(xb), 24, w=1.1, dash='3 2')
    f.text(181, 112, 'x = softness', 7.2, 'middle')
    f.text(120, 136, 'same boundary: where P(sweet | x) = ½', 8, 'middle')


@fig(50402)
def _(f):
    L = lambda t: math.comb(10, 4) * t ** 4 * (1 - t) ** 6
    f.axes(30, 112, 222, 18, (0, 1), (0, 0.3))
    f.area(L, 0, 1, C)
    f.curve(L, 0, 1, w=1.8)
    f.line(f.X(0.4), 112, f.X(0.4), f.Y(L(0.4)), w=1.0, dash='3 2')
    f.circle(f.X(0.4), f.Y(L(0.4)), 2.6, A, 1.1)
    f.circle(f.X(0.5), f.Y(L(0.5)), 2.1, PAPER, 1.0)
    f.circle(f.X(0.3), f.Y(L(0.3)), 2.1, PAPER, 1.0)
    f.text(f.X(0.4) + 5, f.Y(L(0.4)) - 4, 'θ̂ = 4/10 = 0.4, height 0.251', 7.6)
    f.text(f.X(0.5) + 5, f.Y(L(0.5)) + 2, '0.205', 7.2)
    f.text(f.X(0.3) - 5, f.Y(L(0.3)) + 2, '0.200', 7.2, 'end')
    for v in (0, 0.3, 0.4, 0.5, 1):
        f.xtick(v)
    f.text(34, 14, 'P(D; θ), 4 sweet and 6 sour of 10', 7.6)
    f.text(222, 133, 'θ = share of sweet', 7.4, 'end')


@fig(50403)
def _(f):
    f.axes(30, 104, 214, 18, (0, 100), (0.38, 0.52))
    f.line(f.X(0), f.Y(0.4), f.X(100), f.Y(0.4), w=0.8, dash='2 2')
    for m, w in ((0, 1.9), (1, 1.4), (5, 1.4), (20, 1.4)):
        f.curve(lambda n, m=m: (0.4 * n + m) / (n + 2 * m) if m else 0.4, 0, 100, w=w, dash='4 2' if m == 20 else None)
    f.text(216, f.Y(0.4) + 2.5, 'MLE', 7.2)
    f.ytick(0.4, '0.4'); f.ytick(0.5, '½')
    f.xtick(0, '0'); f.xtick(50, '50'); f.xtick(100, '100')
    f.text(36, 14, '(sweet + m)/(n + 2m), crate truly 40 % sweet', 7.4)
    f.text(214, 126, 'n = real tastings', 7.4, 'end')
    f.text(30, 140, '5 sweet of 5:  MLE 1,  m = 1 gives 6/7 ≈ 0.857', 7.6)
    for m, n in ((20, 70), (5, 30), (1, 9)):
        f.text(f.X(n) + 3, f.Y((0.4 * n + m) / (n + 2 * m)) - 4, f'm = {m}', 7.2)


@fig(50404)
def _(f):
    f.axes(18, 112, 226, 16, (0, 1), (0, 3.4))
    prior = lambda t: beta_pdf(t, 3, 3)
    lik = lambda t: beta_pdf(t, 5, 7)          # theta^4 (1-theta)^6 rescaled to area 1
    postr = lambda t: beta_pdf(t, 7, 9)
    f.area(postr, 0, 1, A)
    f.curve(postr, 0, 1, w=1.9)
    f.curve(prior, 0, 1, w=1.4, dash='4 3')
    f.curve(lik, 0, 1, w=1.0)
    for v in (0, 0.4, 0.5, 1):
        f.xtick(v)
    f.text(f.X(0.62), f.Y(1.72), 'prior Beta(3, 3), peak 0.5', 7.4)
    f.text(f.X(0.0) + 4, f.Y(3.25), 'likelihood', 7.4)
    f.text(f.X(0.0) + 4, f.Y(3.25) + 11.5, 'peak 0.4', 7.4)
    f.text(f.X(0.47) + 6, f.Y(3.25), 'posterior Beta(7, 9), peak 0.43', 7.4)
    f.text(120, 135, '4 sweet, 6 sour: Beta(3 + 4, 3 + 6) = Beta(7, 9)', 7.8, 'middle')


@fig(50405)
def _(f):
    f.axes(18, 110, 226, 16, (0, 1), (0, 3.4))
    f.curve(lambda t: beta_pdf(t, 3, 3), 0, 1, w=1.3, dash='4 3')
    f.area(lambda t: beta_pdf(t, 7, 9), 0, 1, A)
    f.curve(lambda t: beta_pdf(t, 7, 9), 0, 1, w=1.9)
    f.line(f.X(0.4), 110, f.X(0.4), 22, w=0.9)
    mp = 6 / 14
    f.line(f.X(mp), 110, f.X(mp), f.Y(beta_pdf(mp, 7, 9)), w=1.0, dash='2 2')
    f.circle(f.X(mp), f.Y(beta_pdf(mp, 7, 9)), 2.6, PAPER, 1.2)
    f.text(f.X(mp) + 6, f.Y(beta_pdf(mp, 7, 9)) - 2, 'MAP = 6/14 = 0.429', 7.6)

    f.text(f.X(0.72), f.Y(1.4), 'prior Beta(3, 3)', 7.4)
    for v in (0, 1):
        f.xtick(v)
    f.xtick(0.4, 'MLE 0.4')
    f.text(120, 135, 'MAP = (4 + 3 − 1)/(10 + 3 + 3 − 2) = 6/14', 7.8, 'middle')


@fig(50406)
def _(f):
    f.axes(18, 108, 226, 14, (0, 1), (0, 3.4))
    p = lambda t: beta_pdf(t, 7, 9)
    for k in range(4, 37):
        t = k / 40
        f.rect(f.X(t) - 2.0, f.Y(p(t)), 4.0, f.Y(0) - f.Y(p(t)), fill=B if t < 0.4375 else C, sw=0.6)
    f.curve(p, 0, 1, w=1.6)
    for v in (0, 1):
        f.xtick(v)
    # three markers on the θ axis, labels stacked on the right with leaders
    marks = ((0.4, 'MLE 0.4', 54), (6 / 14, 'MAP 0.429', 41), (0.4375, 'mean 7/16 = 0.4375', 28))
    for t, lab, yy in marks:
        f.line(f.X(t), 108, f.X(t), yy + 2, w=0.8, dash='2 2')
        f.text(f.X(0.6), yy + 2.5, lab, 7.4)
        f.line(f.X(t), yy, f.X(0.59), yy, w=0.6)
    f.text(f.X(0.75), 80, 'posterior', 7.4, 'middle')
    f.text(f.X(0.75), 91.5, 'Beta(7, 9)', 7.4, 'middle')
    f.text(120, 128, 'every θ votes: ∫ θ P(θ | D) dθ = 0.4375', 7.8, 'middle')
    f.text(120, 140, 'two more sweet: E[θ²] = 0.206, not 0.4375² = 0.191', 7.4, 'middle')


@fig(50407)
def _(f):
    fit = lambda w: 14 * w * w - 38.2 * w + 26.14
    pen = lambda w: 14 * w * w
    f.axes(26, 110, 222, 16, (0, 1.6), (0, 40))
    f.curve(fit, 0, 1.6, w=1.4)
    f.curve(pen, 0, 1.6, w=1.2, dash='4 3')
    f.curve(lambda w: fit(w) + pen(w), 0, 1.6, w=2.0)
    for wv, lab in ((19.1 / 14, '1.364'), (19.1 / 28, '0.682')):
        f.line(f.X(wv), 110, f.X(wv), f.Y(fit(wv) + (pen(wv) if lab == '0.682' else 0)), w=0.9, dash='2 2')
        f.xtick(wv, lab)
    f.xtick(0, '0')
    f.text(f.X(0.03), f.Y(31), 'data fit Σ(yᵢ − w xᵢ)²', 7.4)
    f.text(f.X(1.6), f.Y(38.5), 'penalty 14 w²', 7.4, 'end')
    f.text(f.X(0.42), f.Y(19.2), 'total', 7.4, 'end')
    f.text(f.X(1.6), 123, 'w', 7.6, 'end')
    f.text(120, 138, 'MLE = least squares 1.364;  MAP (ridge, λ = 14) 0.682', 7.6, 'middle')


# ======================= Topic 05 =======================
@fig(50501)
def _(f):
    x0, y0, s = 14, 10, 9.2
    rnd = random.Random(7)
    for i in range(10):
        for j in range(10):
            f.rect(x0 + i * s, y0 + j * s, s, s, fill=PAPER if (i, j) != (6, 3) else C, sw=0.5)
    f.rect(x0 + 6 * s, y0 + 3 * s, s, s, fill=C, sw=1.6)
    pts = set()
    while len(pts) < 34:
        i, j = rnd.randrange(10), rnd.randrange(10)
        if (i, j) != (6, 3):
            pts.add((i, j))
    for i, j in sorted(pts):
        sweet = (i + (9 - j)) > 9 + rnd.choice((-2, -1, 0, 1, 2))
        f.circle(x0 + i * s + s / 2, y0 + j * s + s / 2, 2.3, A if sweet else B, 0.8)
    f.text(x0 + 5 * s, y0 + 10 * s + 10, 'colour (10 levels)', 7.4, 'middle')
    f.text(x0 + 10 * s + 5, y0 + 3 * s + 7, '← query x', 7.4)
    f.text(112, 59, '|B| = 0: P̂ = |C|/|B| = 0/0', 7.4)
    f.text(112, 72, 'n = 1000, K = 10:', 7.6)
    f.text(112, 85, 'E|B| = n / Kᵈ', 7.6)
    f.text(112, 101, 'd = 2:  E|B| = 10', 7.4)
    f.text(112, 114, 'd = 4:  E|B| = 0.1, empty 90 %', 7.4)
    f.text(112, 127, 'd = 7:  no twin, ever', 7.4)
    f.circle(118, 15, 2.3, A, 0.8); f.text(123, 17.5, 'sweet', 7.2)
    f.circle(156, 15, 2.3, B, 0.8); f.text(161, 17.5, 'sour', 7.2)


@fig(50502)
def _(f):
    f.circle(70, 26, 15, A, 1.6)
    f.text(70, 29, 'taste y', 7.8, 'middle')
    kids = ((22, 'colour'), (70, 'softness'), (118, 'smell'))
    for x, lab in kids:
        f.ellipse(x, 92, 21, 11, C, 1.4)
        f.text(x, 94.5, lab, 7.4, 'middle')
        dx, dy = x - 70, 92 - 26
        d = math.hypot(dx, dy)
        f.line(70 + dx / d * 15, 26 + dy / d * 15, x - dx / d * 13, 92 - dy / d * 13, w=1.3, arrow=True)
    for xa, xb in ((43, 49), (91, 97)):
        f.line(xa, 88, xb, 96, w=0.9); f.line(xa, 96, xb, 88, w=0.9)
    f.text(70, 116, 'no arrows between clues', 7.4, 'middle')
    f.text(70, 132, 'P(x | y) = ∏ P(xₐ | y)', 8, 'middle')
    f.text(152, 28, 'Overall:', 7.6)
    f.text(152, 42, 'P(Y, F) = 0.37', 7.6)
    f.text(152, 54, 'P(Y) P(F) = 0.2475', 7.6)
    f.text(152, 70, 'correlated overall,', 7.4)
    f.text(152, 82, 'independent', 7.4)
    f.text(152, 94, 'given the taste', 7.4)


@fig(50503)
def _(f):
    f.axes(26, 108, 222, 18, (0, 3), (0, 0.75))
    vals0, vals1 = (0, 2 / 6, 4 / 6), (1 / 9, 3 / 9, 5 / 9)
    names = ('green', 'mixed', 'yellow')
    for k in range(3):
        c = 0.5 + k
        f.rect(f.X(c) - 17, f.Y(vals0[k]), 15, f.Y(0) - f.Y(vals0[k]) if vals0[k] else 0.01, fill=B, sw=1.1)
        f.rect(f.X(c) + 2, f.Y(vals1[k]), 15, f.Y(0) - f.Y(vals1[k]), fill=A, sw=1.1)
        f.text(f.X(c), 118, names[k], 7.4, 'middle')
    f.text(f.X(0.5) - 9.5, f.Y(0) - 3, '0', 7.2, 'middle')
    f.text(f.X(0.5) + 9.5, f.Y(1 / 9) - 3, '1/9', 7.2, 'middle')
    f.text(f.X(1.5) - 9.5, f.Y(2 / 6) - 3, '2/6', 7.2, 'middle')
    f.text(f.X(1.5) + 9.5, f.Y(3 / 9) - 3, '3/9', 7.2, 'middle')
    f.text(f.X(2.5) - 9.5, f.Y(4 / 6) - 3, '4/6', 7.2, 'middle')
    f.text(f.X(2.5) + 9.5, f.Y(5 / 9) - 3, '5/9', 7.2, 'middle')
    f.rect(32, 20, 8, 7, fill=B, sw=0.9); f.text(43, 26.5, 'l = 0 (MLE)', 7.4)
    f.rect(32, 32, 8, 7, fill=A, sw=0.9); f.text(43, 38.5, 'l = 1 (Laplace)', 7.4)
    f.text(30, 12, 'sweet colour die, counts (0, 2, 4)', 7.4)
    f.text(120, 136, '(count + l) / (6 + 3l): green is never 0', 7.8, 'middle')


@fig(50504)
def _(f):
    words = ('fragrant', 'sticky', 'fibrous', 'bruised')
    sw_, so_ = (7, 4, 2, 1), (2, 2, 5, 5)
    for gx, vals, fill, title in ((18, sw_, A, 'sweet die'), (128, so_, B, 'sour die')):
        base = 104
        f.line(gx, base, gx + 100, base)
        f.text(gx + 50, 14, title, 7.8, 'middle')
        for k, v in enumerate(vals):
            x = gx + 6 + k * 24
            h = v * 10.5
            f.rect(x, base - h, 16, h, fill=fill, sw=1.0)
            f.text(x + 8, base - h - 2.5, f'{v}/14', 7.2, 'middle')
            f.text(x + 8, base + 9, words[k][:5] + ('.' if len(words[k]) > 5 else ''), 7.0, 'middle')
    f.text(120, 128, 'note “fragrant, fragrant, fibrous”', 7.6, 'middle')
    f.text(120, 140, 'log-odds 2 ln(7/2) + ln(2/5) = 1.589  ⇒  0.831', 7.6, 'middle')


@fig(50505)
def _(f):
    V = 0.5
    f.axes(18, 104, 228, 20, (1.5, 9.5), (0, 0.62))
    f.area(lambda x: gauss(x, 4, V), 1.5, 9.5, B)
    f.area(lambda x: gauss(x, 7, V), 1.5, 9.5, A)
    f.curve(lambda x: gauss(x, 4, V), 1.5, 9.5, w=1.4, dash='4 3')
    f.curve(lambda x: gauss(x, 7, V), 1.5, 9.5, w=1.6)
    f.line(f.X(5.5), 104, f.X(5.5), 22, w=1.1, dash='2 2')
    for v in (2, 4, 5.5, 7, 9):
        f.xtick(v)
    f.text(f.X(4) - 24, f.Y(0.55), 'sour', 7.6, 'end')
    f.text(f.X(4) - 24, f.Y(0.55) + 11.5, 'μ = 4', 7.4, 'end')
    f.text(f.X(7) + 24, f.Y(0.55), 'sweet', 7.6)
    f.text(f.X(7) + 24, f.Y(0.55) + 11.5, 'μ = 7', 7.4)
    f.text(f.X(5.5), 15, 'switch at 5.5', 7.4, 'middle')
    f.text(120, 126, 'softness, both σ² = 0.5', 7.4, 'middle')
    f.text(120, 139, 'one bell per feature and class: mean, variance', 7.6, 'middle')


@fig(50506)
def _(f):
    f.axes(24, 116, 224, 14, (0, 6.5), (0, 5.2))
    sx, sy = 200 / 6.5, 102 / 5.2
    for (cx, cy, fill) in ((2, 2, B), (4, 3.5, A)):
        f.ellipse(f.X(cx), f.Y(cy), math.sqrt(0.8) * 1.15 * sx, math.sqrt(0.5) * 1.15 * sy, fill, 1.1, op=0.85)
        f.ellipse(f.X(cx), f.Y(cy), math.sqrt(0.8) * 0.6 * sx, math.sqrt(0.5) * 0.6 * sy, 'none', 0.8)
        f.circle(f.X(cx), f.Y(cy), 1.8, INK, 0)
    f.line(f.X(1.0), f.Y((15.75 - 2.5 * 1.0) / 3), f.X(6.2), f.Y((15.75 - 2.5 * 6.2) / 3), w=1.9)
    f.circle(f.X(3), f.Y(2.75), 2.2, PAPER, 1.1)
    f.text(f.X(2), f.Y(2) + 26, 'sour (2, 2)', 7.4, 'middle')
    f.text(f.X(4.2), f.Y(3.5) - 19, 'sweet (4, 3.5)', 7.4, 'middle')
    f.text(f.X(6.4), f.Y(1.25), '2.5x₁ + 3x₂', 7.4, 'end')
    f.text(f.X(6.4), f.Y(1.25) + 11.5, '= 15.75', 7.4, 'end')
    f.text(f.X(6.5), 126, 'x₁', 7.6, 'end')
    f.text(30, 16, 'x₂', 7.6)
    f.text(120, 140, 'shared spreads ⇒ w = (2.5, 3), b = −15.75; ○ = midpoint', 7.4, 'middle')


# ======================= Topic 06 =======================
@fig(50601)
def _(f):
    f.axes(20, 106, 226, 18, (-6, 6), (0, 1.0))
    f.line(f.X(-6), f.Y(1), f.X(6), f.Y(1), w=0.6, dash='2 3')
    f.line(f.X(0), 106, f.X(0), 20, w=0.6, dash='2 3')
    f.curve(sig, -6, 6, w=1.9)
    for z in (-4.6, -3.1, -1.6, -0.6, 0.7, 1.9):
        f.mango(f.X(z), f.Y(0) - 4, B, 0.75)
    for z in (-1.0, 0.4, 1.5, 2.6, 3.8, 5.0):
        f.mango(f.X(z), f.Y(1) + 0.5, A, 0.75)
    L = math.log(19)
    for z, lab in ((-L, '0.05'), (L, '0.95')):
        f.circle(f.X(z), f.Y(sig(z)), 2.2, PAPER, 1.1)
    f.circle(f.X(0), f.Y(0.5), 2.2, PAPER, 1.1)
    f.text(f.X(0) + 5, f.Y(0.5) + 3, 'σ(0) = ½', 7.4)
    f.text(f.X(L) + 5, f.Y(0.95) + 12, 'σ(2.94) = 0.95', 7.4)
    f.text(f.X(-L) + 2, f.Y(0.05) - 16, 'σ(−2.94) = 0.05', 7.4, 'end')
    f.xtick(-L, '−2.94'); f.xtick(0, '0'); f.xtick(L, '2.94')
    f.ytick(1, '1'); f.ytick(0, '0')
    f.text(120, 128, 'score z = wᵀx', 7.4, 'middle')
    f.text(120, 140, 'P(y | x) = σ(y wᵀx) = 1 / (1 + e^(−y wᵀx))', 7.6, 'middle')


@fig(50602)
def _(f):
    lo = lambda z: math.log1p(math.exp(-z))
    f.axes(16, 112, 226, 18, (-4, 3.5), (0, 4.1))
    f.line(f.X(0), 112, f.X(0), 22, w=0.6, dash='2 3')
    f.curve(lambda z: -z, -4, -0.3, w=0.9, dash='3 3')
    f.curve(lo, -4, 3.5, w=1.9)
    for z in (-2.94, 0, 2.2):
        f.circle(f.X(z), f.Y(lo(z)), 2.3, A, 1.1)
    f.text(f.X(-2.94) + 6, f.Y(lo(-2.94)) - 2, '3.0 (said 5 % sweet)', 7.4)
    f.text(f.X(0) + 8, f.Y(lo(0)) - 14, 'ln 2 = 0.693 (coin flip)', 7.4)
    f.text(f.X(2.2), f.Y(lo(2.2)) - 10, '0.105 (said 90 %)', 7.4, 'middle')
    f.text(f.X(-3.5) + 4, f.Y(3.75), '−z', 7.4)
    for z in (-2.94, 0, 2.2):
        f.xtick(z, f'{z:g}')
    f.text(24, 12, 'cost ln(1 + e^(−z))', 7.4)
    f.text(226, 134, 'margin z = y wᵀx', 7.4, 'end')
    f.text(226, 12, 'basket of four: ℓ 2.773 → 2.228', 7.4, 'end')


@fig(50603)
def _(f):
    XS = (-2, -1.2, -0.5, 0.4, 1.1, 2.3)
    f.axes(20, 106, 226, 18, (-2.6, 2.6), (0, 1.0))
    f.line(f.X(-2.6), f.Y(1), f.X(2.6), f.Y(1), w=0.6, dash='2 3')
    for x in XS:
        y = 1 if x > 0 else 0
        f.circle(f.X(x), f.Y(y), 2.6, A if y else B, 1.0)
    for w, lab, dash, lw in ((4.89, 'λ = 0.01: ŵ = 4.89', None, 1.9), (2.22, 'λ = 0.1: ŵ = 2.22', '5 2', 1.5), (0.82, 'λ = 1: ŵ = 0.82', '2 2', 1.4)):
        f.curve(lambda x, w=w: sig(w * x), -2.6, 2.6, w=lw, dash=dash)
    f.text(f.X(-2.5), f.Y(0.88), 'λ = 0.01: ŵ = 4.89', 7.4)
    f.text(f.X(-2.5), f.Y(0.75), 'λ = 0.1: ŵ = 2.22', 7.4)
    f.text(f.X(-2.5), f.Y(0.62), 'λ = 1: ŵ = 0.82', 7.4)
    f.text(f.X(1.0) + 6, f.Y(sig(0.82)) + 6, '0.694 at x = 1', 7.2)
    f.circle(f.X(1.0), f.Y(sig(0.82)), 1.9, PAPER, 1.0)
    f.xtick(-2, '−2'); f.xtick(0, '0'); f.xtick(1, '1'); f.xtick(2, '2')
    f.ytick(1, '1'); f.ytick(0.5, '½')
    f.text(120, 127, 'separable basket: the MLE runs to ∞', 7.4, 'middle')
    f.text(120, 139.5, 'minimise ℓ(w) + λw²:  λ = 1/(2σ²)', 7.6, 'middle')


@fig(50604)
def _(f):
    f.axes(20, 104, 226, 16, (-4, 4), (0, 1.0))
    f.path([(f.X(-4), f.Y(1)), (f.X(0), f.Y(1)), (f.X(0), f.Y(0)), (f.X(4), f.Y(0))], w=1.2, dash='4 3')
    f.curve(lambda z: sig(-z), -4, 4, w=1.9)
    pts = (('A', 2.5), ('B', 0.2), ('C', -1.5))
    for lab, z in pts:
        v = sig(-z)
        f.circle(f.X(z), f.Y(v), 2.5, A if lab != 'C' else B, 1.1)
    f.text(f.X(2.5) + 4, f.Y(sig(-2.5)) - 5, 'A 0.076', 7.4)
    f.text(f.X(0.2) + 5, f.Y(sig(-0.2)) - 2, 'B 0.450', 7.4)
    f.text(f.X(-1.5) - 5, f.Y(sig(1.5)) + 9, 'C 0.818', 7.4, 'end')
    f.text(f.X(-3.8), f.Y(1) - 4, 'Perceptron: 1 if z ≤ 0', 7.2)
    f.text(f.X(1.0), f.Y(0.72), 'logistic: σ(−z)', 7.4)
    f.xtick(-1.5, '−1.5'); f.xtick(0, '0'); f.xtick(2.5, '2.5')
    f.ytick(1, '1'); f.ytick(0.5, '½')
    f.text(226, 124, 'margin z', 7.4, 'end')
    f.text(120, 139, '−∇ℓ = Σ σ(−zᵢ) yᵢxᵢ = (−0.441, −1.012)', 7.6, 'middle')


@fig(50605)
def _(f):
    nb = lambda n: 0.19 + 0.20 * math.exp(-n / 45)
    lr = lambda n: 0.12 + 0.30 * math.exp(-n / 200)
    f.axes(26, 110, 224, 18, (0, 1000), (0.08, 0.42))
    f.curve(nb, 0, 1000, w=1.9)
    f.curve(lr, 0, 1000, w=1.7, dash='5 3')
    # crossing point
    lo_, hi = 50, 900
    for _ in range(60):
        mid = (lo_ + hi) / 2
        (lo_, hi) = (mid, hi) if nb(mid) < lr(mid) else (lo_, mid)
    nx = (lo_ + hi) / 2
    f.circle(f.X(nx), f.Y(nb(nx)), 2.3, PAPER, 1.1)
    f.line(f.X(nx), 110, f.X(nx), f.Y(nb(nx)), w=0.8, dash='2 2')
    f.xtick(0, '0'); f.xtick(nx, f'≈ {round(nx, -1):.0f}'); f.xtick(1000, '1000')
    f.text(f.X(500), f.Y(nb(500)) - 5, 'naive Bayes (solid)', 7.4)
    f.text(f.X(420), f.Y(lr(600)) + 12, 'logistic regression (dashed)', 7.4)
    f.text(f.X(150), f.Y(0.36), 'few data: NB better', 7.4)
    f.text(30, 14, 'test error', 7.4)
    f.text(224, 132, 'number of tasted mangoes n', 7.4, 'end')


def main():
    body = ',\n'.join(f'  {k}: {json.dumps(v, ensure_ascii=False)}' for k, v in sorted(F.items()))
    with open(os.path.join(ROOT, 'figs_ml_fix_2.js'), 'w') as fh:
        fh.write('/* sticker fixes for group 2, generated by scripts/figs_ml_fix_2.py (overrides figs_ml_cards.js by card id) */\n'
                 f'window.FIGS_ML_CARD = Object.assign(window.FIGS_ML_CARD || {{}}, {{\n{body}\n}});\n')
    print(len(F), 'figures')


if __name__ == '__main__':
    main()
