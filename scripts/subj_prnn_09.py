"""PRNN topic 09: linear models for regression and classification (Week 6 L11, Tutorial 10).
Mango stall: sweetness from colour by least squares, ripe/raw by a sigmoid, three grades by softmax."""
import math, random
from prnn_lib import *

T9 = 9
CARDS = []
def card(k, **kw): CARDS.append(make(T9, k, **kw))


def legend(y, items):
    out = ""
    for x, d, lab in items:
        out += L(x, y, x + 12, y, 1.0, d) + N(x + 15, y + 2.5, lab, 6.3, "start")
    return out


# ---------- 9.01 OLS normal equations ----------
O, Pp, Yt = (70, 90), (150, 78), (150, 22)
card(1, cat="REGRESSION", title="Least Squares: the Normal Equations",
     parts=[PG([(24, 104), (150, 104), (214, 58), (88, 58)], G1, 0.8),
            N(48, 100, "col(X)", 6.5),
            A(O[0], O[1], Pp[0], Pp[1], 1.0), A(O[0], O[1], Yt[0], Yt[1], 1.0),
            L(Pp[0], Pp[1], Yt[0], Yt[1], 0.9, "3 2"),
            P(f"M {Pp[0]} {Pp[1] - 6} L {Pp[0] + 6} {Pp[1] - 7} L {Pp[0] + 6} {Pp[1] - 1}", "none", 0.6),
            N(Yt[0] + 5, Yt[1] + 2, "Y (sweetness readings)", 6.4, "start"),
            N(110, 94, "Xθ*", 6.5),
            N(156, 46, "residual Y − Xθ*", 6.4, "start"), N(156, 56, "⊥ every column of X", 6.4, "start"),
            N(120, 122, "min ‖Y − Xθ‖²:  ∇ = −2XᵀY + 2XᵀXθ = 0", 6.8),
            N(120, 136, "XᵀX θ = XᵀY   ⇒   θ* = (XᵀX)⁻¹ XᵀY", 6.8)],
     cap="The vector of all sweetness readings Y and the plane of everything a linear rule can predict, Xθ. Least "
         "squares drops Y straight onto the plane: the residual is perpendicular to every column of X.",
     core=[r"<strong>Model:</strong> $h_\theta(x)=\theta^\top x+\theta_0$; append a 1 to each $x$ and stack the rows $x_i^\top$ into $X\in\mathbb R^{n\times(d+1)}$.",
           r"<strong>Objective:</strong> $\|X\theta-Y\|^2=Y^\top Y+\theta^\top X^\top X\theta-2\theta^\top X^\top Y$; its gradient is $-2X^\top Y+2X^\top X\theta$.",
           r"<strong>Solution:</strong> the normal equations $X^\top X\theta=X^\top Y$, so $\theta^*=(X^\top X)^{-1}X^\top Y$ when $X^\top X$ is invertible."],
     math_=r"$$\nabla_\theta\|X\theta-Y\|^2=2X^\top X\theta-2X^\top Y=0\quad\Longrightarrow\quad \theta^*=(X^\top X)^{-1}X^\top Y$$",
     conn="<strong>Sweetness from colour.</strong> Each row of X is one mango's colour readings plus a 1, and Y lists "
          "their sweetness. The best straight-line rule is the one whose predictions leave errors unrelated to colour.",
     trap="Writing $\\theta^*=(XX^\\top)^{-1}XY$: with rows $x_i^\\top$, $X$ is $n\\times d$, so $X^\\top X$ is the small "
          "$d\\times d$ matrix; and invertibility needs $n\\ge d$ and independent columns.",
     kind="THEOREM",
     statement=stmt("Ordinary least squares.",
                    ["Let $X\\in\\mathbb R^{n\\times d}$ have rows $x_i^\\top$ (with a constant 1 appended) and $Y\\in\\mathbb R^n$.",
                     "The minimiser of $\\hat R(\\theta)=\\|X\\theta-Y\\|^2$ satisfies the normal equations",
                     ("$X^\\top X\\theta=X^\\top Y$,", 1),
                     "and if $X^\\top X$ is invertible, $\\theta^*=(X^\\top X)^{-1}X^\\top Y$."],
                    "Week 6, Lecture 11; Tutorial 10"),
     hint="Set the gradient of the squared error to zero. Which matrix do you have to invert?",
     bd=[r"<strong>$X\theta$ = every prediction at once.</strong> A point on the plane spanned by the columns of $X$.",
         r"<strong>$X^\top(Y-X\theta)=0$ = residual ⊥ columns.</strong> The normal equations, read geometrically.",
         r"<strong>$(X^\top X)^{-1}X^\top$ = the solver.</strong> Maps the readings to the best coefficients."])

# ---------- 9.02 feature maps ----------
rnd = random.Random(3)
qx = [36, 52, 68, 84, 100, 116, 132, 148, 164, 180, 196, 212]
qs = lambda x: 40 + 0.0075 * (x - 125) ** 2
qy = [qs(x) + rnd.gauss(0, 4) for x in qx]
mx_, my_ = sum(qx) / len(qx), sum(qy) / len(qy)
b1 = sum((x - mx_) * (y - my_) for x, y in zip(qx, qy)) / sum((x - mx_) ** 2 for x in qx)
lin = lambda x: my_ + b1 * (x - mx_)
card(2, cat="FEATURES", title="Feature Maps: Linear in θ, Not in x",
     parts=[axes(26, 112, 226, 14, "days since harvest x", "sweetness"),
            "".join(m(x, y, True, 2.4) for x, y in zip(qx, qy)),
            L(30, lin(30), 222, lin(222), 0.9, "4 2"),
            curve(qs, 30, 222, 1.1),
            legend(127, [(30, None, "φ(x) = [1, x, x²]"), (130, "4 2", "φ(x) = [1, x]")]),
            N(120, 141, "h(x) = θᵀφ(x): still linear in θ, so θ* = (ΦᵀΦ)⁻¹ ΦᵀY", 6.6)],
     cap="Sweetness rises then falls after harvest (higher = sweeter is drawn upward). A straight line (dashed) cannot "
         "follow it. With the features [1, x, x²] the same least-squares formula fits the curve (solid).",
     core=[r"<strong>Feature map:</strong> a fixed, user-chosen $\varphi:\mathbb R^d\to\mathbb R^{\hat d}$; e.g. $\varphi(x)=[1,x,x^2]$ (quadratic regression), or Fourier terms.",
           r"<strong>Model:</strong> $h_\theta(x)=\theta^\top\varphi(x)$ is nonlinear in $x$ but linear in $\theta$ (a generalised linear model).",
           r"<strong>Fit:</strong> transform $D\to\hat D=\{(\varphi(x_i),y_i)\}$ and reuse OLS with $\Phi$ (rows $\varphi(x_i)^\top$): $\hat\theta^*=(\Phi^\top\Phi)^{-1}\Phi^\top Y$."],
     math_=r"$$h_\theta(x)=\theta^\top\varphi(x),\qquad \hat\theta^*=(\Phi^\top\Phi)^{-1}\Phi^\top Y,\quad \Phi=\begin{bmatrix}\varphi(x_1)^\top\\ \vdots\\ \varphi(x_n)^\top\end{bmatrix}$$",
     conn="<strong>Sweetness over the days.</strong> A mango gets sweeter for a few days after harvest, then goes past it. "
          "Feed the rule both the day and the day squared and a plain linear fit traces the rise and fall.",
     trap="Calling a quadratic fit 'non-linear regression': it is linear in the parameters, which is all OLS needs. The "
          "nonlinearity sits in the fixed map $\\varphi$, not in how $\\theta$ enters.",
     kind="DEFINITION",
     statement=stmt("Linear model with a feature map.",
                    ["Let $\\varphi:\\mathbb R^d\\to\\mathbb R^{\\hat d}$ be fixed and $h_\\theta(x)=\\theta^\\top\\varphi(x)$.",
                     "With $\\Phi\\in\\mathbb R^{n\\times\\hat d}$ having rows $\\varphi(x_i)^\\top$, ERM with squared loss gives",
                     ("$\\hat\\theta^*=(\\Phi^\\top\\Phi)^{-1}\\Phi^\\top Y$.", 1),
                     "Example: $\\varphi(x)=[1,x,x^2]$ gives quadratic regression."],
                    "Week 6, Lecture 11"),
     hint="Sweetness goes up then down with days since harvest. What extra column would let a linear fit bend?",
     bd=[r"<strong>$\varphi(x)$ = new columns.</strong> Computed from $x$ once, before fitting.",
         r"<strong>$\theta^\top\varphi(x)$ = linear in $\theta$.</strong> So the least-squares algebra is unchanged.",
         r"<strong>$\Phi$ = the design matrix of features.</strong> It replaces $X$ in the normal equations."])

# ---------- 9.03 logistic / sigmoid ----------
sg = lambda x: 1 / (1 + math.exp(-(x - 128) / 14))
sy = lambda x: 106 - 76 * sg(x)
ripe_x = [112, 130, 146, 160, 172, 186, 200, 214]
raw_x = [40, 54, 66, 80, 94, 108, 120, 138]
card(3, cat="CLASSIFIER", title="Logistic Regression: Squash with a Sigmoid",
     parts=[axes(26, 110, 226, 14),
            L(26, 30, 226, 30, 0.4, "1 3"),
            "".join(m(x, 106, False, 2.5) for x in raw_x), "".join(m(x, 30, True, 2.5) for x in ripe_x),
            curve(sy, 30, 222, 1.1),
            L(26, 68, 222, 68, 0.6, "4 2"), L(128, 68, 128, 110, 0.6, "1 2"),
            N(20, 32.5, "1", 6.5), N(20, 70.5, "τ", 6.8),
            N(222, 22, "σ(θᵀx + θ₀)", 6.5, "end"),
            N(76, 121, "decide raw", 6.5), N(176, 121, "decide ripe", 6.5),
            N(126, 137, "σ(z) = 1 / (1 + e⁻ᶻ) ∈ (0, 1),   h(x) = 1 iff σ(θᵀx + θ₀) > τ", 6.6)],
     cap="Raw mangoes (white, at 0) and ripe ones (grey, at 1) along the colour score. A straight line θᵀx has the "
         "wrong range; the sigmoid squashes it into (0, 1), and thresholding at τ gives the call.",
     core=[r"<strong>Range problem:</strong> for $y\in\{0,1\}$, $\theta^\top x$ takes any real value; squash it with $\sigma(z)=\frac1{1+e^{-z}}\in(0,1)$.",
           r"<strong>Model:</strong> $h_\theta(x)=\sigma(\theta^\top x)$, read as $p(y=1\mid x)$; decide $1$ if $h_\theta(x)\gt\tau$.",
           r"<strong>Boundary:</strong> $\sigma(\theta^\top x)=\tau$ is the hyperplane $\theta^\top x=\log\frac\tau{1-\tau}$, so the classifier is still linear."],
     math_=r"$$h_\theta(x)=\sigma(\theta^\top x)=\frac1{1+e^{-\theta^\top x}},\qquad \hat y=\begin{cases}1&h_\theta(x)\gt\tau\\0&\text{otherwise}\end{cases}$$",
     conn="<strong>From colour to a ripe chance.</strong> A colour score alone can be any number. Squeeze it through the "
          "S-curve and it becomes a chance between 0 and 1; sell the mango as ripe once that chance clears τ.",
     trap="Calling logistic regression a nonlinear classifier: the sigmoid is monotone, so $\\sigma(\\theta^\\top x)\\gt\\tau$ "
          "is the same as $\\theta^\\top x\\gt\\text{const}$, a linear boundary.",
     kind="DEFINITION",
     statement=stmt("Logistic regression (two classes).",
                    ["Let $\\sigma(z)=\\frac1{1+e^{-z}}$ and $h_\\theta(x)=\\sigma(\\theta^\\top x)\\in(0,1)$, with $x$ augmented by a 1.",
                     "The classifier is $\\hat y=1$ if $h_\\theta(x)\\gt\\tau$ and $\\hat y=0$ otherwise;",
                     ("its boundary $\\theta^\\top x=\\log\\frac{\\tau}{1-\\tau}$ is a hyperplane.", 1)],
                    "Week 6, Lecture 11"),
     hint="A colour score can be −5 or 40. How do you turn it into a chance of ripe between 0 and 1?",
     bd=[r"<strong>$\theta^\top x$ = a score.</strong> Any real number, larger for riper-looking mangoes.",
         r"<strong>$\sigma(\cdot)$ = squash.</strong> Maps the score into $(0,1)$, read as a probability.",
         r"<strong>$\gt\tau$ = the call.</strong> One threshold on the chance, one hyperplane in $x$."])

# ---------- 9.04 softmax and CCE ----------
sc = [1.0, 2.0, 0.1]
ex = [math.exp(v) for v in sc]
pr = [e / sum(ex) for e in ex]
names = ["raw", "ripe", "overripe"]
card(4, cat="CLASSIFIER", title="Softmax Regression and Categorical Cross-Entropy",
     parts=[N(64, 18, "scores Θx", 6.6), N(174, 18, "probabilities", 6.6),
            L(20, 92, 108, 92, 0.9), L(130, 92, 222, 92, 0.9),
            "".join(R(28 + 28 * i, 92 - 20 * v, 16, 20 * v, G2, 0.9) + N(36 + 28 * i, 92 - 20 * v - 4, f"{v:.1f}", 6.3)
                    + N(36 + 28 * i, 102, names[i], 5.8) for i, v in enumerate(sc)),
            "".join(R(138 + 28 * i, 92 - 60 * p, 16, 60 * p, RIPE if i == 1 else G1, 0.9)
                    + N(146 + 28 * i, 92 - 60 * p - 4, f"{p:.2f}", 6.3) + N(146 + 28 * i, 102, names[i], 5.8)
                    for i, p in enumerate(pr)),
            A(108, 60, 128, 60, 0.9), N(118, 54, "softmax", 6.3),
            N(120, 120, "softmax(v)ⱼ = exp(vⱼ) / Σᵢ exp(vᵢ):  positive, sums to 1", 6.6),
            N(120, 134, "CCE: L = −Σₖ yᵏ log hθ(x)ᵏ = −log 0.66 ≈ 0.42 for a ripe mango", 6.6)],
     cap="Three grade scores for one mango (left) become three chances that sum to one (right). If the mango is in fact "
         "ripe, the cross-entropy loss is minus the log of the ripe chance.",
     core=[r"<strong>Softmax:</strong> $\mathrm{softmax}(v)_j=\frac{e^{v_j}}{\sum_ie^{v_i}}$ maps $\mathbb R^k$ to probability vectors; $h_\theta(x)=\mathrm{softmax}(\Theta x)$, $\Theta\in\mathbb R^{k\times d}$.",
           r"<strong>Loss:</strong> categorical cross-entropy $L=-\sum_ky^k\log h_\theta(x)^k$ with one-hot $y$: the NLL of a categorical $p(y\mid x)$.",
           r"<strong>Fitting:</strong> ERM with CCE (or $\|\mathrm{softmax}(\Theta x)-y\|^2$) has no closed form; use gradient descent."],
     math_=r"$$h_\theta(x)=\mathrm{softmax}(\Theta x),\quad \mathrm{softmax}(v)_j=\frac{e^{v_j}}{\sum_{i=1}^ke^{v_i}},\quad L=-\sum_{k}y^k\log h_\theta(x)^k$$",
     conn="<strong>Raw, ripe or overripe.</strong> The sorter gives each grade a score. Softmax turns the scores into "
          "chances; the loss only looks at the chance it gave the grade the mango really has.",
     trap="Feeding the scores $\\Theta x$ straight into the log: CCE needs probabilities, so apply softmax first; and "
          "adding a constant to every score leaves the softmax unchanged.",
     kind="DEFINITION",
     statement=stmt("Softmax regression with categorical cross-entropy.",
                    ["For $k$ classes let $h_\\theta(x)=\\mathrm{softmax}(\\Theta x)$, $\\Theta\\in\\mathbb R^{k\\times d}$, $\\mathrm{softmax}(v)_j=e^{v_j}/\\sum_ie^{v_i}$.",
                     "With one-hot labels $y$, the CCE loss is $L(h_\\theta(x),y)=-\\sum_ky^k\\log h_\\theta(x)^k$,",
                     ("the negative log-likelihood of $p(y\\mid x)=\\prod_k\\big(h_\\theta(x)^k\\big)^{y^k}$.", 1),
                     "ERM with this loss has no closed form and is solved by gradient descent."],
                    "Week 6, Lecture 11"),
     hint="Three grade scores, possibly negative. How do you make them three chances, and how do you charge a wrong one?",
     bd=[r"<strong>$e^{v_j}$ = make positive.</strong> Larger scores get exponentially more weight.",
         r"<strong>$/\sum_ie^{v_i}$ = normalise.</strong> The chances sum to one.",
         r"<strong>$-\log h_\theta(x)^k$ = charge the true grade.</strong> Zero only if that grade got probability 1."])

# ---------- 9.05 gradient descent ----------
bowl = lambda x: 104 - 0.0058 * (x - 150) ** 2
steps = [50, 90, 118, 134]
d0 = -2 * 0.0058 * (steps[0] - 150)
card(5, cat="ALGORITHM", title="Gradient Descent",
     parts=[axes(26, 112, 226, 14, "θ", "R̂(θ)"),
            curve(bowl, 30, 224, 1.1),
            L(steps[0] - 18, bowl(steps[0]) - 18 * d0, steps[0] + 18, bowl(steps[0]) + 18 * d0, 0.7, "4 2"),
            "".join(C(x, bowl(x), 2, "#000") + L(x, bowl(x), x, 112, 0.4, "1 2") for x in steps),
            "".join(A(a + 3, bowl(a) + 4, b - 3, bowl(b) + 4, 0.8) for a, b in zip(steps, steps[1:])),
            tick(steps[0], 112, "θ⁰"), tick(steps[1], 112, "θ¹"), tick(steps[2], 112, "θ²"), tick(150, 112, "θ*"),
            N(62, 40, "slope ∇R̂(θ⁰)", 6.3, "start"),
            N(120, 129, "θᵗ⁺¹ = θᵗ − α ∇R̂(θᵗ)    (α: step size)", 6.8),
            N(120, 140, "Taylor: R̂(θ − α∇R̂) ≈ R̂(θ) − α‖∇R̂‖² for small α", 6.4)],
     cap="The empirical risk as a function of one parameter. Each step moves against the slope, by the step size times "
         "the gradient; steps shrink as the slope flattens near the minimum θ*.",
     core=[r"<strong>Update:</strong> $\theta^{t+1}=\theta^t-\alpha\nabla_\theta\hat R(\theta^t)$, with step size (learning rate) $\alpha\gt0$.",
           r"<strong>Why it descends:</strong> first-order Taylor, $\hat R(\theta-\alpha g)\approx\hat R(\theta)-\alpha\|g\|^2$, a decrease for small $\alpha$ when $g\ne0$.",
           r"<strong>Use:</strong> for any differentiable ERM without a closed form (logistic, softmax, neural networks)."],
     math_=r"$$\theta^{t+1}=\theta^t-\alpha\,\nabla_\theta\hat R(\theta^t),\qquad \hat R(\theta^t-\alpha g)\approx\hat R(\theta^t)-\alpha\|g\|^2,\ g=\nabla\hat R(\theta^t)$$",
     conn="<strong>Tuning the sorter by feel.</strong> Nudge each setting of the ripe/raw sorter a little in whichever "
          "direction reduces the mistakes on the crate, and repeat; big nudges when far off, small ones near the best.",
     trap="Choosing $\\alpha$ too large: the Taylor argument only holds for small steps; a large $\\alpha$ overshoots and "
          "can make $\\hat R$ oscillate or diverge.",
     kind="ALGORITHM",
     statement=stmt("Gradient descent.",
                    ["Given a differentiable $\\hat R(\\theta)$, a step size $\\alpha\\gt0$ and $\\theta^0$, iterate",
                     ("$\\theta^{t+1}=\\theta^t-\\alpha\\nabla_\\theta\\hat R(\\theta^t)$.", 1),
                     "By Taylor, $\\hat R(\\theta^{t+1})=\\hat R(\\theta^t)-\\alpha\\|\\nabla\\hat R(\\theta^t)\\|^2+O(\\alpha^2)$,",
                     ("so $\\hat R$ decreases for small enough $\\alpha$ unless $\\nabla\\hat R(\\theta^t)=0$.", 1)],
                    "Week 6, Lecture 11"),
     hint="No formula for the best setting. Which direction should you nudge it, and by how much?",
     bd=[r"<strong>$\nabla_\theta\hat R$ = uphill direction.</strong> Step the other way.",
         r"<strong>$\alpha$ = step size.</strong> Small enough to trust the local slope, large enough to make progress.",
         r"<strong>$-\alpha\|g\|^2$ = guaranteed drop.</strong> The first-order change is always negative."])

# ---------- 9.06 worked OLS ----------
wx = lambda v: 30 + v * 30
wy = lambda v: 110 - v * 14
pts = [(1, 2), (2, 3), (3, 5)]
fit = lambda v: 1 / 3 + 1.5 * v
card(6, cat="WORKED EXAMPLE", title="Worked: Least Squares on Three Mangoes",
     parts=[axes(26, 110, 140, 16, None, "sweetness y"),
            L(wx(0.5), wy(fit(0.5)), wx(3.5), wy(fit(3.5)), 1.1),
            "".join(L(wx(a), wy(b), wx(a), wy(fit(a)), 0.6, "2 1.5") + m(wx(a), wy(b), True, 2.8) for a, b in pts),
            "".join(tick(wx(v), 110, str(v)) for v in (1, 2, 3)),
            N(150, 22, "rows (1, xᵢ); Y = (2, 3, 5)", 6.3, "start"),
            N(150, 36, "XᵀX = [3  6; 6  14]", 6.3, "start"),
            N(150, 48, "XᵀY = (10, 23)", 6.3, "start"),
            N(150, 60, "det XᵀX = 42 − 36 = 6", 6.3, "start"),
            N(150, 74, "θ* = (1/6)[14 −6; −6 3](10, 23)", 6.3, "start"),
            N(150, 86, "    = (1/3, 3/2)", 6.3, "start"),
            N(150, 100, "ŷ = 1/3 + 1.5 x", 6.6, "start"),
            N(120, 127, "residuals 1/6, −1/3, 1/6: they sum to 0", 6.6),
            N(120, 139, "(the residual is ⊥ the column of ones)", 6.4)],
     cap="Three mangoes with colour 1, 2, 3 and sweetness 2, 3, 5. Solving the 2 × 2 normal equations gives the line "
         "ŷ = 1/3 + 1.5x; its residuals (dashed) sum to zero, as orthogonality to the constant column requires.",
     core=[r"<strong>Set up:</strong> $X=\begin{bmatrix}1&1\\1&2\\1&3\end{bmatrix}$, $Y=(2,3,5)^\top$, so $X^\top X=\begin{bmatrix}3&6\\6&14\end{bmatrix}$, $X^\top Y=(10,23)^\top$.",
           r"<strong>Invert:</strong> $\det=6$, $(X^\top X)^{-1}=\frac16\begin{bmatrix}14&-6\\-6&3\end{bmatrix}$, so $\theta^*=\frac16(2,9)^\top=(\frac13,\frac32)^\top$.",
           r"<strong>Check:</strong> predictions $\frac{11}6,\frac{20}6,\frac{29}6$; residuals $\frac16,-\frac13,\frac16$ sum to $0$ and are orthogonal to $(1,2,3)$."],
     math_=r"$$\theta^*=\begin{bmatrix}3&6\\6&14\end{bmatrix}^{-1}\begin{bmatrix}10\\23\end{bmatrix}=\frac16\begin{bmatrix}14&-6\\-6&3\end{bmatrix}\begin{bmatrix}10\\23\end{bmatrix}=\begin{bmatrix}1/3\\3/2\end{bmatrix}$$",
     conn="<strong>Three mangoes, one line.</strong> Colour scores 1, 2, 3; sweetness 2, 3, 5. The best line says each "
          "colour step adds 1.5 sweetness, starting from 1/3, and its misses balance out exactly.",
     trap="Dropping the column of ones: without it the line is forced through the origin and the residuals no longer "
          "sum to zero. Always augment $x$ with 1 for the intercept.",
     kind="WORKED EXAMPLE",
     statement=stmt("OLS on three points.",
                    ["Data $(x_i,y_i)=(1,2),(2,3),(3,5)$, model $\\hat y=\\theta_0+\\theta_1x$.",
                     "Then $X^\\top X=\\begin{bmatrix}3&6\\\\6&14\\end{bmatrix}$, $X^\\top Y=\\begin{bmatrix}10\\\\23\\end{bmatrix}$, and",
                     ("$\\theta^*=(X^\\top X)^{-1}X^\\top Y=(\\tfrac13,\\tfrac32)^\\top$.", 1),
                     "The residuals $\\frac16,-\\frac13,\\frac16$ satisfy $X^\\top(Y-X\\theta^*)=0$."],
                    "Tutorial 10 (normal equations); illustrative data"),
     hint="Build XᵀX and XᵀY from the three rows (1, xᵢ), invert the 2 × 2 matrix, multiply.",
     bd=[r"<strong>$X^\top X=\begin{bmatrix}n&\sum x\\\sum x&\sum x^2\end{bmatrix}$ = counts and sums.</strong> Here $3,6,14$.",
         r"<strong>$X^\top Y=(\sum y,\sum xy)$ = data sums.</strong> Here $10$ and $23$.",
         r"<strong>$X^\top(Y-X\theta^*)=0$ = the check.</strong> Residuals sum to zero and are uncorrelated with $x$."])

STORY = {
    60901: ("STORY 9 · STEP 1 · LEAST SQUARES", "For a linear rule, squared-loss ERM is solved by the <b>normal equations</b> θ* = (XᵀX)⁻¹XᵀY.",
            [[60303, "least squares = MLE"], [60805, "non-parametric so far"]], [[60902, "bend it with features"]]),
    60902: ("STORY 9 · STEP 2 · FEATURES", "A fixed <b>feature map φ</b> makes the fit nonlinear in x but still linear in θ.",
            [[60901, "OLS"]], [[60903, "classification"], [61301, "features via kernels"]]),
    60903: ("STORY 9 · STEP 3 · SIGMOID", "For labels, squash θᵀx with a <b>sigmoid</b> and threshold: a linear boundary.",
            [[60902, "linear in θ"]], [[60904, "more than two classes"]]),
    60904: ("STORY 9 · STEP 4 · SOFTMAX", "<b>Softmax</b> gives k chances; <b>cross-entropy</b> charges the true class.",
            [[60903, "two classes"], [60305, "CE = categorical NLL"]], [[60905, "no closed form: descend"]]),
    60905: ("STORY 9 · STEP 5 · DESCEND", "Without a closed form, step against the gradient: <b>θ ← θ − α∇R̂</b>.",
            [[60904, "softmax ERM"]], [[60906, "a worked OLS"], [61801, "stochastic and adaptive steps"]]),
    60906: ("STORY 9 · STEP 6 · WORKED", "Three mangoes: θ* = (1/3, 3/2), residuals <b>orthogonal</b> to the columns.",
            [[60901, "normal equations"]], [[61001, "next: does it generalise?"]]),
}
