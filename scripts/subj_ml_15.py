"""ML topic 15 (lecture note 18): bagging and random forests. Averaging reduces variance (WLLN), bootstrap
samples, the 1/e left-out fraction, out-of-bag error, random forests.
Mango picture: friends re-draw baskets with replacement from your tasted mangoes and vote."""
from ml_lib import *

TOPIC = 15

def d1():
    out = ""
    for k in range(4):
        x = 30 + k * 40
        out += node(x, 34, 34, 16, f"h{'₁₂₃ₘ'[k]}", sz=6.5)
        out += L(x, 42, 120, 82, 0.7)
    out += N(190, 38, "trees from", 6.2) + N(190, 47, "independent baskets", 6.2)
    out += node(120, 90, 80, 16, "ĥ = (1/m) ∑ hᵢ")
    return (out + N(120, 116, "m → ∞: ĥ → h̄ (weak law of large numbers)", 6.3)
            + N(120, 132, "so the variance term 𝔼[(ĥ − h̄)²] → 0", 6.3))

def d2():
    out = basket(20, 30, 60, 22) + N(50, 24, "tasted: D", 6.3)
    for i, c in enumerate("ABCDE"):
        out += N(30 + i * 10, 46, c, 6.5)
    bags = ["A A C D E", "B C C D D", "A B B E E"]
    for j, b in enumerate(bags):
        y = 28 + j * 26
        out += arrow(84, 42, 128, y + 8, 0.7) + basket(132, y, 64, 18) + N(164, y + 13, b, 6.3)
        out += N(204, y + 13, f"D{'₁₂₃'[j]}", 6.3, "start")
    return (out + N(120, 120, "draw n mangoes with replacement from D", 6.3)
            + N(120, 134, "repeats allowed, some mangoes left out", 6.3))

def d3():
    out = ax(24, 112, 226, 18)
    f_ = lambda n: (1 - 1 / n) ** n
    X = lambda n: 24 + (n - 1) * 10
    out += poly([(X(n), 112 - 220 * f_(n)) for n in range(2, 21)], 1)
    out += "".join(C(X(n), 112 - 220 * f_(n), 1.4, "#000") for n in range(2, 21))
    out += dash(24, 112 - 220 / math.e, 226, 112 - 220 / math.e, 0.7, "3 2")
    return (out + N(222, 124, "n", 6.5, "end") + N(222, 26, "1/e ≈ 0.368", 6.3, "end")
            + N(30, 18, "P(mango i left out)", 6.3, "start") + N(130, 80, "(1 − 1/n)ⁿ", 7)
            + N(120, 138, "about 37% of the basket is out of each bag", 6.3))

def d4():
    out = ""
    rows = [("h₁", "A A C D E"), ("h₂", "B C C D D"), ("h₃", "A C C E E"), ("h₄", "A B D D E")]
    for j, (h, b) in enumerate(rows):
        y = 26 + j * 16
        out += N(30, y, h, 6.5) + N(84, y, b, 6.5)
        has = "B" in b
        out += N(160, y, "uses B" if has else "B is out of bag", 6.3, "start" if not has else "start")
    out += R(150, 17, 78, 14, "none", 0.5) + R(150, 49, 78, 14, "none", 0.5)
    return (out + N(120, 100, "h̃ for B = average of h₁ and h₃ only", 6.5)
            + N(120, 116, "OOB error = (1/n) ∑ᵢ ℓ(h̃ᵢ(xᵢ), yᵢ)", 6.5) + N(120, 134, "a free test estimate, no validation split", 6.3))

def d5():
    out = ""
    for k in range(3):
        cx = 44 + k * 76
        out += node(cx, 26, 40, 14, "split?", sz=6) + L(cx, 33, cx - 14, 52, 0.7) + L(cx, 33, cx + 14, 52, 0.7)
        out += node(cx - 16, 58, 22, 12, "", sz=5) + node(cx + 16, 58, 22, 12, "", sz=5)
        out += N(cx, 78, f"tree {k + 1}", 6.2) + N(cx, 90, ["colour, smell", "soft, weight", "smell, soft"][k], 6)
    return (out + N(120, 112, "each split sees k = √d random features", 6.5)
            + N(120, 128, "bootstrap + feature sampling → decorrelated trees", 6.3)
            + N(120, 141, "average (regression) or vote (classification)", 6.2))

CARDS = {
1: dict(cat="MOTIVATION", title="Averaging Classifiers Reduces Variance", d=d1, kind="PROPOSITION",
  stmt=st("Why bagging works.", [
      "Variance term of the error: $\\mathbb E[(h_D(\\mathbf x)-\\bar h(\\mathbf x))^2]$.",
      "Weak law of large numbers: for i.i.d. $\\mathbf x_i$, $\\frac1m\\sum_{i=1}^m\\mathbf x_i\\to\\bar{\\mathbf x}$ as $m\\to\\infty$.",
      "Apply it to classifiers: with $m$ independent data sets $D_1,\\ldots,D_m$,",
      "> $\\hat h=\\frac1m\\sum_{i=1}^mh_{D_i}\\to\\bar h$ as $m\\to\\infty$, so the variance term goes to 0.",
      "Problem: we have only one data set $D$."], "CS 4780 lecture 18"),
  hint="One friend's rule depends a lot on their basket. What about the average of a hundred friends' rules?",
  bd=["<strong>$h_{D_i}$ = one friend's rule.</strong> Noisy: it depends on their basket.",
      "<strong>$\\frac1m\\sum h_{D_i}$ = the committee.</strong> Basket luck averages out.",
      "<strong>$\\to\\bar h$ = no variance left.</strong> Bias and noise are unchanged."],
  conn="<strong>Ask many friends.</strong> Each friend's checklist reflects the odd mangoes in their basket. Average a hundred friends' verdicts and those quirks cancel, leaving the method's typical judgement.",
  cap="Trees h₁, …, hₘ trained on independent baskets are averaged into ĥ = (1/m)∑hᵢ. By the weak law of large numbers ĥ → h̄, so the variance term 𝔼[(ĥ − h̄)²] → 0.",
  core=["<strong>Target:</strong> the variance term of bias–variance.",
        "<strong>Tool:</strong> averaging, the weak law of large numbers.",
        "<strong>Best for</strong> high-variance learners like deep trees."],
  math="$$\\hat h=\\frac1m\\sum_{i=1}^mh_{D_i}\\ \\xrightarrow{m\\to\\infty}\\ \\bar h$$",
  trap="Averaging removes variance, not bias: averaging many biased linear rules still gives a biased rule."),
2: dict(cat="ALGORITHM", title="Bagging: Bootstrap Aggregating", d=d2, kind="ALGORITHM",
  stmt=st("Bagging.", [
      "Simulate drawing data sets from $P$ by sampling from the empirical distribution $Q$ of $D$:",
      "> draw $n$ points from $D$ uniformly with replacement to get $D_i$; repeat for $i=1,\\ldots,m$.",
      "Train $h_i=\\mathcal A(D_i)$ and output $h(\\mathbf x)=\\frac1m\\sum_{i=1}^mh_i(\\mathbf x)$ (vote for classification).",
      "The $D_i$ are not independent, so the WLLN does not strictly apply; in practice bagging still reduces variance a lot."], "CS 4780 lecture 18"),
  hint="You have one basket but want many. How can you make new baskets from the one you have?",
  bd=["<strong>with replacement = bootstrap.</strong> Some mangoes appear twice, some not at all.",
      "<strong>$Q$ = stand-in for $P$.</strong> The basket plays the role of the stall.",
      "<strong>$\\frac1m\\sum h_i$ = aggregate.</strong> Average or majority vote."],
  conn="<strong>Re-drawing the basket.</strong> Give each friend a basket made by picking n mangoes from yours at random, putting each back after noting it. Each basket is a bit different, so each friend's checklist differs, and their vote is steadier than any one checklist.",
  cap="Bootstrap: from the tasted basket D = {A, …, E}, draw n mangoes with replacement to get D₁, D₂, D₃; repeats are allowed and some mangoes are left out.",
  core=["<strong>Bootstrap:</strong> resample with replacement, same size $n$.",
        "<strong>Aggregate:</strong> mean or vote.",
        "<strong>Parallel:</strong> the $m$ models train independently."],
  math="$$D_i\\sim Q^n,\\qquad h(\\mathbf x)=\\frac1m\\sum_{i=1}^m\\mathcal A(D_i)(\\mathbf x)$$",
  trap="Bootstrap samples are drawn from $D$, not from $P$; they are correlated, so the variance never reaches exactly 0."),
3: dict(cat="FACT", title="Each Bag Leaves Out About 1/e of the Data", d=d3, kind="PROPOSITION",
  stmt=st("Left-out fraction.", [
      "A given point is not chosen in one draw with probability $1-\\frac1n$.",
      "It is left out of a bootstrap sample of size $n$ with probability $\\left(1-\\frac1n\\right)^n\\to\\frac1e\\approx0.37$.",
      "So each bag contains about 63% of the distinct training points."], "CS 4780 lecture 18"),
  hint="Draw 100 mangoes with replacement from a basket of 100. Roughly how many of the originals never get picked?",
  bd=["<strong>$1-\\frac1n$ = missed in one draw.</strong>",
      "<strong>$(1-\\frac1n)^n$ = missed in all $n$ draws.</strong> Independent draws multiply.",
      "<strong>$\\to\\frac1e$ = about 37%.</strong> Already close for $n=20$."],
  conn="<strong>The untasted third.</strong> Each friend's re-drawn basket misses about a third of your original mangoes. Those left-out mangoes are fresh for that friend, which gives a free way to test their checklist.",
  cap="The probability (1 − 1/n)ⁿ that a given mango is left out of a bootstrap bag, against n; it quickly approaches 1/e ≈ 0.368 (dashed).",
  core=["<strong>≈ 37% out of bag</strong> for every tree.",
        "<strong>≈ 63% unique</strong> points per bag.",
        "<strong>Enables</strong> the out-of-bag error."],
  math="$$\\Pr[(\\mathbf x_i,y_i)\\notin D_j]=\\Big(1-\\frac1n\\Big)^n\\xrightarrow{n\\to\\infty}\\frac1e\\approx0.37$$",
  trap="The limit is $1/e$, about 37%, for points left out, not 63%; 63% is the fraction of distinct points that are in the bag."),
4: dict(cat="EVALUATION", title="Out-of-Bag Error", d=d4, kind="DEFINITION",
  stmt=st("Out-of-bag (OOB) error.", [
      "For each training point, let $S_i=\\{k:(\\mathbf x_i,y_i)\\notin D_k\\}$ be the bags it is out of.",
      "Out-of-bag prediction: $\\tilde h_i(\\mathbf x)=\\frac1{|S_i|}\\sum_{k\\in S_i}h_k(\\mathbf x)$.",
      "Out-of-bag error: $\\epsilon_{OOB}=\\frac1n\\sum_{i=1}^n\\ell\\big(\\tilde h_i(\\mathbf x_i),y_i\\big)$.",
      "It is an estimate of the test error that needs no separate validation set."], "CS 4780 lecture 18"),
  hint="To judge the committee on mango B, which friends are allowed to vote?",
  bd=["<strong>$S_i$ = bags without point $i$.</strong> Those models never saw it.",
      "<strong>$\\tilde h_i$ = committee of the unbiased.</strong> Only they vote on $\\mathbf x_i$.",
      "<strong>$\\epsilon_{OOB}$ = honest error.</strong> Averaged over all training points."],
  conn="<strong>Fair judges.</strong> To check how well the friends call mango B, ask only the friends whose re-drawn baskets did not contain B. Repeat for every mango and you have a test score without setting any mangoes aside.",
  cap="Mango B is out of the bags of h₁ and h₃ (boxed), so only they vote on B. Averaging the loss of these out-of-bag votes over all points gives the OOB error, a free test-error estimate.",
  core=["<strong>Free validation:</strong> uses every point, no hold-out needed.",
        "<strong>Each point</strong> is judged only by models that never saw it.",
        "<strong>Use it</strong> to tune $m$ and $k$ in random forests."],
  math="$$\\epsilon_{OOB}=\\frac1n\\sum_{i=1}^n\\ell\\Big(\\frac1{|S_i|}\\sum_{k\\in S_i}h_k(\\mathbf x_i),\\ y_i\\Big)$$",
  trap="Averaging all $m$ models on a training point is not OOB: models that saw the point make the estimate optimistic."),
5: dict(cat="ALGORITHM", title="Random Forests", d=d5, kind="ALGORITHM",
  stmt=st("Random forest.", [
      "Draw $m$ bootstrap data sets $D_1,\\ldots,D_m$ from $D$.",
      "For each $D_j$ train a full-depth (no depth limit) decision tree,",
      "> but at every split consider only $k\\le d$ randomly chosen features (a good default is $k=\\sqrt d$).",
      "Output $h(\\mathbf x)=\\frac1m\\sum_jh_j(\\mathbf x)$. Only two hyperparameters, $m$ and $k$, and the method is insensitive to both.",
      "Needs no feature scaling and works with heterogeneous features; often a strong off-the-shelf default."], "CS 4780 lecture 18"),
  hint="If every friend always asks about colour first, their checklists look alike. How do you make them think differently?",
  bd=["<strong>full-depth trees = low bias.</strong> Their high variance is averaged away.",
      "<strong>$k=\\sqrt d$ random features per split = decorrelation.</strong> Averaging works best on different models.",
      "<strong>$m$, $k$ = the only knobs.</strong> More trees never hurts, it only costs time."],
  conn="<strong>Forcing different viewpoints.</strong> If colour is the strongest clue, every friend's checklist starts with it and their verdicts move together. Letting each question consider only a random two of colour, softness, smell and weight makes the friends genuinely differ, so their vote averages out more.",
  cap="A random forest: each tree is grown on its own bootstrap bag, and each split chooses only among k = √d random features (here two of colour, softness, smell, weight). The trees are averaged or vote.",
  core=["<strong>Bagging + feature subsampling.</strong>",
        "<strong>Decorrelated trees</strong> make averaging more effective.",
        "<strong>Robust default</strong> with almost no tuning."],
  math="$$h(\\mathbf x)=\\frac1m\\sum_{j=1}^mh_j(\\mathbf x),\\qquad k=\\sqrt d\\ \\text{features per split}$$",
  trap="Features are resampled at every split, not once per tree; and the trees are grown to full depth, not pruned."),
}

STORY = {
51501: story("STORY 15 · STEP 1 · AVERAGE", "Averaging rules from independent baskets <b>kills the variance term</b>.", [(51105, "high variance"), (51406, "trees have high variance")], [(51502, "only one basket: bootstrap")]),
51502: story("STORY 15 · STEP 2 · BOOTSTRAP", "Resample the basket <b>with replacement</b>; train and average.", [(51501, "why average")], [(51503, "who is left out")]),
51503: story("STORY 15 · STEP 3 · 1/e", "Each bag misses about <b>37%</b> of the basket.", [(51502, "bootstrap")], [(51504, "use them as a test set")]),
51504: story("STORY 15 · STEP 4 · OOB", "Judge each point by the models that <b>never saw it</b>.", [(51503, "left-out fraction"), (51202, "cross-validation")], [(51505, "random forests")]),
51505: story("STORY 15 · STEP 5 · FOREST", "Bagged full trees with <b>√d random features per split</b>.", [(51502, "bagging"), (51404, "ID3")], [(51601, "the other ensemble: boosting")]),
}
