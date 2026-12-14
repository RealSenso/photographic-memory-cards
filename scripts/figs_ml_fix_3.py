"""Sticker redraws for the ML notebook, group 3 (topics 07, 08, 09), drawn from the Manim lectures' own key visuals
and numbers (running bowl w1^2 + 10 w2^2, the 3-mango basket, the four mangoes, the 10-mango SVM basket + odd mango).
Same frame and conventions as scripts/figs_ml_cards.py: viewBox 240 x 145, ink = currentColor, fills = the three
highlighters var(--fig-a) pink, var(--fig-b) blue, var(--fig-c) lavender and var(--fig-paper); text size inline, >= 7.
Run: cd scripts && python3 figs_ml_fix_3.py  ->  ../figs_ml_fix_3.js"""
import json, math, os
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INK = 'currentColor'
PINK, BLUE, LAV, PAPER = 'var(--fig-a)', 'var(--fig-b)', 'var(--fig-c)', 'var(--fig-paper)'


def f(v):
    return f'{v:.1f}'.rstrip('0').rstrip('.')


class Fig:
    def __init__(self, cid):
        self.cid, self.el = cid, []
        self.mk = f'arr-{cid}-x3'

    # --- coordinate frame: data box (x0, x1, y0, y1) -> pixel box (px0, px1, py0, py1), y up
    def frame(self, x0, x1, y0, y1, px0, px1, py0, py1):
        self.X = lambda x: px0 + (x - x0) / (x1 - x0) * (px1 - px0)
        self.Y = lambda y: py1 - (y - y0) / (y1 - y0) * (py1 - py0)
        self.box = (px0, px1, py0, py1)
        return self

    def P(self, x, y):
        return self.X(x), self.Y(y)

    def add(self, s):
        self.el.append(s)

    # --- primitives in pixel coordinates
    def line(self, x1, y1, x2, y2, w=1.3, dash=None, arrow=False, color=INK, cap=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        a = f' marker-end="url(#{self.mk})"' if arrow else ''
        c = f' stroke-linecap="{cap}"' if cap else ''
        self.add(f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{color}" stroke-width="{w}"{d}{a}{c}/>')

    def poly(self, pts, w=1.5, dash=None, fill='none', close=False, color=INK, clip=True, arrow=False):
        d = 'M' + ' L'.join(f'{f(x)},{f(y)}' for x, y in pts) + (' Z' if close else '')
        ds = f' stroke-dasharray="{dash}"' if dash else ''
        cid = getattr(self, 'clipname', f'clip-{self.cid}-x3')
        cp = f' clip-path="url(#{cid})"' if clip and hasattr(self, 'box') else ''
        a = f' marker-end="url(#{self.mk})"' if arrow else ''
        self.add(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{w}" stroke-linejoin="round"{ds}{cp}{a}/>')

    def fn(self, g, a, b, n=120, **kw):
        xs = np.linspace(a, b, n)
        self.poly([self.P(x, g(x)) for x in xs], **kw)

    def dot(self, x, y, r=2.4, fill=INK, w=1.2):
        self.add(f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{w}"/>')

    def ring(self, x, y, r=5.2, w=1.1):
        self.add(f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="none" stroke="{INK}" stroke-width="{w}"/>')

    def rect(self, x, y, w, h, fill=LAV, sw=0.9, stroke=INK, rx=0):
        self.add(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def text(self, x, y, s, size=8, anchor='start', italic=False):
        st = ' font-style="italic"' if italic else ''
        s = s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
        self.add(f'<text x="{f(x)}" y="{f(y)}" style="font-size:{size}px" text-anchor="{anchor}" fill="{INK}"{st}>{s}</text>')

    def axes(self, xl=None, yl=None, xticks=(), yticks=(), xo=None, yo=None, size=7.2):
        px0, px1, py0, py1 = self.box
        ay = self.Y(yo) if yo is not None else py1
        ax = self.X(xo) if xo is not None else px0
        self.line(px0 - 2, ay, px1 + 4, ay, w=1.1, arrow=True)
        self.line(ax, py1 + 2, ax, py0 - 4, w=1.1, arrow=True)
        for v, s in xticks:
            self.line(self.X(v), ay - 1.8, self.X(v), ay + 1.8, w=0.9)
            self.text(self.X(v), ay + 9, s, size, 'middle')
        for v, s in yticks:
            self.line(ax - 1.8, self.Y(v), ax + 1.8, self.Y(v), w=0.9)
            self.text(ax - 4, self.Y(v) + 2.5, s, size, 'end')
        if xl:
            self.text(xl[0], xl[1], xl[2], size, xl[3] if len(xl) > 3 else 'end')
        if yl:
            self.text(yl[0], yl[1], yl[2], size, yl[3] if len(yl) > 3 else 'start')

    def svg(self):
        clip = ''
        if hasattr(self, 'box'):
            px0, px1, py0, py1 = self.box
            clip = f'<clipPath id="clip-{self.cid}-x3"><rect x="{f(px0)}" y="{f(py0)}" width="{f(px1 - px0)}" height="{f(py1 - py0)}"/></clipPath>'
        defs = (f'<defs><marker id="{self.mk}" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" '
                f'orient="auto-start-reverse"><path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="{INK}"/></marker>{clip}</defs>')
        return f'<svg class="card-fig" role="img" viewBox="0 0 240 145">{defs}{"".join(self.el)}</svg>'


sig = lambda z: 1 / (1 + math.exp(-z))
basket = lambda w: 2 * math.log(1 + math.exp(-w)) + math.log(1 + math.exp(w))
NEG = [(0, 0), (1, 0), (0, 1), (-.5, .5), (.5, -.5)]
POS = [(2, 2), (3, 1.5), (3, 3), (4, 2), (2.5, 3)]


PITCH = 1.62   # a Kalam line box is 1.58 x the font size: lines closer than this touch


def cap(F, lines, size=7.4, last=141):
    """caption lines at the bottom of the frame, centred, the last one on y = last"""
    n = len(lines)
    for i, s in enumerate(lines):
        F.text(120, last - (n - 1 - i) * PITCH * size, s, size, 'middle')


def col(F, x, y0, lines, size=7.4):
    """a column of side notes; empty strings leave half a line"""
    y = y0
    for s in lines:
        if s:
            F.text(x, y, s, size)
            y += PITCH * size
        else:
            y += 0.5 * PITCH * size


# ------------------------------------------------------------------ topic 07
def f50701():
    F = Fig(50701).frame(-3, 5, -1.5, 3, 28, 214, 22, 106)
    F.rect(F.X(-1), 22, F.X(1) - F.X(-1), 84, fill=LAV, sw=0)
    F.axes(xl=(222, 102, 'w', 'start'), xticks=[(-2, '−2'), (2, '2'), (4, '4')], yticks=[(1, '1'), (2, '2'), (-1, '−1')], xo=0, yo=0)
    l1 = lambda w: math.log(1 + math.exp(-w))
    F.fn(l1, -3, 5, w=2.2)
    F.fn(lambda w: 0.693 - 0.5 * w, -3, 5, w=1.3, dash='5 3')
    F.fn(lambda w: 0.693 - 0.5 * w + 0.125 * w * w, -3, 5, w=1.4, dash='1.5 2.5')
    F.dot(*F.P(0, 0.693), r=2.8, fill=PINK)
    F.dot(*F.P(4, -1.307), r=2.2, fill=PAPER)
    F.dot(*F.P(4, 0.018), r=2.2, fill=BLUE)
    F.text(F.X(4) - 5, F.Y(-1.307) + 3, 'line: −1.31', 7.4, 'end')
    F.text(F.X(4) + 4, F.Y(0.018) - 5, 'true 0.02', 7.4, 'middle')
    F.text(F.X(0) + 5, F.Y(0.693) - 5, 'w = 0', 7.4)
    F.text(F.X(-1) + 3, 31, 'small s', 7.4)
    F.text(30, 12, 'ℓ(w) = log(1 + e⁻ʷ), one sweet mango', 7.8)
    cap(F, ['solid true · dashed ℓ + g s · dotted + ½ H s²', 'at s = 4 the line promises a negative loss'])
    return F.svg()


def f50702():
    F = Fig(50702).frame(-1, 12, -1.6, 1.6, 22, 230, 18, 109.6)   # 16 px per unit in w1, 28.6 in w2
    cx, cy = F.P(0, 0)
    sx, sy = F.X(1) - F.X(0), F.Y(0) - F.Y(1)
    for c in (110, 60, 25, 6):
        F.add(f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(sx * math.sqrt(c))}" ry="{f(sy * math.sqrt(c / 10))}" fill="none" '
              f'stroke="{INK}" stroke-width="0.8" stroke-dasharray="2 2" clip-path="url(#clip-50702-x3)"/>')
    F.line(22, cy, 232, cy, w=0.9, arrow=True)
    F.line(cx, 110, cx, 16, w=0.9, arrow=True)
    w = np.array([10., 1.]); path = [w.copy()]
    for _ in range(40):
        w = w - 0.04 * np.array([2 * w[0], 20 * w[1]]); path.append(w.copy())
    F.poly([F.P(*p) for p in path], w=1.6)
    for p in path[:4]:
        F.dot(*F.P(*p), r=2.1, fill=PINK)
    F.dot(*F.P(0, 0), r=2.2, fill=BLUE)
    for p in [(6, 1.0), (3, -1.0)]:           # -g arrows, drawn in pixel space so they cross the rings at right angles
        gx, gy = 2 * p[0] / sx, 20 * p[1] / sy   # -g in pixels is (-gx, +gy): ring normals of the drawn ellipses
        n = math.hypot(gx, gy); x0, y0 = F.P(*p)
        F.line(x0, y0, x0 - 16 * gx / n, y0 + 16 * gy / n, w=1.1, arrow=True)
    F.text(F.X(6) - 16, F.Y(1.0) + 14, '−g', 8)
    F.text(F.X(10), F.Y(1) - 6, '(10, 1), ℓ = 110', 7.4, 'middle')
    F.text(F.X(9.2) - 6, F.Y(0.2) + 13, '(9.2, 0.2), ℓ = 85', 7.4, 'middle')
    F.text(233, cy - 4, 'w₁', 8, 'end')
    F.text(cx + 4, 15, 'w₂', 8)
    F.text(232, 11, 'ℓ = w₁² + 10 w₂², α = 0.04', 7.8, 'end')
    cap(F, ['w₂ (steep) is fixed at once,', 'then a slow walk along the flat w₁ valley'])
    return F.svg()


def f50703():
    F = Fig(50703)
    panels = [(0.1, 'α = 0.1', '× 0.8: creeps'), (0.45, 'α = 0.45', '× 0.1: fast'), (1.1, 'α = 1.1', '× (−1.2): diverges')]
    for k, (a, t1, t2) in enumerate(panels):
        x0 = 6 + 78 * k
        F.frame(-1.75, 1.75, 0, 3.1, x0, x0 + 72, 16, 86)
        F.fn(lambda w: w * w, -1.75, 1.75, w=1.6, clip=False)
        F.line(x0, 86, x0 + 72, 86, w=0.8)
        w = 1.0; pts = [(w, w * w)]
        for _ in range(5 if a < 1 else 3):
            w = (1 - 2 * a) * w; pts.append((w, w * w))
        for (u, v), (s, t) in zip(pts, pts[1:]):
            F.line(*F.P(u, v), *F.P(s, t), w=1.0, arrow=True)
        for i, (u, v) in enumerate(pts):
            F.dot(*F.P(u, v), r=1.9, fill=PINK if i == 0 else PAPER)
        F.text(x0 + 36, 97, t1, 7.6, 'middle')
        F.text(x0 + 36, 97 + PITCH * 7.6, t2, 7.4, 'middle')
    del F.box
    F.text(120, 10, 'ℓ = w², start w = 1, update w ← (1 − 2α) w', 7.4, 'middle')
    cap(F, ['converges iff 0 < α < 2/h (here h = 2)', 'many weights: α < 2/λ_max; bowl: α < 0.1, α* = 1/11'])
    return F.svg()


def f50704():
    F = Fig(50704).frame(-0.25, 1.15, -1.1, 1.1, 30, 226, 18, 108)
    F.rect(30, 18, 196, 90, fill=LAV, sw=0)
    cx, cy = F.P(0, 0)
    sx, sy = (F.X(1) - F.X(0)), (F.Y(0) - F.Y(1))
    for c in (0.6, 0.2, 0.04):             # w1^2 + 0.01 w2^2 = c ; horizontal axis = w2
        F.add(f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(sx * math.sqrt(c / 0.01))}" ry="{f(sy * math.sqrt(c))}" fill="none" '
              f'stroke="{INK}" stroke-width="0.8" stroke-dasharray="2 2" clip-path="url(#clip-50704-x3)"/>')
    F.line(30, cy, 230, cy, w=0.9, arrow=True)
    F.line(cx, 110, cx, 14, w=0.9, arrow=True)
    w = np.array([1., 1.]); gd = [w.copy()]      # (w1, w2)
    for _ in range(40):
        w = w - 0.9 * np.array([2 * w[0], 0.02 * w[1]]); gd.append(w.copy())
    F.poly([F.P(p[1], p[0]) for p in gd], w=1.1)
    w = np.array([1., 1.]); z = np.zeros(2); ad = [w.copy()]
    for _ in range(13):
        g = np.array([2 * w[0], 0.02 * w[1]]); z += g * g; w = w - 0.5 * g / np.sqrt(z + 1e-12); ad.append(w.copy())
    F.poly([F.P(p[1], p[0]) for p in ad], w=2.2, dash='5 2.5')
    F.dot(*F.P(1, 1), r=2.6, fill=PINK)
    F.dot(cx, cy, r=2.2, fill=BLUE)
    F.text(F.X(1) - 5, F.Y(1) + 3, 'start (1, 1)', 7.4, 'end')
    F.text(229, cy - 4, 'w₂ (rare)', 7.4, 'end')
    F.text(cx + 4, 12, 'w₁ (common)', 7.4)
    F.text(232, 12, 'ℓ = w₁² + 0.01 w₂²', 7.6, 'end')
    cap(F, ['solid: GD, α = 0.9, 254 zig-zag steps', 'dashed: Adagrad, α = 0.5, 13 steps'])
    return F.svg()


def f50705():
    F = Fig(50705).frame(-1.6, 3.6, 1.6, 4.2, 30, 226, 20, 104)
    F.axes(xl=(224, 100, 'w', 'end'), xticks=[(0, '0'), (1, '1'), (2, '2'), (3, '3'), (-1, '−1')], yticks=[(2, '2'), (3, '3'), (4, '4')], xo=-1.6, yo=1.6)
    F.fn(basket, -1.6, 3.6, w=2.2)
    F.fn(lambda w: basket(0) - 0.5 * w + 0.375 * w * w, -1.6, 2.2, w=1.4, dash='5 3')
    w1 = 2 / 3
    p1 = basket(0) - 0.5 * w1 + 0.375 * w1 * w1
    F.dot(*F.P(0, basket(0)), r=2.6, fill=PINK)
    F.dot(*F.P(w1, p1), r=2.2, fill=PAPER)
    F.line(F.X(0) + 2, F.Y(basket(0)) + 2, F.X(w1) - 2, F.Y(p1) + 1, w=1.1, arrow=True)
    F.line(F.X(math.log(2)), F.Y(1.6), F.X(math.log(2)), F.Y(basket(math.log(2))), w=0.8, dash='2 2')
    F.dot(*F.P(math.log(2), basket(math.log(2))), r=2.2, fill=BLUE)
    F.dot(*F.P(3, basket(3)), r=2.4, fill=PINK)
    F.text(F.X(0) - 4, F.Y(basket(0)) - 5, 'w₀ = 0', 7.4, 'end')
    F.text(F.X(w1) + 5, F.Y(1.78), 'w₁ = 0.667 ≈ ln 2', 7.4, 'start')
    F.text(F.X(3) - 5, F.Y(basket(3)) - 4, 'w₀ = 3 → −3.33 → 15.6', 7.4, 'end')
    F.text(32, 12, 'basket ℓ(w); dashed: its parabola at w₀ = 0', 7.6)
    cap(F, ['w ← w − ℓ′/ℓ″: errors 2.6·10⁻², 1.1·10⁻⁴, 2.2·10⁻⁹', 'digits double near w*; far away it diverges'])
    return F.svg()


# ------------------------------------------------------------------ topic 08
def f50801():
    F = Fig(50801).frame(0, 10, 8, 22, 30, 226, 16, 108)
    F.axes(xl=(226, 103, 'yellowness x', 'end'), yl=(34, 12, '°Brix y'), xticks=[(2, '2'), (4, '4'), (6, '6'), (8, '8')], yticks=[(10, '10'), (14, '14'), (18, '18')])
    rng = np.random.default_rng(8)
    xs = np.sort(rng.uniform(0.5, 9.5, 26)); ys = 10 + 1.0 * xs + rng.normal(0, 1.1, 26)
    F.fn(lambda x: 10 + x, 0, 10, w=1.8)
    for xc in (2.6, 7.6):                  # bell curves standing on the line, width sigma = 1.1
        yy = np.linspace(-3.3, 3.3, 50)
        F.poly([(F.X(xc) + 22 * math.exp(-v * v / (2 * 1.21)), F.Y(10 + xc + v)) for v in yy], w=1.1, fill=LAV)
        F.line(F.X(xc), F.Y(10 + xc - 3.3), F.X(xc), F.Y(10 + xc + 3.3), w=0.7, dash='2 2')
    for x, y in zip(xs, ys):
        F.dot(*F.P(x, y), r=1.9, fill=BLUE)
    F.dot(*F.P(4, 13.2), r=2.6, fill=PINK)
    F.line(F.X(4), F.Y(13.2), F.X(4), F.Y(14), w=1.1)
    F.text(F.X(4) + 5, F.Y(13.2) + 9, '13.2 = 14 − 0.8', 7.4)
    F.text(236, F.Y(20) + 4, 'wᵀx', 8, 'end')
    F.text(F.X(7.6) + 2, F.Y(20.9) - 4, '𝒩(wᵀx, σ²)', 7.6, 'start')
    cap(F, ['yᵢ = wᵀxᵢ + εᵢ, εᵢ ∼ 𝒩(0, σ²)', 'every bell has the same width σ'])
    return F.svg()


def f50802():
    F = Fig(50802).frame(0, 9, 10, 19.5, 30, 226, 18, 106)
    F.axes(xl=(226, 102, 'yellowness x', 'end'), yl=(34, 13, '°Brix'), xticks=[(k, str(k)) for k in (1, 3, 5, 7)], yticks=[(12, '12'), (15, '15'), (18, '18')])
    xs = np.arange(1, 9.0); ys = np.array([11.2, 11.5, 13.6, 13.1, 15.4, 15.6, 16.2, 18.4])
    s, b = 0.979, 9.971
    F.fn(lambda x: b + s * x, 0, 9, w=1.8)
    for x, y in zip(xs, ys):
        F.line(F.X(x), F.Y(y), F.X(x), F.Y(b + s * x), w=1.3, dash='2.5 1.5')
        F.dot(*F.P(x, y), r=2.2, fill=PINK)
    F.text(F.X(8.8), F.Y(b + s * 8.8) - 8, 'slope 0.979', 7.4, 'end')
    F.text(F.X(1.0), F.Y(17.6), 'Σ rᵢ² = 2.44 (the minimum)', 7.8)
    F.text(F.X(1.0), F.Y(17.6) + PITCH * 7.6, 'σ̂² = 2.44 / 8 = 0.30', 7.6)
    cap(F, ['Gaussian noise ⇒ MLE = least squares', 'miss rᵢ = xᵢᵀw − yᵢ (dashed)'])
    return F.svg()


def f50803():
    F = Fig(50803)
    plane = [(18, 100), (150, 100), (214, 64), (82, 64)]
    F.poly(plane, w=1.0, fill=BLUE, close=True, clip=False)
    o = (60, 90); foot = (138, 78); top = (138, 22); cand = (100, 72)
    F.line(*o, *top, w=1.8, arrow=True)
    F.line(*o, *foot, w=1.6, arrow=True)
    F.line(*top, *foot, w=1.4, dash='4 2.5')
    F.line(*top, *cand, w=0.9, dash='2 2')
    F.dot(*cand, r=2.0, fill=PAPER)
    F.poly([(138, 70), (145, 69), (145, 77)], w=0.9, clip=False)
    F.dot(*o, r=1.6)
    F.text(top[0] + 5, top[1] + 4, '𝐲ᵀ (the 4 readings)', 7.6)
    F.text(foot[0] + 2, foot[1] + 12, 'Xᵀŵ', 8, 'middle')
    F.text(150, 48, 'residual ⊥ features', 7.4)
    F.text(cand[0] - 4, cand[1] - 3, 'Xᵀw', 7.4, 'end')
    F.text(26, 97, 'all predictions Xᵀw', 7.4)
    F.text(6, 12, 'X: one column per mango', 7.6)
    F.text(120, 116, 'XXᵀŵ = X𝐲ᵀ ⇒ ŵ = (XXᵀ)⁻¹X𝐲ᵀ', 8.2, 'middle')
    cap(F, ['x = (0, 1, 2, 3), y = (1, 3, 4, 6): ŵ = (1.6, 1.1)', 'residuals (−0.1, 0.3, −0.3, 0.1), RSS 0.2'])
    return F.svg()


def f50804():
    F = Fig(50804).frame(-1.6, 3.4, 0, 1.25, 26, 226, 22, 104)
    F.axes(xl=(226, 100, 'slope w', 'end'), xticks=[(0, '0'), (1, '1'), (2, '2'), (3, '3'), (-1, '−1')])
    g = lambda x, m, s: math.exp(-(x - m) ** 2 / (2 * s * s))
    F.fn(lambda x: 0.8 * g(x, 2, 0.5), -1.6, 3.4, w=1.6)
    F.fn(lambda x: 0.8 * g(x, 0, 0.5), -1.6, 3.4, w=1.4, dash='4 2.5')
    xs = np.linspace(-1.6, 3.4, 120)
    post = [(F.X(x), F.Y(1.13 * g(x, 1, 0.354))) for x in xs]
    F.poly(post + [(F.X(3.4), F.Y(0)), (F.X(-1.6), F.Y(0))], w=1.8, fill=PINK, close=True)
    F.line(F.X(1), F.Y(0), F.X(1), F.Y(1.13), w=0.8, dash='2 2')
    F.text(F.X(2.45), F.Y(0.72), 'likelihood', 7.4)
    F.text(F.X(2.45), F.Y(0.72) + PITCH * 7.4, '(data: w ≈ 2)', 7.4)
    F.text(F.X(-0.45), F.Y(0.72), 'prior', 7.4, 'end')
    F.text(F.X(-0.45), F.Y(0.72) + PITCH * 7.4, '𝒩(0, τ²)', 7.4, 'end')
    F.text(F.X(1), 16, 'posterior: MAP 1.00 (τ = 0.5)', 7.6, 'middle')
    cap(F, ['τ = 2 → 1.88 · τ = 0.5 → 1.00 · τ = 0.25 → 0.40', 'ridge penalty λ‖w‖² with λ = σ²/τ²'])
    return F.svg()


def f50805():
    F = Fig(50805).frame(-2.4, 2.4, -2.1, 2.1, 30, 166, 16, 108)
    F.axes(xo=0, yo=0)
    F.fn(lambda c: c, -2.1, 2.1, w=0.8, dash='2 2')
    F.fn(lambda c: c / 2, -2.4, 2.4, w=1.6)
    F.fn(lambda c: math.copysign(max(abs(c) - 0.5, 0), c), -2.4, 2.4, w=2.0, dash='5 2.5')
    F.dot(*F.P(0.3, 0.15), r=2.2, fill=PINK)
    F.dot(*F.P(0.3, 0), r=2.2, fill=BLUE)
    F.text(170, F.Y(1.2) + 3, 'ridge c/(1 + λ)', 7.4)
    F.text(170, F.Y(1.9) + 3, 'lasso (dashed)', 7.4)
    F.text(170, F.Y(0) + 3, 'c = ŵ_OLS', 7.4)
    F.text(F.X(0) + 4, 12, 'fitted w, λ = 1', 7.4)
    F.text(170, F.Y(-0.7), 'c = 0.3:', 7.4)
    F.text(170, F.Y(-0.7) + PITCH * 7.4, 'ridge 0.15', 7.4)
    F.text(170, F.Y(-0.7) + 2 * PITCH * 7.4, 'lasso 0', 7.4)
    cap(F, ['ridge shrinks every weight, never to zero', 'lasso deletes |c| < λ/2: sparsity needs ℓ1'])
    return F.svg()


# ------------------------------------------------------------------ topic 09
def basket_axes(F, x0=-0.9, x1=4.6, y0=-0.8, y1=3.5, px=(24, 150), py=(12, 118), labels=True):
    F.frame(x0, x1, y0, y1, px[0], px[1], py[0], py[1])
    F.line(F.X(x0), F.Y(0), F.X(x1) + 4, F.Y(0), w=0.8, arrow=True)
    F.line(F.X(0), F.Y(y0), F.X(0), F.Y(y1) - 3, w=0.8, arrow=True)
    if labels:
        F.text(F.X(x1) + 2, F.Y(0) - 4, 'x₁', 7.4, 'end')
        F.text(F.X(0) + 4, F.Y(y1) + 3, 'x₂', 7.4)


def line_xy(F, wv, b, val, x0, x1, **kw):
    """segment of wv.x + b = val across the frame (wv[1] != 0)"""
    ys = lambda x: (val - b - wv[0] * x) / wv[1]
    F.poly([F.P(x, ys(x)) for x in (x0, x1)], **kw)


def mangoes(F, skip=(), r=2.6):
    for p in NEG:
        if p not in skip:
            F.dot(*F.P(*p), r=r, fill=BLUE)
    for p in POS:
        if p not in skip:
            F.dot(*F.P(*p), r=r, fill=PINK)


def strip(F, wv=(1, 1), b=-2.5):
    line_xy(F, wv, b, 0, -0.9, 4.6, w=1.7)
    line_xy(F, wv, b, -1, -0.9, 4.6, w=1.0, dash='4 2.5')
    line_xy(F, wv, b, 1, -0.9, 4.6, w=1.0, dash='4 2.5')


def f50901():
    F = Fig(50901).frame(0, 5.2, 0, 3.6, 26, 150, 18, 104)
    F.axes(xl=(F.X(5.2), F.Y(0) - 4, 'x₁', 'end'), yl=(30, 14, 'x₂'), xticks=[(k, str(k)) for k in (1, 2, 3, 4, 5)], yticks=[(1, '1'), (2, '2'), (3, '3')])
    F.fn(lambda x: (12 - 3 * x) / 4, 0, 5.2, w=1.8)
    x, foot = (4, 3), (2.56, 1.08)
    F.line(*F.P(*foot), *F.P(*x), w=1.4, dash='4 2')
    F.dot(*F.P(*x), r=2.8, fill=PINK)
    F.dot(*F.P(*foot), r=2.3, fill=PAPER)
    F.line(*F.P(1.0, 2.25), *F.P(1.45, 2.85), w=1.3, arrow=True)
    F.text(F.X(1.45) + 4, F.Y(2.85) + 3, 'w = (3, 4)', 7.4)
    F.text(F.X(4) + 5, F.Y(3) + 3, 'x = (4, 3)', 7.4)
    F.text(F.X(2.56) - 5, F.Y(1.08) + 4, 'xᴾ = (2.56, 1.08)', 7.4, 'end')
    F.text(F.X(3.28) + 5, F.Y(2.04) + 3, '2.4', 8.4)
    F.rect(158, 16, 79, 98, fill=LAV, sw=0.8, rx=3)
    col(F, 162, 28, ['3x₁ + 4x₂ − 12 = 0', 'score: 12 + 12 − 12', '= 12', '‖w‖ = √(9 + 16) = 5', 'distance 12/5 = 2.4', 'α = 12/25 = 0.48', 'β = 3: 36/15 = 2.4'])
    cap(F, ['‖d‖ = |wᵀx + b| / ‖w‖ (never ‖w‖²)'], size=8, last=136)
    return F.svg()


def f50902():
    F = Fig(50902)
    basket_axes(F)
    line_xy(F, (1, 1), 0, 2, -0.9, 3.4, w=0.9, dash='1.5 2')
    strip(F)
    F.line(*F.P(0.5, 0.5), *F.P(1.25, 1.25), w=1.0, arrow=True)
    F.line(*F.P(1.25, 1.25), *F.P(2, 2), w=1.0, arrow=True)
    mangoes(F)
    F.text(F.X(1.05) - 1, F.Y(1.05) + 10, 'γ', 8.5)
    col(F, 156, 20, ['margin γ: distance to', 'the closest mango', 'of either class', '', 'dotted x₁ + x₂ = 2:', 'γ = 0.707', 'solid x₁ + x₂ = 2.5:', 'γ = 1.061, centred'])
    cap(F, ['sweep of w’s angle: 0° → 0.5, 45° → 1.061, 90° → 0.25'], size=7.6, last=137)
    return F.svg()


def f50903():
    F = Fig(50903)
    basket_axes(F)
    strip(F)
    F.line(*F.P(0.5, 0.5), *F.P(2, 2), w=1.0, arrow=True)
    F.line(*F.P(2, 2), *F.P(0.5, 0.5), w=1.0, arrow=True)
    mangoes(F)
    for p in [(1, 0), (0, 1), (2, 2)]:
        F.ring(*F.P(*p))
    F.text(F.X(1.3) + 6, F.Y(1.3) + 6, '2/‖w‖', 7.4)
    col(F, 156, 20, ['w = (⅔, ⅔), b = −5⁄3', '‖w‖ = 0.943', 'margin 1/‖w‖ = 1.061', 'strip 2/‖w‖ = 2.121', '', 'dashed: score ±1', 'circled: score', 'exactly ±1 (tight)'])
    cap(F, ['min wᵀw s.t. yᵢ(wᵀxᵢ + b) ≥ 1 for every mango'], size=7.8, last=137)
    return F.svg()


def f50904():
    F = Fig(50904)
    basket_axes(F)
    strip(F)
    line_xy(F, (12 / 13, 8 / 13), -25 / 13, 0, -0.9, 4.6, w=1.2, dash='1.5 2')
    mangoes(F, skip=[(3, 1.5)])
    F.dot(*F.P(3, 1.5), r=2.4, fill=PAPER)
    F.dot(*F.P(2.5, 1), r=2.6, fill=PINK)
    F.line(*F.P(3, 1.5), *F.P(2.62, 1.12), w=1.0, arrow=True)
    for p in [(1, 0), (0, 1), (2, 2)]:
        F.ring(*F.P(*p))
    F.text(F.X(1) + 7, F.Y(0) + 12, 'α = 2⁄9', 7.4)
    F.text(F.X(0) - 7, F.Y(1) - 2, '2⁄9', 7.4, 'end')
    F.text(F.X(2) - 7, F.Y(2) - 3, '4⁄9', 7.4, 'end')
    col(F, 156, 20, ['circled: support', 'vectors, α > 0;', 'all others α = 0', '', '(3, 1.5) → (2.5, 1)', 'enters the strip:', 'dotted new line,', 'γ 1.061 → 0.901'])
    cap(F, ['only mangoes on the dashed lines fix the boundary'], size=7.8, last=137)
    return F.svg()


def f50905():
    F = Fig(50905)
    basket_axes(F)
    strip(F)
    mangoes(F, r=2.2)
    for p in [(2, 1), (1.6, 0.2)]:
        F.dot(*F.P(*p), r=2.8, fill=PINK)
        t = (4 - p[0] - p[1]) / 2     # foot on the +1 line along (1, 1)
        F.line(*F.P(*p), *F.P(p[0] + t, p[1] + t), w=1.0, arrow=True)
    for p in [(2, 1), (1.6, 0.2), (3, 3)]:
        F.ring(*F.P(*p), r=5)
    F.text(F.X(3) + 7, F.Y(3) + 3, 'ξ = 0', 7.4)
    F.text(F.X(2) + 7, F.Y(1) + 10, 'ξ = ⅔', 7.4)
    F.text(F.X(1.6) + 3, F.Y(0.2) + 13, 'ξ = 22⁄15', 7.4)
    col(F, 156, 20, ['circled: sweet,', 'old line x₁ + x₂ = 2.5', '', 'ξ = 0: clears margin', '0 < ξ ≤ 1: in strip', 'ξ > 1: misclassified', '', 'hard margin with the', 'odd mango: γ = 0.316'])
    cap(F, ['min wᵀw + C Σξᵢ, yᵢ(wᵀxᵢ + b) ≥ 1 − ξᵢ, ξᵢ ≥ 0'], size=7.8, last=137)
    return F.svg()


def f50906():
    F = Fig(50906).frame(-2.2, 3.2, 0, 3.4, 30, 220, 18, 104)
    F.axes(xticks=[(-2, '−2'), (-1, '−1'), (0, '0'), (1, '1'), (2, '2'), (3, '3')], yticks=[(1, '1'), (2, '2'), (3, '3')], xo=-2.2, yo=0)
    F.poly([F.P(-2.2, 1), F.P(0, 1), F.P(0, 0), F.P(3.2, 0)], w=1.2, dash='4 2.5')
    F.fn(lambda z: math.log(1 + math.exp(-z)), -2.2, 3.2, w=1.2, dash='1.5 2')
    F.poly([F.P(-2.2, 3.2), F.P(1, 0), F.P(3.2, 0)], w=2.4)
    F.dot(*F.P(1, 0), r=2.4, fill=PINK)
    F.dot(*F.P(0.5, 0.5), r=2.4, fill=BLUE)
    F.line(*F.P(0.55, 0.6), *F.P(0.75, 1.15), w=0.8)
    F.text(F.X(0.65), F.Y(1.25), 'z = 0.5: hinge 0.5, 0/1 0', 7.4)
    F.text(F.X(1) + 4, F.Y(0) - 5, 'kink at 1', 7.4)
    F.text(F.X(-1.3), F.Y(2.6) - 2, 'hinge max(1 − z, 0)', 7.6, 'start')
    F.text(F.X(-1.95), F.Y(1) - 4, '0/1', 7.4)
    F.text(F.X(2.45), F.Y(0.55), 'log-loss', 7.4, 'middle')
    F.text(222, 127, 'z = y(wᵀx + b)', 7.4, 'end')
    cap(F, ['min wᵀw + C Σ max[1 − yᵢ(wᵀxᵢ + b), 0], λ = 1/(Cn)'], size=7.4, last=140)
    return F.svg()


def f50907():
    F = Fig(50907)
    cases = [((0.38, 0.31), -0.9825, 'C = 0.1: γ = 2.04', 'Σξ = 3.19, 1 error', 4), ((3, 1), -4, 'C = 10: γ = 0.316', 'Σξ = 0, the hard margin', 124)]
    for (w, b, t1, t2, x0) in cases:
        basket_axes(F, x0=-0.9, x1=4.4, y0=-0.9, y1=3.4, px=(x0 + 6, x0 + 110), py=(8, 102), labels=False)
        F.clipname = f'clip-50907-x3-{x0}'
        F.add(f'<clipPath id="{F.clipname}"><rect x="{x0 + 6}" y="8" width="104" height="94"/></clipPath>')
        for val, sty in ((0, dict(w=1.6)), (1, dict(w=1.0, dash='4 2.5')), (-1, dict(w=1.0, dash='4 2.5'))):
            line_xy(F, w, b, val, -0.9, 4.4, **sty)
        mangoes(F, r=2.0)
        F.dot(*F.P(1.6, 0.2), r=2.6, fill=PINK)
        F.ring(*F.P(1.6, 0.2), r=4.8)
        F.text(x0 + 58, 113, t1, 7.6, 'middle')
        F.text(x0 + 58, 113 + PITCH * 7.6, t2, 7.4, 'middle')
    del F.box
    cap(F, ['C acts like 1/λ: choose it by validation'], size=7.6, last=139)
    return F.svg()


FIGS = {50701: f50701, 50702: f50702, 50703: f50703, 50704: f50704, 50705: f50705,
        50801: f50801, 50802: f50802, 50803: f50803, 50804: f50804, 50805: f50805,
        50901: f50901, 50902: f50902, 50903: f50903, 50904: f50904, 50905: f50905, 50906: f50906, 50907: f50907}


def main():
    figs = {k: v() for k, v in FIGS.items()}
    for k, s in figs.items():
        assert '#' not in s.replace('url(#', ''), k
    body = ',\n'.join(f'  {k}: {json.dumps(v, ensure_ascii=False)}' for k, v in sorted(figs.items()))
    with open(os.path.join(ROOT, 'figs_ml_fix_3.js'), 'w') as fh:
        fh.write('/* sticker fixes for group 3, generated by scripts/figs_ml_fix_3.py (overrides figs_ml_cards.js by card id) */\n'
                 f'window.FIGS_ML_CARD = Object.assign(window.FIGS_ML_CARD || {{}}, {{\n{body}\n}});\n')
    print(len(figs), 'figures')


if __name__ == '__main__':
    main()
