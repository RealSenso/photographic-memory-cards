"""PRNN topic 08: non-parametric density estimation and kNN (Week 5 L10).
Mango stall: estimate the weight density straight from the crate, and call a mango by its neighbours on the tray."""
import math
from prnn_lib import *

T8 = 8
CARDS = []
def card(k, **kw): CARDS.append(make(T8, k, **kw))

BASE = 104
XS = [48, 58, 63, 70, 74, 79, 86, 94, 108, 130, 146, 152, 158, 163, 171, 186, 204]


def dots(xs, y=BASE):
    return "".join(m(x, y, True, 2.2) for x in xs)


def legend(y, items):
    out = ""
    for x, d, lab in items:
        out += L(x, y, x + 12, y, 1.0, d) + N(x + 15, y + 2.5, lab, 6.3, "start")
    return out


def kde(xs, s, scale):
    n = len(xs)
    return lambda x: BASE - scale * sum(math.exp(-0.5 * ((x - xi) / s) ** 2) / (s * math.sqrt(2 * math.pi)) for xi in xs) / n


# ---------- 8.01 the k / (nV) estimate ----------
x0, V = 68, 26
inside = [x for x in XS if x0 - V / 2 <= x <= x0 + V / 2]
kk, nn = len(inside), len(XS)
hb = BASE - kk / (nn * V) * 2600
card(1, cat="DENSITY", title="Non-Parametric Density: p(x) ≈ k / (nV)",
     parts=[L(20, BASE, 228, BASE, 0.9), N(228, BASE + 12, "weight", 6.5, "end"),
            R(x0 - V / 2, 34, V, BASE - 34, G1, 0.5, 0, "2 2"),
            curve(kde(XS, 14, 2600), 22, 226, 0.8, "4 2"),
            L(x0 - V / 2, hb, x0 + V / 2, hb, 1.2),
            dots(XS),
            brace_h(x0 - V / 2, x0 + V / 2, 28, "V", 6.5),
            N(x0 + V / 2 + 4, hb + 3, f"k/(nV)", 6.5, "start"),
            N(x0, BASE + 13, f"k = {kk} of n = {nn}", 6.3),
            N(170, 40, "n iid mangoes; each falls in", 6.3), N(170, 50, "R with chance P = ∫R p", 6.3),
            N(120, 127, "k/n ≈ P  and  P ≈ p(x) V   ⇒   p(x) ≈ k / (nV)", 6.8),
            N(120, 140, "fix V and count k: Parzen      fix k and grow V: kNN", 6.4)],
     cap="Seventeen mango weights on the axis. Around x, a window of width V holds k of them. The share k/n estimates the "
         "chance of landing in the window, and dividing by V turns it into a density (solid bar).",
     core=[r"<strong>Region:</strong> $P=\int_Rp(x)\,dx$; each of $n$ iid points falls in $R$ with probability $P$, so the MLE of $P$ is $\frac kn$.",
           r"<strong>Small region:</strong> $p$ is nearly constant on $R$, so $P\approx p(x)V$ and $p(x)\approx\frac k{nV}$, like a histogram bar.",
           r"<strong>Two routes:</strong> fix the volume $V$ and count $k$ (Parzen windows), or fix $k$ and grow $V$ until it holds $k$ points (kNN)."],
     math_=r"$$P=\int_Rp(x')\,dx'\approx\frac kn,\qquad P\approx p(x)\,V\quad\Longrightarrow\quad \hat p(x)=\frac{k}{nV}$$",
     conn="<strong>Count mangoes in a weight band.</strong> No bell, no formula: just count how many mangoes in the crate "
          "weigh within a few grams of 300 g, divide by the crate size and by the band width.",
     trap="Shrinking $V$ without more data: with $n$ fixed, a tiny window holds 0 or 1 points and the estimate spikes. "
          "$V$ must shrink slowly while $k$ still grows as $n\\to\\infty$.",
     kind="PROPOSITION",
     statement=stmt("Basic non-parametric estimate.",
                    ["Let $x_1,\\dots,x_n\\overset{\\text{iid}}{\\sim}p$, $R$ a small region of volume $V$ around $x$, and $k$ the number of $x_i$ in $R$.",
                     "Then $P=\\int_Rp\\approx\\frac kn$ (MLE of a Bernoulli rate) and $P\\approx p(x)V$, so",
                     ("$\\hat p(x)=\\dfrac{k}{nV}$.", 1),
                     "Parzen windows fix $V$; $k$-nearest neighbours fix $k$."],
                    "Week 5, Lecture 10"),
     hint="Without assuming any shape, how would you estimate how common 300 g mangoes are from one crate?",
     bd=[r"<strong>$\frac kn$ = share in the window.</strong> The MLE of the chance of landing there.",
         r"<strong>$p(x)V$ = the same chance.</strong> Density times volume, for a small window.",
         r"<strong>$\frac k{nV}$ = the estimate.</strong> A histogram bar centred at $x$."])

# ---------- 8.02 Parzen hypercube ----------
PX = [60, 72, 80, 130, 150, 158]
h = 28
U = 16
stair = lambda x: BASE - U * sum(1 for xi in PX if abs(x - xi) < h / 2)
card(2, cat="DENSITY", title="Parzen Windows: Hypercube Kernel",
     parts=[L(20, BASE, 228, BASE, 0.9), N(228, BASE + 12, "weight", 6.5, "end"),
            "".join(R(xi - h / 2, BASE - U, h, U, "none", 0.6, 0, "2 2") for xi in PX),
            curve(stair, 24, 224, 1.1, n=400),
            dots(PX),
            brace_h(PX[0] - h / 2, PX[0] + h / 2, BASE - U - 6, "h", 6.5),
            N(176, 40, "one box per mango;", 6.3), N(176, 50, "the estimate is their sum", 6.3),
            N(120, 124, "p(x) = (1 / (n hᵈ)) Σᵢ φ((x − xᵢ)/h)", 6.8),
            N(120, 137, "φ(u) = 1 if |uⱼ| ≤ ½ for every j, else 0", 6.6)],
     cap="Each mango weight puts a box of width h (dashed) on the axis. Stacking the boxes gives the Parzen estimate "
         "(solid), which counts the mangoes within h/2 of x: a histogram whose bins move with x.",
     core=[r"<strong>Window:</strong> $\varphi(u)=1$ if $|u_j|\le\frac12$ for all $j$, else $0$: the unit hypercube; side $h$ gives $V=h^d$.",
           r"<strong>Count:</strong> $k=\sum_i\varphi\big(\frac{x-x_i}h\big)$ is the number of points in the cube centred at $x$.",
           r"<strong>Estimate:</strong> $\hat p(x)=\frac k{nV}=\frac1{nh^d}\sum_i\varphi\big(\frac{x-x_i}h\big)$; it is discontinuous, with jumps at $x_i\pm\frac h2$."],
     math_=r"$$\hat p(x)=\frac1{n\,h^d}\sum_{i=1}^n\varphi\Big(\frac{x-x_i}{h}\Big),\qquad \varphi(u)=\begin{cases}1&|u_j|\le\frac12\ \forall j\\0&\text{otherwise}\end{cases}$$",
     conn="<strong>A sliding weight band.</strong> Slide a 28 g band along the axis and count the mangoes inside at each "
          "position. Where the band covers three mangoes, the estimate is three boxes tall.",
     trap="Forgetting the $h^d$: in $d$ dimensions the cube's volume is $h^d$, not $h$; leaving it out makes the estimate "
          "integrate to $h^{d-1}$ instead of 1.",
     kind="DEFINITION",
     statement=stmt("Parzen window estimate (hypercube).",
                    ["Let $\\varphi(u)=1$ if $|u_j|\\le\\frac12$ for $j=1,\\dots,d$ and $0$ otherwise, and $h\\gt0$.",
                     "The number of samples in the cube of side $h$ at $x$ is $k=\\sum_i\\varphi\\big(\\frac{x-x_i}h\\big)$,",
                     "and the Parzen estimate is",
                     ("$\\hat p(x)=\\dfrac1{nh^d}\\sum_{i=1}^n\\varphi\\Big(\\dfrac{x-x_i}h\\Big)$.", 1)],
                    "Week 5, Lecture 10"),
     hint="Put a box of width h on every mango and stack them. What height do you read at x?",
     bd=[r"<strong>$\varphi(\frac{x-x_i}h)$ = is mango $i$ in the box?</strong> 1 if within $h/2$ in every coordinate.",
         r"<strong>$\sum_i$ = the count $k$.</strong> How many mangoes fall in the window at $x$.",
         r"<strong>$\frac1{nh^d}$ = normalise.</strong> Divide by $n$ and by the volume $V=h^d$."])

# ---------- 8.03 smooth kernel and bandwidth ----------
card(3, cat="DENSITY", title="Smooth Kernels and the Bandwidth h",
     parts=[L(20, BASE, 228, BASE, 0.9), N(228, BASE + 12, "weight", 6.5, "end"),
            curve(kde(PX, 4.5, 1500), 24, 224, 0.8, "4 2", n=240),
            curve(kde(PX, 34, 1500), 24, 224, 0.9, "1 2", n=120),
            curve(kde(PX, 11, 1500), 24, 224, 1.1, n=160),
            dots(PX),
            legend(120, [(26, "4 2", "h small: spiky"), (96, None, "h right"), (150, "1 2", "h large: flat")]),
            N(120, 138, "p(x) = (1/n) Σᵢ (1/hᵈ) φ((x − xᵢ)/h),   φ(u) ∝ exp(−‖u‖²/2)", 6.5)],
     cap="The same six weights with a Gaussian bump on each. A narrow bandwidth (dashed) gives a spike per mango; a "
         "wide one (dotted) blurs the two groups into one hill; a middle h (solid) shows the two varieties.",
     core=[r"<strong>Smooth kernel:</strong> replace the hard box by a smooth bump, e.g. $\varphi(u)\propto\exp(-\|u\|^2/2)$, so $\hat p$ is smooth.",
           r"<strong>Estimate:</strong> $\hat p(x)=\frac1n\sum_i\frac1{h^d}\varphi\big(\frac{x-x_i}h\big)$, a sum of bumps centred on the data.",
           r"<strong>Bandwidth:</strong> small $h$: high variance (spiky); large $h$: high bias (oversmoothed). The estimate depends on the kernel and on $h$."],
     math_=r"$$\hat p(x)=\frac1n\sum_{i=1}^n\frac1{h^d}\,\varphi\Big(\frac{x-x_i}h\Big),\qquad \varphi(u)=\frac{1}{(2\pi)^{d/2}}e^{-\|u\|^2/2}$$",
     conn="<strong>How blurry a memory?</strong> Remember each mango's weight as a fuzzy smear. Smear too little and you "
          "see six spikes; too much and two varieties look like one. The right blur shows both humps.",
     trap="Choosing $h$ by the fit to the same sample: as $h\\to0$ the estimate puts all mass on the data points and "
          "looks perfect there, but generalises worst. Pick $h$ on held-out data.",
     kind="DEFINITION",
     statement=stmt("Kernel density estimate.",
                    ["Let $\\varphi\\ge0$ with $\\int\\varphi=1$ (e.g. Gaussian) and bandwidth $h\\gt0$.",
                     "The kernel estimate is $\\hat p(x)=\\frac1n\\sum_{i=1}^n\\frac1{h^d}\\varphi\\big(\\frac{x-x_i}h\\big)$, a density.",
                     "Small $h$ gives a spiky, high-variance estimate; large $h$ a smooth, biased one."],
                    "Week 5, Lecture 10"),
     hint="Swap each hard box for a soft bump. What does the width of the bump do to the picture?",
     bd=[r"<strong>$\varphi$ = the bump shape.</strong> Smooth and integrating to one, so $\hat p$ is a density.",
         r"<strong>$\frac1{h^d}\varphi(\frac{\cdot}h)$ = bump of width $h$.</strong> Rescaled so each still has area one.",
         r"<strong>$h$ = the bandwidth.</strong> The bias–variance knob of the estimate."])

# ---------- 8.04 kNN density ----------
KX = [52, 58, 62, 66, 71, 76, 84, 140, 160, 196, 214]
xa, xb = 68, 180
ra = sorted(abs(x - xa) for x in KX)[2]
rb = sorted(abs(x - xb) for x in KX)[2]
card(4, cat="DENSITY", title="k-Nearest-Neighbour Density Estimate",
     parts=[L(20, BASE, 228, BASE, 0.9), N(228, BASE + 12, "weight", 6.5, "end"),
            dots(KX),
            L(xa, BASE + 4, xa, BASE - 30, 0.6, "1 2"), L(xb, BASE + 4, xb, BASE - 30, 0.6, "1 2"),
            N(xa, BASE + 13, "x₁", 6.5), N(xb, BASE + 13, "x₂", 6.5),
            P(f"M {xa - ra} {BASE - 8} L {xa - ra} {BASE - 14} L {xa + ra} {BASE - 14} L {xa + ra} {BASE - 8}", "none", 0.9),
            P(f"M {xb - rb} {BASE - 8} L {xb - rb} {BASE - 24} L {xb + rb} {BASE - 24} L {xb + rb} {BASE - 8}", "none", 0.9),
            N(xa, 52, "k = 3: small V", 6.3), N(xa, 62, "p(x₁) high", 6.3),
            N(xb, 52, "k = 3: large V", 6.3), N(xb, 62, "p(x₂) low", 6.3),
            N(120, 131, "grow a window at x until it holds k points: p(x) ≈ k / (nV(x))", 6.4),
            N(120, 142, "V adapts: small where mangoes are dense, large where sparse", 6.4)],
     cap="Grow a window around each point x until it holds k = 3 mangoes. Among the many light mangoes the window stays "
         "small, so the density is high; among the few heavy ones it must stretch, so the density is low.",
     core=[r"<strong>Fix $k$:</strong> centre a region at $x$ and grow it until it contains exactly $k$ samples; its volume is $V(x)$.",
           r"<strong>Estimate:</strong> $\hat p(x)=\frac k{nV(x)}$: the window adapts to the local density.",
           r"<strong>Trade-off:</strong> larger $k$ gives smoother estimates; the estimate is not a proper density (its integral can diverge), but it is good for classification."],
     math_=r"$$\hat p(x)=\frac{k}{n\,V(x)},\qquad V(x)=\text{volume of the smallest ball at }x\text{ holding }k\text{ samples}$$",
     conn="<strong>How far to reach for three mangoes?</strong> Among the many 250 g mangoes, three neighbours are a few "
          "grams away. Among the rare heavy ones you reach much further, and that reach says they are rare.",
     trap="Thinking kNN fixes the volume: Parzen fixes $V$ and counts $k$; kNN fixes $k$ and lets $V(x)$ vary with $x$.",
     kind="DEFINITION",
     statement=stmt("$k$-NN density estimate.",
                    ["Fix $k$. For each $x$ let $V(x)$ be the volume of the smallest region centred at $x$ containing $k$ of the $n$ samples.",
                     "The $k$-NN estimate is",
                     ("$\\hat p(x)=\\dfrac{k}{nV(x)}$.", 1)],
                    "Week 5, Lecture 10"),
     hint="Instead of a fixed weight band, keep reaching out from x until you have touched 3 mangoes. What does the reach tell you?",
     bd=[r"<strong>$k$ = fixed count.</strong> The number of neighbours the window must hold.",
         r"<strong>$V(x)$ = the reach.</strong> Small in dense regions, large in sparse ones.",
         r"<strong>$\frac k{nV(x)}$ = the estimate.</strong> The same formula as before, with $V$ now the variable."])

# ---------- 8.05 kNN classifier ----------
qx, qy = 78, 68
ripe_pts = [(86, 60), (90, 72), (74, 56), (110, 40), (118, 58), (104, 30), (126, 74), (96, 94)]
raw_pts = [(66, 76), (80, 84), (40, 96), (52, 108), (34, 80), (56, 40), (30, 60), (62, 116)]
card(5, cat="CLASSIFIER", title="The k-Nearest-Neighbour Classifier",
     parts=[R(18, 18, 124, 108, G1, 0.6, 3),
            "".join(m(x, y, True, 3) for x, y in ripe_pts), "".join(m(x, y, False, 3) for x, y in raw_pts),
            C(qx, qy, 17.5, "none", 0.9, "3 2"),
            P(f"M {qx} {qy - 4} L {qx + 1.2} {qy - 1.2} L {qx + 4} {qy} L {qx + 1.2} {qy + 1.2} L {qx} {qy + 4} "
              f"L {qx - 1.2} {qy + 1.2} L {qx - 4} {qy} L {qx - 1.2} {qy - 1.2} Z", "#000", 0.6),
            N(80, 14, "colour–firmness tray", 6.3),
            N(150, 30, "k = 5 nearest:", 6.6, "start"),
            N(150, 42, "3 ripe, 2 raw", 6.6, "start"),
            N(150, 58, "p(ripe | x) = kᵢ / k = 3/5", 6.4, "start"),
            N(150, 70, "→ call it ripe", 6.6, "start"),
            N(150, 92, "1-NN as n → ∞:", 6.4, "start"),
            N(150, 104, "R(hNN) ≤ 2 R(hB)", 6.6, "start"),
            N(120, 139, "p(x, yᵢ) ≈ kᵢ/(nV),  p(yᵢ | x) ≈ kᵢ/k:  vote by the neighbours", 6.4)],
     cap="Ripe (grey) and raw (white) mangoes on the colour–firmness tray. The new mango (star) looks at its 5 nearest "
         "neighbours: 3 ripe, 2 raw, so it is called ripe.",
     core=[r"<strong>Joint:</strong> grow $V$ around $x$ to hold $k$ samples, $k_i$ of class $i$ ($\sum_ik_i=k$): $\hat p(x,y_i)=\frac{k_i}{nV}$, $\hat p(x)=\frac k{nV}$.",
           r"<strong>Posterior:</strong> $\hat p(y_i\mid x)=\frac{k_i}k$, so the Bayes rule becomes a majority vote: $h(x)=i$ if $k_i\gt k_j$ for all $j\ne i$.",
           r"<strong>Guarantee:</strong> as $n\to\infty$ the 1-NN rule's risk is at most twice the Bayes risk (Cover–Hart)."],
     math_=r"$$\hat p(y_i\mid x)=\frac{\hat p(x,y_i)}{\hat p(x)}=\frac{k_i/(nV)}{k/(nV)}=\frac{k_i}{k},\qquad R(h_{1NN})\le2R(h_B)\ (n\to\infty)$$",
     conn="<strong>Ask the neighbours on the tray.</strong> Place a new mango among the sorted ones and look at the five "
          "most similar in colour and firmness. If most are ripe, call it ripe.",
     trap="Reading the Cover–Hart bound as 'kNN is twice as bad as Bayes': it is an upper bound for 1-NN with infinite "
          "data; finite-sample kNN can be better or worse, and the volume $V$ cancels in the posterior.",
     kind="PROPOSITION",
     statement=stmt("$k$-NN classifier.",
                    ["Grow a region of volume $V$ at $x$ until it holds $k$ samples, of which $k_i$ have label $y_i$.",
                     "Then $\\hat p(x,y_i)=\\frac{k_i}{nV}$, $\\hat p(x)=\\frac k{nV}$ and $\\hat p(y_i\\mid x)=\\frac{k_i}k$.",
                     "The plug-in Bayes rule is $h(x)=i$ if $k_i\\gt k_j$ for all $j\\ne i$ (majority vote).",
                     "As $n\\to\\infty$, the 1-NN rule satisfies $R(h_{NN})\\le2R(h_B)$."],
                    "Week 5, Lecture 10"),
     hint="A new mango on the tray. Without any model, whose opinion do you take?",
     bd=[r"<strong>$k_i/(nV)$ = joint estimate.</strong> Class-$i$ neighbours per sample per volume.",
         r"<strong>$k_i/k$ = posterior estimate.</strong> $V$ and $n$ cancel: just the vote share.",
         r"<strong>$2R(h_B)$ = the 1-NN ceiling.</strong> With unlimited data, nearest-neighbour is at most twice the floor."])

STORY = {
    60801: ("STORY 8 · STEP 1 · JUST COUNT", "Without a parametric form: count k points in a small volume V, and <b>p(x) ≈ k/(nV)</b>.",
            [[60705, "parametric estimation"], [60203, "MLE of a rate"]], [[60802, "fix V: Parzen"]]),
    60802: ("STORY 8 · STEP 2 · PARZEN", "Fix the window: a <b>hypercube</b> on every sample, summed and normalised by nhᵈ.",
            [[60801, "k/(nV)"]], [[60803, "smooth bumps"]]),
    60803: ("STORY 8 · STEP 3 · BANDWIDTH", "Smooth kernels make a smooth estimate; the <b>bandwidth h</b> trades spikes for blur.",
            [[60802, "hard windows"]], [[60804, "fix k instead"], [61005, "the same trade-off in models"]]),
    60804: ("STORY 8 · STEP 4 · kNN DENSITY", "Fix k and let the <b>volume adapt</b>: small where data are dense.",
            [[60803, "fixed bandwidth"]], [[60805, "classify with it"]]),
    60805: ("STORY 8 · STEP 5 · VOTE", "Neighbour counts estimate the posterior, <b>kᵢ/k</b>: a majority vote within 2× of Bayes.",
            [[60804, "kNN density"], [60402, "the Bayes floor"]], [[60901, "next: linear models"]]),
}
