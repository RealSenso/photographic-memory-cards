"""PRNN topic 13: kernels and Mercer's theorem, kernel SVM (Week 8, Lecture 15).
Mango stall: on the colour-firmness board the ripe mangoes sit in a round patch ringed by raw ones; no straight cut works.
Lift the board into a bowl (a third coordinate) and one flat cut does; a kernel computes that lift's inner products directly."""
import math
from prnn_lib import *

T13 = 13
CARDS = []
def card(k, **kw): CARDS.append(make(T13, k, **kw))

# ripe patch in the middle, raw ring around it (angle in degrees, radius as a fraction of the ring radius)
RIPE_IN = [(20, 0.25), (140, 0.35), (250, 0.3), (320, 0.45), (80, 0.45), (190, 0.1)]
RAW_RING = [(10, 0.95), (55, 1.0), (100, 0.9), (150, 1.0), (200, 0.92), (245, 1.0), (290, 0.95), (335, 1.0)]


def pol(cx, cy, R0, a, r):
    return cx + R0 * r * math.cos(math.radians(a)), cy + R0 * r * math.sin(math.radians(a))


def ring_board(x, y, w, h, R0, sz=2.7):
    cx, cy = x + w / 2, y + h / 2
    out = R(x, y, w, h, "none", 0.5, 3) + N(x + w - 3, y + h - 3, "colour →", 5.6, "end") + N(x + 3, y + 8, "firmness ↓", 5.6, "start")
    for a, r in RIPE_IN:
        out += m(*pol(cx, cy, R0, a, r), True, sz)
    for a, r in RAW_RING:
        out += m(*pol(cx, cy, R0, a, r), False, sz)
    return out


# ---------- 13.01 the lift and the kernel trick ----------
BX, BY, BW = 182, 96, 44      # bowl bottom and half-width
BH = 60                       # bowl height at the rim
def bowl_pt(a, r):
    return BX + 0.85 * BW * r * math.cos(math.radians(a)), BY - BH * r * r + 6 * r * math.sin(math.radians(a))


lift = ""
for a, r in RIPE_IN:
    lift += m(*bowl_pt(a, r), True, 2.6)
for a, r in RAW_RING:
    lift += m(*bowl_pt(a, 0.82), False, 2.6)
cut = BY - BH * 0.42                      # height of the flat cut (between ripe and raw)
card(1, cat="FEATURE MAP", title="Lifting the Data: Feature Map φ and the Kernel Trick",
     parts=[ring_board(8, 10, 96, 88, 34), C(56, 54, 21, "none", 0.8, "3 2"),
            N(56, 108, "ℝᵈ, d = 2: no straight cut", 6.2),
            A(108, 54, 128, 54, 0.9), I(118, 49, "φ", 7.5),
            curve(lambda x: BY - BH * ((x - BX) / BW) ** 2, BX - BW, BX + BW, 0.9),
            E(BX, BY - BH, BW, 8, 0, "none", 0.7),
            PG([(134, cut + 5), (214, cut + 5), (232, cut - 5), (152, cut - 5)], G1, 0.6, "3 2"),
            lift,
            N(236, 18, "ℝᵈ′, d′ = 3", 6.2, "end"),
            N(236, cut + 13, "flat cut", 6.0, "end"),
            N(182, 108, "lifted: a flat cut works", 6.2),
            N(120, 126, "φ(x) = (x₁, x₂, x₁² + x₂²),  k(x, z) = φ(x)ᵀφ(z) = xᵀz + ‖x‖²‖z‖²", 6.2),
            N(120, 139, "the dual and g(x) need only k(xᵢ, xⱼ), never φ itself", 6.4)],
     cap="Left: ripe mangoes in a round patch ringed by raw ones; only a curve (dashed circle) separates them. Right: φ adds "
         "a third coordinate x₁² + x₂², lifting the board into a bowl; the ripe ones sit low and a flat plane cuts them off. "
         "The kernel k gives φ(xᵢ)ᵀφ(xⱼ) without building φ.",
     core=[r"<strong>Why a line?</strong> A linear $g(x)=w^\top x+b$ fails when the classes are nested; map $\phi:\mathbb R^d\to\mathbb R^{d'}$, $d'\gg d$, and separate linearly there.",
           r"<strong>Dual in the lifted space:</strong> $\max\sum_i\mu_i-\frac12\sum_{i,j}\mu_i\mu_jy_iy_j\,\phi(x_i)^\top\phi(x_j)$, so only inner products of lifted points are needed.",
           r"<strong>Kernel trick:</strong> if $k:\mathbb R^d\times\mathbb R^d\to\mathbb R$ has $k(x_i,x_j)=\phi(x_i)^\top\phi(x_j)$, compute $k$ in $\mathbb R^d$ and never form $\phi$."],
     math_=r"$$\phi:\mathbb R^d\to\mathbb R^{d'}\ \ (d'\gg d),\qquad k(x_i,x_j)=\phi(x_i)^\top\phi(x_j)\quad\text{replaces}\quad x_i^\top x_j$$",
     conn="<strong>Lift the tray into a bowl.</strong> The ripe mangoes sit in the middle of the board with raw ones all "
          "around, so no chalk line splits them. Press the middle of the board down into a bowl: the ripe ones sink, the raw "
          "ones stay high, and a flat sheet slid in between separates them.",
     trap="Thinking the kernel trick computes $\\phi$ cheaply: it never computes $\\phi$ at all. It computes the number "
          "$\\phi(x_i)^\\top\\phi(x_j)$ directly from $x_i,x_j$, which is why $d'$ can be huge or infinite.",
     kind="DEFINITION",
     statement=stmt("Feature map and kernel.",
                    ["Let $\\phi:\\mathbb R^d\\to\\mathbb R^{d'}$ be a feature map, typically $d'\\gg d$.",
                     "A kernel is a function $k:\\mathbb R^d\\times\\mathbb R^d\\to\\mathbb R$ with",
                     ("$k(x_i,x_j)=\\phi(x_i)^\\top\\phi(x_j)$ for all $x_i,x_j$.", 1),
                     "Any algorithm that uses the data only through $x_i^\\top x_j$ becomes nonlinear by replacing it with $k(x_i,x_j)$."],
                    "Week 8, Lecture 15"),
     hint="Ripe mangoes in the middle, raw all around: no straight line works. What extra coordinate would make a flat cut work?",
     bd=[r"<strong>$\phi$ = the lift.</strong> New coordinates computed from colour and firmness, e.g. $x_1^2+x_2^2$.",
         r"<strong>$d'\gg d$ = room to separate.</strong> In more dimensions a flat cut can follow a curved boundary below.",
         r"<strong>$k(x_i,x_j)$ = lifted inner product.</strong> One number per pair, computed in the original space."])

# ---------- 13.02 Mercer ----------
gl = [["k(x₁,x₁)", "k(x₁,x₂)", "k(x₁,x₃)"], ["k(x₂,x₁)", "k(x₂,x₂)", "k(x₂,x₃)"], ["k(x₃,x₁)", "k(x₃,x₂)", "k(x₃,x₃)"]]
GX, GY, GC = 50, 26, 28
card(2, cat="THEOREM", title="Mercer's Theorem: a PSD Gram Matrix Means a Valid Kernel",
     parts=["".join(mango(30, GY + GC * i + GC / 2, 5, i != 1) for i in range(3)),
            "".join(N(17, GY + GC * i + GC / 2 + 2, f"x{'₁₂₃'[i]}", 6.5, "end") for i in range(3)),
            grid(GX, GY, 3, 3, GC, gl, lambda i, j: G2 if i == j else "#ffffff", 5.2),
            N(GX + 1.5 * GC, 18, "K̄ᵢⱼ = k(xᵢ, xⱼ)", 6.6),
            N(30, 18, "D", 6.6),
            N(146, 36, "symmetric: K̄ = K̄ᵀ", 6.3, "start"),
            N(146, 52, "PSD: cᵀK̄c ≥ 0 for all c", 6.3, "start"),
            N(146, 68, "for every finite D", 6.3, "start"),
            N(146, 88, "⇒ k(x, z) = φ(x)ᵀφ(z)", 6.3, "start"),
            N(146, 100, "for some φ", 6.3, "start"),
            N(120, 126, "Gram matrix PSD for every D  ⇒  k is a valid kernel", 6.6),
            N(120, 139, "check K̄, not φ: no need to know the lift", 6.4)],
     cap="Any crate D of mangoes gives a Gram matrix K̄ of pairwise kernel values (diagonal shaded). If K̄ is positive "
         "semidefinite for every possible crate, some lift φ exists with k = φᵀφ.",
     core=[r"<strong>Gram matrix:</strong> for $D=\{x_1,\dots,x_n\}$, $\bar K\in\mathbb R^{n\times n}$ with $\bar K_{ij}=k(x_i,x_j)$.",
           r"<strong>Mercer:</strong> if $\bar K$ is PSD for every finite $D$, then $k$ is a valid kernel: $k(x,z)=\phi(x)^\top\phi(z)$ for some $\phi$.",
           r"<strong>Use:</strong> to plug $k$ into the SVM dual, check PSD instead of finding $\phi$; the dual then stays a concave QP."],
     math_=r"$$\bar K_{ij}=k(x_i,x_j),\qquad \bar K\succeq0\ \ \forall\,D=\{x_1,\dots,x_n\}\ \Longrightarrow\ \exists\,\phi:\ k(x,z)=\phi(x)^\top\phi(z)$$",
     conn="<strong>A similarity table for every crate.</strong> Whatever crate of mangoes arrives, list how alike each pair is. "
          "If that table always behaves like a table of dot products (never giving a negative 'length'), the similarity "
          "really is a dot product after some lift, and the sorter can use it.",
     trap="Checking PSD on one dataset only: Mercer needs $\\bar K\\succeq0$ for every finite set of points. Also, "
          "PSD is not 'all entries non-negative': a matrix with negative entries can be PSD and one with positive entries need not be.",
     kind="THEOREM",
     statement=stmt("Mercer's theorem (finite form).",
                    ["Let $k:\\mathbb R^d\\times\\mathbb R^d\\to\\mathbb R$ be symmetric.",
                     "For $D=\\{x_1,\\dots,x_n\\}$ let $\\bar K$ be the $n\\times n$ matrix $\\bar K_{ij}=k(x_i,x_j)$.",
                     "If $\\bar K$ is positive semidefinite for every finite $D$,",
                     ("then $k$ is a valid kernel: $k(x,z)=\\phi(x)^\\top\\phi(z)$ for some map $\\phi$.", 1)],
                    "Week 8, Lecture 15"),
     hint="You have a similarity k but no φ. Which matrix do you build, and what must be true of it for every crate?",
     bd=[r"<strong>$\bar K_{ij}=k(x_i,x_j)$ = Gram matrix.</strong> All pairwise similarities in the crate.",
         r"<strong>$\bar K\succeq0$ = PSD.</strong> $c^\top\bar Kc\ge0$ for all $c$; like $\|\sum_ic_i\phi(x_i)\|^2\ge0$.",
         r"<strong>$\forall D$ = every crate.</strong> One good dataset is not enough."])

# ---------- 13.03 kernel zoo + worked expansion ----------
def mini(x0, xl, fx, a, b, lab_x):
    return axes(x0, 58, x0 + 62, 12) + curve(fx, a, b, 1.0) + N(x0 + 62, 66, lab_x, 5.8, "end")


tx0 = 162   # tanh plot origin x
card(3, cat="KERNELS", title="Common Kernels and the Explicit φ of (1 + xᵀz)²",
     parts=[mini(12, 0, lambda x: 56 - 40 * ((x - 13) / 58) ** 2, 13, 71, "xᵀz"),
            N(44, 9, "(1 + xᵀz)ᵖ", 6.2),
            mini(88, 0, lambda x: 56 - 40 * math.exp(-((x - 89) / 20) ** 2), 89, 147, "‖x − z‖"),
            tick(109, 58, "σ", 6.0), N(120, 9, "exp(−‖x − z‖²/σ²)", 6.2),
            axes(tx0, 58, tx0 + 62, 12), L(tx0 + 31, 58, tx0 + 31, 14, 0.4, "1 2"),
            curve(lambda x: 35 - 20 * math.tanh((x - tx0 - 31) / 10), tx0 + 2, tx0 + 60, 1.0),
            N(tx0 + 62, 66, "xᵀz", 5.8, "end"), N(196, 9, "tanh(a xᵀz + b)", 6.2),
            N(12, 80, "worked, d = 2, p = 2:  (1 + xᵀz)² = (1 + x₁z₁ + x₂z₂)²", 6.2, "start"),
            N(24, 93, "= 1 + 2x₁z₁ + 2x₂z₂ + x₁²z₁² + x₂²z₂² + 2x₁x₂z₁z₂", 6.2, "start"),
            N(24, 106, "= φ(x)ᵀφ(z),  φ(x) = (1, √2x₁, √2x₂, x₁², x₂², √2x₁x₂)", 6.2, "start"),
            N(120, 126, "6 coordinates from 2, but k costs one dot product and one square", 6.3),
            N(120, 139, "Gaussian: φ has infinitely many coordinates", 6.3)],
     cap="Top: the polynomial kernel grows with xᵀz, the Gaussian kernel decays with distance at width σ, the sigmoid kernel "
         "saturates. Bottom: expanding (1 + xᵀz)² for two features gives the explicit six-coordinate lift φ.",
     core=[r"<strong>Polynomial:</strong> $k_p(x_1,x_2)=(1+x_1^\top x_2)^p$: all monomials up to degree $p$ (for $d=2,p=2$: 6 coordinates).",
           r"<strong>Gaussian (RBF):</strong> $k_G(x_1,x_2)=\exp(-\|x_1-x_2\|^2/\sigma^2)$: similarity by distance; $\phi$ is infinite-dimensional.",
           r"<strong>Sigmoid:</strong> $k_s(x_1,x_2)=\tanh(a\,x_1^\top x_2+b)$; the discriminant becomes $g(x)=\sum_{i\in S}\mu_iy_i\tanh(a\,x_i^\top x+b)+b_0$."],
     math_=r"$$k_p=(1+x_1^\top x_2)^p,\qquad k_G=\exp\!\Big(-\frac{\|x_1-x_2\|^2}{\sigma^2}\Big),\qquad k_s=\tanh\big(a\,x_1^\top x_2+b\big)$$",
     conn="<strong>Three ways to say 'alike'.</strong> Polynomial: how strongly two mangoes' colour and firmness agree, "
          "with products of features thrown in. Gaussian: how close they sit on the board, fading over a distance σ. "
          "Sigmoid: agreement squashed between −1 and 1.",
     trap="Assuming every listed kernel is always valid: the polynomial and Gaussian kernels are PSD for all $p\\in\\mathbb N$, "
          "$\\sigma\\gt0$, but $\\tanh(a\\,x^\\top z+b)$ is PSD only for some $(a,b)$. In the worked example the cross terms "
          "carry $\\sqrt2$, so $\\phi(x)$ is not just the list of monomials.",
     kind="WORKED EXAMPLE",
     statement=stmt("Kernels; explicit lift of the quadratic kernel.",
                    ["Polynomial $(1+x_1^\\top x_2)^p$, Gaussian $\\exp(-\\|x_1-x_2\\|^2/\\sigma^2)$, sigmoid $\\tanh(a\\,x_1^\\top x_2+b)$.",
                     "For $x,z\\in\\mathbb R^2$, $p=2$: $(1+x^\\top z)^2=1+2x_1z_1+2x_2z_2+x_1^2z_1^2+x_2^2z_2^2+2x_1x_2z_1z_2$.",
                     "Hence $(1+x^\\top z)^2=\\phi(x)^\\top\\phi(z)$ with",
                     ("$\\phi(x)=(1,\\sqrt2x_1,\\sqrt2x_2,x_1^2,x_2^2,\\sqrt2x_1x_2)\\in\\mathbb R^6$.", 1)],
                    "Week 8, Lecture 15"),
     hint="Square (1 + x₁z₁ + x₂z₂) and group terms into products of a function of x and the same function of z.",
     bd=[r"<strong>$(1+x_1^\top x_2)^p$ = polynomial.</strong> Lift to all monomials of degree $\le p$.",
         r"<strong>$\exp(-\|x_1-x_2\|^2/\sigma^2)$ = Gaussian.</strong> 1 for identical mangoes, near 0 beyond a few $\sigma$.",
         r"<strong>$\tanh(a\,x_1^\top x_2+b)$ = sigmoid.</strong> Scale $a$ and shift $b$ of a squashed dot product."])

# ---------- 13.04 kernel SVM ----------
KX, KY, KR = 76, 58, 31
def kp(a, r):
    return pol(KX, KY, KR, a, r)


SVR = [(60, 0.55), (200, 0.55)]          # ripe support vectors on the inner margin
SVW = [(120, 0.92), (300, 0.92)]       # raw support vectors on the outer margin
QX, QY = 124, 24                # the new mango
kpts = ""
for a, r in [(20, 0.2), (140, 0.3), (250, 0.25), (330, 0.35)]:
    kpts += m(*kp(a, r), True, 2.6)
for a, r in [(20, 1.25), (70, 1.3), (165, 1.25), (220, 1.3), (260, 1.22), (345, 1.28)]:
    kpts += m(*kp(a, r), False, 2.6)
svs = ""
for a, r in SVR:
    x, y = kp(a, r); svs += m(x, y, True, 2.6) + C(x, y, 5, "none", 0.7)
for a, r in SVW:
    x, y = kp(a, r); svs += m(x, y, False, 2.6) + C(x, y, 5, "none", 0.7)
links = "".join(L(QX, QY, *kp(a, r), 0.5, "1.5 1.5") for a, r in SVR + SVW)
card(4, cat="CLASSIFIER", title="The Kernel SVM: Dual and Discriminant with k(xᵢ, xⱼ)",
     parts=[R(8, 8, 136, 104, "none", 0.5, 3), N(140, 107, "colour →", 5.6, "end"), N(11, 16, "firmness ↓", 5.6, "start"),
            C(KX, KY, KR * 0.735, "none", 1.1), C(KX, KY, KR * 0.55, "none", 0.7, "3 2"), C(KX, KY, KR * 0.92, "none", 0.7, "3 2"),
            kpts, links, svs, C(QX, QY, 2.4, "#000000", 0.6),
            N(150, 30, "g(x) = 0: a circle", 6.2, "start"),
            N(150, 44, "g = ±1: dashed margins", 6.2, "start"),
            N(150, 58, "○ support vectors S", 6.2, "start"),
            N(150, 72, "● new mango x", 6.2, "start"),
            N(150, 86, "dotted: k(xᵢ, x), i ∈ S", 6.2, "start"),
            N(150, 100, "ripe if g(x) > 0", 6.2, "start"),
            N(120, 126, "max Σᵢμᵢ − ½ ΣᵢΣⱼ μᵢμⱼyᵢyⱼ k(xᵢ, xⱼ)  s.t.  0 ≤ μᵢ ≤ C,  Σᵢ μᵢyᵢ = 0", 6.2),
            N(120, 139, "g(x) = Σᵢ∈S μᵢ yᵢ k(xᵢ, x) + b", 6.6)],
     cap="With a Gaussian kernel the SVM's boundary g(x) = 0 is the solid circle around the ripe patch; the dashed circles "
         "are g = ±1 and the circled mangoes are the support vectors. A new mango (black) is scored by its kernel "
         "similarity to each support vector (dotted).",
     core=[r"<strong>Dual:</strong> replace $x_i^\top x_j$ by $k(x_i,x_j)$: $\max_\mu\sum_i\mu_i-\frac12\sum_{i,j}\mu_i\mu_jy_iy_jk(x_i,x_j)$, $0\le\mu_i\le C$, $\sum_i\mu_iy_i=0$.",
           r"<strong>Discriminant:</strong> $g(x)=w^\top\phi(x)+b=\big[\sum_{i\in S}\mu_iy_i\phi(x_i)\big]^\top\phi(x)+b=\sum_{i\in S}\mu_iy_ik(x_i,x)+b$.",
           r"<strong>Offset:</strong> from any support vector, $b=y_s-\sum_{i\in S}\mu_iy_ik(x_i,x_s)$; $w$ itself (in $\mathbb R^{d'}$) is never formed."],
     math_=r"$$\max_{0\le\mu_i\le C,\ \sum_i\mu_iy_i=0}\ \sum_i\mu_i-\frac12\sum_{i,j}\mu_i\mu_jy_iy_j\,k(x_i,x_j),\qquad g(x)=\sum_{i\in S}\mu_iy_i\,k(x_i,x)+b$$",
     conn="<strong>Compare with the borderline mangoes.</strong> To grade a new mango, the stall checks how alike it is to "
          "each remembered borderline mango, adds up those similarities with each one's weight and sign, and calls it "
          "ripe if the total is positive.",
     trap="Trying to compute $w=\\sum_i\\mu_iy_i\\phi(x_i)$: for the Gaussian kernel it lives in an infinite-dimensional "
          "space. Keep the support vectors and evaluate $g(x)$ through $k$; prediction cost grows with $|S|$.",
     kind="PROPOSITION",
     statement=stmt("Kernel SVM.",
                    ["Let $k$ be a valid kernel and $C\\gt0$. Solve",
                     ("$\\max_\\mu\\sum_i\\mu_i-\\frac12\\sum_{i,j}\\mu_i\\mu_jy_iy_jk(x_i,x_j)$ s.t. $0\\le\\mu_i\\le C$, $\\sum_i\\mu_iy_i=0$.", 1),
                     "With $S=\\{i:\\mu_i\\gt0\\}$ the discriminant is",
                     ("$g(x)=\\sum_{i\\in S}\\mu_iy_ik(x_i,x)+b$, and $h(x)=\\mathrm{sign}\\,g(x)$.", 1)],
                    "Week 8, Lecture 15"),
     hint="Write g(x) = wᵀφ(x) + b, substitute w = Σ μᵢyᵢφ(xᵢ), and see what is left.",
     bd=[r"<strong>$k(x_i,x_j)$ = in the dual.</strong> The Gram matrix replaces $x_i^\top x_j$.",
         r"<strong>$0\le\mu_i\le C$ = soft-margin box.</strong> Unchanged by the kernel.",
         r"<strong>$\sum_{i\in S}\mu_iy_ik(x_i,x)$ = scoring a new mango.</strong> Weighted similarity to the support vectors."])

STORY = {
    61301: ("STORY 13 · STEP 1 · THE LIFT", "Map the mangoes up with <b>φ</b>; the dual only needs <b>k(xᵢ, xⱼ) = φ(xᵢ)ᵀφ(xⱼ)</b>.",
            [[61207, "linear SVM"], [61204, "the dual uses xᵢᵀxⱼ"], [60902, "feature maps"]], [[61302, "which k are allowed?"]]),
    61302: ("STORY 13 · STEP 2 · MERCER", "If every Gram matrix is <b>PSD</b>, k is a dot product after some lift.",
            [[61301, "the kernel trick"]], [[61303, "kernels in use"]]),
    61303: ("STORY 13 · STEP 3 · KERNEL ZOO", "Polynomial, <b>Gaussian</b> and sigmoid kernels; (1 + xᵀz)² hides a 6-D φ.",
            [[61302, "validity"]], [[61304, "plug into the SVM"]]),
    61304: ("STORY 13 · STEP 4 · KERNEL SVM", "Same dual with <b>k(xᵢ, xⱼ)</b>; score new mangoes by <b>Σ μᵢyᵢk(xᵢ, x) + b</b>.",
            [[61303, "kernels"], [61206, "soft-margin dual"], [61205, "the offset"]], [[61401, "next: learn φ with a network"]]),
}
