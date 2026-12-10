"""ML topic 10 (lecture note 10): empirical risk minimization. Loss + regularizer, classification and regression
losses, regularizers, the constrained form, famous special cases. Mango picture: what a bad pick costs, plus a fine
for an over-complicated picking rule."""
from ml_lib import *

TOPIC = 10

def zx(z): return 120 + z * 30      # margin z = y h(x) on the canvas
def ly(v): return 112 - v * 22      # loss value on the canvas

def d1():
    return (node(62, 40, 86, 30, "loss ℓ(h(xᵢ), yᵢ)", "bad picks in the basket") + N(120, 44, "+", 9)
            + node(178, 40, 86, 30, "regularizer r(w)", "a complicated rule")
            + N(120, 76, "min over w of (1/n) ∑ᵢ ℓ(h(xᵢ), yᵢ) + λ r(w)", 6.8)
            + N(120, 94, "λ trades fit against simplicity", 6.5)
            + N(120, 112, "SVM: hinge + ℓ2   ·   LR: log-loss + ℓ2   ·   ridge: squared + ℓ2", 6)
            + N(120, 132, "training error alone rewards the memorizer", 6.3))

def d2():
    zs = [-3 + i * 0.1 for i in range(64)]
    hinge = poly([(zx(z), ly(max(0, 1 - z))) for z in zs if ly(max(0, 1 - z)) > 18], 1)
    logl = poly([(zx(z), ly(math.log(1 + math.exp(-z)) / math.log(2))) for z in zs if ly(math.log(1 + math.exp(-z)) / math.log(2)) > 18], 1, "4 2")
    expl = poly([(zx(z), ly(math.exp(-z))) for z in zs if ly(math.exp(-z)) > 18], 0.9, "1 2")
    zo = L(30, ly(1), zx(0), ly(1), 1.2) + L(zx(0), ly(0), 226, ly(0), 1.2)
    return (L(24, 112, 226, 112, 0.8, ar=True) + L(120, 116, 120, 16, 0.4, "2 2") + hinge + logl + expl + zo
            + N(226, 124, "y h(x)", 6.3, "end") + N(120, 124, "0", 6.3) + N(150, 124, "1", 6.3)
            + N(178, 30, "hinge (solid), log (dashed)", 6.2) + N(178, 40, "exponential (dotted)", 6.2) + N(60, 84, "0/1 loss", 6.2)
            + N(120, 138, "hinge and exponential lie above the 0/1 loss", 6.3))

def d3():
    zs = [-3 + i * 0.1 for i in range(61)]
    sq = poly([(zx(z), ly(z * z)) for z in zs if ly(z * z) > 18], 1)
    ab = poly([(zx(z), ly(abs(z))) for z in zs], 1, "4 2")
    hub = poly([(zx(z), ly(z * z / 2 if abs(z) <= 1 else abs(z) - 0.5)) for z in zs], 0.9, "1 2")
    return (L(24, 112, 226, 112, 0.8, ar=True) + L(120, 116, 120, 16, 0.4, "2 2") + sq + ab + hub
            + N(226, 124, "h(x) − y", 6.3, "end") + N(120, 124, "0", 6.3)
            + N(150, 26, "squared: mean, outlier-sensitive", 6.2, "start") + N(30, 40, "absolute: median, robust", 6.2, "start")
            + N(120, 131, "Huber (dotted): square near 0, linear far", 6.3)
            + N(120, 141, "log-cosh: like Huber, twice differentiable", 6.3))

def d4():
    cx, cy, r = 62, 70, 30
    return (L(20, cy, 104, cy, 0.5) + L(cx, 30, cx, 110, 0.5) + circ(cx, cy, r, "none", 1)
            + PG(f"{cx},{cy - r} {cx + r},{cy} {cx},{cy + r} {cx - r},{cy}", "none", 1, "4 2")
            + E(150, 46, 42, 18, -20, "none", 0.7) + E(150, 46, 26, 10, -20, "none", 0.7)
            + C(cx, cy - r, 2, "#000") + N(cx + 6, cy - r - 2, "corner: wₐ = 0", 6, "start")
            + N(170, 74, "loss contours", 6.2) + N(cx, 122, "○ ℓ2: dense   ◇ ℓ1: sparse", 6.3)
            + N(172, 96, "elastic net: α‖w‖₁ + (1 − α)‖w‖₂²", 6, "middle")
            + N(120, 138, "ℓp, p < 1: sparser still, but non-convex", 6.3))

def d5():
    cx, cy, r = 70, 72, 26
    return (L(20, cy, 120, cy, 0.5) + L(cx, 28, cx, 116, 0.5) + circ(cx, cy, r, MID, 0.9)
            + E(132, 40, 50, 20, -25, "none", 0.7) + E(132, 40, 32, 12, -25, "none", 0.7) + C(132, 40, 1.6, "#000")
            + C(88, 54, 2.2, "#000") + N(84, 52, "w*", 6.5, "end") + N(cx, cy + r + 9, "r(w) ≤ B", 6.3)
            + N(150, 92, "min ℓ(w) + λ r(w)", 6.5, "start") + N(150, 104, "⇔ min ℓ(w) s.t. r(w) ≤ B", 6.5, "start")
            + N(120, 134, "each λ ≥ 0 has a B ≥ 0 with the same solution", 6.3))

def d6():
    rows = [("OLS", "squared", "none", "closed form"), ("Ridge", "squared", "ℓ2", "closed form"),
            ("Lasso", "squared", "ℓ1", "sparse, (sub)gradient"), ("Elastic net", "squared", "ℓ1 + ℓ2", "strictly convex"),
            ("Logistic reg.", "log-loss", "(ℓ2)", "gradient descent"), ("SVM", "hinge", "ℓ2", "QP / subgradient")]
    out = N(28, 22, "method", 6.3, "start") + N(96, 22, "loss", 6.3, "start") + N(142, 22, "regularizer", 6.3, "start") + L(22, 26, 224, 26, 0.6)
    for i, (a, b, c, d) in enumerate(rows):
        y = 38 + i * 15
        out += N(28, y, a, 6.3, "start") + N(96, y, b, 6.3, "start") + N(142, y, c, 6.3, "start") + N(222, y, d, 5.6, "end")
    return out + N(120, 138, "one template, many famous methods", 6.5)

CARDS = {
1: dict(cat="FRAMEWORK", title="Empirical Risk Minimization: Loss + Regularizer", d=d1, kind="DEFINITION",
  stmt=st("Empirical risk minimization (ERM).", [
      "Learn $\\mathbf w$ by $\\min_{\\mathbf w}\\frac1n\\sum_{i=1}^n\\ell(h_{\\mathbf w}(\\mathbf x_i),y_i)+\\lambda\\,r(\\mathbf w)$,",
      "> where the loss $\\ell$ is a continuous function penalising training error",
      "> and the regularizer $r$ is a continuous function penalising classifier complexity.",
      "Example: the SVM, $\\min_{\\mathbf w}C\\sum_i\\max[1-y_i\\mathbf w^\\top\\mathbf x_i,0]+\\|\\mathbf w\\|_2^2$ (hinge loss + $\\ell_2$)."], "CS 4780 lecture 10"),
  hint="Your picking rule should get the basket right, but should it be allowed any complicated shape to do so?",
  bd=["<strong>$\\frac1n\\sum\\ell$ = empirical risk.</strong> Average cost of the rule's mistakes on the tasted mangoes.",
      "<strong>$r(\\mathbf w)$ = complexity.</strong> Large or many nonzero weights make a complicated rule.",
      "<strong>$\\lambda$ = the exchange rate.</strong> How much fit you give up for simplicity; tuned on validation data."],
  conn="<strong>Two costs.</strong> Every sour mango your rule would have bought costs you; so does a rule that relies on twenty finely balanced clues, because it will not hold up next week. ERM minimises the sum of the two.",
  cap="ERM adds the loss on the basket, (1/n)∑ℓ(h(xᵢ), yᵢ), and a regularizer λ r(w) for rule complexity. SVM, logistic regression and ridge are all instances.",
  core=["<strong>Template:</strong> pick a loss (what an error costs) and a regularizer (what complexity costs).",
        "<strong>MAP connection:</strong> the regularizer is a log prior; the loss a negative log-likelihood.",
        "<strong>λ:</strong> a hyperparameter regulating bias and variance."],
  math="$$\\min_{\\mathbf w}\\ \\frac1n\\sum_{i=1}^n\\ell\\big(h_{\\mathbf w}(\\mathbf x_i),y_i\\big)+\\lambda\\,r(\\mathbf w)$$",
  trap="Minimising the empirical risk alone ($\\lambda=0$) can overfit; the regularizer is what makes ERM generalise."),
2: dict(cat="LOSSES", title="Classification Losses: Hinge, Log, Exponential, 0/1", d=d2, kind="DEFINITION",
  stmt=st("Binary classification losses ($y\\in\\{-1,+1\\}$, $z=y\\,h_{\\mathbf w}(\\mathbf x)$).", [
      "Hinge (SVM): $\\max[1-z,0]^p$; $p=1$ standard, $p=2$ squared hinge (differentiable).",
      "Log-loss (logistic regression): $\\log(1+e^{-z})$; well-calibrated probabilities.",
      "Exponential (AdaBoost): $e^{-z}$; very aggressive, sensitive to noisy labels.",
      "Zero-one: $\\delta(\\operatorname{sign}(h_{\\mathbf w}(\\mathbf x))\\ne y)$; non-continuous, impractical to optimise.",
      "Hinge and exponential losses upper-bound the 0/1 loss; as $z\\to-\\infty$ log and hinge become parallel."], "CS 4780 lecture 10"),
  hint="A mango called confidently wrong, slightly wrong, barely right, or confidently right: how much should each cost?",
  bd=["<strong>$z=y\\,h(\\mathbf x)$ = signed confidence.</strong> Positive is correct, large is confident.",
      "<strong>hinge = zero past the margin.</strong> Correct calls with $z\\ge1$ cost nothing; linear below.",
      "<strong>exponential = explodes when wrong.</strong> One mislabelled mango can dominate the total."],
  conn="<strong>Grading your calls.</strong> Calling a sour mango “certainly sweet” should cost more than calling it “maybe sweet”. Hinge charges only for calls inside the safety margin, log-loss charges a little for every call, and exponential loss charges wildly for confident mistakes.",
  cap="Losses against the margin y h(x): hinge (solid), log-loss (dashed), exponential (dotted), and the 0/1 step. Hinge and exponential lie above the 0/1 loss.",
  core=["<strong>Surrogates:</strong> convex, continuous stand-ins for the 0/1 loss.",
        "<strong>Each method has its loss:</strong> SVM hinge, LR log, AdaBoost exponential.",
        "<strong>Robustness:</strong> exponential loss is hurt most by label noise."],
  math="$$\\max[1-z,0],\\qquad \\log(1+e^{-z}),\\qquad e^{-z},\\qquad z=y\\,h_{\\mathbf w}(\\mathbf x)$$",
  trap="The log-loss is not an upper bound of the 0/1 loss in natural log ($\\log2\\lt1$ at $z=0$); in base 2 it is. Hinge and exponential always are."),
3: dict(cat="LOSSES", title="Regression Losses: Squared, Absolute, Huber, Log-Cosh", d=d3, kind="DEFINITION",
  stmt=st("Regression losses ($z=h(\\mathbf x)-y$).", [
      "Squared: $z^2$; estimates the mean label, differentiable, sensitive to outliers (OLS).",
      "Absolute: $|z|$; estimates the median label, less sensitive to noise, not differentiable at 0.",
      "Huber: $\\frac12z^2$ if $|z|\\lt\\delta$, else $\\delta(|z|-\\frac\\delta2)$; once differentiable, best of both.",
      "Log-cosh: $\\log(\\cosh z)$; like Huber, twice differentiable, more expensive."], "CS 4780 lecture 10"),
  hint="One mango in the basket was rotten and measured 3 °Brix. Should your sweetness line bend toward it?",
  bd=["<strong>$z^2$ = big misses dominate.</strong> The line chases the rotten mango.",
      "<strong>$|z|$ = every °Brix of error counts the same.</strong> The rotten mango is one vote, not a hundred.",
      "<strong>Huber = square near 0, linear far.</strong> Smooth for small errors, robust to big ones."],
  conn="<strong>The rotten mango problem.</strong> With squared loss, one freak reading drags the whole °Brix line toward it. Absolute loss shrugs it off. Huber behaves like squared loss for ordinary mangoes and like absolute loss for the freak.",
  cap="Regression losses against the error h(x) − y: squared (solid), absolute (dashed) and Huber (dotted), which is quadratic near 0 and linear far out.",
  core=["<strong>Squared:</strong> mean, smooth, outlier-sensitive.",
        "<strong>Absolute:</strong> median, robust, kink at 0.",
        "<strong>Huber, log-cosh:</strong> smooth and robust compromises."],
  math="$$z^2,\\quad |z|,\\quad \\begin{cases}\\tfrac12z^2&|z|\\lt\\delta\\\\\\delta(|z|-\\tfrac\\delta2)&\\text{else}\\end{cases},\\quad \\log\\cosh z$$",
  trap="Squared loss estimates the mean and absolute loss the median, not the other way round."),
4: dict(cat="REGULARIZERS", title="Regularizers: ℓ2, ℓ1, Elastic Net, ℓp", d=d4, kind="PROPOSITION",
  stmt=st("Common regularizers.", [
      "$\\ell_2$: $r(\\mathbf w)=\\mathbf w^\\top\\mathbf w=\\|\\mathbf w\\|_2^2$; strictly convex, differentiable, dense solutions.",
      "$\\ell_1$: $r(\\mathbf w)=\\|\\mathbf w\\|_1$; convex (not strictly), not differentiable at 0, sparse solutions.",
      "Elastic net: $\\alpha\\|\\mathbf w\\|_1+(1-\\alpha)\\|\\mathbf w\\|_2^2$, $\\alpha\\in[0,1)$; strictly convex, sparse.",
      "$\\ell_p$ with $0\\lt p\\lt1$: $(\\sum_\\alpha|w_\\alpha|^p)^{1/p}$; non-convex, very sparse, initialisation dependent."], "CS 4780 lecture 10"),
  hint="Should your rule lean a little on every clue, or rely on just the few clues that matter?",
  bd=["<strong>$\\|\\mathbf w\\|_2^2$ = round ball.</strong> Shrinks all weights; every clue keeps some weight.",
      "<strong>$\\|\\mathbf w\\|_1$ = diamond with corners on the axes.</strong> The optimum tends to land on a corner, so many weights are exactly 0.",
      "<strong>elastic net = both.</strong> Sparse like $\\ell_1$, unique like $\\ell_2$."],
  conn="<strong>Fewer clues or smaller clues.</strong> With ℓ2 your rule uses all of colour, softness, smell and weight, each a bit. With ℓ1 it may decide weight is useless and drop it entirely, leaving a shorter checklist.",
  cap="The ℓ2 ball (circle) and the ℓ1 ball (dashed diamond). Loss contours tend to touch the diamond at a corner, where some weight wₐ = 0: ℓ1 gives sparse solutions.",
  core=["<strong>Dense vs sparse:</strong> ℓ2 keeps all features, ℓ1 performs feature selection.",
        "<strong>Convexity:</strong> ℓ2 strictly convex; ℓ1 convex; ℓp ($p\\lt1$) non-convex.",
        "<strong>Bayesian reading:</strong> ℓ2 ↔ Gaussian prior, ℓ1 ↔ Laplace prior."],
  math="$$\\|\\mathbf w\\|_2^2,\\qquad \\|\\mathbf w\\|_1,\\qquad \\alpha\\|\\mathbf w\\|_1+(1-\\alpha)\\|\\mathbf w\\|_2^2$$",
  trap="ℓ1 is convex but not strictly convex, so the lasso may have several solutions; and it is not differentiable at 0 (use subgradients)."),
5: dict(cat="EQUIVALENCE", title="Penalized ⇔ Constrained Form", d=d5, kind="PROPOSITION",
  stmt=st("Penalty and constraint forms.", [
      "The unconstrained problem $\\min_{\\mathbf w}\\ell(\\mathbf w)+\\lambda r(\\mathbf w)$",
      "> is equivalent to the constrained problem $\\min_{\\mathbf w}\\ell(\\mathbf w)$ s.t. $r(\\mathbf w)\\le B$:",
      "for each $\\lambda\\ge0$ there is a $B\\ge0$ with the same solution, and vice versa.",
      "The constrained form gives the geometric picture: the optimum is where the loss contours first touch the ball $r(\\mathbf w)\\le B$."], "CS 4780 lecture 10"),
  hint="Fining a complicated rule, or simply forbidding rules above a complexity budget: are these different?",
  bd=["<strong>$\\lambda r(\\mathbf w)$ = a price on complexity.</strong> Pay per unit.",
      "<strong>$r(\\mathbf w)\\le B$ = a complexity budget.</strong> Anything inside is allowed, nothing outside.",
      "<strong>$\\lambda\\leftrightarrow B$ = same solutions.</strong> A bigger fine corresponds to a smaller budget."],
  conn="<strong>A fine or a budget.</strong> You can charge your rule for every unit of weight it uses, or give it a fixed allowance. For every fine there is an allowance that leads to the same rule.",
  cap="The constraint region r(w) ≤ B (shaded) and the loss contours around the unconstrained minimum. The solution w* is where the contours first touch the region; it equals the penalized solution for a matching λ.",
  core=["<strong>Lagrangian duality</strong> links $\\lambda$ and $B$.",
        "<strong>Geometry:</strong> the shape of the ball (round or diamond) explains dense vs sparse.",
        "<strong>Practice:</strong> tune $\\lambda$ (or $B$) by validation."],
  math="$$\\min_{\\mathbf w}\\ell(\\mathbf w)+\\lambda r(\\mathbf w)\\iff\\min_{\\mathbf w}\\ell(\\mathbf w)\\ \\text{s.t. }r(\\mathbf w)\\le B$$",
  trap="The correspondence between $\\lambda$ and $B$ depends on the data; you cannot convert one into the other by a fixed formula."),
6: dict(cat="SUMMARY", title="Famous Special Cases of ERM", d=d6, kind="DEFINITION",
  stmt=st("Special cases of ERM.", [
      "OLS: squared loss, no regularizer; closed form $\\mathbf w=(XX^\\top)^{-1}X\\mathbf y^\\top$.",
      "Ridge: squared loss + $\\ell_2$; closed form $\\mathbf w=(XX^\\top+\\lambda I)^{-1}X\\mathbf y^\\top$.",
      "Lasso: squared loss + $\\ell_1$; sparse, not strictly convex, solved by (sub)gradient descent.",
      "Elastic net: squared loss + $\\alpha\\ell_1+(1-\\alpha)\\ell_2$; strictly convex and sparse.",
      "Logistic regression: log-loss (often + $\\ell_2$); SVM: hinge loss + $\\ell_2$."], "CS 4780 lecture 10"),
  hint="Which of the methods you know are really the same recipe with a different loss or regularizer?",
  bd=["<strong>Squared loss family.</strong> OLS, ridge, lasso and elastic net differ only in the regularizer.",
      "<strong>Classification family.</strong> LR and SVM differ only in the loss: log vs hinge.",
      "<strong>Solution method follows the pieces.</strong> Quadratic + ℓ2 has a closed form; ℓ1 or hinge need iterative solvers."],
  conn="<strong>One kitchen, many dishes.</strong> Every rule-learning method so far is the same recipe: choose what a bad pick costs, choose what a complicated rule costs, and minimise their sum on the basket.",
  cap="Famous methods as loss + regularizer: OLS, ridge, lasso, elastic net (squared loss), logistic regression (log-loss) and SVM (hinge + ℓ2), with how each is solved.",
  core=["<strong>Unification:</strong> most linear methods are ERM instances.",
        "<strong>Choose the loss</strong> for the task (regression, classification, robustness).",
        "<strong>Choose the regularizer</strong> for the structure you expect (small, sparse)."],
  math="$$\\text{OLS}=\\text{sq}+0,\\ \\text{ridge}=\\text{sq}+\\ell_2,\\ \\text{lasso}=\\text{sq}+\\ell_1,\\ \\text{SVM}=\\text{hinge}+\\ell_2$$",
  trap="The lasso has no closed form, unlike ridge, because $\\|\\mathbf w\\|_1$ is not differentiable at 0."),
}

STORY = {
51001: story("STORY 10 · STEP 1 · THE TEMPLATE", "SVM and regularized LR share a pattern: <b>loss + λ · regularizer</b>. This is ERM.", [(50906, "SVM as hinge + ℓ2"), (50407, "the log prior as regularizer")], [(51002, "classification losses"), (51004, "regularizers")]),
51002: story("STORY 10 · STEP 2 · CLASSIFICATION LOSSES", "Hinge, log and exponential losses are <b>convex stand-ins</b> for the 0/1 loss.", [(51001, "ERM"), (50302, "the margin y w⊤x")], [(51003, "regression losses"), (51604, "exponential loss in AdaBoost")]),
51003: story("STORY 10 · STEP 3 · REGRESSION LOSSES", "Squared, absolute, Huber, log-cosh: <b>mean vs median, smooth vs robust</b>.", [(51002, "classification losses"), (50103, "losses in lecture 1")], [(51004, "the other half: regularizers")]),
51004: story("STORY 10 · STEP 4 · REGULARIZERS", "ℓ2 shrinks every weight, <b>ℓ1 sets some to zero</b>.", [(51001, "ERM")], [(51005, "why: the constrained picture")]),
51005: story("STORY 10 · STEP 5 · BUDGET", "A penalty λ is the same as a <b>budget B</b> on the regularizer.", [(51004, "regularizers")], [(51006, "the famous special cases")]),
51006: story("STORY 10 · STEP 6 · THE FAMILY", "OLS, ridge, lasso, elastic net, LR and SVM are <b>one template</b>.", [(51005, "penalty ⇔ constraint"), (50805, "OLS and ridge")], [(51101, "why regularize: bias and variance")]),
}
