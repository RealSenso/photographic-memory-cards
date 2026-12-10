"""ML topic 13 (lecture notes 13–14): kernels. Feature expansion, w as a combination of inputs, the kernel trick,
common kernels, well-defined kernels, kernel ridge regression and the kernel SVM.
Mango picture: sweet only at medium ripeness (over-ripe mangoes ferment), so no straight cut on colour works."""
from ml_lib import *

TOPIC = 13

def d1():
    xs = [(-2.6, 0), (-2.1, 0), (-1.5, 0), (-0.9, 1), (-0.4, 1), (0.2, 1), (0.7, 1), (1.5, 0), (1.9, 0), (2.4, 0)]
    out = L(16, 48, 104, 48, 0.9, ar=True) + N(104, 58, "x: ripeness", 6.2, "end")
    for x, s in xs:
        out += mango(60 + x * 17, 44, bool(s), 0.68)
    out += N(60, 24, "no single threshold works", 6.3) + arrow(108, 48, 126, 48, 1) + N(117, 42, "φ", 7)
    X = lambda x: 178 + x * 18
    Y = lambda x: 112 - x * x * 12
    out += L(132, 112, 228, 112, 0.8, ar=True) + L(178, 116, 178, 20, 0.6) + N(176, 20, "x²", 6.5, "end")
    out += curve(lambda t: 112 - ((t - 178) / 18) ** 2 * 12, 134, 222, w=0.4, d="2 2")
    for x, s in xs:
        out += mango(X(x), Y(x) - 3, bool(s), 0.68)
    out += dash(134, 94, 226, 94, 0.9, "5 2") + N(226, 90, "cut", 6.2, "end")
    return (out + N(228, 124, "x", 6.5, "end") + N(60, 80, "φ(x) = (x, x²)", 6.5)
            + N(60, 94, "linear in φ, curved in x", 6.3) + N(120, 138, "d features → all 2ᵈ products: too many to store", 6.3) + legend(30, 120))

def d2():
    o = (50, 108)
    vs = [(40, -18), (-6, -44), (52, -30)]
    out = "".join(arrow(o[0], o[1], o[0] + a, o[1] + b, 0.9) for a, b in vs)
    out += N(94, 92, "x₁", 6.5) + N(38, 62, "x₂", 6.5, "end") + N(106, 76, "x₃", 6.5, "start")
    w = (0.6 * 40 - 0.5 * 6 + 0.9 * 52, -0.6 * 18 - 0.5 * 44 * 0 + 0.9 * -30 - 0.4 * 44)
    out += arrow(o[0], o[1], o[0] + w[0], o[1] + w[1], 1.2) + N(o[0] + w[0] + 3, o[1] + w[1], "w", 7, "start")
    return (out + N(176, 30, "w₀ = 0 = ∑ 0 · xᵢ", 6.5) + N(176, 48, "w ← w − s ∑ γᵢ xᵢ", 6.5)
            + N(176, 62, "γᵢ = 2(wᵀxᵢ − yᵢ)", 6.3) + N(176, 80, "so always", 6.3) + N(176, 94, "w = ∑ αᵢ xᵢ", 7)
            + N(120, 134, "w stays in the span of the tasted mangoes", 6.3))

def d3():
    out = N(64, 22, "φ(x)ᵀφ(z): 2ᵈ products", 6.3) + N(64, 34, "1 + x₁z₁ + x₂z₂ + x₁x₂z₁z₂ + …", 6)
    out += N(64, 52, "= ∏ₖ (1 + xₖzₖ)", 6.8) + N(64, 64, "d multiplications", 6.3)
    n = 5
    for i in range(n):
        for j in range(n):
            g = abs(i - j)
            out += R(150 + j * 14, 22 + i * 14, 14, 14, [MID, SWEET, LIGHT, "#fff", "#fff"][g], 0.5)
    out += N(185, 102, "K, Kᵢⱼ = k(xᵢ, xⱼ)", 6.3)
    return (out + N(64, 88, "αᵢ ← αᵢ − 2s(∑ⱼ αⱼKᵢⱼ − yᵢ)", 6.3) + N(64, 102, "h(z) = ∑ⱼ αⱼ k(xⱼ, z)", 6.3)
            + N(120, 130, "never form φ(x): only inner products are needed", 6.3))

def d4():
    out = ax(24, 112, 226, 18)
    out += curve(lambda x: 112 - 84 * math.exp(-((x - 24) / 60) ** 2), 26, 222)
    out += curve(lambda x: 112 - 84 * math.exp(-(x - 24) / 50), 26, 222, d="4 2")
    out += curve(lambda x: 112 - 84 * (1 / (1 + ((x - 24) / 70) ** 2)), 26, 222, w=0.8, d="1 2")
    return (out + N(222, 124, "distance ‖x − z‖", 6.3, "end") + N(30, 18, "similarity k(x, z)", 6.3, "start")
            + N(110, 46, "RBF: e^(−‖x − z‖² / σ²)", 6.2, "start") + N(110, 58, "(solid)", 6.2, "start")
            + N(130, 80, "Laplacian / exponential (dashed)", 6, "start")
            + N(120, 136, "linear xᵀz and polynomial (1 + xᵀz)ᵈ grow with alignment", 6))

def d5():
    out = ""
    m = [[4, 2, 1], [2, 3, 1], [1, 1, 2]]
    for i in range(3):
        for j in range(3):
            out += R(24 + j * 18, 30 + i * 18, 18, 18, LIGHT if i != j else MID, 0.6) + N(33 + j * 18, 42 + i * 18, str(m[i][j]), 6.5)
    out += N(51, 98, "K = Kᵀ, eigenvalues ≥ 0", 6.3) + N(51, 22, "kernel matrix", 6.3)
    rules = ["k = c k₁  (c ≥ 0)", "k = k₁ + k₂", "k = k₁ · k₂", "k = g(x) k₁ g(z)", "k = exp(k₁)", "k = xᵀAz, A ⪰ 0"]
    for i, r in enumerate(rules):
        out += N(118, 28 + i * 13, r, 6.3, "start")
    return out + N(120, 120, "build valid kernels from valid kernels", 6.5) + N(120, 134, "sigmoid tanh(a xᵀz + c) is not PSD in general", 6)

def d6():
    out = ax(24, 112, 226, 18)
    pts = [(46, 70), (80, 52), (118, 40), (154, 58), (196, 82)]
    al = [0.5, 0.4, 0.7, 0.3, 0.6]
    for (x, y), a in zip(pts, al):
        out += curve(lambda t, x=x, a=a: 112 - 60 * a * math.exp(-((t - x) / 22) ** 2), x - 44, x + 44, w=0.4, d="2 2")
    tot = lambda t: 112 - sum(60 * a * math.exp(-((t - x) / 22) ** 2) for (x, _), a in zip(pts, al))
    out += curve(tot, 26, 222)
    out += "".join(mango(x, tot(x) - 2, True, 0.8) for x, _ in pts)
    return (out + N(222, 124, "yellowness", 6.3, "end") + N(30, 18, "°Brix", 6.3, "start")
            + N(160, 22, "h(z) = ∑ αᵢ k(xᵢ, z)", 6.5) + N(160, 32, "one bump per mango (dotted)", 6.2)
            + N(120, 136, "α = (K + τ²I)⁻¹ y", 6.8))

def d7():
    out = plane(xl="colour", yl="softness")
    bd = lambda x: 66 + 30 * math.sin((x - 24) / 202 * 2 * math.pi)
    out += curve(bd, 26, 222)
    sw = [(40, 40), (70, 30), (96, 44), (120, 60), (158, 24), (206, 30)]
    so = [(46, 104), (90, 108), (120, 94), (140, 66), (180, 50), (210, 80)]
    out += "".join(mango(x, y, True) for x, y in sw) + "".join(mango(x, y, False) for x, y in so)
    for x, y in [(120, 60), (140, 66), (180, 50)]:
        out += circ(x, y, 8, "none", 0.8)
    return (out + N(196, 112, "circled: αᵢ > 0", 6.2, "end") + N(120, 136, "h(x) = ∑ αᵢyᵢ k(xᵢ, x) + b", 6.5) + legend(30, 126))

CARDS = {
1: dict(cat="MOTIVATION", title="Feature Expansion: Linear in φ, Curved in x", d=d1, kind="DEFINITION",
  stmt=st("Feature expansion.", [
      "Linear classifiers are fast and convex to train but suffer from high bias when the data are not linearly separable.",
      "Map $\\mathbf x\\mapsto\\phi(\\mathbf x)$, e.g. $\\phi(\\mathbf x)=(1,x_1,\\ldots,x_d,x_1x_2,\\ldots,x_{d-1}x_d,\\ldots,x_1x_2\\cdots x_d)^\\top$,",
      "> and learn a linear classifier $h(\\mathbf x)=\\mathbf w^\\top\\phi(\\mathbf x)$ in the new space.",
      "The data become (more) separable, but $\\phi(\\mathbf x)$ has $2^d$ dimensions: too expensive to compute and store."], "CS 4780 lecture 13"),
  hint="Sweetness peaks at medium ripeness and drops for over-ripe mangoes. Can any single colour threshold separate them?",
  bd=["<strong>$\\phi(\\mathbf x)$ = new features from old.</strong> Products like $x^2$ or $x_1x_2$.",
      "<strong>$\\mathbf w^\\top\\phi(\\mathbf x)$ = still linear.</strong> Training stays convex; the boundary in $\\mathbf x$ is curved.",
      "<strong>$2^d$ = the cost.</strong> With 30 features that is a billion coordinates."],
  conn="<strong>The over-ripe mango.</strong> Green mangoes are sour and over-ripe ones have started to ferment, so the sweet ones sit in the middle of the colour range. No single colour cut works, but add “colour squared” as a feature and one straight cut in the new plane does.",
  cap="Sweet mangoes sit at medium ripeness, so no threshold on x works. Mapping φ(x) = (x, x²) lifts them onto a parabola, where one straight cut separates them. With d features, all 2ᵈ products are too many to store.",
  core=["<strong>Bias fix:</strong> richer features make linear models flexible.",
        "<strong>Same algorithms:</strong> perceptron, SVM, regression run unchanged on $\\phi(\\mathbf x)$.",
        "<strong>Problem:</strong> the expanded space is exponentially large."],
  math="$$h(\\mathbf x)=\\mathbf w^\\top\\phi(\\mathbf x),\\qquad \\phi(\\mathbf x)\\in\\mathbb R^{2^d}$$",
  trap="The model is linear in $\\phi(\\mathbf x)$, not in $\\mathbf x$; the decision boundary in the original space is curved."),
2: dict(cat="KEY LEMMA", title="w Is a Linear Combination of the Inputs", d=d2, kind="LEMMA",
  stmt=st("Lemma (squared loss, gradient descent from $\\mathbf w_0=\\mathbf 0$).", [
      "The gradient of $\\ell(\\mathbf w)=\\sum_i(\\mathbf w^\\top\\mathbf x_i-y_i)^2$ is $\\sum_i\\gamma_i\\mathbf x_i$ with $\\gamma_i=2(\\mathbf w^\\top\\mathbf x_i-y_i)$.",
      "Claim: at every step $\\mathbf w_t=\\sum_{i=1}^n\\alpha_i^{(t)}\\mathbf x_i$. Proof by induction:",
      "> base: $\\mathbf w_0=\\mathbf 0=\\sum_i0\\cdot\\mathbf x_i$;",
      "> step: $\\mathbf w_{t+1}=\\mathbf w_t-s\\sum_i\\gamma_i^{(t)}\\mathbf x_i=\\sum_i\\big(\\alpha_i^{(t)}-s\\gamma_i^{(t)}\\big)\\mathbf x_i$.",
      "The same holds for the perceptron, logistic regression, SVM and other linear classifiers."], "CS 4780 lecture 13"),
  hint="Every update to your rule adds or subtracts some multiple of a tasted mango. What does the rule look like after a hundred updates?",
  bd=["<strong>$\\sum_i\\gamma_i\\mathbf x_i$ = the gradient.</strong> A weighted sum of the training inputs.",
      "<strong>$\\alpha_i$ = how much mango $i$ counts.</strong> Learn $n$ numbers instead of $d$ (or $2^d$) weights.",
      "<strong>$\\mathbf w_0=\\mathbf 0$ = the base case.</strong> Start inside the span and you never leave it."],
  conn="<strong>A rule built from mangoes.</strong> Each correction nudges the rule toward or away from some tasted mango. So the finished rule is just “this much of mango 1, that much of mango 2, …”: you only need to remember one number per mango.",
  cap="The gradient is ∑γᵢxᵢ, so starting from w₀ = 0 every update keeps w = ∑αᵢxᵢ inside the span of the tasted mangoes x₁, x₂, x₃.",
  core=["<strong>Representation:</strong> $\\mathbf w=\\sum_i\\alpha_i\\mathbf x_i$ (or $\\sum_i\\alpha_i\\phi(\\mathbf x_i)$).",
        "<strong>Consequence:</strong> predictions need only inner products $\\mathbf x_i^\\top\\mathbf z$.",
        "<strong>Gateway</strong> to the kernel trick."],
  math="$$\\mathbf w=\\sum_{i=1}^n\\alpha_i\\mathbf x_i,\\qquad \\mathbf w^\\top\\mathbf z=\\sum_{i=1}^n\\alpha_i\\,\\mathbf x_i^\\top\\mathbf z$$",
  trap="The induction needs the starting point in the span of the inputs (e.g. $\\mathbf w_0=\\mathbf 0$); a random start adds a component that never changes."),
3: dict(cat="KERNEL TRICK", title="The Kernel Trick: Inner Products Without φ", d=d3, kind="PROPOSITION",
  stmt=st("Kernel trick.", [
      "For $\\phi(\\mathbf x)=(1,x_1,\\ldots,x_1x_2,\\ldots,x_1\\cdots x_d)$: $\\phi(\\mathbf x)^\\top\\phi(\\mathbf z)=\\prod_{k=1}^d(1+x_kz_k)$, $O(d)$ instead of $O(2^d)$.",
      "Kernel function $k(\\mathbf x,\\mathbf z)=\\phi(\\mathbf x)^\\top\\phi(\\mathbf z)$; kernel matrix $K_{ij}=k(\\mathbf x_i,\\mathbf x_j)$, computed once.",
      "Training (squared loss): $\\alpha_i\\leftarrow\\alpha_i-2s\\big(\\sum_j\\alpha_jK_{ij}-y_i\\big)$.",
      "Testing: $h(\\mathbf z)=\\mathbf w^\\top\\phi(\\mathbf z)=\\sum_j\\alpha_j\\,k(\\mathbf x_j,\\mathbf z)$."], "CS 4780 lecture 13"),
  hint="You need the inner product of two enormous feature vectors. Can you get it without writing either one down?",
  bd=["<strong>$\\prod_k(1+x_kz_k)$ = all $2^d$ products at once.</strong> Expanding the product lists every term.",
      "<strong>$K_{ij}$ = all you store.</strong> An $n\\times n$ table of pairwise similarities.",
      "<strong>$\\sum_j\\alpha_jk(\\mathbf x_j,\\mathbf z)$ = prediction.</strong> Compare the new mango with each tasted one."],
  conn="<strong>Comparing, not describing.</strong> Instead of listing a billion combined features for each mango, you only ever ask “how alike are these two mangoes?”, a number computed from four measurements. The table of all such comparisons is everything the training needs.",
  cap="φ(x)ᵀφ(z) has 2ᵈ terms but equals ∏ₖ(1 + xₖzₖ), d multiplications. Training updates α using the kernel matrix K, Kᵢⱼ = k(xᵢ, xⱼ); prediction is h(z) = ∑ⱼ αⱼ k(xⱼ, z).",
  core=["<strong>Never form $\\phi$:</strong> only inner products appear.",
        "<strong>Cost:</strong> $O(n^2)$ kernel matrix instead of $O(2^d)$ features.",
        "<strong>Works for any algorithm</strong> written in terms of inner products."],
  math="$$\\phi(\\mathbf x)^\\top\\phi(\\mathbf z)=\\prod_{k=1}^d(1+x_kz_k),\\qquad h(\\mathbf z)=\\sum_j\\alpha_j\\,k(\\mathbf x_j,\\mathbf z)$$",
  trap="The kernel trick trades dimension for sample size: memory and time scale with $n^2$, which hurts for very large data sets."),
4: dict(cat="KERNELS", title="Common Kernels", d=d4, kind="DEFINITION",
  stmt=st("Common kernel functions.", [
      "Linear: $k(\\mathbf x,\\mathbf z)=\\mathbf x^\\top\\mathbf z$.",
      "Polynomial: $k(\\mathbf x,\\mathbf z)=(1+\\mathbf x^\\top\\mathbf z)^d$.",
      "Radial basis function (RBF / Gaussian): $k(\\mathbf x,\\mathbf z)=e^{-\\|\\mathbf x-\\mathbf z\\|^2/\\sigma^2}$; universal approximator.",
      "Exponential: $e^{-\\|\\mathbf x-\\mathbf z\\|/(2\\sigma^2)}$; Laplacian: $e^{-|\\mathbf x-\\mathbf z|/\\sigma}$.",
      "Sigmoid: $\\tanh(a\\mathbf x^\\top\\mathbf z+c)$."], "CS 4780 lecture 13"),
  hint="How alike are two mangoes? By how they line up, or by how close they are?",
  bd=["<strong>$\\mathbf x^\\top\\mathbf z$, $(1+\\mathbf x^\\top\\mathbf z)^d$ = alignment.</strong> Polynomial features of degree up to $d$.",
      "<strong>$e^{-\\|\\mathbf x-\\mathbf z\\|^2/\\sigma^2}$ = closeness.</strong> 1 for identical mangoes, near 0 for very different ones.",
      "<strong>$\\sigma$ = how far “alike” reaches.</strong> Small σ: only near neighbours count, risk of overfitting."],
  conn="<strong>Kinds of likeness.</strong> The RBF kernel says two mangoes are alike if their colour, softness and smell are close, and fades smoothly with distance. A small σ makes only near-twins count; a large σ lets the whole basket vote.",
  cap="Similarity against distance: the RBF kernel e^(−‖x − z‖²/σ²) (solid) and the Laplacian / exponential kernels (dashed) decay with distance; linear and polynomial kernels grow with alignment instead.",
  core=["<strong>RBF:</strong> the default; infinite-dimensional feature space.",
        "<strong>Polynomial:</strong> explicit degree-$d$ interactions.",
        "<strong>σ</strong> is a hyperparameter, chosen by cross-validation."],
  math="$$\\mathbf x^\\top\\mathbf z,\\quad (1+\\mathbf x^\\top\\mathbf z)^d,\\quad e^{-\\|\\mathbf x-\\mathbf z\\|^2/\\sigma^2}$$",
  trap="The sigmoid kernel is not positive semi-definite for all $a,c$, so it is not always a well-defined kernel."),
5: dict(cat="THEORY", title="Well-Defined Kernels", d=d5, kind="THEOREM",
  stmt=st("Well-defined kernels.", [
      "$k$ is a well-defined kernel iff $k(\\mathbf x,\\mathbf z)=\\phi(\\mathbf x)^\\top\\phi(\\mathbf z)$ for some $\\phi$",
      "> iff every kernel matrix $K$ is symmetric positive semi-definite (Mercer).",
      "If $k_1,k_2$ are well defined, so are: $ck_1$ ($c\\ge0$), $k_1+k_2$, $k_1k_2$, $g(\\mathbf x)k_1(\\mathbf x,\\mathbf z)g(\\mathbf z)$,",
      "> $f(k_1)$ for a polynomial $f$ with non-negative coefficients, $e^{k_1}$, and $\\mathbf x^\\top A\\mathbf z$ with $A\\succeq0$."], "CS 4780 lecture 13"),
  hint="You invent a new mango similarity score. How do you know it corresponds to some feature map at all?",
  bd=["<strong>$K\\succeq0$ = the test.</strong> Symmetric with non-negative eigenvalues for every data set.",
      "<strong>sums and products = closure.</strong> Combine valid kernels and the result stays valid.",
      "<strong>$e^{k_1}$ = how RBF is proved valid.</strong> Write it as products and exponentials of a linear kernel."],
  conn="<strong>Checking a new likeness score.</strong> If you invent a mango similarity by adding or multiplying proven ones, it is automatically legitimate. An arbitrary score may not correspond to any set of features, and then the SVM optimisation can break.",
  cap="A kernel matrix must be symmetric with non-negative eigenvalues. Valid kernels stay valid under scaling, sums, products, g(x)k₁g(z), exp and xᵀAz with A ⪰ 0.",
  core=["<strong>Mercer condition:</strong> PSD kernel matrix ⇔ inner product in some space.",
        "<strong>Constructive rules</strong> prove RBF and polynomial kernels valid.",
        "<strong>Why it matters:</strong> PSD keeps the optimisation convex."],
  math="$$k(\\mathbf x,\\mathbf z)=\\phi(\\mathbf x)^\\top\\phi(\\mathbf z)\\iff K\\succeq0\\ \\text{for all data}$$",
  trap="PSD must hold for every finite set of points, not just the training set you happen to have."),
6: dict(cat="KERNEL MACHINES", title="Kernel Ridge Regression", d=d6, kind="PROPOSITION",
  stmt=st("Kernelized (ridge) regression.", [
      "With $\\mathbf w=\\sum_i\\alpha_i\\phi(\\mathbf x_i)$, the predictions on the training set are $K\\boldsymbol\\alpha$.",
      "Ordinary least squares: $\\boldsymbol\\alpha=K^{-1}\\mathbf y$.",
      "With ℓ2 regularization (ridge, $\\lambda=\\tau^2$): $\\boldsymbol\\alpha=(K+\\tau^2I)^{-1}\\mathbf y$.",
      "Prediction: $h(\\mathbf z)=\\sum_{i=1}^n\\alpha_i\\,k(\\mathbf x_i,\\mathbf z)$."], "CS 4780 lecture 14"),
  hint="Predict a new mango's °Brix from how alike it is to each tasted mango.",
  bd=["<strong>$K\\boldsymbol\\alpha$ = fitted values.</strong> Each fitted °Brix is a weighted sum of similarities.",
      "<strong>$(K+\\tau^2I)^{-1}$ = ridge in the dual.</strong> τ² keeps the inverse stable and the fit smooth.",
      "<strong>$\\sum_i\\alpha_ik(\\mathbf x_i,\\mathbf z)$ = sum of bumps.</strong> With RBF, one bump per tasted mango."],
  conn="<strong>Sweetness from neighbours.</strong> Each tasted mango contributes a bump of sweetness around its own look; the predicted °Brix of a new mango is the sum of the bumps it falls under. The ridge term stops the bumps from chasing every quirky reading.",
  cap="Kernel ridge regression with an RBF kernel: one bump per tasted mango (dotted), weighted by α = (K + τ²I)⁻¹y, summed into the prediction h(z) = ∑αᵢk(xᵢ, z) (solid).",
  core=["<strong>Closed form</strong> in the dual: an $n\\times n$ solve.",
        "<strong>Non-linear regression</strong> with a linear-algebra solution.",
        "<strong>Compare:</strong> primal ridge $(XX^\\top+\\lambda I)^{-1}X\\mathbf y^\\top$ needs $d\\times d$."],
  math="$$\\boldsymbol\\alpha=(K+\\tau^2I)^{-1}\\mathbf y,\\qquad h(\\mathbf z)=\\sum_i\\alpha_i\\,k(\\mathbf x_i,\\mathbf z)$$",
  trap="Without regularization $K$ may be singular; $\\tau^2I$ guarantees invertibility (and is the ridge prior from lecture 8)."),
7: dict(cat="KERNEL MACHINES", title="Kernel SVM: the Dual", d=d7, kind="THEOREM",
  stmt=st("Kernel SVM.", [
      "Dual problem: $\\min_{\\alpha_1,\\ldots,\\alpha_n}\\frac12\\sum_{i,j}\\alpha_i\\alpha_jy_iy_jK_{ij}-\\sum_i\\alpha_i$",
      "> s.t. $0\\le\\alpha_i\\le C$ and $\\sum_i\\alpha_iy_i=0$.",
      "Primal solution $\\mathbf w=\\sum_i\\alpha_iy_i\\phi(\\mathbf x_i)$; classifier $h(\\mathbf x)=\\operatorname{sign}\\big(\\sum_i\\alpha_iy_ik(\\mathbf x_i,\\mathbf x)+b\\big)$.",
      "Only support vectors have $\\alpha_i\\gt0$. For one with $0\\lt\\alpha_i\\lt C$: $b=y_i-\\sum_j y_j\\alpha_jk(\\mathbf x_j,\\mathbf x_i)$.",
      "Interpretation: a “smart nearest neighbour”, voting with only the support vectors, weighted by $\\alpha_iy_i$."], "CS 4780 lecture 14"),
  hint="Which tasted mangoes does the final rule still need to remember?",
  bd=["<strong>$K_{ij}$ = data enter only through similarities.</strong> Swap in any kernel for a curved boundary.",
      "<strong>$\\alpha_i\\gt0$ = support vectors.</strong> All other mangoes can be forgotten.",
      "<strong>$b$ from a margin support vector.</strong> It sits exactly on the margin, $y_i h(\\mathbf x_i)=1$."],
  conn="<strong>A jury of hard cases.</strong> The kernel SVM keeps only the mangoes that were hard to call, the ones near the boundary. A new mango is judged by how alike it is to each of them, each vote weighted by how much that mango mattered.",
  cap="A kernel SVM gives a curved boundary between sweet and sour mangoes. Only the circled support vectors have αᵢ > 0, and h(x) = ∑αᵢyᵢ k(xᵢ, x) + b votes with them alone.",
  core=["<strong>Dual QP</strong> in $n$ variables with box constraints.",
        "<strong>Sparse:</strong> prediction cost scales with the number of support vectors.",
        "<strong>Kernel + max margin:</strong> non-linear and well-regularized."],
  math="$$\\min_{0\\le\\alpha_i\\le C,\\ \\sum\\alpha_iy_i=0}\\ \\tfrac12\\sum_{i,j}\\alpha_i\\alpha_jy_iy_jK_{ij}-\\sum_i\\alpha_i$$",
  trap="$b$ must be computed from a support vector with $0\\lt\\alpha_i\\lt C$; those with $\\alpha_i=C$ may lie inside the margin."),
}

STORY = {
51301: story("STORY 13 · STEP 1 · NEW FEATURES", "Linear rules underfit curved data: <b>expand the features</b> φ(x), but there are 2ᵈ of them.", [(50306, "XOR breaks the perceptron"), (51105, "high bias")], [(51302, "w lives in the data span")]),
51302: story("STORY 13 · STEP 2 · w = ∑ αᵢxᵢ", "Gradient updates are sums of inputs, so <b>w = ∑αᵢxᵢ</b> forever.", [(51301, "feature expansion"), (50303, "perceptron updates")], [(51303, "only inner products remain")]),
51303: story("STORY 13 · STEP 3 · THE TRICK", "Inner products in φ-space cost <b>O(d)</b>: compute K and learn α.", [(51302, "w = ∑ αᵢxᵢ")], [(51304, "choosing k"), (51305, "which k are allowed")]),
51304: story("STORY 13 · STEP 4 · LIKENESS", "Kernels are <b>similarities</b>: linear, polynomial, RBF.", [(51303, "kernel trick"), (50202, "k-NN distances")], [(51305, "valid kernels")]),
51305: story("STORY 13 · STEP 5 · VALID", "A kernel is valid iff its matrix is <b>PSD</b>; sums and products keep it so.", [(51304, "common kernels")], [(51306, "kernel ridge"), (51307, "kernel SVM")]),
51306: story("STORY 13 · STEP 6 · KERNEL RIDGE", "Ridge in the dual: <b>α = (K + τ²I)⁻¹y</b>.", [(50804, "primal ridge"), (51303, "the trick")], [(51307, "kernel SVM")]),
51307: story("STORY 13 · STEP 7 · KERNEL SVM", "The SVM dual uses only K; <b>support vectors</b> carry all the weight.", [(50904, "support vectors"), (51306, "kernel ridge")], [(51401, "a different non-linear model: trees")]),
}
