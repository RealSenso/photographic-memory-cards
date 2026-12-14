"""Sticker fixes for ML topics 15-17 (group 6): each card's sticker redrawn after the key visual of its Manim
lecture part (topic_15 / topic_16 / topic_17), with the lecture's own numbers, in the restyled card frame:
240 x 145 viewBox, ink = currentColor, fills = the three highlighters var(--fig-a/b/c) and var(--fig-paper),
labels in viewBox units (>= 7 px), no hard-coded colours.
Run: cd scripts && python3 figs_ml_fix_6.py  ->  ../figs_ml_fix_6.js"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A, B, C, PAPER = 'var(--fig-a)', 'var(--fig-b)', 'var(--fig-c)', 'var(--fig-paper)'
FS = 7.6     # default label size
SW = 1.35    # default stroke


def f(v):
    return f'{v:.1f}'.rstrip('0').rstrip('.') if isinstance(v, float) else str(v)


class Fig:
    def __init__(self, cid):
        self.cid, self.out = cid, []

    def arrowdef(self):
        return (f'<defs><marker id="arr-{self.cid}" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" '
                f'orient="auto-start-reverse"><path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="currentColor"/></marker></defs>')

    def t(self, x, y, s, size=FS, anchor='middle', style=''):
        s = s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
        st = f'font-size:{size}px' + (';' + style if style else '')
        self.out.append(f'<text x="{f(x)}" y="{f(y)}" style="{st}" text-anchor="{anchor}" fill="currentColor">{s}</text>')

    def line(self, x1, y1, x2, y2, w=SW, dash=None, arrow=False):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        a = f' marker-end="url(#arr-{self.cid})"' if arrow else ''
        self.out.append(f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="currentColor" stroke-width="{w}"{d}{a}/>')

    def rect(self, x, y, w, h, fill='none', sw=SW, rx=0, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        st = f' stroke="currentColor" stroke-width="{sw}"' if sw else ''
        self.out.append(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{rx}" fill="{fill}"{st}{d}/>')

    def circ(self, x, y, r, fill='currentColor', sw=1.0):
        st = f' stroke="currentColor" stroke-width="{sw}"' if sw else ''
        self.out.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}"{st}/>')

    def path(self, d, w=SW, fill='none', dash=None, arrow=False):
        ds = f' stroke-dasharray="{dash}"' if dash else ''
        a = f' marker-end="url(#arr-{self.cid})"' if arrow else ''
        st = f' stroke="currentColor" stroke-width="{w}"' if w else ''
        self.out.append(f'<path d="{d}" fill="{fill}"{st}{ds}{a}/>')

    def poly(self, pts, **kw):
        self.path('M' + ' L'.join(f'{f(x)},{f(y)}' for x, y in pts), **kw)

    def svg(self):
        return f'<svg class="card-fig" role="img" viewBox="0 0 240 145">{self.arrowdef()}{"".join(self.out)}</svg>'


FIGS = {}


def fig(cid):
    def deco(fn):
        g = Fig(cid)
        fn(g)
        FIGS[cid] = g.svg()
        return fn
    return deco


# ---------------- topic 15 ----------------
@fig(51501)   # S1: error budget vs committee size m
def _(g):
    Y = lambda v: 120 - v * 160
    g.t(120, 11, 'error = noise + bias² + variance/m')
    g.line(30, 120, 178, 120); g.line(30, 120, 30, 20)
    for v in (0, 0.2, 0.4):
        g.line(27, Y(v), 30, Y(v), w=1); g.t(25, Y(v) + 2.5, f'{v:g}', anchor='end')
    for x, m in ((45, 1), (95, 10), (145, 100)):
        tops = [(0, 0.10, C), (0.10, 0.15, B), (0.15, 0.15 + 0.40 / m, A)]
        for lo, hi, col in tops:
            g.rect(x, Y(hi), 30, Y(lo) - Y(hi), fill=col, sw=1.0)
        top = 0.15 + 0.40 / m
        g.t(x + 15, Y(top) - 3, f'{top:g}')
        g.t(x + 15, 131, f'm = {m}')
    g.line(30, Y(0.15), 182, Y(0.15), w=1.0, dash='3 2')
    g.t(185, Y(0.15) + 2.5, 'floor 0.15', anchor='start')
    for i, (col, lab) in enumerate(((A, 'variance 0.40/m'), (B, 'bias² 0.05'), (C, 'noise 0.10'))):
        y = 32 + i * 14
        g.rect(182, y - 6, 8, 7, fill=col, sw=0.8); g.t(194, y, lab, anchor='start', size=7.2)
    g.t(120, 142, 'averaging shrinks only the variance block')


@fig(51502)   # S2: bootstrap animation, basket A-E -> three bags
def _(g):
    def row(x0, y0, letters, hi=()):
        for i, ch in enumerate(letters):
            g.rect(x0 + 11 * i, y0, 11, 14, fill=A if i in hi else PAPER, sw=0.9)
            g.t(x0 + 11 * i + 5.5, y0 + 10, ch, size=7.6)
    g.t(40, 55, 'basket D (n = 5)')
    row(13, 62, 'ABCDE')
    bags = (('ACCDE', (1, 2), 'no B'), ('ABBDE', (1, 2), 'no C'), ('ACDDE', (2, 3), 'no B'))
    for k, (s, hi, miss) in enumerate(bags):
        y = 14 + k * 40
        g.t(118, y + 10, f'D{"₁₂₃"[k]}', anchor='end')
        row(124, y, s, hi)
        g.t(184, y + 10, miss, anchor='start')
        g.line(70, 69, 121, y + 7, w=1.0, arrow=True)
    g.t(120, 131, 'n draws with replacement: repeats (pink), one left out')
    g.t(120, 142, 'bagging: one model per bag, then average or vote')


@fig(51503)   # S4: (1-1/n)^n climbing to 1/e
def _(g):
    X = lambda n: 30 + n * 9.5
    Y = lambda v: 118 - v * 240
    g.line(30, 118, 226, 118, arrow=True); g.line(30, 118, 30, 16, arrow=True)
    g.t(36, 14, 'P(mango left out)', anchor='start')
    g.t(233, 121, 'n', anchor='middle')
    for v in (0.2,):
        g.line(27, Y(v), 30, Y(v), w=1); g.t(25, Y(v) + 2.5, '0.2', anchor='end')
    g.t(25, 120.5, '0', anchor='end')
    pts = [(X(n), Y((1 - 1 / n) ** n)) for n in range(1, 21)]
    g.poly(pts, w=1.2)
    for x, y in pts:
        g.circ(x, y, 1.3, sw=0)
    g.line(30, Y(1 / math.e), 222, Y(1 / math.e), w=1.0, dash='3 2')
    g.t(222, Y(1 / math.e) - 4, '1/e ≈ 0.368', anchor='end')
    for n, lab in ((5, '0.33'), (10, '0.35'), (20, '0.36')):
        v = (1 - 1 / n) ** n
        g.circ(X(n), Y(v), 2.2, fill=A)
        g.t(X(n), Y(v) + 11, lab)
    for n in (1, 5, 10, 20):
        g.line(X(n), 118, X(n), 121, w=1); g.t(X(n), 129, str(n))
    g.t(130, 82, '(1 − 1/n)ⁿ', size=8.6)
    g.t(120, 142, 'each bag misses about 37 % of the basket')


@fig(51504)   # S5: who saw whom - membership table and S_i
def _(g):
    bags = ['ACCDE', 'ABBDE', 'ACDDE', 'BBCEE']
    x0, y0, w, h = 40, 22, 22, 15
    for j, ch in enumerate('ABCDE'):
        g.t(x0 + w * j + w / 2, y0 - 5, ch)
    g.t(165, y0 - 5, 'bag', anchor='start')
    for i, bag in enumerate(bags):
        g.t(x0 - 6, y0 + h * i + 10.5, f'D{"₁₂₃₄"[i]}', anchor='end')
        for j, ch in enumerate('ABCDE'):
            n = bag.count(ch)
            g.rect(x0 + w * j, y0 + h * i, w, h, fill=A if n == 0 else PAPER, sw=0.9)
            g.t(x0 + w * j + w / 2, y0 + h * i + 10.5, str(n))
        g.t(165, y0 + h * i + 10.5, bag, anchor='start')
    ys = y0 + 4 * h + 13
    g.t(x0 - 6, ys, 'Sᵢ', anchor='end')
    for j, s in enumerate(['{4}', '{1, 3}', '{2}', '{4}', '∅']):
        g.t(x0 + w * j + w / 2, ys, s, size=7.2)
    g.t(120, 113, 'zeros (pink): trees that never saw that mango', size=7.4)
    g.t(120, 127, 'only they judge it; E has no judge and is skipped', size=7.4)
    g.t(120, 141, 'ε(OOB) = (1 + 0 + 4 + 1)/4 = 1.5', size=7.6)


@fig(51505)   # S6: bagged trees all rooted at colour vs forest trees with different roots
def _(g):
    def tree(cx, y, root, col):
        g.rect(cx - 24, y, 48, 13, fill=col, sw=1.0, rx=3)
        g.t(cx, y + 9.3, root, size=7.4)
        for dx in (-15, 15):
            g.line(cx, y + 13, cx + dx, y + 24, w=0.9)
            g.rect(cx + dx - 9, y + 24, 18, 9, fill=PAPER, sw=0.9, rx=2)
    g.t(4, 10, 'bagging: every tree starts with colour, ρ high', anchor='start')
    for cx in (45, 120, 195):
        tree(cx, 16, 'colour?', A)
    g.t(4, 72, 'random forest, k = 2 of d = 4 at every split', anchor='start')
    for cx, r, col in ((45, 'colour?', A), (120, 'softness?', B), (195, 'weight?', C)):
        tree(cx, 78, r, col)
    g.t(120, 128, 'colour offered at a split with chance k/d = 1/2', size=7.4)
    g.t(120, 141, 'variance 0.604 (bagging) → 0.250 (forest), M = 100', size=7.4)


# ---------------- topic 16 ----------------
@fig(51601)   # S1: staircase of 7 stumps following the diagonal border
def _(g):
    x0, y0, s = 22, 18, 105
    g.rect(x0, y0, s, s, fill='none', sw=1.0)
    st = s / 7
    pts = [(x0, y0 + s)]
    for k in range(7):
        x, y = pts[-1]
        pts += [(x, y - st), (x + st, y - st)]
    g.path('M' + ' L'.join(f'{f(x)},{f(y)}' for x, y in pts) + f' L{x0},{y0} Z', w=0, fill=C)
    g.poly(pts, w=1.6)
    g.line(x0, y0 + s, x0 + s, y0, w=1.0, dash='3 2')
    sweet = [(35, 40), (45, 70), (60, 35), (80, 30), (52, 55), (95, 25), (30, 90)]
    sour = [(60, 105), (85, 95), (100, 70), (115, 50), (75, 115), (110, 100), (118, 85)]
    for x, y in sweet:
        g.circ(x, y, 3, fill=A, sw=0.9)
    for x, y in sour:
        g.circ(x, y, 3, fill=B, sw=0.9)
    g.t(x0 + s / 2, 134, 'yellowness')
    g.t(x0, 13, 'softness', anchor='start')
    lines = ['H₇ = Σ αₜhₜ, seven stumps', 'each hₜ: one straight cut', 'sign(H₇): a staircase', 'hugging the slanted border', '', 'training error:', '1 stump 22 %', '10 stumps 1.5 %']
    for i, s_ in enumerate(lines):
        if s_:
            g.t(136, 30 + i * 12, s_, anchor='start', size=7.4)
    g.circ(140, 125, 3, fill=A, sw=0.9); g.t(146, 127.5, 'sweet', anchor='start', size=7.2)
    g.circ(182, 125, 3, fill=B, sw=0.9); g.t(188, 127.5, 'sour', anchor='start', size=7.2)


@fig(51602)   # S2: five mangoes' wishes and the winning stump h_A
def _(g):
    xs = [40 + 38 * i for i in range(5)]
    ys = [9, 11, 14, 16, 15]
    Y = lambda b: 125 - (b - 8) * 10
    g.line(25, 125, 222, 125, w=1.0)
    g.line(25, Y(13), 210, Y(13), w=1.4)
    g.t(213, Y(13) + 2.5, 'H = 13', anchor='start')
    g.t(10, 22, 'r', anchor='middle', style='font-style:italic')
    for x, b, r in zip(xs, ys, [4, 2, -1, -3, -2]):
        tip = Y(b) + (-4 if b < 13 else 4)
        g.line(x, Y(13), x, tip, w=1.2, arrow=True)
        g.circ(x, Y(b), 3, fill=A, sw=0.9)
        g.t(x, 22, f'{r:+d}'.replace('-', '−'))
        g.t(x, 135, str(len([1 for xx in xs if xx <= x])))
    g.line(97, 30, 97, 125, w=1.0, dash='3 2')
    g.t(100, 121, 'h_A cut 2.5'.replace('h_A', 'hA'), anchor='start', size=7.2)
    g.t(68, 40, 'hA = −1', size=7.2); g.t(150, 40, 'hA = +1', size=7.2)
    g.t(232, 135, '°Brix: 9, 11, 14, 16, 15', anchor='end', size=7.0)
    g.t(4, 144, 'Σ rᵢhA(xᵢ) = −12: loss 17 → 7.5', anchor='start', size=7.2)


@fig(51603)   # S4: GBRT hand-run on x = 1..4, round 1
def _(g):
    X = lambda x: 25 + 50 * x
    Y = lambda b: 125 - b * 8.2
    g.line(32, 125, 230, 125, w=1.0); g.line(32, 125, 32, 22, w=1.0)
    for b in (0, 6, 12):
        g.t(28, Y(b) + 2.5, str(b), anchor='end')
    g.t(36, 14, '°Brix', anchor='start')
    g.line(32, Y(6), 222, Y(6), w=1.0, dash='3 2')
    g.t(224, Y(6) + 2.5, 'H₀ = 6', anchor='start', size=7.2)
    for x, y, t in zip((1, 2, 3, 4), (2, 4, 7, 11), ('−4', '−2', '+1', '+5')):
        g.line(X(x), Y(6), X(x), Y(y), w=2.2)
        g.circ(X(x), Y(y), 3, fill=A, sw=0.9)
        g.t(X(x) + 5, (Y(6) + Y(y)) / 2 + 2.5, t, anchor='start', size=7.2)
        g.t(X(x), 134, str(x))
    g.line(125, 30, 125, 125, w=1.0, dash='2 2')
    g.line(32, Y(4.5), 125, Y(4.5), w=1.5); g.line(125, Y(7.5), 222, Y(7.5), w=1.5)
    g.t(78, Y(4.5) + 10, 'H₁ = 4.5', size=7.2); g.t(175, Y(7.5) + 10, 'H₁ = 7.5', size=7.2)
    g.t(128, 27, 'stump on residuals: −3 | +3', anchor='start', size=7.2)
    g.t(232, 143, 'α = 0.5, SSE 46 → 19 → 6.75', anchor='end', size=7.2)
    g.t(36, 143, 'x', anchor='start', style='font-style:italic')


@fig(51604)   # S5: 0/1, hinge, logistic and exponential loss against the margin
def _(g):
    X = lambda z: 30 + (z + 3) * 40
    Y = lambda L: 120 - L * 19
    g.line(26, 120, 232, 120, w=1.0); g.line(X(0), 122, X(0), 18, w=0.8)
    for z in (-3, 0, 2):
        g.t(X(z), 130, str(z).replace('-', '−'))
    g.t(130, 142, 'margin z = yH(x)')
    g.poly([(X(-3), Y(1)), (X(0), Y(1)), (X(0), Y(0)), (X(2), Y(0))], w=1.0)
    g.poly([(X(-3), Y(4)), (X(1), Y(0)), (X(2), Y(0))], w=1.1, dash='1.5 2')
    zs = [-3 + 0.1 * k for k in range(51)]
    g.poly([(X(z), Y(math.log2(1 + math.exp(-z)))) for z in zs], w=1.2, dash='4 2')
    z0 = -math.log(5)
    zs = [z0 + (2 - z0) * k / 40 for k in range(41)]
    g.poly([(X(z), Y(math.exp(-z))) for z in zs], w=2.0)
    g.t(X(z0) + 4, 20, 'e⁻ᶻ = 20.1 at z = −3', anchor='start', size=7.2)
    g.circ(X(-3), Y(math.log2(1 + math.e ** 3)), 2.2, fill=B)
    g.circ(X(-3), Y(4), 2.2, fill=C)
    g.t(25, Y(4.4) + 1, '4.4', anchor='end', size=7.2)
    g.t(25, Y(3.8) + 4, '4', anchor='end', size=7.2)
    g.t(25, Y(1) + 2.5, '1', anchor='end', size=7.2)
    leg = (('exponential (AdaBoost)', 2.0, None), ('logistic', 1.2, '4 2'), ('hinge (SVM)', 1.1, '1.5 2'), ('0/1', 1.0, None))
    for i, (lab, w, d) in enumerate(leg):
        y = 44 + i * 12
        g.line(150, y - 2.5, 166, y - 2.5, w=w, dash=d)
        g.t(170, y, lab, anchor='start', size=7.2)


@fig(51605)   # S6: the vote alpha(eps)
def _(g):
    X = lambda e: 30 + e * 200
    Y = lambda a: 68 - a * 38
    g.line(30, Y(0), 228, Y(0), w=1.0); g.line(30, 122, 30, 10, w=1.0)
    g.t(233, Y(0) + 2.5, 'ε', anchor='middle', style='font-style:italic')
    g.t(36, 12, 'α', anchor='start', style='font-style:italic')
    g.t(X(1), Y(0) + 11, '1'); g.t(26, Y(0) + 2.5, '0', anchor='end')
    es = [0.04 + 0.9 * k / 80 for k in range(81)]
    g.poly([(X(e), Y(0.5 * math.log((1 - e) / e))) for e in es], w=1.6)
    pts = ((0.1, 'ε = 0.1: α = 1.10', 'start', 6, 2), (0.2, '0.2: α = 0.69', 'start', 6, 2),
           (0.5, '0.5: α = 0, ignored', 'start', 4, -6), (0.8, '0.8: α = −0.69, flipped', 'end', -6, 3))
    for e, lab, anc, dx, dy in pts:
        a = 0.5 * math.log((1 - e) / e)
        g.circ(X(e), Y(a), 2.4, fill=A)
        g.t(X(e) + dx, Y(a) + dy, lab, anchor=anc, size=7.2)
    g.t(232, 22, 'α = ½ ln((1 − ε)/ε)', anchor='end', size=7.8)
    g.t(120, 130, 'then wrong × 1/(2ε), right × 1/(2(1 − ε))', size=7.4)
    g.t(120, 142, 'ε = 0.2: normaliser 2√(0.16) = 0.8', size=7.4)


@fig(51606)   # S8: exp loss, training error staircase, test error
def _(g):
    X = lambda T: 30 + T * 2
    Y = lambda v: 120 - v * 260
    g.line(30, 120, 232, 120, w=1.0); g.line(30, 120, 30, 16, w=1.0)
    for v in (0.2,):
        g.t(26, Y(v) + 2.5, '0.2', anchor='end')
    g.t(26, 122.5, '0', anchor='end')
    Ts = [1 + k for k in range(100)]
    g.poly([(X(T), Y(0.36 * math.exp(-0.034 * T))) for T in Ts], w=1.8)
    stair = [(1, 0.22), (4, 0.15), (8, 0.10), (13, 0.06), (19, 0.03), (25, 0.01), (31, 0.0)]
    pts = []
    for (T, v), nxt in zip(stair, stair[1:] + [(100, 0.0)]):
        pts += [(X(T), Y(v)), (X(nxt[0]), Y(v))]
    g.poly(pts, w=1.2, dash='3 2')
    tst = [(T, 0.07 + 0.18 * math.exp(-0.15 * (T - 1))) for T in Ts]
    g.poly([(X(T), Y(v)) for T, v in tst], w=1.1, dash='1 1.8')
    g.line(X(31), 120, X(31), 124, w=1)
    g.t(X(31), 131, '31'); g.t(X(100), 131, '100')
    g.t(232, 142, 'rounds T', anchor='end')
    g.t(64, 30, 'exp. loss / n = ∏Zₜ', anchor='start', size=7.4)
    g.t(130, Y(0.07) - 5, 'test error ≈ 7 %', anchor='start', size=7.4)
    g.t(64, 114, 'training error: 0 from round 31', anchor='start', size=7.2)
    g.t(232, 12, 'train err ≤ ∏Zₜ ≤ e^(−2c²T)', anchor='end', size=7.4)


# ---------------- topic 17 ----------------
@fig(51701)   # S1: XOR corners and their images in the hidden space
def _(g):
    g.t(55, 14, 'input (x₁, x₂)')
    g.rect(25, 30, 60, 60, sw=0.8, dash='2 2')
    P = {(0, 0): (25, 90), (1, 0): (85, 90), (0, 1): (25, 30), (1, 1): (85, 30)}
    for (a, b), (x, y) in P.items():
        g.circ(x, y, 3.6, fill=A if a != b else B, sw=0.9)
    g.t(25, 102, '0'); g.t(85, 102, '1'); g.t(19, 92.5, '0', anchor='end'); g.t(19, 32.5, '1', anchor='end')
    g.line(97, 60, 128, 60, w=1.2, arrow=True)
    g.t(112, 54, 'ReLU', size=7.2)
    g.t(185, 14, 'hidden (u₁, u₂)')
    U = lambda u1, u2: (145 + 40 * u1, 95 - 50 * u2)
    g.line(140, 95, 232, 95, w=0.8); g.line(145, 100, 145, 30, w=0.8)
    for (u1, u2), col in (((0, 0), B), ((1, 0), A), ((2, 1), B)):
        x, y = U(u1, u2)
        g.circ(x, y, 3.6, fill=col, sw=0.9)
    g.t(140, 108, '(0, 0)', anchor='end', size=7.2)
    g.t(185, 108, '(1, 0) ×2', size=7.2)
    g.t(219, 43, '(2, 1)', anchor='end', size=7.2)
    x1, y1 = U(0.5, 0); x2, y2 = U(2.2, 0.85)
    g.line(x1, y1 + 5, x2, y2, w=1.3, dash='4 2')
    g.t(160, 70, 'u₁ − 2u₂ = ½', anchor='start', size=7.2)
    g.t(120, 128, 'u₁ = max(0, x₁ + x₂), u₂ = max(0, x₁ + x₂ − 1)', size=7.2)
    g.t(120, 141, 'the hidden layer folds XOR until one line works', size=7.2)


@fig(51702)   # S3: computational graph f = (x + y) z, forward values and backward slopes
def _(g):
    def slope(x, y, s):
        g.rect(x - 7, y - 7.5, 14, 10, fill=A, sw=0, rx=2)
        g.t(x, y, s, size=7.4)
    g.t(120, 11, 'f = (x + y)·z: values forward, slopes backward (pink)', size=7.4)
    g.t(4, 30, 'x = −2', anchor='start'); g.t(4, 76, 'y = 5', anchor='start'); g.t(4, 123, 'z = −4', anchor='start')
    g.line(32, 28, 86, 46, w=1.1, arrow=True)
    g.line(32, 74, 86, 55, w=1.1, arrow=True)
    g.circ(95, 50, 8, fill=C, sw=1.1); g.t(95, 53, '+', size=8.5)
    slope(60, 49, '−4'); slope(60, 77, '−4')
    g.line(103, 54, 157, 82, w=1.1, arrow=True)
    g.t(122, 58, 'q = 3', size=7.4)
    slope(140, 85, '−4')
    g.line(32, 120, 156, 90, w=1.1, arrow=True)
    slope(100, 116, '3')
    g.circ(165, 85, 8, fill=C, sw=1.1); g.t(165, 88, '×', size=8.5)
    g.line(173, 85, 203, 85, w=1.1, arrow=True)
    g.t(206, 88, 'f = −12', anchor='start')
    slope(188, 100, '1')
    g.t(120, 141, '+ copies the slope, × swaps its inputs', size=7.4)


@fig(51703)   # S6: 6x6 image with a 2x2 blemish, 3x3 filter, 4x4 feature map
def _(g):
    c = 10
    g.t(40, 16, 'image 6 × 6')
    for i in range(6):
        for j in range(6):
            dark = 1 <= i <= 2 and 1 <= j <= 2
            g.rect(10 + c * j, 22 + c * i, c, c, fill=A if dark else PAPER, sw=0.6)
    g.rect(10, 22, 3 * c, 3 * c, sw=2.0)
    g.t(81, 55, '∗', size=10)
    g.t(105, 31, 'filter', size=7.4)
    for i in range(3):
        for j in range(3):
            g.rect(91 + c * j, 37 + c * i, c, c, fill=C, sw=0.6)
            g.t(96 + c * j, 44.5 + c * i, '1', size=7)
    g.t(134, 55, '=', size=10)
    fm = [[4, 4, 2, 0], [4, 4, 2, 0], [2, 2, 1, 0], [0, 0, 0, 0]]
    c2 = 12
    g.t(170, 16, 'feature map 4 × 4')
    for i in range(4):
        for j in range(4):
            v = fm[i][j]
            g.rect(146 + c2 * j, 22 + c2 * i, c2, c2, fill=A if v == 4 else PAPER, sw=0.6)
            g.t(152 + c2 * j, 30.5 + c2 * i, str(v), size=7.2)
    g.rect(146, 22, c2, c2, sw=2.0)
    g.t(120, 100, 'side ⌊(6 − 3)/1⌋ + 1 = 4', size=7.4)
    g.t(120, 115, '9 shared weights + 1 bias for every position', size=7.4)
    g.t(120, 130, 'move the blemish → the 4s move with it', size=7.4)
    g.t(120, 142, '(equivariant, not invariant)', size=7.2)


@fig(51704)   # S8-S9: max pooling, batch norm numbers, residual block
def _(g):
    fm = [[1, 3, 2, 0], [4, 2, 1, 5], [0, 1, 7, 2], [3, 2, 1, 1]]
    cols = [[A, B], [C, PAPER]]
    c = 12
    g.t(34, 14, '4 × 4 map')
    for i in range(4):
        for j in range(4):
            g.rect(10 + c * j, 20 + c * i, c, c, fill=cols[i // 2][j // 2], sw=0.6)
            g.t(16 + c * j, 28.5 + c * i, str(fm[i][j]), size=7.2)
    g.line(62, 44, 78, 44, w=1.1, arrow=True)
    g.t(96, 14, 'max pool')
    pm = [[4, 5], [3, 7]]
    for i in range(2):
        for j in range(2):
            g.rect(82 + 14 * j, 30 + 14 * i, 14, 14, fill=cols[i][j], sw=0.8)
            g.t(89 + 14 * j, 40 + 14 * i, str(pm[i][j]), size=7.6)
    g.t(135, 50, 'x', anchor='middle', style='font-style:italic')
    g.line(140, 47, 160, 47, w=1.1, arrow=True)
    g.rect(162, 38, 34, 18, fill=C, sw=1.0, rx=3); g.t(179, 50, 'f(x)')
    g.line(196, 47, 212, 47, w=1.1, arrow=True)
    g.circ(220, 47, 6, fill=PAPER, sw=1.0); g.t(220, 50, '+', size=8)
    g.path('M 150 47 L 150 26 L 220 26 L 220 37', w=1.1, arrow=True)
    g.t(185, 21, 'skip')
    g.t(220, 66, 'x + f(x)', size=7.2)
    g.t(6, 92, 'batch norm, z = (4, 6, 6, 12): μ = 7, σ = 3', anchor='start', size=7.4)
    g.t(6, 106, 'γ = 2, β = 0.5 → (−1.5, −0.17, −0.17, 3.83)', anchor='start', size=7.4)
    g.t(6, 120, 'test: running μ̄ = 7, σ̄ = 3, z = 10 → 2.5', anchor='start', size=7.4)
    g.t(6, 136, 'residual: 0.5⁵⁰ ≈ 9·10⁻¹⁶ but 1.01⁵⁰ = 1.64', anchor='start', size=7.4)


@fig(51705)   # S12: z = e + p as vector addition, the same word at two places
def _(g):
    O = (36, 120)
    P = lambda u, v: (O[0] + 52 * u, O[1] - 52 * v)
    g.line(30, 120, 175, 120, w=0.8); g.line(36, 126, 36, 28, w=0.8)
    g.t(120, 12, 'z = e + p: same word, other place, other vector', size=7.4)
    e = P(0.9, 0.1)
    g.line(*O, *e, w=1.8, arrow=True)
    g.t(60, 133, 'e(soft) = (0.9, 0.1)', anchor='start', size=7.2)
    z1 = P(0.9, 1.1)
    g.line(*e, *z1, w=1.2, dash='3 2', arrow=True)
    g.t(e[0] - 4, 82, 'p₁ = (0, 1)', anchor='end', size=7.2)
    g.circ(*z1, 3, fill=A)
    g.t(z1[0] + 6, z1[1] - 2, 'place 1: (0.9, 1.1)', anchor='start', size=7.2)
    z2 = P(1.74, 0.64)
    g.line(*e, *z2, w=1.2, dash='3 2', arrow=True)
    g.t(z2[0] - 10, 105, 'p₂ = (0.84, 0.54)', anchor='start', size=7.2)
    g.circ(*z2, 3, fill=B)
    g.t(z2[0] + 6, z2[1] - 3, 'place 2: (1.74, 0.64)', anchor='start', size=7.2)
    g.t(232, 133, 'pₜ·pₜ₊ₖ = Σ cos(ωᵢk)', anchor='end', size=7.2)
    g.t(232, 144, 'd = 4, k = 1: 1.540', anchor='end', size=7.2)


@fig(51706)   # S15: attention matrix of the hand example
def _(g):
    U = [[0.446, 0.108, 0.446], [0.108, 0.446, 0.446], [0.164, 0.164, 0.673]]
    names = ['soft', 'yellow', 'fragrant']
    x0, y0, w, h = 72, 30, 34, 20
    g.t(120, 11, 'U = softmax(QKᵀ/√2), rows = queries', size=7.4)
    for j, n in enumerate(names):
        g.t(x0 + w * j + w / 2, y0 - 5, n, size=7.2)
    for i, n in enumerate(names):
        g.t(x0 - 5, y0 + h * i + 13, n, anchor='end', size=7.2)
        for j in range(3):
            v = U[i][j]
            g.rect(x0 + w * j, y0 + h * i, w, h, fill=A if v > 0.6 else B if v > 0.4 else C, sw=0.8)
            g.t(x0 + w * j + w / 2, y0 + h * i + 13, f'{v:.3f}', size=7.2)
        g.t(x0 + 3 * w + 5, y0 + h * i + 13, 'Σ = 1', anchor='start', size=7.2)
    yc = y0 + 3 * h + 14
    g.t(x0 - 5, yc, 'column Σ', anchor='end', size=7.2)
    for j, s in enumerate(['0.72', '0.72', '1.56']):
        g.t(x0 + w * j + w / 2, yc, s, size=7.2)
    g.t(120, 126, 'softmax over keys j: rows sum to 1, columns need not', size=7.2)
    g.t(120, 140, 'new soft = (1, 0) + mix = (1.892, 0.554)', size=7.2)


@fig(51707)   # S18: next-token probabilities and the top-p cut
def _(g):
    names = ['sweet', 'ripe', 'sour', 'blue']
    ps = [0.55, 0.25, 0.12, 0.08]
    cum = [0.55, 0.80, 0.92, 1.00]
    base = 106
    for k, (n, p, c) in enumerate(zip(names, ps, cum)):
        x = 34 + 46 * k
        g.rect(x, base - p * 150, 28, p * 150, fill=A if k < 2 else C, sw=1.0)
        g.t(x + 14, base - p * 150 - 3, f'{p:.2f}', size=7.4)
        g.t(x + 14, 116, n, size=7.4)
        g.t(x + 14, 127, f'{c:.2f}', size=7.2)
    g.line(28, base, 222, base, w=1.0)
    g.t(26, 127, 'Σ', anchor='end', size=7.2)
    g.line(119, 12, 119, 122, w=1.2, dash='3 2')
    g.t(123, 16, 'top-p cut, p = 0.8', anchor='start', size=7.4)
    g.t(123, 27, 'keep 0.80 ≥ 0.8', anchor='start', size=7.2)
    g.t(4, 12, '“this mango tastes …”', anchor='start', size=7.2)
    g.t(120, 140, 'renormalise: sweet 0.6875, ripe 0.3125', size=7.4)


def main():
    body = ',\n'.join(f'  {k}: {json.dumps(v, ensure_ascii=False)}' for k, v in sorted(FIGS.items()))
    with open(os.path.join(ROOT, 'figs_ml_fix_6.js'), 'w') as fh:
        fh.write('/* sticker fixes for ML topics 15-17, redrawn after the Manim lectures (generated by scripts/figs_ml_fix_6.py) */\n'
                 f'window.FIGS_ML_CARD = Object.assign(window.FIGS_ML_CARD || {{}}, {{\n{body}\n}});\n')
    print(len(FIGS), 'figures')


if __name__ == '__main__':
    main()
