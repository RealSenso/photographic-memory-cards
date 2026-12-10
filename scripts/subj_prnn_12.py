"""PRNN topic 12: maximum-margin classifiers / SVM (Week 7 L14, Week 8 L15).
Mango stall: one straight cut on the colour-firmness board, as far as possible from the nearest ripe and raw mangoes."""
import math
from prnn_lib import *

T12 = 12
CARDS = []
def card(k, **kw): CARDS.append(make(T12, k, **kw))

C0 = (120, 60)
D = (0.8944, -0.4472)   # along the boundary (screen)
NN = (0.4472, 0.8944)   # normal (screen), ripe side is +
MG = 14                 # half-margin in px


def at(t, s):
    return (C0[0] + t * D[0] + s * NN[0], C0[1] + t * D[1] + s * NN[1])


def bline(s, w=1.1, d=None, t0=-84, t1=88):
    a, b = at(t0, s), at(t1, s)
    return L(a[0], a[1], b[0], b[1], w, d)


RIPE_P = [(-36, 30), (-8, 40), (20, 30), (44, 40), (70, 26), (-60, 22)]
RAW_P = [(-40, -30), (-10, -40), (30, -30), (50, -20), (-70, -22), (6, -24)]
SV_R = [(-6, MG), (28, MG)]
SV_W = [(12, -MG)]


def scatter(extra_r=(), extra_w=()):
    out = ""
    for t, s in list(RIPE_P) + list(SV_R) + list(extra_r):
        x, y = at(t, s); out += m(x, y, True, 2.8)
    for t, s in list(RAW_P) + list(SV_W) + list(extra_w):
        x, y = at(t, s); out += m(x, y, False, 2.8)
    return out


def board():
    return R(14, 10, 212, 104, "none", 0.5, 3) + N(220, 108, "colour →", 5.8, "end") + N(18, 18, "firmness ↓", 5.8, "start")


def ring(t, s, rr=5.5):
    x, y = at(t, s)
    return C(x, y, rr, "none", 0.8)


# ---------- 12.01 separability ----------
card(1, cat="CLASSIFIER", title="Linear Separability and the Discriminant g(x) = wᵀx + b",
     parts=[board(), scatter(),
            P(f"M {at(-70, 0)[0]:.1f} {at(-70, 0)[1]:.1f} L {at(90, 0)[0]:.1f} {at(90, 0)[1]:.1f}", "none", 1.1),
            L(70, 104, 182, 14, 0.7, "4 2"), L(48, 82, 210, 30, 0.7, "4 2"),
            N(120, 128, "ripe y = +1 (grey), raw y = −1 (white); h(x) = sign(wᵀx + b)", 6.4),
            N(120, 140, "separable: yᵢ(wᵀxᵢ + b) > 0 for all i, by infinitely many lines", 6.4)],
     cap="Ripe and raw mangoes on the colour–firmness board. Many straight cuts separate them (dashed, solid). Which "
         "one should the stall use for mangoes it has not seen yet?",
     core=[r"<strong>Setting:</strong> $y\in\{-1,+1\}$; a discriminant $g:\mathbb R^d\to\mathbb R$ gives $h(x)=+1$ if $g(x)\gt0$, else $-1$.",
           r"<strong>Linear:</strong> $g(x)=w^\top x+b$, optimal for some class-conditional densities (e.g. equal-covariance Gaussians).",
           r"<strong>Separable:</strong> $w^\top x_i+b\gt0$ for $y_i=+1$ and $\lt0$ for $y_i=-1$, i.e. $y_i(w^\top x_i+b)\gt0$; then infinitely many separators exist."],
     math_=r"$$h(x)=\mathrm{sign}\big(w^\top x+b\big),\qquad \text{separable}\iff\exists\,(w,b):\ y_i\big(w^\top x_i+b\big)\gt0\ \ \forall i$$",
     conn="<strong>A chalk line on the tray.</strong> Draw one straight line on the colour–firmness board so every ripe "
          "mango is on one side and every raw one on the other. If one line works, many do.",
     trap="Treating any separating line as equally good: they all have zero training error, but a line that grazes the "
          "data misclassifies slightly shifted new mangoes. The choice among them matters.",
     kind="DEFINITION",
     statement=stmt("Linear separability.",
                    ["Let $D=\\{(x_i,y_i)\\}$, $y_i\\in\\{-1,+1\\}$, and $g(x)=w^\\top x+b$, $h(x)=\\mathrm{sign}\\,g(x)$.",
                     "$D$ is linearly separable if some $(w,b)$ satisfies",
                     ("$y_i(w^\\top x_i+b)\\gt0$ for all $i$.", 1),
                     "If one such $(w,b)$ exists, infinitely many do."],
                    "Week 7, Lecture 14"),
     hint="Several straight lines split ripe from raw on the board. What would make one of them better than the rest?",
     bd=[r"<strong>$w$ = the line's normal.</strong> Points along the direction of increasing ripeness score.",
         r"<strong>$b$ = the offset.</strong> Slides the line without turning it.",
         r"<strong>$y_i(w^\top x_i+b)\gt0$ = right side.</strong> Positive exactly when mango $i$ is classified correctly."])

# ---------- 12.02 margin and primal ----------
a1, a2 = at(-74, -MG), at(-74, MG)
card(2, cat="OPTIMISATION", title="Maximum Margin: the Hard-Margin SVM Primal",
     parts=[board(), bline(0), bline(MG, 0.8, "4 2"), bline(-MG, 0.8, "4 2"), scatter(),
            "".join(ring(t, s) for t, s in SV_R + SV_W),
            A(a2[0], a2[1], a1[0], a1[1], 0.7), A(a1[0], a1[1], a2[0], a2[1], 0.7),
            N(a1[0] - 4, a1[1] + 4, "2 / ‖w‖", 6.5, "end"),
            N(120, 128, "min ½‖w‖²  s.t.  yᵢ(wᵀxᵢ + b) ≥ 1 for all i", 6.8),
            N(120, 140, "convex quadratic cost, linear constraints", 6.4)],
     cap="The separating line with the widest empty band around it. The band's edges are wᵀx + b = ±1; the circled "
         "mangoes touch them. Widening the band means shrinking ‖w‖.",
     core=[r"<strong>Rescale:</strong> fix $(w,b)$ so that $w^\top x+b\ge1$ for $y=+1$ and $\le-1$ for $y=-1$, i.e. $y_i(w^\top x_i+b)\ge1$.",
           r"<strong>Margin:</strong> no point lies between $w^\top x+b=\pm1$; their distance is $\frac2{\|w\|}$.",
           r"<strong>Primal:</strong> maximise $\frac2{\|w\|}$ $\iff$ $\min\frac12\|w\|^2$ s.t. $y_i(w^\top x_i+b)\ge1$: a convex QP."],
     math_=r"$$\min_{w,b}\ \frac12\|w\|^2\quad\text{s.t.}\quad y_i\big(w^\top x_i+b\big)\ge1,\ \ i=1,\dots,n$$",
     conn="<strong>Leave room for wobble.</strong> Tomorrow's mangoes will sit a little off today's. Choose the line with "
          "the widest gap to the nearest ripe and raw mangoes, so small shifts don't flip a call.",
     trap="Writing the margin as $\\frac1{\\|w\\|}$: that is the distance from the boundary to one edge; the full band "
          "between $w^\\top x+b=+1$ and $-1$ is $\\frac2{\\|w\\|}$.",
     kind="DEFINITION",
     statement=stmt("Hard-margin SVM (primal).",
                    ["For separable data, rescale $(w,b)$ so that $\\min_iy_i(w^\\top x_i+b)=1$.",
                     "The margin between $w^\\top x+b=1$ and $w^\\top x+b=-1$ is $\\frac2{\\|w\\|}$.",
                     "The max-margin classifier solves",
                     ("$\\min_{w,b}\\frac12\\|w\\|^2$ s.t. $y_i(w^\\top x_i+b)\\ge1$, $i=1,\\dots,n$.", 1)],
                    "Week 7, Lecture 14"),
     hint="Among all separating lines, which one leaves the most room on both sides?",
     bd=[r"<strong>$y_i(w^\top x_i+b)\ge1$ = outside the band.</strong> Every mango on the correct side, at least one unit away.",
         r"<strong>$\frac2{\|w\|}$ = band width.</strong> Distance between the two edge lines.",
         r"<strong>$\min\frac12\|w\|^2$ = widest band.</strong> Squared for a smooth convex objective."])

# ---------- 12.03 KKT and support vectors ----------
wv = at(-40, 0)
card(3, cat="THEOREM", title="KKT Conditions: w Is Built from Support Vectors",
     parts=[board(), bline(0), bline(MG, 0.8, "4 2"), bline(-MG, 0.8, "4 2"), scatter(),
            "".join(ring(t, s) for t, s in SV_R + SV_W),
            A(wv[0], wv[1], wv[0] + 26 * NN[0], wv[1] + 26 * NN[1], 1.0),
            N(wv[0] + 26 * NN[0] - 2, wv[1] + 26 * NN[1] + 9, "w", 7, "end"),
            N(at(28, MG)[0] + 8, at(28, MG)[1] + 10, "μᵢ > 0", 6.3, "start"),
            N(at(50, -20)[0] + 6, at(50, -20)[1] + 3, "μᵢ = 0", 6.3, "start"),
            N(120, 128, "w* = Σᵢ μᵢ yᵢ xᵢ,  Σᵢ μᵢ yᵢ = 0,  μᵢ(1 − yᵢ(wᵀxᵢ + b)) = 0", 6.4),
            N(120, 140, "only the circled mangoes (on the margin) have μᵢ > 0", 6.4)],
     cap="The normal w is a weighted sum of the mangoes, but complementary slackness gives zero weight to every mango "
         "strictly outside the band. Only the circled support vectors build w.",
     core=[r"<strong>Lagrangian:</strong> $L(w,b,\mu)=\frac12\|w\|^2+\sum_i\mu_i\big[1-y_i(w^\top x_i+b)\big]$, $\mu_i\ge0$.",
           r"<strong>Stationarity:</strong> $\nabla_wL=0\Rightarrow w^*=\sum_i\mu_iy_ix_i$; $\partial_bL=0\Rightarrow\sum_i\mu_iy_i=0$.",
           r"<strong>Complementary slackness:</strong> $\mu_i\big(1-y_i(w^\top x_i+b)\big)=0$, so $\mu_i\gt0$ only on the margin: the support vectors $S$, and $w^*=\sum_{i\in S}\mu_iy_ix_i$."],
     math_=r"$$w^*=\sum_{i\in S}\mu_i\,y_i\,x_i,\qquad \sum_i\mu_iy_i=0,\qquad \mu_i\big(1-y_i(w^{*\top}x_i+b^*)\big)=0,\ \mu_i\ge0$$",
     conn="<strong>Only the borderline mangoes matter.</strong> Remove any clearly ripe or clearly raw mango and the line "
          "stays put. Move one of the few borderline mangoes and the line moves with it.",
     trap="Thinking all training points shape the SVM: every point with $y_i(w^\\top x_i+b)\\gt1$ has $\\mu_i=0$ and can be "
          "deleted without changing $w^*$ or $b^*$.",
     kind="THEOREM",
     statement=stmt("KKT conditions for the hard-margin SVM.",
                    ["With $L(w,b,\\mu)=\\frac12\\|w\\|^2+\\sum_i\\mu_i[1-y_i(w^\\top x_i+b)]$, an optimum satisfies",
                     ("$w^*=\\sum_i\\mu_iy_ix_i$, $\\sum_i\\mu_iy_i=0$, $\\mu_i\\ge0$,", 1),
                     ("$\\mu_i\\big(1-y_i(w^{*\\top}x_i+b^*)\\big)=0$ for every $i$.", 1),
                     "Hence $\\mu_i\\gt0$ only for support vectors $S=\\{i:y_i(w^{*\\top}x_i+b^*)=1\\}$, and $w^*=\\sum_{i\\in S}\\mu_iy_ix_i$."],
                    "Week 7, Lecture 14"),
     hint="Set the Lagrangian's gradient in w to zero. Then ask which multipliers can be nonzero.",
     bd=[r"<strong>$\sum_i\mu_iy_ix_i$ = w from the data.</strong> A signed, weighted sum of training points.",
         r"<strong>$\mu_i(1-y_ig(x_i))=0$ = slackness.</strong> Either the constraint is tight or its multiplier is zero.",
         r"<strong>$S$ = support vectors.</strong> The points on the margin; they alone determine the classifier."])

# ---------- 12.04 the dual ----------
labs = [["x₁ᵀx₁", "x₁ᵀx₂", "…", "x₁ᵀxₙ"], ["x₂ᵀx₁", "x₂ᵀx₂", "…", "x₂ᵀxₙ"],
        ["⋮", "⋮", "⋱", "⋮"], ["xₙᵀx₁", "xₙᵀx₂", "…", "xₙᵀxₙ"]]
card(4, cat="DUALITY", title="The SVM Dual: Data Only Through Inner Products",
     parts=[grid(14, 26, 4, 4, 24, labs, lambda i, j: G1 if i == j else "#ffffff", 5.6),
            N(62, 18, "Gram matrix xᵢᵀxⱼ", 6.4),
            N(124, 32, "q(μ) = Σᵢ μᵢ − ½ Σᵢ Σⱼ μᵢ μⱼ yᵢ yⱼ xᵢᵀxⱼ", 6.3, "start"),
            N(124, 50, "max q(μ)  s.t.  μᵢ ≥ 0,  Σᵢ μᵢ yᵢ = 0", 6.4, "start"),
            N(124, 68, "a QP in n variables;", 6.4, "start"),
            N(124, 80, "solver: SMO (LibSVM)", 6.4, "start"),
            N(124, 98, "then w* = Σᵢ μᵢ yᵢ xᵢ", 6.4, "start"),
            N(120, 132, "Σ μᵢ yᵢ b would send inf over b to −∞ unless Σ μᵢ yᵢ = 0", 6.4)],
     cap="Substituting w* back into the Lagrangian leaves a problem in the multipliers alone, and the mangoes appear only "
         "through their pairwise inner products: the Gram matrix on the left.",
     core=[r"<strong>Dual function:</strong> $q(\mu)=\inf_{w,b}L(w,b,\mu)$; the $b$ term forces $\sum_i\mu_iy_i=0$ (else $q=-\infty$).",
           r"<strong>Substitute</strong> $w^*=\sum_i\mu_iy_ix_i$: $q(\mu)=\sum_i\mu_i-\frac12\sum_{i,j}\mu_i\mu_jy_iy_jx_i^\top x_j$.",
           r"<strong>Dual problem:</strong> $\max_\mu q(\mu)$ s.t. $\mu_i\ge0$, $\sum_i\mu_iy_i=0$: a QP with linear constraints (SMO); data enter only as $x_i^\top x_j$."],
     math_=r"$$\max_{\mu}\ \sum_{i=1}^n\mu_i-\frac12\sum_{i,j=1}^n\mu_i\mu_jy_iy_j\,x_i^\top x_j\quad\text{s.t.}\quad\mu_i\ge0,\ \sum_i\mu_iy_i=0$$",
     conn="<strong>Only similarities needed.</strong> To find the line, the solver never looks at a mango's colour and "
          "firmness on their own, only at how alike each pair of mangoes is. That opens the door to other similarity measures.",
     trap="Forgetting the equality constraint $\\sum_i\\mu_iy_i=0$: it is not optional; it comes from $\\partial L/\\partial b=0$, "
          "and without it the dual function is $-\\infty$.",
     kind="THEOREM",
     statement=stmt("SVM dual problem.",
                    ["The dual of the hard-margin SVM is",
                     ("$\\max_\\mu\\ q(\\mu)=\\sum_i\\mu_i-\\frac12\\sum_{i,j}\\mu_i\\mu_jy_iy_jx_i^\\top x_j$", 1),
                     ("s.t. $\\mu_i\\ge0$, $\\sum_i\\mu_iy_i=0$.", 1),
                     "At the optimum, $w^*=\\sum_i\\mu_i^*y_ix_i$; the data appear only through inner products $x_i^\\top x_j$."],
                    "Week 8, Lecture 15"),
     hint="Plug w = Σ μᵢyᵢxᵢ back into the Lagrangian. What is left, and where do the mangoes appear?",
     bd=[r"<strong>$\inf_{w,b}L$ = the dual function.</strong> A lower bound on the primal for every $\mu\ge0$.",
         r"<strong>$x_i^\top x_j$ = the only data access.</strong> The Gram matrix; replaceable by a kernel.",
         r"<strong>$\sum_i\mu_iy_i=0$ = from $b$.</strong> Keeps the dual finite."])

# ---------- 12.05 b* from a support vector ----------
sv = at(28, MG)
card(5, cat="DERIVATION", title="Recovering b* from a Support Vector",
     parts=[board(), bline(0), bline(MG, 0.8, "4 2"), bline(-MG, 0.8, "4 2"), scatter(),
            ring(28, MG, 6.5), L(sv[0] + 5, sv[1] + 4, 186, 91, 0.5),
            N(184, 99, "xₛ, yₛ = +1", 6.3, "start"),
            N(120, 128, "yₛ(w*ᵀxₛ + b*) = 1  ⇒  b* = yₛ − w*ᵀxₛ   (yₛ² = 1)", 6.6),
            N(120, 140, "average over all support vectors for stability", 6.4)],
     cap="A support vector sits exactly on its margin line, so its constraint holds with equality; that one equation "
         "gives the offset b*.",
     core=[r"<strong>Support vector:</strong> $\mu_s\gt0$, so by complementary slackness $y_s(w^{*\top}x_s+b^*)=1$.",
           r"<strong>Solve:</strong> multiply by $y_s$ ($y_s^2=1$): $b^*=y_s-w^{*\top}x_s=y_s-\sum_{i\in S}\mu_iy_ix_i^\top x_s$.",
           r"<strong>In practice:</strong> average $b^*$ over all support vectors to reduce round-off; the classifier is $h(x)=\mathrm{sign}(\sum_{i\in S}\mu_iy_ix_i^\top x+b^*)$."],
     math_=r"$$b^*=y_s-\sum_{i\in S}\mu_i\,y_i\,x_i^\top x_s\quad\text{for any }s\text{ with }\mu_s\gt0,\qquad h(x)=\mathrm{sign}\Big(\sum_{i\in S}\mu_iy_ix_i^\top x+b^*\Big)$$",
     conn="<strong>Pin the line with one mango.</strong> The direction of the line comes from the multipliers; to place it, "
          "use any borderline mango, which must sit exactly one unit from the cut.",
     trap="Using a non-support vector: for $\\mu_i=0$ the constraint may be slack, $y_i(w^\\top x_i+b)\\gt1$, so solving it "
          "as an equality gives the wrong $b$.",
     kind="PROPOSITION",
     statement=stmt("Offset of the SVM.",
                    ["Let $\\mu^*$ solve the dual and $w^*=\\sum_i\\mu_i^*y_ix_i$.",
                     "For any $s$ with $\\mu_s^*\\gt0$, complementary slackness gives $y_s(w^{*\\top}x_s+b^*)=1$, so",
                     ("$b^*=y_s-w^{*\\top}x_s$.", 1),
                     "Support vectors lie on the margin hyperplanes $w^{*\\top}x+b^*=\\pm1$."],
                    "Week 8, Lecture 15"),
     hint="Which mangoes satisfy their margin constraint with equality, and what does that equation give you?",
     bd=[r"<strong>$\mu_s\gt0$ = a support vector.</strong> Its constraint is active.",
         r"<strong>$y_s(w^\top x_s+b)=1$ = on the margin line.</strong> One linear equation in $b$.",
         r"<strong>$b^*=y_s-w^{*\top}x_s$ = the offset.</strong> Since $1/y_s=y_s$ for $y_s=\pm1$."])

# ---------- 12.06 soft margin ----------
inner = (60, 6)
wrong = (-30, -12)
pi_, pw_ = at(*inner), at(*wrong)
qi_, qw_ = at(inner[0], MG), at(wrong[0], MG)
card(6, cat="OPTIMISATION", title="Soft Margin: Slack Variables and the Box Constraint",
     parts=[board(), bline(0), bline(MG, 0.8, "4 2"), bline(-MG, 0.8, "4 2"),
            scatter(extra_r=[inner, wrong]),
            L(pi_[0], pi_[1], qi_[0], qi_[1], 0.8, "1.5 1"), L(pw_[0], pw_[1], qw_[0], qw_[1], 0.8, "1.5 1"),
            N(pi_[0] + 6, pi_[1] - 4, "0 < ξ < 1", 6.0, "start"),
            N(pw_[0] - 6, pw_[1] - 5, "ξ > 1", 6.0, "end"),
            N(120, 126, "min ½‖w‖² + C Σᵢ ξᵢ  s.t.  yᵢ(wᵀxᵢ + b) ≥ 1 − ξᵢ, ξᵢ ≥ 0", 6.4),
            N(120, 139, "dual: same q(μ), with 0 ≤ μᵢ ≤ C and Σ μᵢ yᵢ = 0", 6.4)],
     cap="Two ripe mangoes break the hard margin: one inside the band (slack between 0 and 1, still correct) and one on "
         "the raw side (slack above 1, misclassified). Each pays C times its slack.",
     core=[r"<strong>Slack:</strong> allow $y_i(w^\top x_i+b)\ge1-\xi_i$, $\xi_i\ge0$, and pay $C\sum_i\xi_i$; $0\lt\xi_i\lt1$: inside the margin, $\xi_i\gt1$: misclassified.",
           r"<strong>KKT:</strong> multipliers $\mu_i,\lambda_i\ge0$; $w^*=\sum_i\mu_iy_ix_i$, $\sum_i\mu_iy_i=0$, $\mu_i+\lambda_i=C$, $\lambda_i\xi_i=0$.",
           r"<strong>Dual:</strong> the same objective $q(\mu)$, now with the box constraint $0\le\mu_i\le C$."],
     math_=r"$$\min_{w,b,\xi}\ \frac12\|w\|^2+C\sum_{i=1}^n\xi_i\quad\text{s.t.}\quad y_i\big(w^\top x_i+b\big)\ge1-\xi_i,\ \ \xi_i\ge0$$",
     conn="<strong>Some mangoes won't cooperate.</strong> A ripe mango can look raw. Let a few cross into the band or even "
          "over the line, but charge each one by how far it strays; C sets the price.",
     trap="Leaving the slack unpriced: without $C\\sum\\xi_i$ every constraint can be met with huge $\\xi_i$ and $w=0$. Large "
          "$C$ approaches the hard margin; small $C$ tolerates more violations.",
     kind="DEFINITION",
     statement=stmt("Soft-margin SVM.",
                    ["Primal: $\\min\\frac12\\|w\\|^2+C\\sum_i\\xi_i$ s.t. $y_i(w^\\top x_i+b)\\ge1-\\xi_i$, $\\xi_i\\ge0$.",
                     "KKT: $w^*=\\sum_i\\mu_iy_ix_i$, $\\sum_i\\mu_iy_i=0$, $\\mu_i+\\lambda_i=C$,",
                     ("$\\mu_i\\big(1-\\xi_i-y_i(w^\\top x_i+b)\\big)=0$, $\\lambda_i\\xi_i=0$.", 1),
                     "Dual: $\\max_\\mu\\sum_i\\mu_i-\\frac12\\sum_{i,j}\\mu_i\\mu_jy_iy_jx_i^\\top x_j$ s.t. $0\\le\\mu_i\\le C$, $\\sum_i\\mu_iy_i=0$."],
                    "Week 8, Lecture 15"),
     hint="A ripe mango sits on the raw side. How do you keep the margin idea but allow it?",
     bd=[r"<strong>$\xi_i$ = how far mango $i$ strays.</strong> Measured in margin units past its own edge.",
         r"<strong>$C\sum_i\xi_i$ = the fine.</strong> Trades margin width against violations.",
         r"<strong>$0\le\mu_i\le C$ = box.</strong> From $\mu_i+\lambda_i=C$ with $\lambda_i\ge0$."])

# ---------- 12.07 hinge loss ----------
zx = lambda z: 30 + (z + 2) * 38
ly = lambda l: 108 - l * 26
card(7, cat="EQUIVALENCE", title="SVM = Hinge Loss + L2 Regularisation",
     parts=[axes(26, 108, 226, 14, "yᵢ g(xᵢ)", "loss"),
            L(zx(-2), ly(3), zx(1), ly(0), 1.1), L(zx(1), ly(0), zx(3), ly(0), 1.1),
            L(zx(-2), ly(1), zx(0), ly(1), 0.9, "4 2"), L(zx(0), ly(1), zx(0), ly(0), 0.5, "1 2"),
            L(zx(0), ly(0) - 0.5, zx(3), ly(0) - 0.5, 0.9, "4 2"),
            tick(zx(0), 108, "0"), tick(zx(1), 108, "1"),
            N(zx(-1.4), ly(2.6), "hinge max(0, 1 − y g)", 6.3, "start"),
            N(zx(-1.3), ly(1) - 4, "0-1 loss", 6.3, "start"),
            N(zx(2), ly(0) - 6, "no loss beyond the margin", 6.0),
            N(120, 126, "ξᵢ ≥ max(0, 1 − yᵢ(wᵀxᵢ + b))  ⇒", 6.4),
            N(120, 139, "min ½‖w‖² + C Σᵢ max(0, 1 − yᵢ(wᵀxᵢ + b))", 6.8)],
     cap="The hinge loss (solid) against the 0-1 loss (dashed), as a function of the signed margin y·g(x). The hinge is a "
         "convex upper bound: zero beyond the margin, linear inside it and on the wrong side.",
     core=[r"<strong>Optimal slack:</strong> at the optimum $\xi_i=\max\big(0,1-y_i(w^\top x_i+b)\big)$, the smallest slack allowed.",
           r"<strong>Unconstrained form:</strong> $\min_{w,b}\frac12\|w\|^2+C\sum_i\max(0,1-y_ih(x_i))=\Omega(w)+C\sum_iL(h(x_i),y_i)$.",
           r"<strong>So:</strong> SVM $=$ ERM with a linear hypothesis, the hinge loss $L=\max(0,1-yh(x))$ and $L_2$ regularisation."],
     math_=r"$$\min_{w,b}\ \underbrace{\tfrac12\|w\|^2}_{\Omega(w)}+C\sum_{i=1}^n\underbrace{\max\big(0,\,1-y_i(w^\top x_i+b)\big)}_{\text{hinge loss}}$$",
     conn="<strong>A fine only for close calls.</strong> A mango well inside its own side costs nothing. One near the line "
          "costs a little, and one on the wrong side costs more the further it strays.",
     trap="Calling the hinge loss the 0-1 loss: it also charges correctly classified points with $0\\lt yg(x)\\lt1$, and it "
          "grows linearly for errors; this convex surrogate is what makes the SVM a QP.",
     kind="PROPOSITION",
     statement=stmt("SVM as regularised ERM.",
                    ["In the soft-margin SVM the optimal slacks are $\\xi_i=\\max(0,1-y_i(w^\\top x_i+b))$.",
                     "Hence it is equivalent to",
                     ("$\\min_{w,b}\\frac12\\|w\\|^2+C\\sum_i\\max\\big(0,1-y_i(w^\\top x_i+b)\\big)$,", 1),
                     "i.e. ERM with a linear hypothesis, the hinge loss $L(h(x),y)=\\max(0,1-yh(x))$ and an $L_2$ penalty."],
                    "Week 8, Lecture 15"),
     hint="At the optimum each slack is as small as its constraint allows. Write that minimal slack as a function of the margin.",
     bd=[r"<strong>$\max(0,1-yg(x))$ = hinge.</strong> Zero once the point clears the margin.",
         r"<strong>$\frac12\|w\|^2$ = $L_2$ penalty.</strong> The margin term reappears as regularisation.",
         r"<strong>$C$ = $1/\lambda$.</strong> Large $C$ means weak regularisation."])

STORY = {
    61201: ("STORY 12 · STEP 1 · MANY LINES", "Separable data admit <b>infinitely many</b> separating lines; which is best?",
            [[61106, "regularisation"], [60903, "linear classifiers"]], [[61202, "the widest band"]]),
    61202: ("STORY 12 · STEP 2 · MAX MARGIN", "Maximise the band 2/‖w‖: <b>min ½‖w‖²</b> s.t. yᵢ(wᵀxᵢ + b) ≥ 1.",
            [[61201, "separability"]], [[61203, "KKT"]]),
    61203: ("STORY 12 · STEP 3 · SUPPORT VECTORS", "KKT: <b>w = Σ μᵢyᵢxᵢ</b>, with μᵢ > 0 only on the margin.",
            [[61202, "the primal"]], [[61204, "the dual"], [61205, "the offset"]]),
    61204: ("STORY 12 · STEP 4 · DUAL", "The dual sees the data only through <b>inner products</b> xᵢᵀxⱼ.",
            [[61203, "w from multipliers"]], [[61205, "recover b"], [61301, "replace them by a kernel"]]),
    61205: ("STORY 12 · STEP 5 · THE OFFSET", "Any support vector gives <b>b* = yₛ − w*ᵀxₛ</b>.",
            [[61204, "the dual"]], [[61206, "non-separable data"]]),
    61206: ("STORY 12 · STEP 6 · SOFT MARGIN", "Allow <b>slack</b> ξᵢ at price C; the dual gains the box 0 ≤ μᵢ ≤ C.",
            [[61205, "hard margin"]], [[61207, "as a loss function"]]),
    61207: ("STORY 12 · STEP 7 · HINGE", "SVM = linear ERM with the <b>hinge loss</b> and an L2 penalty.",
            [[61206, "soft margin"], [61101, "Reg-ERM"]], [[61301, "next: kernels"]]),
}
