"""PRNN topic 04: the Bayes classifier (Week 3 L6, Tutorials 3 and 10).
Mango stall: call each mango ripe or raw from its colour, using the posterior, the costs and the class densities."""
import math
from prnn_lib import *

T4 = 4
CARDS = []
def card(k, **kw): CARDS.append(make(T4, k, **kw))


def cross(f1, f2, a, b):
    """x in [a,b] where screen curves f1 and f2 meet (bisection)"""
    for _ in range(60):
        c = (a + b) / 2
        if (f1(a) - f2(a)) * (f1(c) - f2(c)) <= 0: b = c
        else: a = c
    return (a + b) / 2


def between(f_top, f_bot, a, b, fill=G4, n=30):
    """region between two screen curves from x=a to x=b"""
    up = [(a + (b - a) * i / n, f_top(a + (b - a) * i / n)) for i in range(n + 1)]
    dn = [(a + (b - a) * i / n, f_bot(a + (b - a) * i / n)) for i in range(n, -1, -1)]
    return P("M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in up + dn) + " Z", fill, 0.4)


# ---------- 4.01 the Bayes rule for 0-1 loss ----------
sg = lambda x: 1 / (1 + math.exp(-(x - 126) / 16))
pr = lambda x: 110 - 80 * sg(x)
pw = lambda x: 110 - 80 * (1 - sg(x))
card(1, cat="CLASSIFIER", title="The Bayes Classifier: Pick the Larger Posterior",
     parts=[axes(26, 110, 226, 14, "colour x"),
            area(lambda x: max(pr(x), pw(x)), 30, 222, 110, G3),
            curve(pr, 30, 222, 1.1), curve(pw, 30, 222, 1.1, "4 2"),
            L(126, 110, 126, 70, 0.7, "2 2"), L(23, 70, 29, 70, 0.8), N(19, 72.5, "½", 6.5),
            N(40, 25, "p(raw | x)", 6.5, "start"), N(222, 22, "p(ripe | x)", 6.5, "end"),
            N(76, 121, "decide raw", 6.5), N(176, 121, "decide ripe", 6.5),
            N(126, 136, "hB(x) = 1 iff p(ripe | x) ≥ p(raw | x)", 6.8)],
     cap="The two posteriors along the colour axis (solid: ripe, dashed: raw). The Bayes rule calls each mango by the "
         "larger one, so it switches at the crossing; the shaded band is the smaller posterior, the chance of being wrong.",
     core=[r"<strong>Setting:</strong> $y\in\{0,1\}$, 0-1 loss, and the true $P_{XY}$ known.",
           r"<strong>Rule:</strong> $h_B(x)=1$ if $p(y=1\mid x)\ge p(y=0\mid x)$, else $0$: the maximum a-posteriori class.",
           r"<strong>Bayes' theorem form:</strong> equivalently $h_B(x)=1$ iff $p_{x\mid y=1}(x)\,p_{y=1}\gt p_{x\mid y=0}(x)\,p_{y=0}$."],
     math_=r"$$h_B(x)=\begin{cases}1 & p(y=1\mid x)\ge p(y=0\mid x)\\ 0&\text{otherwise}\end{cases}\iff p(x\mid 1)\,p_1\ \gtrless\ p(x\mid 0)\,p_0$$",
     conn="<strong>Ripe or raw at a glance.</strong> Look at a mango's colour and ask which is more likely given that colour. "
          "Call it whatever wins. With a 0-1 cost there is nothing cleverer to do.",
     trap="Comparing the class densities $p(x\\mid y)$ alone: the rule compares posteriors, so the priors $p_y$ multiply "
          "the densities. Only with equal priors does the larger density win.",
     kind="DEFINITION",
     statement=stmt("Bayes classifier (0-1 loss).",
                    ["Let $(X,Y)\\sim P_{XY}$ with $Y\\in\\{0,1\\}$ and the 0-1 loss.",
                     "The Bayes classifier is",
                     ("$h_B(x)=1$ if $p(y=1\\mid x)\\ge p(y=0\\mid x)$ and $h_B(x)=0$ otherwise,", 1),
                     "equivalently $h_B(x)=1$ iff $p_{x\\mid y=1}(x)\\,p_{y=1}\\ge p_{x\\mid y=0}(x)\\,p_{y=0}$."],
                    "Week 3, Lecture 6"),
     hint="You know exactly how likely each colour is for ripe and raw mangoes. One colour in front of you: which call?",
     bd=[r"<strong>$p(y\mid x)$ = the posterior.</strong> How likely ripe or raw is, given this colour.",
         r"<strong>$\ge$ = take the bigger one.</strong> The call with the smaller chance of being wrong.",
         r"<strong>$p(x\mid y)\,p_y$ = Bayes' numerator.</strong> The evidence $p(x)$ cancels, so the joint decides."])

# ---------- 4.02 optimality ----------
g0 = bell(88, 22, 64, 110)
g1 = bell(152, 22, 50, 110)
xB = cross(g0, g1, 100, 150)
xh = 172
card(2, cat="THEOREM", title="The Bayes Classifier Has the Smallest Risk",
     parts=[axes(26, 110, 226, 14),
            area(lambda x: max(g0(x), g1(x)), 30, 222, 110, G3),
            between(g0, g1, xB, xh, G4),
            curve(g0, 30, 222, 1.1, "4 2"), curve(g1, 30, 222, 1.1),
            L(xB, 110, xB, 30, 0.7, "2 2"), N(xB, 26, "hB", 6.5),
            L(xh, 110, xh, 52, 0.7, "1 2"), N(xh, 48, "some h", 6.5),
            N(54, 40, "p₀ p(x | raw)", 6.5, "end"), N(186, 64, "p₁ p(x | ripe)", 6.5, "start"),
            N(80, 121, "shaded: R(hB)", 6.3), L(96, 118, xB - 4, 104, 0.5),
            N(196, 121, "darker: extra risk of h", 6.3), L(178, 117, xh - 6, 100, 0.5),
            N(126, 137, "R(hB) = ∫ min(p₀ p(x|0), p₁ p(x|1)) dx ≤ R(h)", 6.8)],
     cap="The weighted class densities p₀p(x | raw) (dashed) and p₁p(x | ripe). Any rule pays the curve it did not pick; "
         "the Bayes cut pays the lower one everywhere (shaded). Moving the cut to h adds the darker strip.",
     core=[r"<strong>Regions:</strong> $S_i(h)=\{x:h(x)=i\}$ are disjoint and cover $\mathbb R^d$.",
           r"<strong>Risk:</strong> $R(h)=P[h(X)\ne Y]=p_0\int_{S_1}p_{x\mid0}\,dx+p_1\int_{S_0}p_{x\mid1}\,dx$.",
           r"<strong>Bayes:</strong> $h_B$ puts each $x$ where the integrand is smaller, so $R(h_B)=\int\min(p_0p_{x\mid0},p_1p_{x\mid1})\,dx\le R(h)$."],
     math_=r"$$R(h_B)=\int_{\mathbb R^d}\min\big(p_0\,p_{x\mid0}(x),\;p_1\,p_{x\mid1}(x)\big)\,dx\;\le\;R(h)\quad\forall h$$",
     conn="<strong>No sorter beats it.</strong> Every rule must call each colour one way, and pays the chance of the other "
          "variety at that colour. Paying the smaller one at every colour is the cheapest anyone can do.",
     trap="Reading $R(h_B)=0$ as the goal: where the two weighted densities overlap, even the best rule errs. The Bayes "
          "risk is the floor, not zero, and no amount of data removes it.",
     kind="THEOREM",
     statement=stmt("Optimality of the Bayes classifier.",
                    ["Let $Y\\in\\{0,1\\}$, the 0-1 loss, and $S_i(h)=\\{x:h(x)=i\\}$.",
                     "For every classifier $h$,",
                     ("$R(h)=p_0\\int_{S_1(h)}p_{x\\mid0}(x)\\,dx+p_1\\int_{S_0(h)}p_{x\\mid1}(x)\\,dx$,", 1),
                     "and the Bayes classifier attains",
                     ("$R(h_B)=\\int\\min\\big(p_0p_{x\\mid0}(x),\\,p_1p_{x\\mid1}(x)\\big)dx\\le R(h)$.", 1),
                     "The same holds for $k$ classes."],
                    "Week 3, Lecture 6"),
     hint="Any sorting rule splits the colour axis into a 'raw' part and a 'ripe' part. What does it pay on each part?",
     bd=[r"<strong>$S_0(h),S_1(h)$ = where $h$ says raw, ripe.</strong> They partition the colour axis.",
         r"<strong>$p_0\int_{S_1}p_{x\mid0}$ = raw mangoes called ripe.</strong> Each region pays the class it did not pick.",
         r"<strong>$\min(\cdot,\cdot)$ = the cheaper choice at every $x$.</strong> Pointwise smallest gives the smallest integral."])

# ---------- 4.03 general loss and conditional risk ----------
card(3, cat="RISK", title="General Loss: Minimise the Conditional Risk",
     parts=[N(66, 18, "truth", 6.5),
            N(53, 34, "ripe", 6.3), N(79, 34, "raw", 6.3),
            grid(40, 38, 2, 2, 26, [["0", "10"], ["1", "0"]], lambda i, j: G2 if (i, j) == (0, 1) else "#ffffff", 7),
            N(37, 53, "call ripe", 6.3, "end"), N(37, 79, "call raw", 6.3, "end"),
            N(66, 102, "L(α, c)", 6.5),
            L(122, 100, 172, 100, 0.9),
            R(128, 36, 16, 64, RIPE, 0.9), R(150, 84, 16, 16, RAW, 0.9),
            N(136, 32, "0.8", 6.3), N(158, 80, "0.2", 6.3),
            N(136, 109, "ripe", 6.3), N(158, 109, "raw", 6.3), N(147, 20, "p(c | x)", 6.5),
            N(182, 40, "R(call ripe | x)", 6.3, "start"), N(186, 50, "= 10 × 0.2 = 2", 6.3, "start"),
            N(182, 66, "R(call raw | x)", 6.3, "start"), N(186, 76, "= 1 × 0.8 = 0.8", 6.3, "start"),
            N(182, 94, "→ call it raw", 6.5, "start"),
            N(120, 132, "R(αᵢ | x) = Σⱼ L(αᵢ, cⱼ) p(cⱼ | x); take the smallest", 6.8)],
     cap="Left: the stall's costs (selling a raw mango as ripe costs 10, holding back a ripe one costs 1). Middle: the "
         "posterior for one mango. Right: the conditional risk of each call; the cheaper call is raw, though ripe is likelier.",
     core=[r"<strong>Decisions and loss:</strong> actions $\alpha_i$, classes $c_j$, cost $L(\alpha_i,c_j)$; the number of actions may differ from the number of classes.",
           r"<strong>Conditional risk:</strong> $R(\alpha_i\mid x)=\sum_jL(\alpha_i,c_j)\,p(c_j\mid x)$, and $R(h)=\int R(h(x)\mid x)\,p(x)\,dx$.",
           r"<strong>Bayes rule:</strong> $h_B(x)=\arg\min_iR(\alpha_i\mid x)$; for the 0-1 loss $R(\alpha_i\mid x)=1-p(c_i\mid x)$, back to max posterior."],
     math_=r"$$R(\alpha_i\mid x)=\sum_{j}L(\alpha_i,c_j)\,p(c_j\mid x),\qquad h_B(x)=\arg\min_{i}R(\alpha_i\mid x)$$",
     conn="<strong>A sour customer costs more.</strong> Selling a raw mango as ripe loses a customer; holding back a ripe one "
          "loses a little. Even at 80% ripe, the expected cost of calling it ripe (2) beats calling it raw (0.8), so you hold it.",
     trap="Still picking the most probable class under an unequal loss: minimise the expected cost $\\sum_jL\\,p(c_j\\mid x)$, "
          "not $1-p$. Here ripe has probability 0.8 yet the right call is raw.",
     kind="DEFINITION",
     statement=stmt("Bayes classifier for a general loss.",
                    ["Let the classes be $c_1,\\dots,c_M$, the actions $\\alpha_1,\\dots,\\alpha_k$ and the loss $L(\\alpha_i,c_j)$.",
                     "The conditional risk of $\\alpha_i$ is $R(\\alpha_i\\mid x)=\\sum_jL(\\alpha_i,c_j)\\,p(c_j\\mid x)$,",
                     "and $R(h)=\\mathbb E_X\\big[R(h(X)\\mid X)\\big]=\\int R(h(x)\\mid x)\\,p(x)\\,dx$.",
                     "The Bayes classifier is",
                     ("$h_B(x)=\\arg\\min_iR(\\alpha_i\\mid x)$ (ties broken arbitrarily).", 1)],
                    "Tutorial 3, Problem 1"),
     hint="Selling a raw mango as ripe costs far more than holding back a ripe one. Does 'most likely ripe' still mean 'sell'?",
     bd=[r"<strong>$L(\alpha_i,c_j)$ = the price list.</strong> What action $i$ costs when the truth is class $j$.",
         r"<strong>$\sum_jL\,p(c_j\mid x)$ = the expected bill.</strong> Weight each price by how likely that truth is.",
         r"<strong>$\arg\min_i$ = the cheapest call.</strong> Minimising pointwise minimises the integral $R(h)$."])

# ---------- 4.04 two-class likelihood-ratio test ----------
lr = lambda x: 112 - 90 / (1 + math.exp(-(x - 130) / 25))
xr = lambda Y: 130 + 25 * math.log(((112 - Y) / 90) / (1 - (112 - Y) / 90))
x1, x2 = xr(80), xr(44)
card(4, cat="DECISION RULE", title="Two Classes: The Likelihood-Ratio Test",
     parts=[axes(26, 112, 226, 14, "colour x", "ℓ(x) = p(x | ripe) / p(x | raw)"),
            curve(lr, 30, 222, 1.1),
            L(26, 80, 222, 80, 0.7, "4 2"), L(26, 44, 222, 44, 0.7, "4 2"),
            N(32, 76, "η = 1", 6.5, "start"), N(32, 40, "η = 4", 6.5, "start"),
            L(x1, 80, x1, 112, 0.6, "1 2"), L(x2, 44, x2, 112, 0.6, "1 2"),
            tick(x1, 112, "x₁"), tick(x2, 112, "x₂"),
            A(x1 + 4, 100, x2 - 4, 100, 0.7), N((x1 + x2) / 2, 96, "cut moves", 6),
            N(126, 136, "decide ripe iff ℓ(x) > η = p₀ L(ripe, raw) / (p₁ L(raw, ripe))", 6.6)],
     cap="The likelihood ratio rises with colour. The rule calls ripe where it clears the threshold η. Raising η (selling "
         "a raw mango as ripe now costs 4 times the other mistake) pushes the cut from x₁ to x₂.",
     core=[r"<strong>Two classes:</strong> decide $\alpha_0$ if $L(0,1)\,p(1\mid x)\le L(1,0)\,p(0\mid x)$, where $L(i,j)$ is the cost of deciding $i$ when the truth is $j$.",
           r"<strong>Ratio form:</strong> decide 1 iff $\ell(x)=\frac{p(x\mid1)}{p(x\mid0)}\gt\eta=\frac{p_0\,L(1,0)}{p_1\,L(0,1)}$.",
           r"<strong>Threshold:</strong> priors and costs only move $\eta$; the data enter only through $\ell(x)$."],
     math_=r"$$\frac{p(x\mid y=1)}{p(x\mid y=0)}\ \underset{0}{\overset{1}{\gtrless}}\ \eta=\frac{p_0\,L(1,0)}{p_1\,L(0,1)}$$",
     conn="<strong>How sure before you sell?</strong> The ratio says how much more typical this colour is of ripe mangoes. "
          "If raw mangoes are common or selling one is costly, you demand a bigger ratio before calling ripe.",
     trap="Putting the costs the wrong way up: the cost of wrongly calling class 1, $L(1,0)$, goes in the numerator with "
          "$p_0$. A costlier false 'ripe' raises the threshold, it does not lower it.",
     kind="PROPOSITION",
     statement=stmt("Two-class Bayes rule as a likelihood-ratio test.",
                    ["Let $Y\\in\\{0,1\\}$, priors $p_0,p_1$, and $L(i,j)$ the cost of deciding $i$ when $Y=j$, with $L(0,0)=L(1,1)=0$.",
                     "Then $h_B(x)=1$ iff $L(0,1)\\,p(1\\mid x)\\gt L(1,0)\\,p(0\\mid x)$, i.e.",
                     ("$\\dfrac{p(x\\mid1)}{p(x\\mid0)}\\gt\\eta=\\dfrac{p_0\\,L(1,0)}{p_1\\,L(0,1)}$.", 1),
                     "For the 0-1 loss and equal priors, $\\eta=1$."],
                    "Tutorial 3, Problem 1"),
     hint="Divide the two expected costs by each other. What single number of the mango is left on one side?",
     bd=[r"<strong>$\ell(x)=p(x\mid1)/p(x\mid0)$ = what the colour says.</strong> How much more typical of ripe than raw.",
         r"<strong>$p_0/p_1$ = how common each class is.</strong> More raw mangoes, higher bar.",
         r"<strong>$L(1,0)/L(0,1)$ = which mistake hurts more.</strong> A costly false 'ripe', higher bar."])

# ---------- 4.05 Gaussian class densities ----------
a0, a1 = bell(48, 12, 50, 100), bell(82, 12, 50, 100)
w0, n1 = bell(178, 26, 28, 100), bell(178, 8, 56, 100)
c1, c2 = cross(w0, n1, 150, 178), cross(w0, n1, 178, 206)
card(5, cat="DISCRIMINANT", title="Gaussian Classes: Quadratic or Linear Boundary",
     parts=[L(14, 100, 114, 100, 0.9), L(126, 100, 230, 100, 0.9),
            curve(a0, 16, 112, 1.1, "4 2"), curve(a1, 16, 112, 1.1),
            L(65, 100, 65, 30, 0.7, "2 2"), N(48, 45, "raw", 6.3), N(82, 45, "ripe", 6.3),
            N(64, 18, "equal σ: one cut", 6.5),
            curve(w0, 128, 228, 1.1, "4 2"), curve(n1, 150, 206, 1.1),
            L(c1, 100, c1, 30, 0.7, "2 2"), L(c2, 100, c2, 30, 0.7, "2 2"),
            N(196, 50, "ripe", 6.3, "start"), N(138, 82, "raw", 6.3),
            N(178, 18, "unequal σ: two cuts", 6.5),
            N(64, 110, "linear", 6.3), N(178, 110, "quadratic", 6.3),
            N(120, 126, "log [p₁ p(x|1)] − log [p₀ p(x|0)] = a x² + b x + c", 6.6),
            N(120, 138, "a ∝ 1/σ₀² − 1/σ₁²: zero iff σ₀ = σ₁", 6.6)],
     cap="Left: two sweetness bells with the same spread; the boundary is one cut at the midpoint. Right: a narrow ripe "
         "bell inside a wide raw one; the log-ratio is quadratic, so the ripe region is an interval between two cuts.",
     core=[r"<strong>Log-ratio:</strong> with $p(x\mid i)=\mathcal N(\mu_i,\sigma_i^2)$, $g(x)=\log\frac{p_1p(x\mid1)}{p_0p(x\mid0)}$ is a quadratic $ax^2+bx+c$.",
           r"<strong>Equal variances:</strong> $a=0$, a linear rule; with equal priors and costs the cut is $x=\frac{\mu_0+\mu_1}2$.",
           r"<strong>Unequal variances:</strong> $a\ne0$; e.g. $\mu_0=\mu_1=0$, $\sigma_0\gt\sigma_1$ gives class 1 iff $x^2\lt\frac{2\sigma_0^2\sigma_1^2}{\sigma_0^2-\sigma_1^2}\ln\frac{\sigma_0}{\sigma_1}$."],
     math_=r"$$g(x)=\tfrac12x^2\Big(\tfrac1{\sigma_0^2}-\tfrac1{\sigma_1^2}\Big)+x\Big(\tfrac{\mu_1}{\sigma_1^2}-\tfrac{\mu_0}{\sigma_0^2}\Big)+\tfrac12\Big(\tfrac{\mu_0^2}{\sigma_0^2}-\tfrac{\mu_1^2}{\sigma_1^2}\Big)+\ln\tfrac{\sigma_0\,p_1}{\sigma_1\,p_0}$$",
     conn="<strong>Sweetness of ripe and raw.</strong> If both kinds spread equally, one sweetness cut sorts them. If ripe "
          "mangoes cluster tightly and raw ones scatter widely, very low and very high readings both point to raw.",
     trap="Assuming the Bayes boundary between Gaussians is always a single cut: with unequal variances it is quadratic, "
          "giving two cuts in 1-D (and a conic in $\\mathbb R^d$).",
     kind="PROPOSITION",
     statement=stmt("Bayes boundary for Gaussian class densities.",
                    ["Let $p(x\\mid y=i)=\\mathcal N(x;\\mu_i,\\sigma_i^2)$, $i=0,1$, with priors $p_0,p_1$ and the 0-1 loss.",
                     "Then $h_B(x)=1$ iff $g(x)=\\log\\frac{p_1p(x\\mid1)}{p_0p(x\\mid0)}\\gt0$, where $g(x)=ax^2+bx+c$ with",
                     ("$a=\\frac12\\big(\\frac1{\\sigma_0^2}-\\frac1{\\sigma_1^2}\\big)$, $b=\\frac{\\mu_1}{\\sigma_1^2}-\\frac{\\mu_0}{\\sigma_0^2}$.", 1),
                     "If $\\sigma_0=\\sigma_1$ and $p_0=p_1$, the rule is $x\\gtrless\\frac{\\mu_0+\\mu_1}2$ (linear)."],
                    "Tutorial 3, Problem 2"),
     hint="Take the log of the ratio of two bells. When does the x² term cancel?",
     bd=[r"<strong>$ax^2$ = the curvature term.</strong> Present only when the two spreads differ.",
         r"<strong>$bx$ = the slope term.</strong> Pulls the boundary toward the class with the larger mean over variance.",
         r"<strong>$\ln\frac{\sigma_0p_1}{\sigma_1p_0}$ = the offset.</strong> Priors and spreads shift the cut."])

# ---------- 4.06 Bayes error for equal-variance Gaussians ----------
e0, e1 = bell(90, 20, 60, 108), bell(150, 20, 60, 108)
card(6, cat="ERROR", title="Bayes Error for Two Equal-Variance Gaussians",
     parts=[L(26, 108, 226, 108, 0.9),
            area(e0, 120, 214, 108, G3), area(e1, 36, 120, 108, G3),
            curve(e0, 30, 214, 1.1, "4 2"), curve(e1, 36, 222, 1.1),
            L(120, 108, 120, 46, 0.7, "2 2"),
            brace_h(90, 150, 40, "|μ₁ − μ₀|", 6.5, False),
            N(56, 74, "p(x | raw)", 6.5, "end"), N(184, 74, "p(x | ripe)", 6.5, "start"),
            tick(90, 108, "μ₀"), tick(150, 108, "μ₁"), tick(120, 108, "(μ₀+μ₁)/2"),
            N(126, 136, "P(error) = Φ(−|μ₁ − μ₀| / 2σ)   (equal priors, 0-1 loss)", 6.8)],
     cap="Raw (dashed) and ripe sweetness bells with the same σ, cut at the midpoint. The two shaded tails are the "
         "mistakes; their total is Φ(−|μ₁ − μ₀| / 2σ), which shrinks as the means move apart.",
     core=[r"<strong>Rule:</strong> equal priors and $\sigma_0=\sigma_1=\sigma$, $\mu_0\lt\mu_1$: decide 0 iff $x\lt\frac{\mu_0+\mu_1}2$.",
           r"<strong>Risk:</strong> $R(h_B)=\frac12\Phi\big(\frac{\mu_0-\mu_1}{2\sigma}\big)+\frac12\big[1-\Phi\big(\frac{\mu_1-\mu_0}{2\sigma}\big)\big]$.",
           r"<strong>Simplified:</strong> by symmetry $R(h_B)=\Phi\big(-\frac{|\mu_1-\mu_0|}{2\sigma}\big)$; it depends only on the separation in units of $\sigma$."],
     math_=r"$$R(h_B)=\Phi\!\left(-\frac{|\mu_1-\mu_0|}{2\sigma}\right),\qquad \Phi(t)=\int_{-\infty}^t\mathcal N(s;0,1)\,ds$$",
     conn="<strong>How well can sweetness sort?</strong> If ripe and raw sweetness differ by two spreads, the best "
          "sorter is wrong Φ(−1) ≈ 16% of the time. Only a bigger gap or a tighter spread does better.",
     trap="Dropping the factor 2: the threshold is halfway, so each tail starts $|\\mu_1-\\mu_0|/2$ from its mean, giving "
          "$\\Phi(-|\\mu_1-\\mu_0|/2\\sigma)$, not $\\Phi(-|\\mu_1-\\mu_0|/\\sigma)$.",
     kind="PROPOSITION",
     statement=stmt("Bayes risk, equal-variance Gaussians.",
                    ["Let $p(x\\mid i)=\\mathcal N(\\mu_i,\\sigma^2)$, $\\mu_0\\lt\\mu_1$, $p_0=p_1=\\frac12$, 0-1 loss.",
                     "Then $h_B(x)=0$ iff $x\\lt\\frac{\\mu_0+\\mu_1}2$, and",
                     ("$R(h_B)=\\frac12\\Phi\\big(\\frac{\\mu_0-\\mu_1}{2\\sigma}\\big)+\\frac12\\big[1-\\Phi\\big(\\frac{\\mu_1-\\mu_0}{2\\sigma}\\big)\\big]=\\Phi\\big(-\\frac{|\\mu_1-\\mu_0|}{2\\sigma}\\big)$.", 1)],
                    "Tutorial 3, Problem 3"),
     hint="The cut is halfway between the two mean sweetnesses. How far is each mean from the cut, in units of σ?",
     bd=[r"<strong>$\frac{\mu_0+\mu_1}2$ = the cut.</strong> Halfway, by symmetry of equal bells.",
         r"<strong>$\frac{|\mu_1-\mu_0|}{2\sigma}$ = distance to the cut.</strong> In standard units, the same for both classes.",
         r"<strong>$\Phi(-t)$ = one tail.</strong> Both tails are equal, and the halves of the prior add back to one tail."])

# ---------- 4.07 worked: uniform squares ----------
ux = lambda v: 14 + v * 24
uy = lambda v: 128 - v * 24
card(7, cat="WORKED EXAMPLE", title="Worked: Bayes Classifier for Two Uniform Squares",
     parts=[A(14, 128, 120, 128, 0.9), A(14, 128, 14, 18, 0.9),
            "".join(tick(ux(v), 128, str(v)) for v in (1, 2, 3, 4)),
            "".join(L(12, uy(v), 16, uy(v), 0.8) + N(8, uy(v) + 2.5, str(v), 6.3) for v in (1, 2, 3, 4)),
            R(ux(1), uy(3), 48, 48, "none", 1.0), R(ux(2), uy(4), 48, 48, "none", 1.0, 0, "4 2"),
            R(ux(2), uy(3), 24, 24, G3, 0.5),
            L(ux(1), uy(4), ux(4), uy(1), 0.8, "1 2"),
            N(ux(1.45), uy(1.35), "I", 7.5), N(ux(3.6), uy(3.55), "II", 7.5),
            N(ux(3.95), uy(0.65), "x + y = 5", 6.3, "end"),
            N(124, 20, "densities ¼ and ¼, priors ½", 6.2, "start"),
            N(124, 31, "overlap [2,3]²: a tie, any split", 6.2, "start"),
            N(124, 42, "is Bayes: x + y = 5 works, not unique", 6.2, "start"),
            N(124, 53, "R(hB) = ∫ min = ½ · ¼ · 1 = 1/8", 6.2, "start"),
            L(124, 62, 232, 62, 0.4),
            N(124, 74, "II on [2,5]²: density 1/9", 6.2, "start"),
            N(124, 85, "overlap: ¼ > 1/9, so class I;", 6.2, "start"),
            N(124, 96, "now unique, x + y = 5 is not Bayes", 6.2, "start"),
            N(124, 110, "calling II as I costs 10:", 6.2, "start"),
            N(124, 121, "10 · 1/9 > 1 · ¼, so class II", 6.2, "start")],
     cap="Totapuri (I) and Alphonso (II) mangoes spread uniformly over two colour-firmness squares. On the shaded "
         "overlap the densities tie, so any split there is a Bayes classifier and the risk is 1/8.",
     core=[r"<strong>Densities:</strong> class I uniform on $[1,3]^2$ and class II on $[2,4]^2$, each $\frac14$; priors $\frac12$; 0-1 loss.",
           r"<strong>Bayes:</strong> outside the overlap one class has zero density; on $[2,3]^2$ they tie, so $x+y=5$ is Bayes but not unique. $R(h_B)=\int_{[2,3]^2}\frac12\cdot\frac14=\frac18$.",
           r"<strong>Variants:</strong> with II on $[2,5]^2$ (density $\frac19$) the overlap goes to I, uniquely; if calling II as I costs 10, compare $10\cdot\frac19\gt\frac14$: the overlap goes to II."],
     math_=r"$$R(h_B)=\int\min\big(\tfrac12p(x\mid\mathrm I),\tfrac12p(x\mid\mathrm{II})\big)\,dx=\int_{[2,3]^2}\tfrac12\cdot\tfrac14\,dx=\tfrac18$$",
     conn="<strong>Two varieties on one board.</strong> Totapuri and Alphonso fill overlapping squares of colour and firmness. "
          "Where only one variety can be, there is no doubt; on the shared square it is a coin toss at best.",
     trap="Calling a Bayes classifier unique: wherever the weighted densities tie, every split is optimal. Uniqueness "
          "returns (up to measure zero) once a density or a cost breaks the tie.",
     kind="WORKED EXAMPLE",
     statement=stmt("Two uniform squares.",
                    ["Class I $\\sim\\mathrm U([1,3]^2)$, class II $\\sim\\mathrm U([2,4]^2)$, equal priors, 0-1 loss.",
                     "(a) The line $x+y=5$ is a Bayes classifier, but not unique; $R(h_B)=\\frac18$.",
                     "(b) If class II $\\sim\\mathrm U([2,5]^2)$, decide I on $[1,3]^2$ and II elsewhere;",
                     ("this classifier is unique, and $x+y=5$ is not Bayes.", 1),
                     "(c) In (b), if deciding I when the truth is II costs 10 and the reverse costs 1,",
                     ("decide II on the overlap, since $10\\cdot\\frac19\\gt\\frac14$.", 1)],
                    "Tutorial 10, Problem 1"),
     hint="On the overlap square both varieties have density ¼. What does the Bayes rule do with a tie?",
     bd=[r"<strong>$\frac14$ = one over the area.</strong> A uniform density on a $2\times2$ square.",
         r"<strong>$\frac12\cdot\frac14$ = the weighted density.</strong> Prior times density, equal on the overlap.",
         r"<strong>$10\cdot\frac19$ vs $1\cdot\frac14$ = costed comparison.</strong> Multiply each class's density by the cost of missing it."])

STORY = {
    60401: ("STORY 4 · STEP 1 · THE BEST CALL", "With the true distribution known and a 0-1 cost, call each mango by its <b>larger posterior</b>.",
            [[60305, "losses for labels"], [60302, "risk"]], [[60402, "why nothing beats it"]]),
    60402: ("STORY 4 · STEP 2 · THE FLOOR", "The Bayes rule pays the <b>smaller weighted density</b> at every colour, so its risk is the lowest possible.",
            [[60401, "the rule"]], [[60403, "other price lists"], [60805, "nearest neighbour is within 2×"]]),
    60403: ("STORY 4 · STEP 3 · PRICES", "With unequal costs, minimise the <b>conditional risk</b>, not the chance of a mistake.",
            [[60402, "0-1 optimality"]], [[60404, "two classes: a ratio test"]]),
    60404: ("STORY 4 · STEP 4 · ONE NUMBER", "For two classes everything reduces to a <b>likelihood ratio</b> against a threshold set by priors and costs.",
            [[60403, "conditional risk"]], [[60405, "Gaussian classes"], [60504, "Neyman–Pearson uses the same ratio"]]),
    60405: ("STORY 4 · STEP 5 · SHAPES", "Gaussian classes give a <b>quadratic</b> boundary, <b>linear</b> when the variances match.",
            [[60404, "the ratio"], [60204, "Gaussian MLE"]], [[60406, "how often it errs"], [60503, "the minimax cut"]]),
    60406: ("STORY 4 · STEP 6 · HOW GOOD", "For equal-variance Gaussians the Bayes error is <b>Φ(−|μ₁−μ₀|/2σ)</b>: only separation helps.",
            [[60405, "the linear cut"]], [[60407, "a worked tie"], [60505, "d′ and the ROC"]]),
    60407: ("STORY 4 · STEP 7 · WORKED", "Two uniform squares: ties make the Bayes rule <b>non-unique</b>; densities or costs break them.",
            [[60406, "Bayes error"], [60403, "costs"]], [[60501, "when the priors are unknown"]]),
}
