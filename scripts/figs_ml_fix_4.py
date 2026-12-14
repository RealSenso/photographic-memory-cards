"""Sticker drawings for ML topics 10-12 (cards 51001-51006, 51101-51105, 51201-51205), redrawn from the key visual of
each card's Manim lecture (topic_10 S1-S7, topic_11 S1-S6, topic_12 S1-S7) with the lecture's own numbers.
Same frame and conventions as scripts/figs_ml_cards.py: 240 x 145 viewBox, ink = currentColor, highlighters
var(--fig-a) pink, var(--fig-b) blue, var(--fig-c) lavender, var(--fig-paper); labels inline style font-size >= 7.
Every number is computed here (numpy) or copied from the lecture's verified tables (numbers11.py, verify_numbers.py).
Run: python3 scripts/figs_ml_fix_4.py  ->  figs_ml_fix_4.js"""
import json, math, os
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INK = 'currentColor'
PINK, BLUE, LAV, PAPER = 'var(--fig-a)', 'var(--fig-b)', 'var(--fig-c)', 'var(--fig-paper)'


def n(v):
    s = f'{v:.2f}'.rstrip('0').rstrip('.')
    return '0' if s == '-0' else s


def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def sub(base, s, size=7):
    """base with a subscript that stays at least 7 px"""
    return f'{esc(base)}<tspan dy="1.8" style="font-size:{size}px">{esc(s)}</tspan><tspan dy="-1.8"> </tspan>'


class Fig:
    def __init__(self, cid):
        self.cid, self.el = cid, []

    def line(self, x1, y1, x2, y2, w=1.35, dash=None, col=INK, arrow=False, cap='round'):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        a = f' marker-end="url(#arr-{self.cid})"' if arrow else ''
        self.el.append(f'<line x1="{n(x1)}" y1="{n(y1)}" x2="{n(x2)}" y2="{n(y2)}" stroke="{col}" stroke-width="{w}"'
                       f' stroke-linecap="{cap}"{d}{a}/>')

    def path(self, pts, w=1.35, dash=None, col=INK, fill='none', close=False, opacity=None):
        d = 'M' + ' L'.join(f'{n(x)},{n(y)}' for x, y in pts) + (' Z' if close else '')
        ds = f' stroke-dasharray="{dash}"' if dash else ''
        op = f' opacity="{opacity}"' if opacity else ''
        self.el.append(f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{w}" stroke-linejoin="round"'
                       f' stroke-linecap="round"{ds}{op}/>')

    def hl(self, pts, col=PINK, w=6):
        """highlighter stroke under a curve"""
        self.path(pts, w=w, col=col)

    def rect(self, x, y, w, h, fill=LAV, stroke='none', sw=0.8, rx=0, dash=None):
        ds = f' stroke-dasharray="{dash}"' if dash else ''
        self.el.append(f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" rx="{rx}" fill="{fill}" stroke="{stroke}"'
                       f' stroke-width="{sw}"{ds}/>')

    def circle(self, cx, cy, r, fill='none', stroke=INK, sw=1.0, dash=None):
        ds = f' stroke-dasharray="{dash}"' if dash else ''
        self.el.append(f'<circle cx="{n(cx)}" cy="{n(cy)}" r="{n(r)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{ds}/>')

    def dot(self, cx, cy, r=1.6, fill=INK):
        self.circle(cx, cy, r, fill=fill, stroke='none', sw=0)

    def text(self, x, y, t, size=7.5, anchor='start', raw=False, italic=False):
        it = ' font-style="italic"' if italic else ''
        self.el.append(f'<text x="{n(x)}" y="{n(y)}" style="font-size:{size}px" text-anchor="{anchor}"{it} fill="{INK}">'
                       f'{t if raw else esc(t)}</text>')

    def svg(self):
        defs = (f'<defs><marker id="arr-{self.cid}" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5"'
                f' orient="auto-start-reverse"><path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="{INK}"/></marker></defs>')
        return f'<svg class="card-fig" role="img" viewBox="0 0 240 145">{defs}{"".join(self.el)}</svg>'


class Ax:
    """data -> sticker coordinates"""
    def __init__(self, xr, yr, X, Y):
        self.x0, self.x1 = xr
        self.y0, self.y1 = yr
        self.X0, self.X1 = X           # left, right pixel
        self.Y0, self.Y1 = Y           # bottom, top pixel

    def px(self, x):
        return self.X0 + (x - self.x0) / (self.x1 - self.x0) * (self.X1 - self.X0)

    def py(self, y):
        return self.Y0 + (y - self.y0) / (self.y1 - self.y0) * (self.Y1 - self.Y0)

    def p(self, x, y):
        return self.px(x), self.py(y)

    def curve(self, xs, ys, ylo=None, yhi=None):
        lo = self.y0 if ylo is None else ylo
        hi = self.y1 if yhi is None else yhi
        return [self.p(x, min(max(y, lo), hi)) for x, y in zip(xs, ys)]

    def frame(self, f, xticks=(), yticks=(), xfmt=n, yfmt=n, size=7, w=0.9):
        f.line(self.X0, self.Y0, self.X1 + 3, self.Y0, w=w, arrow=True)
        f.line(self.X0, self.Y0, self.X0, self.Y1 - 3, w=w, arrow=True)
        for t in xticks:
            f.line(self.px(t), self.Y0, self.px(t), self.Y0 + 2.2, w=0.7)
            f.text(self.px(t), self.Y0 + 9, xfmt(t), size=size, anchor='middle')
        for t in yticks:
            f.line(self.X0 - 2.2, self.py(t), self.X0, self.py(t), w=0.7)
            f.text(self.X0 - 3.5, self.py(t) + 2.4, yfmt(t), size=size, anchor='end')


# ---------------------------------------------------------------- topic 10
def f51001():
    f = Fig(51001)
    f.text(120, 10, 'ERM = average loss + λ · complexity', 8.5, 'middle')
    a = Ax((0, 6), (0, 4), (14, 104), (100, 20))
    f.rect(12, 16, 96, 88, fill=PAPER, stroke=INK, sw=0.5, rx=3)
    pos = [(1, 2.6), (2, 3.0), (3, 2.9), (4.5, 3.4), (5, 3.6), (3.5, 1.9)]
    neg = [(1, 0.7), (2, 1.1), (3, 1.0), (4.5, 1.6), (5.3, 1.4)]
    xs = np.linspace(0.1, 5.9, 120)
    wig = 0.4 * xs + 1 + 0.3 * np.sin(4 * xs) - 0.9 * np.exp(-((xs - 3.5) / 0.35) ** 2)
    f.path(a.curve(xs, wig), w=1.3, dash='3 2')
    f.path([a.p(0.1, 1.04), a.p(5.9, 3.36)], w=1.5)
    for p in pos:
        f.circle(*a.p(*p), 2.2, fill=PINK, stroke=INK, sw=0.8)
    for p in neg:
        f.circle(*a.p(*p), 2.2, fill=BLUE, stroke=INK, sw=0.8)
    f.text(16, 113, 'A wiggly (dashed): 0 errors', 7.3)
    f.text(16, 122, 'B straight: 1 error in 11', 7.3)
    # bills at lambda = 0.05
    f.text(174, 26, 'bills at λ = 0.05', 8, 'middle')
    sc = 230.0
    x0 = 134
    for y, lab, L, r, tot in [(34, 'A', 0.0, 6, '0.30'), (56, 'B', 1 / 11, 1, '0.141 ✓')]:
        f.text(x0 - 4, y + 8.5, lab, 8, 'end')
        if L:
            f.rect(x0, y, L * sc, 11, fill=BLUE, stroke=INK, sw=0.5)
        f.rect(x0 + L * sc, y, 0.05 * r * sc, 11, fill=PINK, stroke=INK, sw=0.5)
        f.text(x0 + (L + 0.05 * r) * sc + 3, y + 8.5, tot, 7.5)
    f.rect(122, 76, 8, 6, fill=BLUE, stroke=INK, sw=0.5)
    f.text(133, 82, 'average loss: A 0, B 1/11', 7.2)
    f.rect(122, 87, 8, 6, fill=PINK, stroke=INK, sw=0.5)
    f.text(133, 93, 'λ · r with r = 6 and r = 1', 7.2)
    f.text(120, 133, 'equal bills: 6λ = 1/11 + λ, so λ = 1/55 ≈ 0.018', 7.5, 'middle')
    f.text(120, 142, 'λ = 0 always picks the wiggly rule A', 7.5, 'middle')
    return f


def f51002():
    f = Fig(51002)
    a = Ax((-3, 3), (0, 4), (24, 146), (118, 16))
    a.frame(f, xticks=(-2, -1, 0, 1, 2), yticks=(1, 2, 3))
    zs = np.linspace(-3, 3, 241)
    f.path([a.p(-3, 1), a.p(0, 1)], w=2.2)
    f.path([a.p(0, 0), a.p(3, 0)], w=2.2)
    f.line(a.px(0), a.py(1), a.px(0), a.py(0), w=0.6, dash='1.5 1.5')
    f.hl(a.curve(zs, np.maximum(1 - zs, 0)), col=BLUE, w=4.5)
    f.path(a.curve(zs, np.maximum(1 - zs, 0)), w=1.3)
    f.path(a.curve(zs, np.log1p(np.exp(-zs))), w=1.3, dash='4 2')
    ze = zs[zs >= -math.log(4)]
    f.path(a.curve(ze, np.exp(-ze)), w=1.3, dash='1 2')
    for zv in (2, -0.5, 1, -0.3):
        f.circle(a.px(zv), a.py(0), 1.9, fill=PAPER, stroke=INK, sw=0.8)
    f.dot(a.px(0), a.py(math.log(2)), 1.7)
    f.text(a.X1 + 4, a.Y0 + 3, 'z', 8)
    f.text(85, 140, 'margin z = y·wᵀx  (○ = the four example mangoes)', 7.2, 'middle')
    lx = 156
    for y, dash, lab in [(22, None, '0/1 step'), (33, 'hl', 'hinge max(1 − z, 0)'), (44, '4 2', 'log ln(1 + e^(−z))'),
                         (55, '1 2', 'exp e^(−z)')]:
        if dash == 'hl':
            f.line(lx, y - 2.5, lx + 10, y - 2.5, w=4.5, col=BLUE)
        f.line(lx, y - 2.5, lx + 10, y - 2.5, w=2.2 if dash is None else 1.3, dash=None if dash in (None, 'hl') else dash)
        f.text(lx + 13, y, lab, 7.2)
    f.text(lx, 72, 'average loss on the 4:', 7.3)
    f.text(lx, 82, '0/1 0.5 · hinge 0.7', 7.3)
    f.text(lx, 92, 'ln 0.567 · log₂ 0.818', 7.3)
    f.text(lx, 102, 'exp 0.875', 7.3)
    f.text(lx, 116, '• z = 0: ln 2 = 0.69 < 1', 7.3)
    f.text(lx, 125, 'ln-loss is no upper bound', 7.3)
    return f


def f51003():
    f = Fig(51003)
    bx = np.arange(1, 8.0)
    by = np.array([11.2, 11.8, 13.1, 13.9, 15.2, 15.8, 17.1])
    yr = by.copy()
    yr[5] = 3.0
    A = np.c_[bx, np.ones(7)]
    s_ols, b_ols = np.linalg.lstsq(A, yr, rcond=None)[0]
    best = None
    for s in np.linspace(-1, 3, 4001):
        b = np.median(yr - s * bx)
        v = np.abs(yr - s * bx - b).sum()
        if best is None or v < best[0]:
            best = (v, s, b)
    s_lad, b_lad = best[1], best[2]
    sb = np.array([s_ols, b_ols])
    for _ in range(500):
        r = yr - A @ sb
        w = np.where(np.abs(r) <= 1, 1.0, 1 / np.maximum(np.abs(r), 1e-12))
        sb = np.linalg.solve(A.T @ (w[:, None] * A), A.T @ (w * yr))
    s_hub, b_hub = sb
    assert abs(s_ols - 0.08) < 0.005 and abs(s_lad - 1.00) < 0.005 and abs(s_hub - 0.91) < 0.005, (s_ols, s_lad, s_hub)
    a = Ax((0, 8), (0, 19), (22, 134), (116, 14))
    a.frame(f, xticks=(2, 4, 6), yticks=(5, 10, 15))
    f.text(a.X0 + 3, a.Y1 - 1, '°Brix', 7.3)
    f.text(78, 126, 'days since harvest', 7.3, 'middle')
    for (s, b), dash, w in [((s_ols, b_ols), None, 1.6), ((s_lad, b_lad), '4 2', 1.3), ((s_hub, b_hub), '1 2', 1.4)]:
        f.path([a.p(0.4, s * 0.4 + b), a.p(7.6, s * 7.6 + b)], w=w, dash=dash)
    for i, (x, y) in enumerate(zip(bx, yr)):
        if i == 5:
            f.circle(*a.p(x, by[5]), 2.2, fill='none', stroke=INK, sw=0.7, dash='1 1')
            f.line(a.px(x), a.py(by[5]) + 3, a.px(x), a.py(3) - 5, w=0.8, arrow=True)
            f.circle(*a.p(x, 3), 2.6, fill=PINK, stroke=INK, sw=0.9)
            f.text(a.px(x) + 5, a.py(3) + 2.5, 'rotten: 15.8 → 3', 7.2)
        else:
            f.circle(*a.p(x, y), 2.2, fill=BLUE, stroke=INK, sw=0.8)
    lx = 146
    f.text(lx, 18, 'slope of the fit', 7.6)
    f.text(lx, 26, '(clean data: ≈ 0.99)', 7.2)
    for y, dash, w, lab in [(38, None, 1.6, 'squared: ' + n(s_ols)), (49, '4 2', 1.3, 'absolute: ' + f'{s_lad:.2f}'),
                            (60, '1 2', 1.4, 'Huber δ = 1: ' + n(s_hub))]:
        f.line(lx, y - 2.5, lx + 11, y - 2.5, w=w, dash=dash)
        f.text(lx + 14, y, lab, 7.3)
    bas = np.array([12, 13, 14, 15, 16, 3.0])
    f.text(lx, 80, 'basket 12–16 + rotten 3:', 7.3)
    f.text(lx, 90, f'mean {bas.mean():.2f} (moved 1.83)', 7.3)
    f.text(lx, 100, f'median {np.median(bas):.1f} (moved 0.5)', 7.3)
    f.text(lx, 110, 'Huber 13.5 (δ = 1),', 7.3)
    f.text(lx, 119, '13.0 (δ = 5)', 7.3)
    f.text(120, 140, 'squared → mean, absolute → median, Huber in between', 7.3, 'middle')
    return f


def f51004():
    f = Fig(51004)
    c = np.array([1.6, 0.6])
    Aq = np.array([[1, 0.35], [0.35, 0.8]])
    a = Ax((-1.25, 2.45), (-1.25, 1.55), (8, 130), (126, 34))
    f.line(a.px(-1.25), a.py(0), a.px(2.45), a.py(0), w=0.7, arrow=True)
    f.line(a.px(0), a.py(-1.25), a.px(0), a.py(1.55), w=0.7, arrow=True)
    f.text(a.px(2.45) - 2, a.py(0) + 9, 'w₁', 7.5, 'middle')
    f.text(a.px(0) - 4, a.py(1.55) + 6, 'w₂', 7.5, 'end')
    t = np.linspace(0, 2 * math.pi, 181)
    f.path([a.p(math.cos(u), math.sin(u)) for u in t], w=1.3)
    f.path([a.p(1, 0), a.p(0, 1), a.p(-1, 0), a.p(0, -1)], close=True, w=1.3, dash='4 2', fill=LAV)
    ev, evec = np.linalg.eigh(Aq)
    m = evec @ np.diag(1 / np.sqrt(ev))

    def ell(k):
        pts = c[:, None] + math.sqrt(k) * (m @ np.vstack([np.cos(t), np.sin(t)]))
        return [a.p(x, y) for x, y in pts.T]
    q = lambda w: float((w - c) @ Aq @ (w - c))
    W = np.c_[np.cos(np.linspace(0, 2 * math.pi, 20001)), np.sin(np.linspace(0, 2 * math.pi, 20001))]
    t2 = W[np.argmin([q(w) for w in W])]
    assert abs(t2[0] - 0.90) < 0.01 and abs(t2[1] - 0.44) < 0.01, t2
    f.path(ell(q(np.array([1.0, 0.0]))), w=0.8)
    f.path(ell(q(t2)), w=0.8)
    f.path(ell(0.08), w=0.8)
    f.dot(*a.p(*c), 1.8)
    f.text(a.px(c[0]) + 3, a.py(c[1]) - 4, 'ŵ', 8)
    f.circle(*a.p(*t2), 2.4, fill=BLUE, stroke=INK, sw=0.9)
    f.circle(*a.p(1, 0), 2.4, fill=PINK, stroke=INK, sw=0.9)
    f.text(6, 14, '○ ℓ2: touches at (0.90, 0.44), dense', 7.3)
    f.text(6, 24, '◇ ℓ1: touches the corner (1, 0), sparse', 7.3)
    # soft threshold vs ridge, lambda = 1
    b = Ax((-3, 3), (-3, 3), (150, 232), (100, 40))
    f.line(b.px(-3), b.py(0), b.px(3), b.py(0), w=0.6)
    f.line(b.px(0), b.py(-3), b.px(0), b.py(3), w=0.6)
    f.rect(b.px(-1), b.py(0) - 3, b.px(1) - b.px(-1), 6, fill=PINK)
    f.path([b.p(-3, -3), b.p(3, 3)], w=0.6, dash='1.5 1.5')
    f.path([b.p(-3, -1.5), b.p(3, 1.5)], w=1.3)
    f.path([b.p(-3, -2), b.p(-1, 0), b.p(1, 0), b.p(3, 2)], w=1.3, dash='4 2')
    f.text(191, 36, 'w* against a, λ = 1', 7.3, 'middle')
    f.text(b.px(3) + 1, b.py(1.5) + 8, 'ridge', 7.2, 'end')
    f.text(b.px(-3) + 1, b.py(-2) - 7, 'lasso', 7.2)
    f.text(191, 111, 'dead zone |a| ≤ λ', 7.2, 'middle')
    f.text(146, 124, 'ŵ = (3, −0.5, 1.2):', 7.3)
    f.text(146, 133, 'ridge (1.5, −0.25, 0.6)', 7.3)
    f.text(146, 142, 'lasso (2, 0, 0.2)', 7.3)
    return f


def f51005():
    f = Fig(51005)
    c = np.array([1.6, 0.6])
    Aq = np.array([[1, 0.35], [0.35, 0.8]])
    q = lambda w: float((w - c) @ Aq @ (w - c))

    def solve(B, m=8000):
        if abs(c).sum() <= B:
            return c.copy()
        s = np.linspace(0, 4, m, endpoint=False)
        k = np.floor(s).astype(int)
        fr = s - k
        P = np.array([[1, 0], [0, 1], [-1, 0], [0, -1], [1, 0]]) * B
        D = P[k] * (1 - fr)[:, None] + P[k + 1] * fr[:, None]
        return D[np.argmin([q(d) for d in D])]
    path = [solve(B) for B in np.linspace(0.02, 2.3, 116)]
    brk = next(B for B in np.linspace(0.5, 2, 1501) if solve(B)[1] > 1e-3)
    assert 1.15 < brk < 1.25, brk
    a = Ax((-0.45, 2.3), (-0.5, 1.5), (10, 128), (130, 44))
    f.line(a.px(-0.45), a.py(0), a.px(2.3), a.py(0), w=0.7, arrow=True)
    f.line(a.px(0), a.py(-0.5), a.px(0), a.py(1.5), w=0.7, arrow=True)
    f.text(a.px(2.3) - 2, a.py(0) + 9, 'w₁', 7.5, 'middle')
    f.text(a.px(0) - 4, a.py(1.5) + 6, 'w₂', 7.5, 'end')
    B = 1.2
    f.path([a.p(B, 0), a.p(0, B), a.p(-B, 0), a.p(0, -B)], close=True, w=1.2, fill=LAV)
    f.path([a.p(2.2, 0), a.p(0, 2.2), a.p(-0.45, 1.75)], w=0.6, dash='2 2')
    ev, evec = np.linalg.eigh(Aq)
    m = evec @ np.diag(1 / np.sqrt(ev))
    t = np.linspace(0, 2 * math.pi, 181)
    for k in (0.08, q(solve(B))):
        pts = c[:, None] + math.sqrt(k) * (m @ np.vstack([np.cos(t), np.sin(t)]))
        f.path([a.p(x, y) for x, y in pts.T], w=0.8)
    f.hl([a.p(*w) for w in path], col=PINK, w=4)
    f.path([a.p(*w) for w in path], w=1.4)
    f.dot(*a.p(*c), 1.9)
    f.text(a.px(c[0]) + 4, a.py(c[1]) - 4, 'ŵ, ‖ŵ‖₁ = 2.2', 7.3)
    f.circle(*a.p(1.2, 0), 2.3, fill=PAPER, stroke=INK, sw=0.9)
    f.text(a.px(0.08), a.py(0) + 13, 'path: w₂ = 0 up to B ≈ 1.2', 7.2)
    f.text(6, 12, 'budget ‖w‖₁ ≤ B, here B = 1.2', 7.6)
    f.text(6, 22, 'loss contours around ŵ = (1.6, 0.6)', 7.3)
    f.text(6, 31, 'B ≥ 2.2: the budget stops mattering', 7.3)
    lx = 150
    f.text(lx, 50, 'ℓ = (w − a)², r = w²', 7.6)
    f.text(lx, 60, 'w = a/(1 + λ) = √B', 7.6)
    f.line(lx, 66, 236, 66, w=0.5)
    f.text(lx, 76, 'a = 2, λ = 1: w = 1, B = 1', 7.3)
    f.text(lx, 86, 'a = 4, λ = 1: w = 2, B = 4', 7.3)
    f.text(lx, 96, 'a = 2, λ = 3: w = 0.5,', 7.3)
    f.text(lx + 44, 105, 'B = 0.25', 7.3)
    f.line(lx, 111, 236, 111, w=0.5)
    f.text(lx, 121, 'same λ, different B:', 7.3)
    f.text(lx, 130, 'no fixed formula λ ↔ B', 7.3)
    return f


def f51006():
    f = Fig(51006)
    cols = [6, 58, 98, 148, 236]
    heads = ['method', 'loss', 'regularizer', 'solved by']
    rows = [('OLS', 'squared', 'none', 'closed form'), ('ridge', 'squared', 'ℓ2', 'closed form'),
            ('lasso', 'squared', 'ℓ1', 'coordinate descent'), ('elastic net', 'squared', 'ℓ1 + ℓ2', 'coordinate descent'),
            ('logistic reg.', 'log-loss', 'ℓ2 (often)', 'gradient / Newton'), ('SVM', 'hinge', 'ℓ2', 'QP / subgradient')]
    top, rh = 6, 12.5
    f.rect(cols[0], top + rh, cols[-1] - cols[0], 4 * rh, fill=LAV)
    f.rect(cols[0], top + 5 * rh, cols[-1] - cols[0], 2 * rh, fill=BLUE)
    f.rect(cols[3], top + rh, cols[4] - cols[3], 2 * rh, fill=PINK)
    for j, h in enumerate(heads):
        f.text(cols[j] + 3, top + 9, h, 7.6)
    for i, r in enumerate(rows):
        y = top + (i + 1) * rh + 9
        for j, v in enumerate(r):
            f.text(cols[j] + 3, y, v, 7.3)
    for i in range(8):
        f.line(cols[0], top + i * rh, cols[-1], top + i * rh, w=0.5 if i not in (1, 5) else 0.9)
    for x in cols:
        f.line(x, top, x, top + 7 * rh, w=0.5)
    y0 = top + 7 * rh
    f.text(6, y0 + 12, 'ridge: w = (XXᵀ + λI)⁻¹ Xyᵀ, invertible for any λ > 0', 7.3)
    f.text(6, y0 + 22, 'x = (1, 2, 3), y = (2, 3, 5): OLS 23/14 = 1.643, ridge λ = 1: 23/15 = 1.533', 7.2)
    f.text(6, y0 + 32, 'one mango x = (1, 1), y = 2: XXᵀ singular; ridge (0.667, 0.667)', 7.2)
    return f


# ---------------------------------------------------------------- topic 11
SIG = 1.5
fy = lambda x: 6 + 10 * np.tanh(4 * np.asarray(x, float))


def f51101():
    f = Fig(51101)
    a = Ax((0, 1), (4, 23), (22, 144), (122, 12))
    a.frame(f, xticks=(0, 0.5, 1), yticks=(5, 10, 15, 20))
    f.text(83, 141, 'x = yellowness', 7.3, 'middle')
    f.text(a.X0 + 3, a.Y1 + 1, '°Brix', 7.3)
    xs = np.linspace(0, 1, 101)
    rng = np.random.default_rng(11)
    for _ in range(4):
        x = rng.uniform(0, 1, 20)
        y = fy(x) + rng.normal(0, SIG, 20)
        cf = np.polyfit(x, y, 1)
        f.path(a.curve(xs, np.polyval(cf, xs)), w=0.6, opacity=0.75)
    f.hl(a.curve(xs, fy(xs)), col=PINK, w=5)
    f.path(a.curve(xs, fy(xs)), w=1.5)
    f.path(a.curve(xs, 10.73 + 7.21 * xs), w=1.4, dash='4 2')
    rng = np.random.default_rng(5)
    ys = fy(0.5) + rng.normal(0, SIG, 14)
    for i, v in enumerate(ys):
        f.circle(a.px(0.5) + 1.6 * ((i % 3) - 1), a.py(v), 1.3, fill=BLUE, stroke=INK, sw=0.5)
    yb, hb = float(fy(0.1)), 10.73 + 7.21 * 0.1
    f.line(a.px(0.1) - 6, a.py(yb), a.px(0.1) - 6, a.py(hb), w=0.9)
    f.line(a.px(0.1) - 8, a.py(yb), a.px(0.1) - 4, a.py(yb), w=0.9)
    f.line(a.px(0.1) - 8, a.py(hb), a.px(0.1) - 4, a.py(hb), w=0.9)
    f.text(a.px(0.1) + 2, a.py(hb) - 16, 'bias 1.65', 7.3)
    f.line(a.px(0.1) + 8, a.py(hb) - 13, a.px(0.1) - 4, a.py((yb + hb) / 2), w=0.6, arrow=True)
    lx = 152
    f.line(lx, 14, lx + 10, 14, w=5, col=PINK)
    f.line(lx, 14, lx + 10, 14, w=1.5)
    f.text(lx + 13, 16.5, 'ȳ(x) = 6 + 10 tanh 4x', 7.2)
    f.line(lx, 25, lx + 10, 25, w=0.6)
    f.text(lx + 13, 27.5, '4 friends’ lines, n = 20', 7.2)
    f.line(lx, 36, lx + 10, 36, w=1.4, dash='4 2')
    f.text(lx + 13, 38.5, 'h̄ ≈ 10.73 + 7.21x', 7.2)
    f.text(lx, 55, 'x = 0.5: 14 mangoes,', 7.3)
    f.text(lx, 64, 'average ȳ = 15.64', 7.3)
    f.text(lx, 80, 'x = 0.1: ȳ = 9.80,', 7.3)
    f.text(lx, 89, 'h̄ = 11.45 → bias 1.65', 7.3)
    f.text(lx, 98, 'single lines: s.d. 1.06', 7.3)
    f.text(lx, 114, 'noise σ = 1.5', 7.3)
    return f


def f51102():
    f = Fig(51102)
    base, sc = 124, 10.0
    f.line(14, base, 132, base, w=0.9)
    for x, parts, name, tot in [(28, (2.25, 6.657, 0.445), 'constant', '9.35'), (82, (2.25, 2.23, 0.59), 'line', '5.07')]:
        y = base
        for v, col, lab in zip(parts, (LAV, PINK, BLUE), ('noise', 'bias²', 'var')):
            h = v * sc
            f.rect(x, y - h, 36, h, fill=col, stroke=INK, sw=0.6)
            if h >= 9:
                f.text(x + 18, y - h / 2 + 2.6, f'{v:.2f}', 7.3, 'middle')
            else:
                f.text(x + 39, y - h / 2 + 2.6, f'{v:.2f}', 7.2)
            y -= h
        f.text(x + 18, y - 3.5, tot, 8, 'middle')
        f.text(x + 18, base + 9, name, 7.4, 'middle')
    for y, col, lab in [(16, BLUE, 'variance'), (26, PINK, 'bias²'), (36, LAV, 'noise σ² = 2.25')]:
        f.rect(138, y - 6, 8, 6, fill=col, stroke=INK, sw=0.5)
        f.text(149, y, lab, 7.3)
    rng = np.random.default_rng(4)
    cases = [(0.0, 0.12, 'low bias', 'low var'), (0.0, 0.42, 'low bias', 'high var'),
             (0.55, 0.12, 'high bias', 'low var'), (0.55, 0.42, 'high bias', 'high var')]
    for i, (b, s, l1, l2) in enumerate(cases):
        cx, cy, R = 160 + 44 * (i % 2), 62 + 44 * (i // 2), 13
        for rr in (R, R * 0.66, R * 0.33):
            f.circle(cx, cy, rr, sw=0.6)
        f.dot(cx, cy, 1.1)
        cc = np.array([b * 0.8, b * 0.6])
        pts = [cc + rng.normal(0, s, 2) for _ in range(9)]
        pts = [p if np.linalg.norm(p) < 1.05 else p / np.linalg.norm(p) for p in pts]
        for p in pts:
            f.circle(cx + p[0] * R / 0.95, cy - p[1] * R / 0.95, 1.4, fill=PINK, stroke=INK, sw=0.5)
        f.text(cx, cy + R + 8, l1 + ', ' + l2, 7, 'middle')
    f.text(68, 142, 'test error = variance + bias² + noise', 7.4, 'middle')
    return f


def f51103():
    f = Fig(51103)
    yb, hb = 9.80, 11.45
    a = Ax((6.5, 14.5), (0, 1), (12, 228), (56, 56))
    f.line(12, 56, 228, 56, w=1.0)
    for t in range(7, 15):
        f.line(a.px(t), 54, a.px(t), 58, w=0.6)
        f.text(a.px(t), 66, str(t), 7, 'middle')
    rng = np.random.default_rng(2)
    hs = hb + rng.normal(0, 1.06, 9)
    hs = hs - hs.mean() + hb
    ys = yb + rng.normal(0, 1.5, 9)
    ys = ys - ys.mean() + yb
    for i, v in enumerate(sorted(hs)):
        f.circle(a.px(v), 47 - 5 * (i % 2), 1.8, fill=BLUE, stroke=INK, sw=0.5)
    for i, v in enumerate(sorted(ys)):
        f.circle(a.px(v), 74 + 5 * (i % 2), 1.8, fill=PINK, stroke=INK, sw=0.5)
    f.line(a.px(hb), 30, a.px(hb), 56, w=1.2)
    f.line(a.px(yb), 56, a.px(yb), 88, w=1.2)
    f.text(a.px(hb) + 2, 28, 'h̄ = 11.45', 7.5)
    f.text(a.px(yb) - 2, 96, 'ȳ = 9.80', 7.5, 'end')
    f.line(a.px(yb), 36, a.px(hb), 36, w=0.8, arrow=True)
    f.text((a.px(yb) + a.px(hb)) / 2 - 4, 33, 'bias 1.65', 7.2, 'end')
    f.text(228, 14, 'blue: 9 baskets’ predictions h_D,', 7.2, 'end')
    f.text(228, 23, 'gaps h_D − h̄ average to 0', 7.2, 'end')
    f.text(228, 88, 'pink: 9 mangoes y of this look,', 7.2, 'end')
    f.text(228, 97, 'gaps ȳ − y average to 0', 7.2, 'end')
    f.text(12, 12, '°Brix ruler at x = 0.1', 7.6)
    e1 = '(h_D − y)² = (h_D − h̄)² + (h̄ − y)² + '
    e2 = '(h̄ − y)² = (h̄ − ȳ)² + (ȳ − y)² + '
    f.text(8, 116, e1, 7.4)
    f.text(8, 136, e2, 7.4)
    x1 = 8 + 3.32 * len(e1)
    x2 = 8 + 3.32 * len(e2)
    f.text(x1, 116, '2(h_D − h̄)(h̄ − y)', 7.4)
    f.text(x2, 136, '2(h̄ − ȳ)(ȳ − y)', 7.4)
    f.line(x1 - 1, 114, x1 + 63, 110, w=1.1)
    f.line(x2 - 1, 134, x2 + 55, 130, w=1.1)
    f.text(x1 + 66, 116, 'E_D = 0', 7.2)
    f.text(x2 + 58, 136, 'E_y|x = 0', 7.2)
    f.text(x1 + 66, 125, '(D ⟂ test pair)', 7)
    f.text(x2 + 58, 145 - 1.5, '(tower rule)', 7)
    return f


POLY = {0: (6.657, 0.113, 9.020, 8.726), 1: (2.193, 0.225, 4.668, 4.184), 2: (0.322, 0.339, 2.911, 2.227),
        3: (0.014, 0.456, 2.720, 1.814), 4: (0.002, 0.577, 2.829, 1.689), 5: (0.001, 0.708, 2.959, 1.576),
        6: (0.000, 0.854, 3.104, 1.463), 7: (0.000, 1.030, 3.280, 1.350), 8: (0.000, 1.267, 3.517, 1.238),
        9: (0.000, 1.650, 3.900, 1.125), 10: (0.000, 2.422, 4.672, 1.013), 11: (0.000, 4.424, 6.674, 0.900)}


def f51104():
    f = Fig(51104)
    a = Ax((0, 11), (0, 9.5), (22, 144), (120, 14))
    a.frame(f, xticks=(0, 1, 3, 5, 7, 9, 11), yticks=(2, 4, 6, 8))
    f.text(83, 140, 'polynomial degree (complexity)', 7.3, 'middle')
    f.text(a.X0 + 3, a.Y1 - 1, 'error', 7.3)
    d = list(range(12))
    col = lambda k: [POLY[i][k] for i in d]
    f.line(a.px(0), a.py(2.25), a.px(11), a.py(2.25), w=0.6, dash='1 2')
    f.hl(a.curve(d, col(0)), col=PINK, w=4)
    f.path(a.curve(d, col(0)), w=1.1)
    f.hl(a.curve(d, col(1)), col=BLUE, w=4)
    f.path(a.curve(d, col(1)), w=1.1)
    f.path(a.curve(d, col(2)), w=1.8)
    f.path(a.curve(d, col(3)), w=1.3, dash='4 2')
    f.circle(*a.p(3, 2.72), 2.6, fill=PAPER, stroke=INK, sw=1.1)
    f.text(a.px(3) + 2, a.py(2.72) + 11, 'degree 3: 2.72', 7.3)
    lx = 150
    for y, kind, lab in [(16, 'p', 'bias²'), (26, 'b', 'variance'), (36, 's', 'test = sum + 2.25'), (46, 'd', 'training (dashed)'),
                         (56, 'n', 'noise σ² = 2.25')]:
        if kind in 'pb':
            f.line(lx, y - 2.5, lx + 10, y - 2.5, w=4, col=PINK if kind == 'p' else BLUE)
            f.line(lx, y - 2.5, lx + 10, y - 2.5, w=1.1)
        elif kind == 's':
            f.line(lx, y - 2.5, lx + 10, y - 2.5, w=1.8)
        elif kind == 'd':
            f.line(lx, y - 2.5, lx + 10, y - 2.5, w=1.3, dash='4 2')
        else:
            f.line(lx, y - 2.5, lx + 10, y - 2.5, w=0.6, dash='1 2')
        f.text(lx + 13, y, lab, 7.2)
    f.text(lx, 76, 'bias² + var → test', 7.3)
    f.text(lx, 86, 'deg 1: 2.19 + 0.23 → 4.67', 7.2)
    f.text(lx, 96, 'deg 3: 0.01 + 0.46 → 2.72', 7.2)
    f.text(lx, 106, 'deg 9: 0.00 + 1.65 → 3.90', 7.2)
    f.text(lx, 116, 'deg 11: 0 + 4.42 → 6.67', 7.2)
    f.text(lx, 132, 'training only falls:', 7.3)
    f.text(lx, 141, '4.18 → 1.81 → 0.90', 7.3)
    return f


NS = [20, 25, 30, 40, 50, 60, 80, 100, 150, 200]
LC1 = [(4.18, 4.67), (4.24, 4.62), (4.28, 4.59), (4.32, 4.56), (4.35, 4.53), (4.36, 4.52), (4.38, 4.50), (4.40, 4.49), (4.41, 4.47), (4.42, 4.47)]
LC9 = [(1.13, 3.90), (1.35, 3.34), (1.50, 3.10), (1.69, 2.85), (1.80, 2.72), (1.88, 2.63), (1.97, 2.54), (2.03, 2.48), (2.10, 2.40), (2.14, 2.36)]


def f51105():
    f = Fig(51105)
    for k, (lc, X, title, notes) in enumerate([
            (LC9, (20, 112), 'A: degree 9, high variance', [('n = 20: 1.13 / 3.90', 1.13, 3.90), ('n = 40: test 2.85 < 3', None, None)]),
            (LC1, (138, 230), 'B: line, high bias', [('n = 20: 4.18 / 4.67', None, None), ('n → ∞: 4.44 > 3', None, None)])]):
        a = Ax((20, 200), (0, 5.2), X, (106, 22))
        a.frame(f, xticks=(20, 100, 200), yticks=(1, 2, 3, 4, 5) if k == 0 else (1, 2, 3, 4, 5))
        tr = [p[0] for p in lc]
        te = [p[1] for p in lc]
        gap = a.curve(NS, te) + a.curve(NS[::-1], tr[::-1])
        f.path(gap, w=0, fill=PINK if k == 0 else 'none', col='none')
        f.line(a.px(20), a.py(3), a.px(200), a.py(3), w=0.9)
        f.line(a.px(20), a.py(2.25), a.px(200), a.py(2.25), w=0.6, dash='1 2')
        f.path(a.curve(NS, te), w=1.6)
        f.path(a.curve(NS, tr), w=1.3, dash='4 2')
        f.text((X[0] + X[1]) / 2, 12, title, 7.5, 'middle')
        f.text((X[0] + X[1]) / 2, 124, notes[0][0], 7.2, 'middle')
        f.text((X[0] + X[1]) / 2, 133, notes[1][0], 7.2, 'middle')
        if k == 0:
            f.circle(*a.p(40, 2.85), 2.2, fill=PAPER, stroke=INK, sw=0.9)
            f.text(a.px(200), a.py(3) - 2.5, 'ε = 3', 7.2, 'end')
        else:
            f.rect(a.px(20), a.py(4.67), a.px(200) - a.px(20), a.py(4.18) - a.py(4.67) if False else 0, fill='none')
            f.text(a.px(200), a.py(3) + 8, 'ε = 3', 7.2, 'end')
            f.text(a.px(200), a.py(2.25) + 8, 'noise 2.25', 7, 'end')
    f.text(120, 143, 'solid: test   dashed: training   x-axis: basket size n', 7.2, 'middle')
    return f


# ---------------------------------------------------------------- topic 12
def ridge14():
    rng = np.random.default_rng(4)
    fs = lambda x: np.sin(2 * np.pi * x)
    xtr = np.sort(rng.uniform(0, 1, 14)); ytr = fs(xtr) + rng.normal(0, 0.25, 14)
    xva = np.sort(rng.uniform(0, 1, 200)); yva = fs(xva) + rng.normal(0, 0.25, 200)
    feat = lambda x: np.vstack([x ** j for j in range(10)]).T

    def errs(le):
        xm = feat(xtr)
        w = np.linalg.solve(xm.T @ xm + 14 * 10 ** le * np.eye(10), xm.T @ ytr)
        return np.mean((feat(xtr) @ w - ytr) ** 2), np.mean((feat(xva) @ w - yva) ** 2)
    return errs


def f51201():
    f = Fig(51201)
    errs = ridge14()
    le = np.linspace(-9, 2, 111)
    E = np.array([errs(v) for v in le])
    for v, (t0, v0) in [(-9, (0.049, 0.213)), (-5, (0.076, 0.073)), (0, (0.347, 0.521))]:
        tr, va = errs(v)
        assert abs(tr - t0) < 0.0015 and abs(va - v0) < 0.0015, (v, tr, va)
    a = Ax((-9, 2), (0, 0.75), (24, 150), (114, 16))
    a.frame(f, xticks=(-9, -7, -5, -3, -1, 1), yticks=(0.2, 0.4, 0.6), yfmt=lambda t: f'{t:.1f}')
    f.text(87, 135, 'log₁₀ λ  (right = simpler)', 7.3, 'middle')
    f.text(a.X0 + 3, a.Y1 - 1, 'error', 7.3)
    f.rect(a.px(-6.2), a.Y1, a.px(-3.6) - a.px(-6.2), a.Y0 - a.Y1, fill=LAV)
    f.path(a.curve(le, E[:, 0]), w=1.3, dash='4 2')
    f.hl(a.curve(le, E[:, 1]), col=PINK, w=4)
    f.path(a.curve(le, E[:, 1]), w=1.6)
    for v, (t0, v0) in [(-9, (0.049, 0.213)), (-5, (0.076, 0.073)), (0, (0.347, 0.521))]:
        f.circle(*a.p(v, v0), 2, fill=PAPER, stroke=INK, sw=0.9)
    f.text(a.px(-7.6), a.py(0.6), 'overfit', 7.5, 'middle')
    f.text(a.px(-4.9), a.py(0.6), 'sweet spot', 7.5, 'middle')
    f.text(a.px(0.6), a.py(0.68), 'underfit', 7.5, 'middle')
    lx = 158
    f.line(lx, 22.5, lx + 10, 22.5, w=4, col=PINK)
    f.line(lx, 22.5, lx + 10, 22.5, w=1.6)
    f.text(lx + 13, 25, 'validation ε_VA', 7.3)
    f.line(lx, 33.5, lx + 10, 33.5, w=1.3, dash='4 2')
    f.text(lx + 13, 36, 'training ε_TR', 7.3)
    f.text(lx, 52, 'degree-9 ridge, n = 14', 7.3)
    f.text(lx, 66, 'λ:    10⁻⁹   10⁻⁵   1', 7.3)
    f.text(lx, 76, 'ε_TR: 0.049 0.076 0.347', 7.3)
    f.text(lx, 86, 'ε_VA: 0.213 0.073 0.521', 7.3)
    f.text(lx, 102, 'λ* = 10⁻⁵', 7.8)
    f.text(lx, 116, 'ε_TR only rises with λ:', 7.3)
    f.text(lx, 125, 'it always votes λ = 0', 7.3)
    return f


def f51202():
    f = Fig(51202)
    errs = [0.111, 0.126, 0.081, 0.188, 0.058]
    x0, cw, y0, rh = 30, 19, 16, 13
    f.text(x0 + 2.5 * cw, 10, 'folds D₁ … D₅ (5 mangoes each)', 7.3, 'middle')
    for k in range(5):
        y = y0 + k * rh
        f.text(x0 - 3, y + 9, f'run {k + 1}', 7.2, 'end')
        for j in range(5):
            f.rect(x0 + j * cw, y, cw - 1.5, rh - 2.5, fill=PINK if j == k else BLUE, stroke=INK, sw=0.5, rx=1.5)
        f.text(x0 + 5 * cw + 4, y + 8.5, f'ε{"₁₂₃₄₅"[k]} = {errs[k]:.3f}', 7.3)
    m = sum(errs) / 5
    assert abs(m - 0.1128) < 1e-9
    yb = y0 + 5 * rh + 2
    f.line(x0 + 5 * cw + 4, yb - 2, x0 + 5 * cw + 52, yb - 2, w=0.6)
    f.text(x0 + 5 * cw + 4, yb + 8, f'mean = {m:.3f}', 7.8)
    f.rect(8, yb + 14, 8, 6, fill=BLUE, stroke=INK, sw=0.5)
    f.text(19, yb + 20, 'fit on 20', 7.2)
    f.rect(58, yb + 14, 8, 6, fill=PINK, stroke=INK, sw=0.5)
    f.text(69, yb + 20, 'held out 5', 7.2)
    f.text(8, yb + 34, 'λ = 10⁻⁶, degree-12 ridge, 25 mangoes', 7.3)
    f.text(8, yb + 44, 'LOOCV (K = 25) agrees: 0.107', 7.3)
    lx = 176
    f.text(lx, 20, 'CV mean ε_λ', 7.5)
    for i, (lam, v) in enumerate([('10⁻¹²', 0.270), ('10⁻⁹', 0.171), ('10⁻⁶', 0.113), ('10⁻³', 0.148), ('1', 0.376)]):
        y = 31 + 10 * i
        if lam == '10⁻⁶':
            f.rect(lx - 2, y - 7.5, 60, 10, fill=PINK)
        f.text(lx, y, lam, 7.3)
        f.text(lx + 56, y, f'{v:.3f}', 7.3, 'end')
    f.text(lx, 92, 'λ* = 10⁻⁶,', 7.5)
    f.text(lx, 101, 'then refit on all 25', 7.2)
    f.text(lx, 116, '1-SE: 0.113 + 0.050/√5', 7)
    f.text(lx, 125, '= 0.135 < 0.148', 7)
    return f


def f51203():
    f = Fig(51203)
    coarse = [13.974, 13.973, 13.957, 13.803, 12.528, 7.918, 4.275, 4.846]
    fine = [6.289, 5.031, 4.569, 4.368, 4.275, 4.234, 4.220, 4.221, 4.230]
    a = Ax((-5, 2), (3.5, 15), (34, 214), (58, 14))
    a.frame(f, xticks=(), yticks=(4, 9, 14))
    for k in range(-5, 3):
        f.line(a.px(k), a.Y0, a.px(k), a.Y0 + 2.2, w=0.7)
        f.text(a.px(k), a.Y0 + 9, '10' + '⁻⁵⁻⁴⁻³⁻²⁻¹⁰¹²'[0:0] + {-5: '⁻⁵', -4: '⁻⁴', -3: '⁻³', -2: '⁻²', -1: '⁻¹', 0: '⁰', 1: '¹', 2: '²'}[k], 7, 'middle')
    f.path([a.p(k, v) for k, v in zip(range(-5, 3), coarse)], w=1.0)
    for k, v in zip(range(-5, 3), coarse):
        f.circle(*a.p(k, v), 1.8, fill=BLUE, stroke=INK, sw=0.6)
    f.circle(*a.p(1, coarse[6]), 4.2, fill='none', stroke=INK, sw=1.1)
    f.text(a.px(1) - 6, a.py(coarse[6]) - 4, '4.275', 7.2, 'end')
    f.text(a.px(-5), a.py(14) - 4, '≈ 14 (too little penalty)', 7.2)
    f.text(236, 22, 'stage 1:', 7.3, 'end')
    f.text(236, 31, '8 runs', 7.3, 'end')
    b = Ax((2, 18), (4.1, 6.4), (34, 214), (122, 84))
    b.frame(f, xticks=(2, 4, 6, 8, 10, 12, 14, 16, 18), yticks=(4.5, 5.5), yfmt=lambda t: f'{t:.1f}')
    f.line(a.px(1) - 3, a.Y0 + 11, b.X0, 78, w=0.6, dash='2 2')
    f.line(a.px(1) + 3, a.Y0 + 11, b.X1, 78, w=0.6, dash='2 2')
    f.path([b.p(l, v) for l, v in zip(range(2, 19, 2), fine)], w=1.0)
    for l, v in zip(range(2, 19, 2), fine):
        f.circle(*b.p(l, v), 1.8, fill=PINK if l == 14 else BLUE, stroke=INK, sw=0.6)
    f.text(b.px(14), b.py(4.22) - 6, '14: 4.220', 7.3, 'middle')
    f.text(236, 92, 'stage 2:', 7.3, 'end')
    f.text(236, 101, '9 runs', 7.3, 'end')
    f.text(120, 140, 'λ* = 14 after 8 + 9 = 17 trainings (63 for a fine grid)', 7.4, 'middle')
    f.text(4, 40, 'ε_VA', 7.2)
    return f


def f51204():
    f = Fig(51204)
    g = lambda a, b: 0.30 - 0.15 * np.exp(-((a - 0.62) / 0.08) ** 2) + 0.01 * b
    gv = [1 / 6, 1 / 2, 5 / 6]
    rnd = [(0.262, 0.298), (0.814, 0.092), (0.6, 0.729), (0.188, 0.055), (0.275, 0.657), (0.562, 0.15), (0.433, 0.669),
           (0.423, 0.633), (0.967, 0.683)]
    best_g = min(g(a, b) for a in gv for b in gv)
    best_r = min(rnd, key=lambda p: g(*p))
    assert abs(best_g - 0.286) < 5e-4 and abs(g(*best_r) - 0.166) < 5e-4
    for k, (pts, title, best) in enumerate([([(a, b) for a in gv for b in gv], 'grid 3 × 3', f'best {best_g:.3f}'),
                                             (rnd, 'random, 9 draws', f'best {g(*best_r):.3f}')]):
        X0 = 14 + k * 80
        sq = Ax((0, 1), (0, 1), (X0, X0 + 62), (74, 16))
        f.rect(X0, 16, 62, 58, fill=PAPER, stroke=INK, sw=0.7)
        f.text(X0 + 31, 11, title, 7.5, 'middle')
        st = Ax((0, 1), (0.13, 0.32), (X0, X0 + 62), (118, 86))
        f.line(X0, 118, X0 + 62, 118, w=0.6)
        aa = np.linspace(0, 1, 121)
        f.hl(st.curve(aa, g(aa, 0)), col=LAV, w=4)
        f.path(st.curve(aa, g(aa, 0)), w=1.1)
        for (pa, pb) in pts:
            hit = abs(pa - best_r[0]) < 1e-9 and k == 1
            f.circle(*sq.p(pa, pb), 2.1, fill=PINK if hit else BLUE, stroke=INK, sw=0.6)
            f.line(sq.px(pa), 76, sq.px(pa), st.py(g(pa, pb)) - 2, w=0.4, dash='1 1.5')
            f.circle(st.px(pa), st.py(g(pa, pb)), 1.6, fill=PINK if hit else BLUE, stroke=INK, sw=0.5)
        f.text(X0 + 31, 128, best, 7.4, 'middle')
        f.text(X0 + 64, 77, 'a', 7.2)
        f.text(X0 - 2, 22, 'b', 7.2, 'end')
    f.text(14, 141, 'strip: ε_VA against a only; valley near a = 0.62', 7.2)
    lx = 176
    f.text(lx, 22, 'only a matters', 7.3)
    f.text(lx, 34, 'grid: 3 values of a', 7.2)
    f.text(lx, 43, 'random: 9 values', 7.2)
    f.text(lx, 60, 'grid cost ∏ mⱼ:', 7.2)
    f.text(lx, 69, '5 values, 4 knobs', 7.2)
    f.text(lx, 78, '→ 5⁴ = 625 runs', 7.2)
    f.text(lx, 95, 'random, N = 60:', 7.2)
    f.text(lx, 104, '1 − 0.95⁶⁰ = 0.954', 7.2)
    f.text(lx, 113, 'hits the top 5 %', 7.2)
    return f


def gd_curves():
    rng = np.random.default_rng(3); d, nn = 30, 40
    wt = rng.normal(0, 0.3, d)
    xtr = rng.normal(size=(nn, d)); ytr = xtr @ wt + rng.normal(0, 1.5, nn)
    xva = rng.normal(size=(2000, d)); yva = xva @ wt + rng.normal(0, 1.5, 2000)
    w = np.zeros(d); tr = []; va = []
    for m in range(121):
        tr.append(np.mean((xtr @ w - ytr) ** 2)); va.append(np.mean((xva @ w - yva) ** 2))
        w = w - 0.1 * 2 / nn * xtr.T @ (xtr @ w - ytr)
    return np.array(tr), np.array(va)


def f51205():
    f = Fig(51205)
    tr, va = gd_curves()
    ms = int(np.argmin(va))
    assert ms == 11 and abs(va[ms] - 4.362) < 0.002, (ms, va[ms])
    a = Ax((0, 120), (0, 9), (22, 140), (114, 18))
    a.frame(f, xticks=(0, 20, 40, 60, 80, 100, 120), yticks=(2, 4, 6, 8))
    M = np.arange(121)
    f.path(a.curve(M, tr), w=1.3, dash='4 2')
    f.hl(a.curve(M, va), col=PINK, w=4)
    f.path(a.curve(M, va), w=1.6)
    f.line(a.px(ms), a.Y0, a.px(ms), a.Y1 + 4, w=0.9, dash='3 2')
    f.circle(*a.p(ms, va[ms]), 2.3, fill=PAPER, stroke=INK, sw=1)
    f.text(a.px(ms) + 3, a.Y1 + 6, f'stop: M* = {ms}', 7.4)
    f.text(a.px(ms) + 4, a.py(va[ms]) + 10, f'ε_VA = {va[ms]:.2f}', 7.2)
    f.text(81, 135, 'gradient steps M', 7.3, 'middle')
    f.text(a.X0 + 3, a.Y1 - 3, 'error', 7.2)
    f.text(a.px(120), a.py(va[120]) - 5, f'→ OLS 13.97', 7.2, 'end')
    f.text(a.px(120), a.py(tr[120]) - 4, 'training', 7.2, 'end')
    lx = 148
    f.text(lx, 18, 'shrink factor kept along s:', 7.3)
    f.text(lx, 28, 'early stop η = 0.1, M = 50', 7.1)
    f.text(lx, 37, 'vs ridge λ = 1/(ηM) = 0.2', 7.1)
    f.line(lx, 42, 236, 42, w=0.5)
    for i, (s_, e_, r_) in enumerate([(5, 1.000, 0.962), (1, 0.995, 0.833), (0.2, 0.636, 0.500), (0.02, 0.095, 0.091)]):
        assert abs((1 - (1 - 0.1 * s_) ** 50) - e_) < 6e-4 and abs(s_ / (s_ + 0.2) - r_) < 6e-4
        y = 52 + 10 * i
        f.text(lx, y, f's = {n(s_)}', 7.2)
        f.text(lx + 44, y, f'{e_:.3f}', 7.2)
        f.text(lx + 70, y, f'{r_:.3f}', 7.2)
    f.text(lx, 98, 'strong kept, weak cut:', 7.2)
    f.text(lx, 107, 'more steps = smaller λ', 7.2)
    f.text(lx, 124, '‖w‖: 1.66 at M*,', 7.2)
    f.text(lx, 133, '3.88 for OLS', 7.2)
    return f


FIGS = [f51001, f51002, f51003, f51004, f51005, f51006, f51101, f51102, f51103, f51104, f51105,
        f51201, f51202, f51203, f51204, f51205]


def main():
    figs = {}
    for fn in FIGS:
        fig = fn()
        figs[fig.cid] = fig.svg()
    body = ',\n'.join(f'  {k}: {json.dumps(v, ensure_ascii=False)}' for k, v in sorted(figs.items()))
    with open(os.path.join(ROOT, 'figs_ml_fix_4.js'), 'w') as fh:
        fh.write('/* sticker fixes for group 4, generated by scripts/figs_ml_fix_4.py (overrides figs_ml_cards.js by card id) */\n'
                 f'window.FIGS_ML_CARD = Object.assign(window.FIGS_ML_CARD || {{}}, {{\n{body}\n}});\n')
    print(len(figs), 'figures')


if __name__ == '__main__':
    main()
