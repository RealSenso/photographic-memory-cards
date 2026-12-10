"""PRNN drawing helpers and card kit. The everyday picture for all of PRNN is the MANGO STALL:
a vendor sorts each mango as ripe (y = 1) or raw (y = 0) from its colour score and firmness (the feature x);
a crate of mangoes is the dataset D; the vendor's sorting rule is the classifier h; the two varieties mixed in a crate
(Alphonso, Totapuri) are the hidden variable z; a camera photo of each mango is the CNN input; the daily colour record of a
ripening mango is the sequence for the RNN and attention; a big sorting machine teaches a phone app (distillation).
Black-and-white hand style: thin strokes (<= 1.2), normal-weight text, light grey fills."""
import math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TOPICS = {
    1: ("01_Probabilistic_Framework_and_Distributions", "01 · Probabilistic Framework & Data"),
    2: ("02_Information_Entropy_KL_and_Maximum_Likelihood", "02 · Entropy, KL & Maximum Likelihood"),
    3: ("03_Loss_Risk_and_Empirical_Risk_Minimization", "03 · Loss, Risk & ERM"),
    4: ("04_Bayes_Classifier_and_Decision_Theory", "04 · The Bayes Classifier"),
    5: ("05_Minimax_Neyman_Pearson_and_ROC", "05 · Minimax, Neyman-Pearson & ROC"),
    6: ("06_Mixture_Models_Latent_Variables_and_EM", "06 · Mixtures, Latent Variables & EM"),
    7: ("07_Bayesian_Estimation_MAP_and_Conjugate_Priors", "07 · Bayesian Estimation & MAP"),
    8: ("08_Nonparametric_Density_Estimation_Parzen_and_kNN", "08 · Parzen Windows & k-NN"),
    9: ("09_Linear_Models_for_Regression_and_Classification", "09 · Linear & Logistic Models"),
    10: ("10_Generalization_and_Bias_Variance_Tradeoff", "10 · Generalization & Bias-Variance"),
    11: ("11_Regularization", "11 · Regularization"),
    12: ("12_Support_Vector_Machines_Margin_and_Duality", "12 · SVM: Margin & Duality"),
    13: ("13_Kernel_Methods_and_Mercer_Theorem", "13 · Kernels & Mercer"),
    14: ("14_Neural_Networks_MLP_and_Backpropagation", "14 · MLPs & Backpropagation"),
    15: ("15_Convolutional_Neural_Networks", "15 · Convolutional Networks"),
    16: ("16_Recurrent_Networks_BPTT_GRU_and_LSTM", "16 · RNNs, GRU & LSTM"),
    17: ("17_Attention_and_Transformers", "17 · Attention & Transformers"),
    18: ("18_Optimizers_Transfer_Learning_and_Distillation", "18 · Optimizers, Transfer & Distillation"),
}

HL = ["highlight-cyan", "highlight-amber", "highlight-emerald", "highlight-purple"]
G1, G2, G3, G4 = "#f8fafc", "#f1f5f9", "#e2e8f0", "#cbd5e1"   # light to darker fills
RIPE, RAW = "#c3cbd6", "#ffffff"                              # ripe mango filled grey, raw mango white


def f(v):
    return f"{v:.1f}" if isinstance(v, float) else str(v)


# ---------- primitives ----------
def T(x, y, s, sz=7, a="middle", st="normal"):
    s = str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return (f'<text x="{f(x)}" y="{f(y)}" font-size="{sz}" font-family="sans-serif" font-style="{st}" '
            f'font-weight="normal" text-anchor="{a}" fill="#000000">{s}</text>')


def N(x, y, s, sz=7, a="middle"):
    return T(x, y, s, sz, a)


def I(x, y, s, sz=7.5, a="middle"):
    """italic label for a symbol"""
    return T(x, y, s, sz, a, "italic")


def L(x1, y1, x2, y2, w=1, d=None, ar=False):
    dash = f' stroke-dasharray="{d}"' if d else ""
    mk = ' marker-end="url(#ARR)"' if ar else ""
    return f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="#000000" stroke-width="{w}"{dash}{mk}/>'


def A(x1, y1, x2, y2, w=1, d=None):
    return L(x1, y1, x2, y2, w, d, True)


def P(d, fill="none", w=1, dash=None, ar=False):
    ds = f' stroke-dasharray="{dash}"' if dash else ""
    mk = ' marker-end="url(#ARR)"' if ar else ""
    return f'<path d="{d}" fill="{fill}" stroke="#000000" stroke-width="{w}"{ds}{mk}/>'


def C(cx, cy, r=2, fill="#000000", w=0.8, d=None):
    ds = f' stroke-dasharray="{d}"' if d else ""
    return f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="{fill}" stroke="#000000" stroke-width="{w}"{ds}/>'


def R(x, y, w, h, fill=G2, sw=1, rx=0, d=None):
    ds = f' stroke-dasharray="{d}"' if d else ""
    return (f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{rx}" fill="{fill}" '
            f'stroke="#000000" stroke-width="{sw}"{ds}/>')


def E(cx, cy, rx, ry, rot=0, fill="none", w=1, d=None):
    ds = f' stroke-dasharray="{d}"' if d else ""
    return (f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}" stroke="#000000" '
            f'stroke-width="{w}"{ds} transform="rotate({rot} {f(cx)} {f(cy)})"/>')


def PG(pts, fill=G2, w=1, d=None):
    ds = f' stroke-dasharray="{d}"' if d else ""
    s = " ".join(f"{f(x)},{f(y)}" for x, y in pts) if not isinstance(pts, str) else pts
    return f'<polygon points="{s}" fill="{fill}" stroke="#000000" stroke-width="{w}"{ds}/>'


def poly(pts, w=1, d=None, fill="none"):
    return P("M " + " L ".join(f"{f(x)} {f(y)}" for x, y in pts), fill, w, d)


def svg(cid, *parts):
    body = "".join(parts).replace("ARR", f"arr-{cid}")
    return (f'<svg viewBox="0 0 240 145" class="w-full h-full">'
            f'<defs><marker id="arr-{cid}" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" '
            f'orient="auto-start-reverse"><path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#000000"/></marker></defs>'
            f'{body}</svg>')


# ---------- plotting ----------
def axes(x0, y0, x1, y1, xl=None, yl=None, sz=6.8):
    """x axis from (x0,y0) to (x1,y0), y axis from (x0,y0) up to (x0,y1); labels at the arrow tips"""
    out = A(x0, y0, x1, y0, 0.9) + A(x0, y0, x0, y1, 0.9)
    if xl: out += N(x1, y0 + 9, xl, sz, "end")
    if yl: out += N(x0 + 3, y1 + 2, yl, sz, "start")
    return out


def fpath(fx, a, b, n=60):
    pts = [(a + (b - a) * i / n, fx(a + (b - a) * i / n)) for i in range(n + 1)]
    return "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts)


def curve(fx, a, b, w=1.1, d=None, n=60, fill="none"):
    """screen-space curve y = fx(x) for x from a to b"""
    return P(fpath(fx, a, b, n), fill, w, d)


def bell(mu, s, h, base):
    """screen-space Gaussian bump: centre mu, width s (px), height h (px) above baseline base"""
    return lambda x: base - h * math.exp(-0.5 * ((x - mu) / s) ** 2)


def area(fx, a, b, base, fill=G3, n=40):
    """shaded region between the curve and the baseline"""
    pts = [(a, base)] + [(a + (b - a) * i / n, fx(a + (b - a) * i / n)) for i in range(n + 1)] + [(b, base)]
    return P("M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z", fill, 0.4)


def tick(x, y, lab, sz=6.5, below=True):
    return L(x, y - 2, x, y + 2, 0.8) + N(x, y + 9 if below else y - 5, lab, sz)


def brace_h(x1, x2, y, lab, sz=6.5, up=False):
    """a bracket over [x1,x2] at height y with a label"""
    k = -3 if up else 3
    return (P(f"M {f(x1)} {f(y + k)} L {f(x1)} {f(y)} L {f(x2)} {f(y)} L {f(x2)} {f(y + k)}", "none", 0.8)
            + N((x1 + x2) / 2, y - 3 if not up else y + 8, lab, sz))


# ---------- the mango stall ----------
def mango(x, y, r=5, ripe=True, rot=-25, stem=True):
    """a mango: a slightly tilted oval with a little stem; ripe = grey, raw = white"""
    out = E(x, y, r * 1.25, r, rot, RIPE if ripe else RAW, 0.8)
    if stem and r >= 4:
        a = math.radians(rot - 90)
        sx, sy = x + 1.05 * r * math.cos(a) * 0.9, y + 1.05 * r * math.sin(a)
        out += L(sx, sy, sx + 1.5, sy - 2.2, 0.8)
    return out


def m(x, y, ripe=True, r=2.6):
    """a scatter marker: small mango (ripe grey, raw white)"""
    return E(x, y, r * 1.25, r, -25, RIPE if ripe else RAW, 0.7)


def crate(x, y, w, h, n=None, ripe_pattern=None):
    """an open crate (x, y = top-left) with slats, optionally filled with a row of mangoes"""
    out = R(x, y, w, h, G1, 0.9)
    for i in range(1, 3):
        out += L(x, y + h * i / 3, x + w, y + h * i / 3, 0.4)
    if n:
        for i in range(n):
            rp = ripe_pattern[i % len(ripe_pattern)] if ripe_pattern else True
            out += mango(x + (i + 0.5) * w / n, y - 3.5, 3.4, rp, stem=False)
    return out


def box(x, y, w, h, lab, sz=6.8, fill=G2, lab2=None):
    out = R(x, y, w, h, fill, 0.9, 2)
    if lab2:
        return out + N(x + w / 2, y + h / 2 - 1, lab, sz) + N(x + w / 2, y + h / 2 + sz, lab2, sz * 0.92)
    return out + N(x + w / 2, y + h / 2 + sz * 0.35, lab, sz)


def node(x, y, r=4.5, fill="#ffffff", lab=None, sz=6):
    return C(x, y, r, fill, 0.9) + (N(x, y + sz * 0.35, lab, sz) if lab else "")


def grid(x, y, nx, ny, c, vals=None, fill_fn=None, sz=5.5):
    """an nx-by-ny grid of cells of size c; optional numbers and fills"""
    out = ""
    for i in range(ny):
        for j in range(nx):
            fl = fill_fn(i, j) if fill_fn else "#ffffff"
            out += R(x + j * c, y + i * c, c, c, fl, 0.5)
            if vals is not None:
                out += N(x + j * c + c / 2, y + i * c + c / 2 + sz * 0.35, vals[i][j], sz)
    return out


def phone(x, y, w=22, h=36):
    return R(x, y, w, h, "#ffffff", 0.9, 3) + R(x + 2.5, y + 4, w - 5, h - 9, G1, 0.5) + C(x + w / 2, y + h - 2.6, 1.1, "none", 0.5)


# ---------- card kit ----------
def ln(s, indent=0):
    cls = "ln" if not indent else ("ln in" if indent == 1 else "ln in2")
    return f'<span class="{cls}">{s}</span>'


def stmt(head, lines, src):
    """head: bold title; lines: list of str (a hypothesis or conclusion each) or (str, indent); src: source line"""
    out = f"<b>{head}</b>"
    for l in lines:
        out += ln(*l) if isinstance(l, tuple) else ln(l)
    return out + f'<span class="src">{src}</span>'


def make(topic, k, *, cat, title, parts, cap, core, math_, conn, trap, kind, statement, hint, bd):
    tid, ttitle = TOPICS[topic]
    cid = 60000 + topic * 100 + k
    assert len(bd) == 3 and len(core) == 3, cid
    return {
        "id": cid, "subject": "PRNN", "topicId": tid, "topicTitle": ttitle, "cardNumber": f"{k:02d}",
        "category": cat, "highlighterClass": HL[(k - 1) % 4], "title": title,
        "drawingSvg": svg(cid, *parts), "drawingCaption": cap, "coreTranslation": core, "math": math_,
        "personalConnection": conn, "examTrap": trap, "stmtKind": kind, "statement": statement, "hint": hint,
        "breakdown": bd, "textbookImg": None, "textbookRef": None,
    }
