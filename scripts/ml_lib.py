"""ML (Cornell CS 4780) drawing helpers and card builder. The everyday picture for all of ML is picking a sweet mango at the
fruit stall. Each mango is one example x with features (colour, firmness, smell, weight); its label is y = +1 sweet or
-1 sour; its sweetness in °Brix is the regression target. The mangoes you have bought and tasted are the training data D,
the stall's whole season of mangoes is P(X, Y), the next mango you pick up is a test point, and your picking rule is h.

Build: python3 scripts/build_ml.py  (imports every scripts/subj_ml_NN.py, writes cards_ml.js and story_ml.js)."""
import json, math, os, re
from air_lib import arrow, dot, dash, circ, fn, f  # noqa: F401
from subj_lib import T, N, L, P, C, R, E, PG, svg, poly  # noqa: F401

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ML_TOPICS = {
    1: ("01_ML_Setup_and_Generalization", "01 · Setup, Loss & Generalization"),
    2: ("02_kNN_and_the_Curse_of_Dimensionality", "02 · k-NN & the Curse of Dimensionality"),
    3: ("03_The_Perceptron", "03 · The Perceptron"),
    4: ("04_MLE_MAP_and_Bayesian_Estimation", "04 · MLE, MAP & the Bayesian View"),
    5: ("05_Naive_Bayes", "05 · Naive Bayes"),
    6: ("06_Logistic_Regression", "06 · Logistic Regression"),
    7: ("07_Gradient_Descent_Adagrad_and_Newton", "07 · Gradient Descent, Adagrad & Newton"),
    8: ("08_Linear_Regression_OLS_and_Ridge", "08 · Linear Regression: OLS & Ridge"),
    9: ("09_Support_Vector_Machines", "09 · Support Vector Machines"),
    10: ("10_Empirical_Risk_Minimization_Losses_and_Regularizers", "10 · ERM: Losses & Regularizers"),
    11: ("11_Bias_Variance_Tradeoff", "11 · Bias–Variance Tradeoff"),
    12: ("12_Model_Selection_and_Cross_Validation", "12 · Model Selection & Cross-Validation"),
    13: ("13_Kernels_and_Kernel_Machines", "13 · Kernels & Kernel Machines"),
    14: ("14_Decision_Trees_ID3_and_CART", "14 · Decision Trees: ID3 & CART"),
    15: ("15_Bagging_and_Random_Forests", "15 · Bagging & Random Forests"),
    16: ("16_Boosting_AdaBoost_and_Gradient_Boosting", "16 · Boosting: AdaBoost & Gradient Boosting"),
    17: ("17_Neural_Networks_CNNs_and_Transformers", "17 · Neural Networks, CNNs & Transformers"),
}

HL = ["highlight-cyan", "highlight-amber", "highlight-emerald", "highlight-purple"]
SWEET, SOUR, LIGHT, MID = "#c3c9d3", "#ffffff", "#f1f5f9", "#e2e6ec"

# ---------------------------------------------------------------- drawing helpers

def mango(x, y, sweet=True, s=1.0, rot=-15):
    """a small mango (kidney shape with a stem) centred at (x, y); sweet = grey fill, sour = white"""
    fill = SWEET if sweet else SOUR
    sw = 0.9 / s
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({rot}) scale({s})">'
            f'<path d="M -6 1 C -6.5 -4 1 -6 5.5 -2.5 C 8 0 6 4.5 0.5 4.6 C -3.5 4.7 -6 3.6 -6 1 Z" fill="{fill}" stroke="#000000" stroke-width="{sw:.2f}"/>'
            f'<path d="M -4.6 -2.6 L -6 -4.6" fill="none" stroke="#000000" stroke-width="{sw:.2f}"/></g>')

def mangoes(pts, s=0.9):
    """pts = [(x, y, sweet)]"""
    return "".join(mango(x, y, sw, s) for x, y, sw in pts)

def legend(x, y, sz=6.5):
    """sweet / sour key at (x, y)"""
    return mango(x, y - 2, True, 0.7) + N(x + 7, y, "sweet", sz, "start") + mango(x + 36, y - 2, False, 0.7) + N(x + 43, y, "sour", sz, "start")

def ax(x0=24, y0=118, x1=226, y1=18, w=1):
    """x and y axes with arrow heads"""
    return L(x0, y0, x1, y0, w, ar=True) + L(x0, y0, x0, y1, w, ar=True)

def plane(x0=24, y0=114, x1=226, y1=16, xl="colour (green → yellow)", yl="softness", sz=6.5):
    """the feature plane every mango lives in, with axis names"""
    return ax(x0, y0, x1, y1) + N(x1, y0 + 9, xl, sz, "end") + N(x0 + 4, y1 + 2, yl, sz, "start")

def tick(x, y, lab, sz=6.5):
    return L(f(x), f(y - 2), f(x), f(y + 2), 1) + N(x, y + 9, lab, sz)

def ytick(x, y, lab, sz=6.5):
    return L(f(x - 2), f(y), f(x + 2), f(y), 1) + N(x - 4, y + 2.5, lab, sz, "end")

def area(fx, a, b, base, n=30, fill=MID):
    pts = [(a + (b - a) * i / n, fx(a + (b - a) * i / n)) for i in range(n + 1)] + [(b, base), (a, base)]
    return PG(" ".join(f"{x:.1f},{y:.1f}" for x, y in pts), fill, 0.6)

def curve(fx, a, b, n=48, w=1.2, d=None):
    return fn(fx, a, b, n, w, d)

def node(x, y, w, h, *lines, fill=LIGHT, sz=6.5):
    """rounded box centred at (x, y) with one or more text lines"""
    out = R(f(x - w / 2), f(y - h / 2), w, h, fill, 0.9, 3)
    k = len(lines)
    for i, s in enumerate(lines):
        out += N(x, round(y + 2.3 + (i - (k - 1) / 2) * (sz + 1.5), 1), s, sz)
    return out

def basket(x, y, w=44, h=18):
    """a woven basket, (x, y) = top-left of its rim"""
    out = PG(f"{f(x)},{f(y)} {f(x + w)},{f(y)} {f(x + w - 5)},{f(y + h)} {f(x + 5)},{f(y + h)}", "#f8fafc", 1)
    for i in range(1, 4):
        out += L(f(x + 1.5 * i / 4 * 4), f(y + h * i / 4), f(x + w - 1.5 * i / 4 * 4), f(y + h * i / 4), 0.5)
    return out

def bars(vals, x0, base, step, scale, w=None, fill=LIGHT, labels=None, sz=6):
    w = w or step * 0.62
    out = ""
    for i, v in enumerate(vals):
        cx = x0 + i * step
        out += R(f(cx - w / 2), f(base - v * scale), f(w), f(v * scale), fill, 0.9)
        if labels:
            out += N(cx, base + 8, str(labels[i]), sz)
    return out

def brace(x1, x2, y, lab, sz=6.5, up=False):
    """a horizontal bracket from x1 to x2 at height y with a label"""
    t = -3 if up else 3
    return (P(f"M {f(x1)} {f(y)} L {f(x1)} {f(y + t)} L {f(x2)} {f(y + t)} L {f(x2)} {f(y)}", w=0.8)
            + N((x1 + x2) / 2, y + (t * 3.6 if not up else t * 1.8), lab, sz))

# ---------------------------------------------------------------- card text helpers

def lt(s):
    """inside $...$ math, '<' and '>' must be \\lt and \\gt (a bare '<' starts an HTML tag)"""
    return re.sub(r"\$[^$]*\$", lambda m: m.group(0).replace("<", r"\lt ").replace(">", r"\gt "), s)

_SUB = dict(zip("0123456789aehijklmnoprstuvx", "₀₁₂₃₄₅₆₇₈₉ₐₑₕᵢⱼₖₗₘₙₒₚᵣₛₜᵤᵥₓ"))

def unscore(svg_text):
    """no underscores in drawing text: a real Unicode subscript if one exists, else drop the underscore"""
    return re.sub(r">[^<]*<", lambda m: re.sub(r"_\(?(\w)\)?", lambda k: _SUB.get(k.group(1), k.group(1)), m.group(0)), svg_text)

def st(head, lines, src):
    """statement, one hypothesis or conclusion per line; a line starting with '> ' is indented, '>> ' twice"""
    out = f"<b>{head}</b>"
    for s in lines:
        cls = "ln"
        if s.startswith(">> "): cls, s = "ln in2", s[3:]
        elif s.startswith("> "): cls, s = "ln in", s[2:]
        out += f'<span class="{cls}">{s}</span>'
    return out + f'<span class="src">{src}</span>'

def make(topic, k, v):
    """v = dict(cat, title, d, cap, core[3], math, conn, trap, kind, stmt, hint, bd[3])"""
    tid, ttitle = ML_TOPICS[topic]
    cid = 50000 + topic * 100 + k
    assert len(v["bd"]) == 3 and len(v["core"]) == 3, cid
    drawing = unscore(svg(cid, v["d"]()))
    drawing = drawing.replace('font-weight="bold"', 'font-weight="normal"')
    drawing = re.sub(r'stroke-width="([\d.]+)"', lambda m: f'stroke-width="{min(float(m.group(1)), 1.2):g}"', drawing)
    return {
        "id": cid, "subject": "ML", "topicId": tid, "topicTitle": ttitle, "cardNumber": f"{k:02d}",
        "category": v["cat"], "highlighterClass": HL[(k - 1) % 4], "title": v["title"],
        "drawingSvg": drawing, "drawingCaption": unscore(">" + v["cap"] + "<")[1:-1], "coreTranslation": [lt(x) for x in v["core"]],
        "math": lt(v["math"]), "personalConnection": lt(v["conn"]), "examTrap": lt(v["trap"]),
        "stmtKind": v["kind"], "statement": lt(v["stmt"]), "hint": lt(v["hint"]),
        "breakdown": [lt(b) for b in v["bd"]], "textbookImg": None, "textbookRef": None,
    }

def story(s, b, f_, n_):
    return {"s": s, "b": b, "f": [[str(a), w] for a, w in f_], "n": [[str(a), w] for a, w in n_]}

def write_all(cards, stories):
    cards = sorted(cards, key=lambda c: c["id"])
    ids = [c["id"] for c in cards]
    assert len(ids) == len(set(ids)), "duplicate ids"
    with open(os.path.join(ROOT, "cards_ml.js"), "w", encoding="utf-8") as fh:
        fh.write("/* ML (Cornell CS 4780) knowledge plates. Generated by scripts/build_ml.py from scripts/subj_ml_NN.py. */\n")
        fh.write("window.MASTER_CARDS_DATA = (window.MASTER_CARDS_DATA || []).concat(\n")
        fh.write(json.dumps(cards, indent=2, ensure_ascii=False))
        fh.write("\n);\n")
    known = set(str(i) for i in ids)
    for k, v in stories.items():
        for lnk in v["f"] + v["n"]:
            if lnk[0] not in known: print(f"warning: story {k} links to unknown card {lnk[0]}")
    d = dict(sorted(stories.items(), key=lambda kv: int(kv[0])))
    with open(os.path.join(ROOT, "story_ml.js"), "w", encoding="utf-8") as fh:
        fh.write("/* ML story bands: where each card sits in the big picture and what it links to. Generated by scripts/build_ml.py. */\n"
                 "window.STORY_DATA = Object.assign(window.STORY_DATA || {}, " + json.dumps(d, indent=1, ensure_ascii=False) + ");\n")
    print(f"cards_ml.js: {len(cards)} cards; story_ml.js: {len(d)} story bands")
