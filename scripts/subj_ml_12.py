"""ML topic 12 (lecture note 12): model selection. Hyperparameters and Occam's razor, under/overfitting against λ,
k-fold cross-validation and LOOCV, telescopic / grid / random search, early stopping.
Mango picture: hold back some tasted mangoes to choose how strict the picking rule should be."""
from ml_lib import *

TOPIC = 12

def d1():
    out = ax(24, 112, 226, 16)
    out += curve(lambda x: 112 - (8 + 0.3 * (x - 24)), 30, 222, d="4 2")
    out += curve(lambda x: 112 - (26 + 0.0045 * (x - 112) ** 2), 30, 222)
    return (out + L(112, 112, 112, 60, 0.5, "2 2") + N(112, 56, "sweet spot", 6.2)
            + N(222, 124, "λ (log scale) →", 6.3, "end") + N(30, 22, "error", 6.3, "start")
            + N(64, 22, "overfit: small λ", 6.2, "start") + N(222, 22, "underfit: large λ", 6.2, "end")
            + N(150, 96, "training (dashed)", 6.2, "start") + N(120, 136, "validation error (solid) is U-shaped in λ", 6.3))

def d2():
    out = ""
    for r in range(5):
        y = 26 + r * 16
        for c in range(5):
            out += R(40 + c * 32, y, 30, 12, MID if c == r else LIGHT, 0.7)
        out += N(34, y + 9, f"run {r + 1}", 6, "end")
    return (out + N(120, 18, "5 folds of the tasted mangoes: grey = held out", 6.3)
            + N(120, 118, "ε(λ) = (1/K) ∑ₖ error on fold k of the rule fit on the rest", 6.3)
            + N(120, 132, "λ* = argmin ε(λ); K = n gives leave-one-out", 6.3))

def d3():
    out = ax(24, 60, 226, 20, 0.8)
    for i, e in enumerate(range(-4, 4)):
        x = 34 + i * 26
        out += L(x, 58, x, 62, 0.8) + N(x, 70, {-4: "10⁻⁴", -3: "10⁻³", -2: "10⁻²", -1: "10⁻¹", 0: "1", 1: "10", 2: "10²", 3: "10³"}[e], 5.6)
    out += C(34 + 5 * 26, 32, 2, "#000") + N(34 + 5 * 26, 26, "best", 6)
    out += L(24, 112, 226, 112, 0.8, ar=True)
    for i in range(9):
        x = 40 + i * 20
        out += L(x, 110, x, 114, 0.8) + N(x, 122, f"{(i + 1) * 2}", 5.6)
    out += C(40 + 4 * 20, 92, 2, "#000")
    return (out + N(130, 86, "fine search around 10", 6.2) + N(120, 136, "telescopic search: order of magnitude first, then refine", 6.3))

def d4():
    out = R(18, 22, 92, 92, "#fff", 0.8) + R(130, 22, 92, 92, "#fff", 0.8)
    for i in range(3):
        for j in range(3):
            out += C(30 + i * 34, 34 + j * 34, 2, "#000")
    import random
    rnd = random.Random(3)
    for _ in range(9):
        out += C(round(136 + rnd.random() * 80, 1), round(28 + rnd.random() * 80, 1), 2, "#000")
    return (out + N(64, 124, "grid: 3 values of each", 6.3) + N(176, 124, "random: 9 values of each", 6.3)
            + N(64, 18, "λ →", 6, "end") + N(176, 18, "λ →", 6, "end")
            + N(120, 138, "if only one hyperparameter matters, random search tries more of it", 6))

def d5():
    out = ax(24, 112, 226, 16)
    out += curve(lambda x: 112 - (20 + 70 * math.exp(-(x - 24) / 40)), 30, 222, d="4 2")
    out += curve(lambda x: 112 - (34 + 56 * math.exp(-(x - 24) / 40) + 0.0018 * max(0, x - 100) ** 2), 30, 222)
    return (out + L(100, 112, 100, 70, 0.8) + N(104, 102, "stop here", 6.3, "start")
            + N(222, 124, "gradient steps →", 6.3, "end") + N(30, 22, "error", 6.3, "start")
            + N(180, 40, "validation (solid)", 6.2) + N(190, 100, "training (dashed)", 6.2)
            + N(120, 136, "stopping after M steps limits how far w can grow", 6.3))

CARDS = {
1: dict(cat="FRAMEWORK", title="Hyperparameters, Occam's Razor and the Sweet Spot", d=d1, kind="DEFINITION",
  stmt=st("Model selection.", [
      "In ERM, $\\min_{\\mathbf w}\\frac1n\\sum_i\\ell(h_{\\mathbf w}(\\mathbf x_i),y_i)+\\lambda r(\\mathbf w)$, $\\mathbf w$ is learned but $\\lambda$ is a hyperparameter set by hand.",
      "Occam's razor: the simplest explanation of the data is preferred (“as simple as possible, but not simpler”).",
      "Underfitting: training and test error both high. Overfitting: training error low, test error rising.",
      "Choose $\\lambda$ by training on a training split and evaluating on a validation split",
      "> for values such as $10^{-5},10^{-4},\\ldots,10^{1},10^{2}$."], "CS 4780 lecture 12"),
  hint="How strict should your rule be? You cannot judge that on the mangoes it was fitted to.",
  bd=["<strong>$\\lambda$ = a knob the data does not set.</strong> Training error always prefers $\\lambda=0$.",
      "<strong>small $\\lambda$ = overfit.</strong> Training error tiny, validation error high.",
      "<strong>large $\\lambda$ = underfit.</strong> Both errors high; the rule is too plain."],
  conn="<strong>Hold some mangoes back.</strong> Fit rules of different strictness on most of your basket, then taste the held-back mangoes to see which rule picks best. A rule that is too loose memorises the basket; one that is too strict ignores real clues.",
  cap="Training error (dashed) rises with λ; validation error (solid) is U-shaped, high for overfit (small λ) and underfit (large λ) rules, lowest at the sweet spot.",
  core=["<strong>Parameters vs hyperparameters:</strong> $\\mathbf w$ learned, $\\lambda$ (and $C$, $k$, depth…) chosen.",
        "<strong>Never pick λ by training error:</strong> it always prefers the most complex model.",
        "<strong>Validation curve</strong> shows the sweet spot."],
  math="$$\\lambda^*=\\operatorname*{argmin}_{\\lambda}\\ \\epsilon_{VA}\\big(\\mathbf w_\\lambda\\big),\\qquad \\mathbf w_\\lambda=\\operatorname*{argmin}_{\\mathbf w}\\ \\epsilon_{TR}(\\mathbf w)+\\lambda r(\\mathbf w)$$",
  trap="Picking λ by minimising training error always returns λ = 0. Training error increases monotonically with λ."),
2: dict(cat="ALGORITHM", title="k-Fold Cross-Validation and LOOCV", d=d2, kind="ALGORITHM",
  stmt=st("K-fold cross-validation.", [
      "Partition the training data into $K$ folds $D_1,\\ldots,D_K$.",
      "For each candidate $\\lambda$: for $k=1,\\ldots,K$, train on $D\\setminus D_k$ and record the error $\\epsilon_{k,\\lambda}$ on $D_k$.",
      "> Average: $\\epsilon_\\lambda=\\frac1K\\sum_k\\epsilon_{k,\\lambda}$ (also gives a standard deviation).",
      "Pick $\\lambda^*=\\operatorname{argmin}_\\lambda\\epsilon_\\lambda$, then retrain on all the data.",
      "$K=n$ is leave-one-out cross-validation (LOOCV), useful for small data sets."], "CS 4780 lecture 12; ESL 7.10"),
  hint="With only 25 tasted mangoes, how can every one of them serve both to fit and to check?",
  bd=["<strong>$D\\setminus D_k$ = fit on the rest.</strong> Each run leaves one fold out.",
      "<strong>$\\frac1K\\sum_k\\epsilon_{k,\\lambda}$ = average held-out error.</strong> Every mango is held out exactly once.",
      "<strong>$K=n$ = LOOCV.</strong> Most training data per run, $n$ runs, best for tiny data sets."],
  conn="<strong>Taking turns.</strong> Split your basket into five piles. Fit the rule on four piles, taste the fifth, and repeat so that each pile is tasted once. The average of the five verdicts is a far steadier estimate than one small held-out pile.",
  cap="Five runs over five folds of the tasted mangoes; in each run the grey fold is held out. Average the held-out errors to get ε(λ), and pick λ* = argmin ε(λ).",
  core=["<strong>Trade-off solved:</strong> small validation sets are noisy, large ones starve training; CV uses everything.",
        "<strong>Cost:</strong> $K$ trainings per candidate λ.",
        "<strong>LOOCV:</strong> $K=n$, important when $n$ is small."],
  math="$$\\epsilon_\\lambda=\\frac1K\\sum_{k=1}^K\\epsilon_{k,\\lambda},\\qquad \\lambda^*=\\operatorname*{argmin}_\\lambda\\epsilon_\\lambda$$",
  trap="The test set stays outside cross-validation. Using CV error as the final reported error after choosing λ by it is optimistic."),
3: dict(cat="SEARCH", title="Telescopic Search", d=d3, kind="ALGORITHM",
  stmt=st("Telescopic search for one hyperparameter.", [
      "First search over orders of magnitude, e.g. $\\lambda\\in\\{10^{-5},10^{-4},\\ldots,10^{1},10^{2}\\}$.",
      "Then search finely around the best value found, e.g. if $10$ is best, try $\\lambda\\in\\{2,4,\\ldots,18\\}$.",
      "Each candidate is scored on the validation set (or by cross-validation)."], "CS 4780 lecture 12"),
  hint="You have no idea whether the right strictness is 0.001 or 100. Where do you start looking?",
  bd=["<strong>orders of magnitude = coarse map.</strong> The right λ can be anywhere across many scales.",
      "<strong>fine grid around the best = zoom in.</strong> Spend effort only where it matters.",
      "<strong>validation scores = the judge.</strong> Each candidate is fit and tested on held-out mangoes."],
  conn="<strong>Zooming in.</strong> First try very lenient, lenient, middling, strict and very strict rules to see roughly where the best one lies. Then try strictness levels close to that one to fine-tune it.",
  cap="Telescopic search: a coarse sweep over powers of ten finds 10 as best, then a fine sweep over 2, 4, …, 18 around it picks the final λ.",
  core=["<strong>Two stages:</strong> logarithmic, then linear.",
        "<strong>Cheap:</strong> far fewer trainings than a fine grid over every scale.",
        "<strong>Assumes</strong> the validation error is reasonably smooth in λ."],
  math="$$\\lambda\\in\\{10^{-5},\\ldots,10^2\\}\\ \\to\\ \\lambda^\\circ\\ \\to\\ \\lambda\\in\\lambda^\\circ\\cdot\\{0.2,0.4,\\ldots,1.8\\}$$",
  trap="A coarse search with too few values can miss a narrow optimum; zoom only once the coarse curve is clearly U-shaped."),
4: dict(cat="SEARCH", title="Grid Search vs Random Search", d=d4, kind="ALGORITHM",
  stmt=st("Searching several hyperparameters.", [
      "Grid search: fix a set of values per hyperparameter and try every combination;",
      "> the cost grows exponentially with the number of hyperparameters.",
      "Random search: sample each hyperparameter at random within a range.",
      "If the model is insensitive to one hyperparameter, a 6×6 grid explores only 6 values of the important one,",
      "> while 36 random settings explore 36 different values of it."], "CS 4780 lecture 12"),
  hint="Strictness and a kernel width both need tuning, but only one of them really matters. Which search wastes fewer tastings?",
  bd=["<strong>grid = every combination.</strong> 3 values each for 2 knobs = 9 runs, but only 3 distinct values per knob.",
      "<strong>random = every run is new.</strong> 9 runs give 9 distinct values of each knob.",
      "<strong>exponential cost = the grid's weakness.</strong> Adding a knob multiplies the runs."],
  conn="<strong>Two dials, one matters.</strong> If only the strictness dial affects how good your picks are, a grid keeps re-trying the same three strictness settings with different useless dial positions. Random settings test a new strictness every time.",
  cap="Left: a 3 × 3 grid tries only 3 values of each hyperparameter. Right: 9 random settings try 9 values of each, which pays off when only one of them matters.",
  core=["<strong>Grid:</strong> simple, systematic, exponential in the number of hyperparameters.",
        "<strong>Random:</strong> same budget, better coverage of each single dimension.",
        "<strong>Both</strong> are scored by validation or cross-validation."],
  math="$$\\text{grid: }\\prod_jm_j\\ \\text{runs};\\qquad \\text{random: }N\\ \\text{runs, }N\\ \\text{distinct values per hyperparameter}$$",
  trap="Random search is not worse than grid search “because it is random”: for the same budget it explores each individual hyperparameter more densely."),
5: dict(cat="REGULARIZATION", title="Early Stopping", d=d5, kind="ALGORITHM",
  stmt=st("Early stopping.", [
      "Stop the optimisation after $M\\ge0$ gradient steps, even if it has not converged.",
      "Choose $M$ by monitoring the validation error and stopping where it is lowest.",
      "Starting from $\\mathbf w=\\mathbf 0$, fewer steps keep $\\mathbf w$ small: early stopping acts as a regularizer."], "CS 4780 lecture 12"),
  hint="While you keep refining the rule on the basket, the held-out mangoes start doing worse. When should you stop refining?",
  bd=["<strong>$M$ = number of steps.</strong> A hyperparameter like λ.",
      "<strong>training error keeps falling.</strong> More steps always fit the basket better.",
      "<strong>validation error turns up = stop.</strong> Past that point the rule fits the basket's quirks."],
  conn="<strong>Stop polishing.</strong> Each round of adjusting the rule fits the basket a bit better. At first the held-back mangoes agree; after a while they start disagreeing, because you are now tuning to quirks of your basket. Stop there.",
  cap="Training error (dashed) keeps falling with gradient steps, validation error (solid) falls then rises. Early stopping halts at its minimum, limiting how far w grows.",
  core=["<strong>Cheap regularizer:</strong> no extra term in the objective.",
        "<strong>Implicit:</strong> limits the effective complexity of $\\mathbf w$.",
        "<strong>Widely used</strong> for neural networks and boosting."],
  math="$$\\mathbf w^{(M)},\\qquad M^*=\\operatorname*{argmin}_M\\ \\epsilon_{VA}(\\mathbf w^{(M)})$$",
  trap="Early stopping chooses M on validation data, so the validation error at M* is optimistic; report the test error separately."),
}

STORY = {
51201: story("STORY 12 · STEP 1 · CHOOSE λ", "The <b>hyperparameters</b> (λ, C, k, depth) are not learned; pick them on held-out mangoes.", [(51104, "the sweet spot"), (50104, "the validation split")], [(51202, "use every mango for validation")]),
51202: story("STORY 12 · STEP 2 · TAKE TURNS", "<b>K-fold CV</b> holds out each fold once and averages; K = n is LOOCV.", [(51201, "validation")], [(51203, "which values to try")]),
51203: story("STORY 12 · STEP 3 · ZOOM IN", "Search λ over <b>orders of magnitude</b>, then refine.", [(51202, "scoring a value")], [(51204, "several hyperparameters at once")]),
51204: story("STORY 12 · STEP 4 · GRID OR RANDOM", "With several knobs, <b>random search</b> covers each one better than a grid.", [(51203, "one knob")], [(51205, "stopping as a knob")]),
51205: story("STORY 12 · STEP 5 · STOP EARLY", "The number of gradient steps is a hyperparameter too: <b>early stopping</b> regularizes.", [(51204, "search"), (50703, "gradient steps")], [(51301, "more flexible models: kernels")]),
}
