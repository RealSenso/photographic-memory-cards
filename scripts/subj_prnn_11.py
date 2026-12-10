"""PRNN topic 11: regularisation (Week 7 L13).
Mango stall: keep the sweetness rule's dials small so it stops chasing one crate's quirks."""
import math, random
from prnn_lib import *

T11 = 11
CARDS = []
def card(k, **kw): CARDS.append(make(T11, k, **kw))


def legend(y, items, sz=6.3):
    out = ""
    for x, d, lab in items:
        out += L(x, y, x + 12, y, 1.0, d) + N(x + 15, y + 2.5, lab, sz, "start")
    return out


Z0 = 56  # screen x of theta = 0

# ---------- 11.01 regularised ERM ----------
Rh = lambda x: 10 + 0.0042 * (x - 170) ** 2
Om = lambda x: 4 + 0.0030 * (x - Z0) ** 2
tot = lambda x: Rh(x) + Om(x)
xs = min(range(40, 220), key=tot)


def seg(fx, a, b, top=92):
    """x-range inside [a,b] where fx stays below top (cost units)"""
    r = [x for x in range(int(a), int(b) + 1) if fx(x) <= top]
    return r[0], r[-1]


card(1, cat="REGULARISATION", title="Regularised ERM: Penalise Large Parameters",
     parts=[axes(30, 112, 226, 14, "θ", "cost"),
            curve(lambda x: 112 - Rh(x), *seg(Rh, 34, 222), 0.9, "4 2"),
            curve(lambda x: 112 - Om(x), *seg(Om, 34, 222), 0.9, "1 2"),
            curve(lambda x: 112 - tot(x), *seg(tot, 34, 222), 1.1),
            tick(Z0, 112, "0"), tick(170, 112, "θ̂ (ERM)"), tick(xs, 112, "θ̂λ"),
            L(xs, 112, xs, 112 - tot(xs), 0.5, "1 2"),
            legend(127, [(30, "4 2", "R̂(θ)"), (82, "1 2", "λ Ω(θ)"), (140, None, "R̂ + λΩ")]),
            N(120, 141, "argmin R̂(θ) s.t. Ω(θ) < k  →  argmin R̂(θ) + λ Ω(θ)", 6.5)],
     cap="The crate's error (dashed) is lowest at θ̂; the penalty (dotted) is lowest "
         "at 0. Their sum (solid) settles at θ̂λ, pulled toward zero.",
     core=[r"<strong>Constrained form:</strong> $\min_\theta\frac1n\sum_iL(h_\theta(x_i),y_i)$ subject to $\Omega(\theta)\lt k$.",
           r"<strong>Lagrangian form:</strong> $\hat R_r(\theta)=\frac1n\sum_iL+\lambda\big(\Omega(\theta)-k\big)$; $\lambda\ge0$ is a hyperparameter, minimised by gradient methods.",
           r"<strong>Choices:</strong> $\Omega=\|\theta\|_2^2$ (ridge), $\|\theta\|_1$ (lasso); any method that adds bias to cut variance counts as regularisation."],
     math_=r"$$\hat R_r(\theta)=\frac1n\sum_{i=1}^nL\big(h_\theta(x_i),y_i\big)+\lambda\,\Omega(\theta),\qquad \Omega(\theta)=\|\theta\|_2^2\ \text{or}\ \|\theta\|_1$$",
     conn="<strong>Don't over-tune the sorter.</strong> Fitting the crate perfectly needs extreme dial settings. Charge a "
          "fee for big settings, and the sorter settles for slightly worse on this crate but steadier on the next.",
     trap="Thinking regularisation lowers training error: it raises it (adds bias) in exchange for lower variance; and "
          "$\\lambda=0$ is plain ERM, while $\\lambda\\to\\infty$ forces $\\theta\\to0$.",
     kind="DEFINITION",
     statement=stmt("Regularised ERM.",
                    ["Given a penalty $\\Omega(\\theta)\\ge0$ and a budget $k$, solve $\\min_\\theta\\hat R(\\theta)$ s.t. $\\Omega(\\theta)\\lt k$,",
                     "or, via the Lagrangian with multiplier $\\lambda\\ge0$,",
                     ("$\\min_\\theta\\ \\hat R_r(\\theta)=\\frac1n\\sum_iL(h_\\theta(x_i),y_i)+\\lambda\\,\\Omega(\\theta)$.", 1),
                     "Ridge: $\\Omega=\\|\\theta\\|_2^2$. Lasso: $\\Omega=\\|\\theta\\|_1$."],
                    "Week 7, Lecture 13"),
     hint="The rule fits the crate best with wild settings. What could you add to the objective to discourage that?",
     bd=[r"<strong>$\hat R(\theta)$ = fit the crate.</strong> The usual empirical risk.",
         r"<strong>$\Omega(\theta)$ = size of the dials.</strong> A norm of the parameters.",
         r"<strong>$\lambda$ = the exchange rate.</strong> How much crate error you accept per unit of parameter size."])

# ---------- 11.02 L1 vs L2 geometry ----------
def panel(cx, cy, r, l1, tx, ty):
    out = A(cx - 44, cy, cx + 46, cy, 0.7) + A(cx, cy + 44, cx, cy - 46, 0.7)
    out += N(cx + 46, cy + 9, "θ₁", 6.3, "end") + N(cx - 4, cy - 40, "θ₂", 6.3, "end")
    if l1:
        out += PG([(cx + r, cy), (cx, cy - r), (cx - r, cy), (cx, cy + r)], G2, 0.9)
    else:
        out += C(cx, cy, r, G2, 0.9)
    return out


cx1, cy = 62, 70
cx2 = 178
r = 20


def touch(ccx, ccy, ex, ey, rx, ry, rot, l1):
    """scale the ellipse (centre ex,ey) until it first touches the region; return (scale, contact point)"""
    a = math.radians(rot)
    best = None
    for i in range(720):
        t = 2 * math.pi * i / 720
        if l1:
            u, v = math.cos(t), math.sin(t)
            k = r / (abs(u) + abs(v))
            px, py = ccx + k * u, ccy + k * v
        else:
            px, py = ccx + r * math.cos(t), ccy + r * math.sin(t)
        dx, dy = px - ex, py - ey
        xr = dx * math.cos(a) + dy * math.sin(a)
        yr = -dx * math.sin(a) + dy * math.cos(a)
        sc = math.hypot(xr / rx, yr / ry)
        if best is None or sc < best[0]:
            best = (sc, px, py)
    return best


e1 = (cx1 + 30, cy - 34, 12, 6.5, -35)
e2 = (cx2 + 28, cy - 38, 13, 6, -20)
s1, p1x, p1y = touch(cx1, cy, *e1, False)
s2, p2x, p2y = touch(cx2, cy, *e2, True)
card(2, cat="REGULARISATION", title="L2 vs L1 Penalty: Why Lasso Gives Zeros",
     parts=[panel(cx1, cy, r, False, 0, 0), panel(cx2, cy, r, True, 0, 0),
            E(e1[0], e1[1], e1[2] * s1, e1[3] * s1, e1[4], "none", 0.9, "4 2"), C(e1[0], e1[1], 1.6, "#000"),
            C(p1x, p1y, 2, "#000"),
            E(e2[0], e2[1], e2[2] * s2, e2[3] * s2, e2[4], "none", 0.9, "4 2"), C(e2[0], e2[1], 1.6, "#000"),
            C(p2x, p2y, 2, "#000"),
            N(e1[0] + 4, e1[1] + 2, "θ̂", 6.5, "start"), N(e2[0] + 4, e2[1] + 2, "θ̂", 6.5, "start"),
            N(cx1, 128, "L2: ‖θ‖₂ ≤ k, a disc", 6.4), N(cx1, 139, "touches off the axes", 6.3),
            N(cx2, 128, "L1: ‖θ‖₁ ≤ k, a diamond", 6.4), N(cx2, 139, "touches at a corner: θ₁ = 0", 6.3)],
     cap="The error's level curve (dashed) grows from the ERM solution until it first touches the allowed region. A "
         "disc is touched at a generic point; a diamond is usually touched at a corner, where a coordinate is exactly zero.",
     core=[r"<strong>Ridge ($L_2$):</strong> the feasible set $\|\theta\|_2\le k$ is round; the optimum shrinks all coordinates but rarely makes any exactly zero.",
           r"<strong>Lasso ($L_1$):</strong> $\|\theta\|_1\le k$ has corners on the axes; the expanding error ellipse typically meets a corner, so some $\theta_j=0$.",
           r"<strong>Use:</strong> $L_1$ selects features (sparsity); $L_2$ spreads weight smoothly across correlated features."],
     math_=r"$$\min_\theta\hat R(\theta)\ \text{s.t.}\ \|\theta\|_2^2\le k\quad\text{vs}\quad\min_\theta\hat R(\theta)\ \text{s.t.}\ \|\theta\|_1=\sum_j|\theta_j|\le k$$",
     conn="<strong>Which measurements matter?</strong> With colour, firmness, weight and smell as inputs, an L1 budget "
          "switches the useless ones off completely; an L2 budget just turns every dial down a bit.",
     trap="Expecting ridge to give sparse weights: the disc has no corners, so the tangency is generically off the axes; "
          "only the $L_1$ (or $L_p$, $p\\le1$) ball produces exact zeros.",
     kind="PROPOSITION",
     statement=stmt("Geometry of $L_2$ and $L_1$ regularisation.",
                    ["Minimising $\\hat R(\\theta)$ over $\\{\\|\\theta\\|_2\\le k\\}$ shrinks $\\theta$ toward 0 but generically leaves all $\\theta_j\\ne0$.",
                     "Over $\\{\\|\\theta\\|_1\\le k\\}$, whose extreme points lie on the coordinate axes,",
                     ("the solution typically sits at a corner or edge, so several $\\theta_j=0$ (sparsity).", 1)],
                    "Week 7, Lecture 13"),
     hint="Grow an ellipse until it touches a disc, then a diamond. Where does the first contact happen?",
     bd=[r"<strong>$\|\theta\|_2\le k$ = disc.</strong> Smooth boundary, no preferred directions.",
         r"<strong>$\|\theta\|_1\le k$ = diamond.</strong> Corners sit on the axes.",
         r"<strong>$\theta_j=0$ at a corner = sparsity.</strong> The lasso drops features."])

# ---------- 11.03 ridge = MAP with Gaussian prior ----------
th_ml = 176
sl, sp = 18, 40
sn = 1 / math.sqrt(1 / sl ** 2 + 1 / sp ** 2)
mn = sn ** 2 * (th_ml / sl ** 2 + Z0 / sp ** 2)
card(3, cat="EQUIVALENCE", title="Ridge Regression = MAP with a Gaussian Prior",
     parts=[L(22, 108, 230, 108, 0.9),
            curve(bell(Z0, sp, 30, 108), 22, 228, 0.9, "4 2"),
            curve(bell(th_ml, sl, 30 * sp / sl, 108), 100, 228, 0.9, "1 2"),
            curve(bell(mn, sn, 30 * sp / sn, 108), 100, 228, 1.1),
            tick(Z0, 108, "0"), tick(mn, 108, "θ ridge"), tick(th_ml + 10, 108, "θ̂"),
            A(th_ml - 4, 30, mn + 4, 30, 0.8), N(th_ml + 2, 27, "shrink", 6.3, "start"),
            legend(126, [(26, "4 2", "prior N(0, I)"), (98, "1 2", "likelihood"), (162, None, "posterior")]),
            N(120, 140, "−log posterior = (1/2)Σ(yᵢ − hθ(xᵢ))² + (1/2)‖θ‖² + const", 6.5)],
     cap="A weight of the sweetness rule. The data alone (dotted) favour θ̂; a Gaussian prior centred at 0 (dashed) "
         "favours small weights. The posterior's peak (solid), the MAP, is the ridge solution, shrunk toward 0.",
     core=[r"<strong>Likelihood:</strong> $p(y\mid x,\theta)=\mathcal N(y;h_\theta(x),I)$; <strong>prior:</strong> $p(\theta)=\mathcal N(\theta;0,I)$ (scaled: $\mathcal N(0,\frac1\lambda I)$).",
           r"<strong>Log-posterior:</strong> $\log p(\theta\mid D)=-\frac12\sum_i\|y_i-h_\theta(x_i)\|^2-\frac\lambda2\|\theta\|^2+\text{const}$.",
           r"<strong>So:</strong> MAP $=\arg\min\sum_i\|y_i-h_\theta(x_i)\|^2+\lambda\|\theta\|^2$, the ridge objective; for linear $h$: $\theta=(X^\top X+\lambda I)^{-1}X^\top Y$."],
     math_=r"$$\theta_{MAP}=\arg\min_\theta\Big[\sum_{i=1}^n\|y_i-h_\theta(x_i)\|^2+\lambda\|\theta\|_2^2\Big]=(X^\top X+\lambda I)^{-1}X^\top Y\ \ (h_\theta=\theta^\top x)$$",
     conn="<strong>Expect small effects.</strong> Before seeing the crate you believe each measurement nudges sweetness only a "
          "little. Writing that belief as a bell around zero and taking the MAP gives exactly the ridge rule.",
     trap="Forgetting that the prior's width sets $\\lambda$: a prior $\\mathcal N(0,\\tau^2I)$ with noise variance "
          "$\\sigma^2$ gives $\\lambda=\\sigma^2/\\tau^2$; a vaguer prior means weaker regularisation.",
     kind="PROPOSITION",
     statement=stmt("Ridge regression as MAP.",
                    ["Let $y\\mid x,\\theta\\sim\\mathcal N(h_\\theta(x),\\sigma^2I)$ and $\\theta\\sim\\mathcal N(0,\\tau^2I)$.",
                     "Then $\\theta_{MAP}=\\arg\\min_\\theta\\sum_i\\|y_i-h_\\theta(x_i)\\|^2+\\lambda\\|\\theta\\|_2^2$ with $\\lambda=\\sigma^2/\\tau^2$,",
                     "i.e. $L_2$-regularised ERM. For $h_\\theta(x)=\\theta^\\top x$,",
                     ("$\\theta_{MAP}=(X^\\top X+\\lambda I)^{-1}X^\\top Y$.", 1)],
                    "Week 7, Lecture 13"),
     hint="Take the log of a Gaussian likelihood times a Gaussian prior centred at zero. What two terms appear?",
     bd=[r"<strong>$\sum\|y-h_\theta(x)\|^2$ = −log likelihood.</strong> Squared error from Gaussian noise.",
         r"<strong>$\lambda\|\theta\|^2$ = −log prior.</strong> A Gaussian centred at zero penalises large weights quadratically.",
         r"<strong>$(X^\top X+\lambda I)^{-1}$ = always invertible.</strong> Adding $\lambda I$ also fixes ill-conditioning."])

# ---------- 11.04 lasso = Laplace prior ----------
cx = 126
gauss = lambda x: 108 - 64 * math.exp(-0.5 * ((x - cx) / 30) ** 2)
lap = lambda x: 108 - 94 * math.exp(-abs(x - cx) / 21)
card(4, cat="EQUIVALENCE", title="Lasso = MAP with a Laplace Prior",
     parts=[L(22, 108, 230, 108, 0.9),
            curve(gauss, 24, 228, 0.9, "4 2"), curve(lap, 24, 228, 1.1, n=200),
            tick(cx, 108, "0"),
            N(cx + 6, 18, "Laplace: sharp peak at 0", 6.3, "start"),
            N(184, 72, "Gaussian", 6.3, "start"),
            N(46, 92, "heavier tails", 6.3),
            N(120, 126, "p(θⱼ) ∝ exp(−λ|θⱼ|)  ⇒  −log p(θ) = λ‖θ‖₁ + const", 6.6),
            N(120, 139, "MAP = argmin Σ(yᵢ − hθ(xᵢ))² + λ‖θ‖₁: the lasso", 6.6)],
     cap="Two priors for a weight with equal spread. The Laplace prior (solid) puts more mass right at zero and in the "
         "tails than the Gaussian (dashed); its cusp at zero is what makes MAP weights exactly zero.",
     core=[r"<strong>Prior:</strong> independent Laplace weights $p(\theta_j)=\frac\lambda2e^{-\lambda|\theta_j|}$, so $-\log p(\theta)=\lambda\|\theta\|_1+\text{const}$.",
           r"<strong>MAP:</strong> with Gaussian noise, $\theta_{MAP}=\arg\min\sum_i\|y_i-h_\theta(x_i)\|^2+\lambda'\|\theta\|_1$: the lasso.",
           r"<strong>Sparsity:</strong> the Laplace density has more mass near the mean and a cusp at 0, so many MAP coordinates are exactly 0."],
     math_=r"$$p(\theta)=\prod_j\tfrac\lambda2e^{-\lambda|\theta_j|}\ \Longrightarrow\ \theta_{MAP}=\arg\min_\theta\Big[\sum_i\|y_i-h_\theta(x_i)\|^2+\lambda'\|\theta\|_1\Big]$$",
     conn="<strong>Most measurements don't matter.</strong> If you believe most inputs (smell, stem length, sticker colour) "
          "have no effect at all, a Laplace prior says so, and the MAP switches those inputs off.",
     trap="Saying the Laplace prior is 'narrower': at equal variance it is both more peaked at 0 and heavier-tailed. "
          "The cusp (non-differentiable at 0) is what produces exact zeros.",
     kind="PROPOSITION",
     statement=stmt("Lasso as MAP.",
                    ["Let $y\\mid x,\\theta\\sim\\mathcal N(h_\\theta(x),\\sigma^2I)$ and $\\theta_j\\overset{\\text{iid}}{\\sim}\\mathrm{Laplace}(0,b)$, $p(\\theta_j)=\\frac1{2b}e^{-|\\theta_j|/b}$.",
                     "Then $\\theta_{MAP}=\\arg\\min_\\theta\\sum_i\\|y_i-h_\\theta(x_i)\\|^2+\\lambda\\|\\theta\\|_1$ with $\\lambda=2\\sigma^2/b$,",
                     ("i.e. $L_1$-regularised ERM (lasso), which induces sparsity.", 1)],
                    "Week 7, Lecture 13"),
     hint="Which prior's negative log is |θ| rather than θ²?",
     bd=[r"<strong>$e^{-\lambda|\theta_j|}$ = Laplace prior.</strong> Peaked, with a cusp at zero.",
         r"<strong>$\lambda\|\theta\|_1$ = its −log.</strong> The lasso penalty.",
         r"<strong>$\theta_j=0$ = switched-off input.</strong> The cusp makes zero a stable optimum."])

# ---------- 11.05 noise injection ----------
rnd = random.Random(21)
nx = [40, 64, 88, 112, 136, 160, 184, 208]
tr = lambda x: 86 - 0.24 * (x - 30)
ny = [tr(x) + rnd.gauss(0, 9) for x in nx]
card(5, cat="REGULARISATION", title="Noise Injection Is Regularisation",
     parts=[axes(26, 112, 226, 14, "colour x", "sweetness"),
            "".join(C(x, y, 7, "none", 0.5, "1.5 1.5") for x, y in zip(nx, ny)),
            P("M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in zip(nx, ny)), "none", 0.8, "4 2"),
            L(30, tr(30), 222, tr(222), 1.1),
            "".join(m(x, y, True, 2.4) for x, y in zip(nx, ny)),
            legend(127, [(28, "4 2", "fit to the crate"), (110, None, "fit to jittered copies")]),
            N(120, 141, "E over ε of (y − θᵀ(x + ε))² = (y − θᵀx)² + α‖θ‖²", 6.6)],
     cap="Each mango's colour reading is jittered by small random noise (dotted circles) and the rule is refitted to the "
         "noisy copies. The rule can no longer follow every reading (dashed) and comes out smoother (solid).",
     core=[r"<strong>Augment:</strong> replace each $x_i$ by $\hat x_i=x_i+\epsilon$, $\epsilon\sim\mathcal N(0,\alpha I)$, and run ERM on the noisy data $\hat D$.",
           r"<strong>Linear case:</strong> $\mathbb E_\epsilon(y-\theta^\top(x+\epsilon))^2=(y-\theta^\top x)^2+\alpha\|\theta\|^2$, since $\mathbb E\epsilon=0$, $\mathbb E\epsilon\epsilon^\top=\alpha I$.",
           r"<strong>So:</strong> ERM on $\hat D$ is (in expectation) Reg-ERM on $D$ with an $L_2$ penalty, $\lambda=\alpha$ (Bishop); for nonlinear models approximately."],
     math_=r"$$\mathbb E_{\epsilon\sim\mathcal N(0,\alpha I)}\big(y-\theta^\top(x+\epsilon)\big)^2=(y-\theta^\top x)^2+\alpha\,\|\theta\|_2^2$$",
     conn="<strong>A shaky colour meter.</strong> If the colour reading wobbles a little each time, a rule that leans hard "
          "on tiny colour differences gets punished. Training on wobbly readings forces a gentler rule.",
     trap="Thinking injected noise just 'adds error': the noise averages to zero in the fit term, and what survives is "
          "exactly a penalty $\\alpha\\|\\theta\\|^2$ on the weights.",
     kind="PROPOSITION",
     statement=stmt("Input-noise injection as $L_2$ regularisation.",
                    ["Let $\\hat x_i=x_i+\\epsilon_i$ with $\\epsilon_i\\overset{\\text{iid}}{\\sim}\\mathcal N(0,\\alpha I)$ and $h_\\theta(x)=\\theta^\\top x$.",
                     "Then $\\mathbb E_\\epsilon\\frac1n\\sum_i(y_i-\\theta^\\top\\hat x_i)^2=\\frac1n\\sum_i(y_i-\\theta^\\top x_i)^2+\\alpha\\|\\theta\\|^2$,",
                     ("so expected ERM on the noisy data is ridge on the clean data with $\\lambda=\\alpha$.", 1)],
                    "Week 7, Lecture 13"),
     hint="Expand (y − θᵀx − θᵀε)² and average over ε. Which term survives?",
     bd=[r"<strong>$x+\epsilon$ = jittered input.</strong> Gaussian noise of variance $\alpha$ per coordinate.",
         r"<strong>$\mathbb E[\theta^\top\epsilon]=0$ = cross term vanishes.</strong> The noise is centred.",
         r"<strong>$\mathbb E(\theta^\top\epsilon)^2=\alpha\|\theta\|^2$ = the penalty.</strong> Large weights amplify the noise."])

# ---------- 11.06 SGD and early stopping ----------
e_tr = lambda x: 10 + 70 * math.exp(-(x - 30) / 40)
e_va = lambda x: 24 + 60 * math.exp(-(x - 30) / 30) + 0.0014 * (x - 30) ** 2
xe = min(range(30, 222), key=e_va)
card(6, cat="OPTIMISATION", title="SGD and Early Stopping as Implicit Regularisers",
     parts=[axes(26, 112, 226, 14, "iterations t", "error"),
            curve(lambda x: 112 - e_tr(x), 30, 222, 1.0, "4 2"),
            curve(lambda x: 112 - e_va(x), 30, 222, 1.1),
            L(xe, 112, xe, 112 - e_va(xe), 0.6, "1 2"),
            N(xe, 112 - e_va(xe) - 6, "stop here", 6.5),
            legend(127, [(28, None, "held-out error"), (110, "4 2", "training error")]),
            N(120, 141, "SGD: θᵗ⁺¹ = θᵗ − β ∇R̂B(θᵗ), a random batch B of size ≪ n", 6.4)],
     cap="Training error (dashed) keeps falling with more iterations, while the error on held-out mangoes (solid) "
         "turns up once the rule starts fitting the crate's noise. Stopping at its minimum limits how far θ can travel.",
     core=[r"<strong>SGD:</strong> $\hat R_B(\theta)=\frac1B\sum_{i\in D_B}L(h_\theta(x_i),y_i)$ on a random batch, $B\ll n$; $\theta^{t+1}=\theta^t-\beta\nabla\hat R_B(\theta^t)$.",
           r"<strong>Implicit regulariser:</strong> the batch gradient is a noisy estimate of the full one; the noise acts like perturbing the data.",
           r"<strong>Early stopping:</strong> stop when the held-out error stops improving; fewer steps keep $\theta$ near its start, like a norm constraint."],
     math_=r"$$\theta^{t+1}=\theta^t-\beta\,\nabla_\theta\hat R_B(\theta^t),\qquad \hat R_B(\theta)=\frac1B\sum_{i\in D_B}L\big(h_\theta(x_i),y_i\big),\ B\ll n$$",
     conn="<strong>Tune on a handful, stop in time.</strong> Adjust the sorter using a few random mangoes at a time, and "
          "check it on mangoes you set aside. When those start getting worse, stop tuning.",
     trap="Using the training curve to decide when to stop: it only goes down. Early stopping needs a held-out set, and "
          "the stopping time then acts as the regularisation hyperparameter.",
     kind="ALGORITHM",
     statement=stmt("SGD and early stopping.",
                    ["At step $t$ draw a batch $D_B\\subset D$, $|D_B|=B\\ll n$, and set $\\theta^{t+1}=\\theta^t-\\beta\\nabla\\hat R_B(\\theta^t)$,",
                     ("where $\\hat R_B(\\theta)=\\frac1B\\sum_{i\\in D_B}L(h_\\theta(x_i),y_i)$ is an unbiased, noisy estimate of $\\hat R(\\theta)$.", 1),
                     "Early stopping: monitor the error on held-out data and return the $\\theta^t$ where it is smallest.",
                     "Both restrict the effective hypothesis class and act as regularisers."],
                    "Week 7, Lecture 13"),
     hint="Training error only goes down. What other error would tell you to stop?",
     bd=[r"<strong>$\nabla\hat R_B$ = noisy gradient.</strong> Cheap, unbiased, and the noise helps generalise.",
         r"<strong>$B\ll n$ = small batch.</strong> Many cheap steps instead of few expensive ones.",
         r"<strong>$\arg\min_t$ held-out error = early stop.</strong> The number of steps becomes a hyperparameter."])

STORY = {
    61101: ("STORY 11 · STEP 1 · A FEE FOR SIZE", "Add a penalty: <b>R̂ + λΩ(θ)</b> trades a little bias for less variance.",
            [[61005, "the U-curve"]], [[61102, "L1 vs L2"]]),
    61102: ("STORY 11 · STEP 2 · SHAPES", "A disc shrinks smoothly; a <b>diamond's corners</b> zero out coordinates.",
            [[61101, "Reg-ERM"]], [[61103, "ridge as MAP"]]),
    61103: ("STORY 11 · STEP 3 · RIDGE = MAP", "A Gaussian prior on θ turns MAP into <b>ridge regression</b>.",
            [[61102, "L2 geometry"], [60704, "MAP"]], [[61104, "the Laplace prior"]]),
    61104: ("STORY 11 · STEP 4 · LASSO = MAP", "A <b>Laplace prior</b> gives the L1 penalty and sparse weights.",
            [[61103, "ridge as MAP"]], [[61105, "noise as a regulariser"]]),
    61105: ("STORY 11 · STEP 5 · JITTER", "Training on <b>noisy inputs</b> is ridge in disguise.",
            [[61104, "explicit penalties"]], [[61106, "the optimiser regularises too"]]),
    61106: ("STORY 11 · STEP 6 · STOP IN TIME", "Batch noise and <b>early stopping</b> regularise without a penalty term.",
            [[61105, "noise injection"], [60905, "gradient descent"]], [[61201, "next: the widest margin"]]),
}
