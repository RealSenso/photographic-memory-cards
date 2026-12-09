"""ML topic 08 (lecture note 8): linear regression, its MLE (ordinary least squares), the closed form,
and MAP with a Gaussian prior (ridge regression). Mango picture: predict sweetness (°Brix) from yellowness."""
from ml_lib import *

TOPIC = 8

XS = [40, 58, 72, 90, 104, 122, 138, 152, 170, 188, 204]
NOISE = [6, -8, 3, 10, -5, -9, 7, -3, 9, -6, 2]
line = lambda x: 104 - (x - 30) * 0.42
PTS = [(x, line(x) + e) for x, e in zip(XS, NOISE)]

def g(x, mu, s): return math.exp(-0.5 * ((x - mu) / s) ** 2)

def d1():
    out = ax(24, 118, 226, 16) + L(30, line(30), 220, line(220), 1)
    for x0 in (70, 150):
        y0 = line(x0)
        out += curve(lambda y, x0=x0, y0=y0: 0, 0, 0) if False else ""
        out += poly([(x0 + 18 * g(y, y0, 9), y) for y in [y0 - 26 + i for i in range(53)]], 0.8) + L(x0, y0 - 26, x0, y0 + 26, 0.4, "2 2")
    out += "".join(C(x, y, 1.8, "#000") for x, y in PTS)
    return (out + N(222, 128, "yellowness x", 6.3, "end") + N(30, 24, "sweetness y (°Brix)", 6.3, "start")
            + N(200, 30, "wᵀx", 6.5) + N(92, 50, "N(wᵀx, σ²)", 6.3, "start")
            + N(120, 140, "yᵢ = wᵀxᵢ + εᵢ, εᵢ ∼ N(0, σ²)", 6.5))

def d2():
    out = ax(24, 118, 226, 16) + L(30, line(30), 220, line(220), 1)
    for x, y in PTS:
        out += L(x, y, x, line(x), 0.7, "2 1.5") + C(x, y, 1.8, "#000")
    return (out + N(222, 128, "yellowness x", 6.3, "end") + N(30, 24, "°Brix", 6.3, "start")
            + N(150, 32, "minimise ∑ᵢ (xᵢᵀw − yᵢ)²", 6.5) + N(120, 140, "Gaussian noise ⇒ MLE = least squares", 6.5))

def d3():
    return (R(26, 30, 50, 34, LIGHT, 0.9) + N(51, 50, "X X ᵀ", 7) + N(51, 74, "d × d", 6)
            + N(88, 50, "w =", 7) + R(96, 30, 50, 34, MID, 0.9) + N(121, 50, "(X Xᵀ)⁻¹", 7) + R(154, 30, 30, 34, LIGHT, 0.9) + N(169, 50, "X", 7)
            + R(190, 42, 34, 10, LIGHT, 0.9) + N(207, 50, "yᵀ", 6.5)
            + N(150, 22, "w = (X Xᵀ)⁻¹ X yᵀ", 7)
            + N(120, 92, "X = [x₁, …, xₙ] is d × n (one column per mango)", 6.3)
            + N(120, 104, "y = [y₁, …, yₙ] the measured °Brix", 6.3)
            + N(120, 124, "from ∇ = 2(X Xᵀ w − X yᵀ) = 0: the normal equations", 6.3))

def d4():
    out = ax(24, 118, 226, 16)
    out += curve(lambda x: 112 - 70 * g(x, 125, 14), 30, 220) + curve(lambda x: 112 - 50 * g(x, 90, 22), 30, 220, d="4 2")
    out += L(125, 112, 125, 40, 0.5, "2 2") + L(90, 112, 90, 60, 0.5, "2 2")
    return (out + N(26, 22, "belief about w", 6.3, "start") + N(140, 40, "MLE (no prior)", 6.3, "start") + N(30, 54, "prior N(0, τ²)", 6.3, "start")
            + C(104, 112, 2, "#000") + N(104, 126, "MAP: pulled toward 0", 6.3) + N(220, 126, "w", 6.3, "end")
            + N(120, 140, "min ∑ (xᵢᵀw − yᵢ)² + λ‖w‖², λ = σ²/τ²", 6.5))

def d5():
    rows = [("OLS", "∑ (xᵢᵀw − yᵢ)²", "w = (X Xᵀ)⁻¹ X yᵀ", "MLE, no regularizer"),
            ("Ridge", "∑ (xᵢᵀw − yᵢ)² + λ‖w‖²", "w = (X Xᵀ + λI)⁻¹ X yᵀ", "MAP, Gaussian prior")]
    out = ""
    for i, (a, b, c, d) in enumerate(rows):
        y = 36 + 40 * i
        out += R(18, y - 14, 204, 34, LIGHT if i == 0 else MID, 0.8, 3) + N(26, y, a, 7, "start") + N(70, y - 2, b, 6.5, "start") + N(70, y + 9, c, 6.5, "start") + N(214, y + 16, d, 5.8, "end")
    return out + N(120, 120, "λ I makes X Xᵀ + λI invertible even when d > n", 6.5) + N(120, 134, "both solvable by GD or Newton (one Newton step)", 6.3)

CARDS = {
1: dict(cat="MODEL", title="Linear Regression: Sweetness from a Straight Line", d=d1, kind="DEFINITION",
  stmt=st("Linear regression model.", [
      "Data assumption: $y_i\\in\\mathbb R$.",
      "Model assumption: $y_i=\\mathbf w^\\top\\mathbf x_i+\\epsilon_i$ with $\\epsilon_i\\sim\\mathcal N(0,\\sigma^2)$ i.i.d.",
      "Equivalently $y_i\\mid\\mathbf x_i\\sim\\mathcal N(\\mathbf w^\\top\\mathbf x_i,\\sigma^2)$:",
      "> $P(y_i\\mid\\mathbf x_i,\\mathbf w)=\\frac1{\\sqrt{2\\pi\\sigma^2}}e^{-\\frac{(\\mathbf x_i^\\top\\mathbf w-y_i)^2}{2\\sigma^2}}$.",
      "A bias is added through a constant feature, as for the Perceptron."], "CS 4780 lecture 8; Bishop PRML ch. 3"),
  hint="Yellower mangoes tend to be sweeter, but not exactly. How do you model “a line plus some scatter”?",
  bd=["<strong>$\\mathbf w^\\top\\mathbf x_i$ = the line.</strong> The expected °Brix for a mango with features $\\mathbf x_i$.",
      "<strong>$\\epsilon_i\\sim\\mathcal N(0,\\sigma^2)$ = the scatter.</strong> Two equally yellow mangoes still differ in sweetness.",
      "<strong>$\\mathcal N(\\mathbf w^\\top\\mathbf x_i,\\sigma^2)$ = a bell curve around the line.</strong> The task is to estimate the slope $\\mathbf w$."],
  conn="<strong>Brix from yellowness.</strong> You measure the sweetness of each tasted mango with a refractometer. The yellower ones are sweeter on average, but each one scatters around that trend like a bell curve centred on the line.",
  cap="Tasted mangoes (dots) scatter around the line wᵀx. At each yellowness the measured °Brix follows a bell curve N(wᵀx, σ²): yᵢ = wᵀxᵢ + εᵢ.",
  core=["<strong>Regression:</strong> labels are real numbers.",
        "<strong>Gaussian noise</strong> around a linear trend through the origin (bias via a constant feature).",
        "<strong>Estimate $\\mathbf w$</strong> by MLE (OLS) or MAP (ridge)."],
  math="$$y_i=\\mathbf w^\\top\\mathbf x_i+\\epsilon_i,\\quad \\epsilon_i\\sim\\mathcal N(0,\\sigma^2)\\ \\Rightarrow\\ y_i|\\mathbf x_i\\sim\\mathcal N(\\mathbf w^\\top\\mathbf x_i,\\sigma^2)$$",
  trap="“Linear” means linear in $\\mathbf w$; features such as $x^2$ are allowed. The noise model is on $y$ given $\\mathbf x$, not on $\\mathbf x$."),
2: dict(cat="DERIVATION", title="MLE = Ordinary Least Squares", d=d2, kind="PROPOSITION",
  stmt=st("MLE for linear regression.", [
      "$\\hat{\\mathbf w}=\\operatorname{argmax}_{\\mathbf w}\\prod_iP(y_i,\\mathbf x_i\\mid\\mathbf w)=\\operatorname{argmax}_{\\mathbf w}\\prod_iP(y_i\\mid\\mathbf x_i,\\mathbf w)P(\\mathbf x_i)$",
      "> $=\\operatorname{argmax}_{\\mathbf w}\\sum_i\\big[\\log\\frac1{\\sqrt{2\\pi\\sigma^2}}-\\frac{(\\mathbf x_i^\\top\\mathbf w-y_i)^2}{2\\sigma^2}\\big]$",
      "> $=\\operatorname{argmin}_{\\mathbf w}\\frac1n\\sum_{i=1}^n(\\mathbf x_i^\\top\\mathbf w-y_i)^2$.",
      "This squared loss defines ordinary least squares (OLS)."], "CS 4780 lecture 8"),
  hint="Under the bell-curve scatter, which line makes your measured °Brix values most likely?",
  bd=["<strong>$P(\\mathbf x_i)$ dropped = $\\mathbf x$ does not depend on $\\mathbf w$.</strong> Only $P(y_i|\\mathbf x_i,\\mathbf w)$ is modelled.",
      "<strong>$\\log e^{-z}=-z$ = the Gaussian becomes a square.</strong> Constants drop out.",
      "<strong>$\\frac1n\\sum(\\mathbf x_i^\\top\\mathbf w-y_i)^2$ = the squared loss.</strong> Average squared vertical miss."],
  conn="<strong>The line with the smallest squared misses.</strong> For each mango, measure how far the line's °Brix guess is from the refractometer reading, square it, and add up. The most likely line under Gaussian scatter is the one with the smallest total.",
  cap="Each tasted mango's vertical miss (dashed) from the line. Minimising ∑(xᵢᵀw − yᵢ)² gives the MLE under Gaussian noise: ordinary least squares.",
  core=["<strong>Chain of steps:</strong> independence, chain rule, drop $P(\\mathbf x_i)$, take logs, drop constants.",
        "<strong>OLS:</strong> convex quadratic in $\\mathbf w$.",
        "<strong>Solve</strong> by gradient descent or by Newton (one step: the closed form)."],
  math="$$\\hat{\\mathbf w}_{MLE}=\\operatorname*{argmin}_{\\mathbf w}\\frac1n\\sum_{i=1}^n(\\mathbf x_i^\\top\\mathbf w-y_i)^2$$",
  trap="The squared loss is the MLE only under Gaussian noise; Laplace noise gives the absolute loss instead."),
3: dict(cat="CLOSED FORM", title="The Closed Form w = (XXᵀ)⁻¹Xyᵀ", d=d3, kind="PROPOSITION",
  stmt=st("Closed-form OLS solution.", [
      "Let $X=[\\mathbf x_1,\\ldots,\\mathbf x_n]\\in\\mathbb R^{d\\times n}$ and $\\mathbf y=[y_1,\\ldots,y_n]$.",
      "The loss $\\sum_i(\\mathbf x_i^\\top\\mathbf w-y_i)^2=\\|X^\\top\\mathbf w-\\mathbf y^\\top\\|^2$ has gradient $2(XX^\\top\\mathbf w-X\\mathbf y^\\top)$.",
      "Setting it to zero (the normal equations), if $XX^\\top$ is invertible:",
      "> $\\hat{\\mathbf w}=(XX^\\top)^{-1}X\\mathbf y^\\top$."], "CS 4780 lecture 8"),
  hint="For a quadratic loss, can you skip the walking and solve for the bottom directly?",
  bd=["<strong>$X$ = one column per mango.</strong> $d\\times n$, as in the course notes.",
      "<strong>$XX^\\top$ = how the features co-vary.</strong> A $d\\times d$ matrix; it must be invertible.",
      "<strong>$X\\mathbf y^\\top$ = how features line up with sweetness.</strong> Correlation of each feature with the labels."],
  conn="<strong>Solving instead of searching.</strong> Because the squared misses form a perfect bowl in the weights, you can write down where its bottom is: one matrix inverse gives the best yellowness and softness weights at once.",
  cap="The closed form w = (XXᵀ)⁻¹Xyᵀ with X the d × n matrix of mango features (one column per mango) and y the measured °Brix; it solves the normal equations XXᵀw = Xyᵀ.",
  core=["<strong>Normal equations:</strong> $XX^\\top\\mathbf w=X\\mathbf y^\\top$.",
        "<strong>Newton connection:</strong> one Newton step from any start lands here.",
        "<strong>Cost:</strong> $O(d^3)$ to invert; for large $d$ gradient descent is cheaper."],
  math="$$\\hat{\\mathbf w}=(XX^\\top)^{-1}X\\mathbf y^\\top,\\qquad X=[\\mathbf x_1,\\ldots,\\mathbf x_n]\\in\\mathbb R^{d\\times n}$$",
  trap="With $X$ as $d\\times n$ (columns are points) the formula is $(XX^\\top)^{-1}X\\mathbf y^\\top$; books with rows as points write $(X^\\top X)^{-1}X^\\top\\mathbf y$. If $d\\gt n$, $XX^\\top$ is singular."),
4: dict(cat="DERIVATION", title="MAP = Ridge Regression", d=d4, kind="PROPOSITION",
  stmt=st("MAP for linear regression (ridge).", [
      "Additional assumption: $P(\\mathbf w)=\\frac1{\\sqrt{2\\pi\\tau^2}}e^{-\\frac{\\mathbf w^\\top\\mathbf w}{2\\tau^2}}$.",
      "$\\hat{\\mathbf w}=\\operatorname{argmax}_{\\mathbf w}\\sum_i\\log P(y_i\\mid\\mathbf x_i,\\mathbf w)+\\log P(\\mathbf w)$",
      "> $=\\operatorname{argmin}_{\\mathbf w}\\sum_i(\\mathbf x_i^\\top\\mathbf w-y_i)^2+\\frac{\\sigma^2}{\\tau^2}\\mathbf w^\\top\\mathbf w=\\operatorname{argmin}_{\\mathbf w}\\sum_i(\\mathbf x_i^\\top\\mathbf w-y_i)^2+\\lambda\\|\\mathbf w\\|_2^2$.",
      "Closed form: $\\hat{\\mathbf w}=(XX^\\top+\\lambda I)^{-1}X\\mathbf y^\\top$."], "CS 4780 lecture 8"),
  hint="You doubt that a little extra yellowness can add many °Brix. How does that doubt change the fitted line?",
  bd=["<strong>$P(\\mathbf w)$ Gaussian = small slopes expected.</strong> Variance $\\tau^2$ says how large the weights may plausibly be.",
      "<strong>$\\lambda\\|\\mathbf w\\|^2$ = the log prior.</strong> A penalty pulling every weight toward 0.",
      "<strong>$\\lambda=\\sigma^2/\\tau^2$ = noise over prior width.</strong> Noisy data or a tight prior means strong shrinkage."],
  conn="<strong>Do not over-read the scatter.</strong> With ten mangoes, a chance cluster of sweet yellow ones can make the slope huge. The prior says slopes are usually modest, so the fitted line is flattened a little toward zero.",
  cap="Belief about a weight w: the Gaussian prior centred at 0 (dashed), the likelihood peaked at the MLE (solid). The MAP estimate lies between them, shrunk toward 0: ridge with λ = σ²/τ².",
  core=["<strong>Gaussian prior ⇒ $\\ell_2$ penalty</strong>, as in MAP logistic regression.",
        "<strong>Shrinkage:</strong> reduces variance at the cost of some bias.",
        "<strong>Always solvable:</strong> $XX^\\top+\\lambda I$ is positive definite for $\\lambda\\gt0$."],
  math="$$\\hat{\\mathbf w}_{ridge}=\\operatorname*{argmin}_{\\mathbf w}\\sum_i(\\mathbf x_i^\\top\\mathbf w-y_i)^2+\\lambda\\|\\mathbf w\\|^2=(XX^\\top+\\lambda I)^{-1}X\\mathbf y^\\top$$",
  trap="With the loss averaged as $\\frac1n\\sum$, the same prior gives $\\lambda=\\frac{\\sigma^2}{n\\tau^2}$; check which normalisation the question uses."),
5: dict(cat="SUMMARY", title="OLS vs Ridge at a Glance", d=d5, kind="DEFINITION",
  stmt=st("Ordinary least squares and ridge regression.", [
      "OLS: $\\min_{\\mathbf w}\\frac1n\\sum_i(\\mathbf x_i^\\top\\mathbf w-y_i)^2$; squared loss, no regularization;",
      "> closed form $\\mathbf w=(XX^\\top)^{-1}X\\mathbf y^\\top$; the MLE under Gaussian noise.",
      "Ridge: $\\min_{\\mathbf w}\\frac1n\\sum_i(\\mathbf x_i^\\top\\mathbf w-y_i)^2+\\lambda\\|\\mathbf w\\|_2^2$; squared loss, $\\ell_2$ regularization;",
      "> closed form $\\mathbf w=(XX^\\top+\\lambda I)^{-1}X\\mathbf y^\\top$; the MAP with a Gaussian prior."], "CS 4780 lecture 8"),
  hint="Two ways to draw the °Brix line: what does each assume, and when does the first one break?",
  bd=["<strong>$(XX^\\top)^{-1}$ = OLS needs invertibility.</strong> Fails with more features than mangoes or duplicated features.",
      "<strong>$+\\lambda I$ = ridge always works.</strong> Adds $\\lambda$ to every eigenvalue.",
      "<strong>MLE vs MAP = no prior vs Gaussian prior.</strong> The same loss, one extra penalty."],
  conn="<strong>Fitting °Brix with or without caution.</strong> OLS draws the line that fits the tasted mangoes best. Ridge draws a slightly flatter line that fits them a bit worse but predicts the next mango more reliably when the basket is small or the features overlap.",
  cap="OLS: squared loss, closed form (XXᵀ)⁻¹Xyᵀ, the MLE. Ridge: squared loss plus λ‖w‖², closed form (XXᵀ + λI)⁻¹Xyᵀ, the MAP; the λI keeps the matrix invertible.",
  core=["<strong>Both:</strong> squared loss, closed form, also solvable by gradient descent.",
        "<strong>Ridge:</strong> strictly convex, unique solution, lower variance.",
        "<strong>Next:</strong> other losses and regularizers (lasso, elastic net) in ERM."],
  math="$$\\mathbf w_{OLS}=(XX^\\top)^{-1}X\\mathbf y^\\top,\\qquad \\mathbf w_{ridge}=(XX^\\top+\\lambda I)^{-1}X\\mathbf y^\\top$$",
  trap="Ridge does not set weights exactly to zero; it shrinks them. Sparsity needs the $\\ell_1$ penalty (lasso)."),
}

STORY = {
50801: story("STORY 8 · STEP 1 · A NOISY LINE", "For °Brix we need <b>regression</b>: a line plus Gaussian scatter.", [(50102, "regression labels"), (50705, "optimisation tools")], [(50802, "fit it by MLE")]),
50802: story("STORY 8 · STEP 2 · LEAST SQUARES", "Gaussian noise turns the MLE into <b>least squares</b>.", [(50801, "the model"), (50402, "MLE")], [(50803, "solve it in closed form"), (51003, "regression losses")]),
50803: story("STORY 8 · STEP 3 · CLOSED FORM", "The squared loss is a bowl: its bottom is <b>$(XX^\\top)^{-1}X\\mathbf y^\\top$</b>.", [(50802, "OLS"), (50705, "Newton's step")], [(50804, "add a prior")]),
50804: story("STORY 8 · STEP 4 · RIDGE", "A Gaussian prior on $\\mathbf w$ adds <b>λ‖w‖²</b>: ridge regression.", [(50803, "OLS"), (50603, "the same prior for LR")], [(50805, "side by side"), (51306, "kernel ridge")]),
50805: story("STORY 8 · STEP 5 · SIDE BY SIDE", "OLS is the MLE, ridge the MAP; <b>λI keeps the system solvable</b>.", [(50804, "ridge")], [(50901, "back to classification: SVM"), (51001, "loss + regularizer in general")]),
}
