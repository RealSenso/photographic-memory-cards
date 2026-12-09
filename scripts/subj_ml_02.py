"""ML topic 02 (lecture note 2): k-nearest neighbours, distances, the Bayes optimal classifier, the best constant,
Cover–Hart, and the curse of dimensionality. Mango picture: judge a new mango by the k most similar mangoes you remember."""
from ml_lib import *

TOPIC = 2

def d1():
    pts = [(60, 50, True), (84, 44, True), (120, 40, True), (150, 54, True), (104, 66, True), (136, 76, False),
           (70, 92, False), (100, 98, False), (160, 100, False), (186, 70, False), (190, 40, True), (128, 102, False)]
    return (plane() + mangoes(pts)
            + circ(118, 64, 18, "none", 0.9, "3 2") + C(118, 64, 2.4, "#000")
            + N(140, 32, "S_x: the 3 nearest", 6.5, "start") + L(132, 36, 126, 50, 0.6)
            + N(118, 133, "2 sweet, 1 sour → h(x) = mode = sweet", 6.8) + legend(160, 128 - 116 + 4))

def d2():
    cx, cy, r = 60, 70, 30
    diamond = PG(f"{cx},{cy - r} {cx + r},{cy} {cx},{cy + r} {cx - r},{cy}", "none", 1)
    return (L(20, cy, 100, cy, 0.6) + L(cx, 30, cx, 110, 0.6) + diamond + circ(cx, cy, r, "none", 1)
            + R(cx - r, cy - r, 2 * r, 2 * r, "none", 1, 0, "3 2")
            + N(cx, 24, "all mangoes at distance 1", 6.5) + N(cx, 118, "◇ p = 1   ○ p = 2   ⬚ p → ∞", 6.5)
            + N(170, 36, "dist(x, z) = (∑ᵣ |xᵣ − zᵣ|ᵖ)^(1/p)", 6.8)
            + N(122, 60, "p = 1: Manhattan, ∑ |xᵣ − zᵣ|", 6.5, "start") + N(122, 74, "p = 2: Euclidean", 6.5, "start")
            + N(122, 88, "p → ∞: maxᵣ |xᵣ − zᵣ|", 6.5, "start")
            + N(122, 110, "which mango is “nearest”", 6.5, "start") + N(122, 120, "depends on p and on scaling", 6.5, "start"))

def d3():
    return (mango(48, 62, True, 2.2) + N(48, 92, "this mango x", 6.5)
            + R(110, 40, 100, 14, MID, 0.9) + R(110, 40, 80, 14, SWEET, 0.9) + N(150, 50, "P(sweet | x) = 0.8", 6.3)
            + N(201, 50, "0.2", 6)
            + N(160, 32, "what the season says about mangoes like x", 6.3)
            + N(110, 72, "hₒₚₜ(x) = argmax over y of P(y | x)", 6.5, "start") + N(110, 81, "= sweet", 6.5, "start")
            + N(110, 96, "still wrong 1 time in 5:", 6.5, "start") + N(110, 107, "ε = 1 − P(y* | x) = 0.2", 6.8, "start")
            + N(120, 126, "no rule using the same features can do better", 6.8))

def d4():
    vals = [3, 7, 2]
    return (bars([v / 10 for v in vals], 60, 104, 34, 80, 20, LIGHT, ["sour", "sweet", "?"])
            + N(60, 20, "classification: most common label", 6.5) + N(94, 40, "← always say “sweet”", 6.5, "start")
            + L(160, 20, 160, 120, 0.5, "2 2")
            + "".join(C(178 + 9 * i, 104 - y, 1.8, "#000") for i, y in enumerate([20, 26, 34, 40, 72])) + L(172, 104 - 30, 222, 104 - 30, 1)
            + L(172, 104 - 34, 222, 104 - 34, 1, "3 2") + N(192, 20, "°Brix", 6.5)
            + N(224, 66, "mean", 6, "end") + N(224, 84, "median", 6, "end")
            + N(120, 132, "the baseline every learned rule must beat", 6.8))

def d5():
    return (mango(56, 56, True, 1.6) + mango(76, 60, False, 1.6) + N(56, 40, "test x", 6.5) + N(84, 78, "nearest x′", 6.5)
            + N(66, 96, "n → ∞: x′ → x", 6.5)
            + N(118, 34, "mistake = labels differ:", 6.5, "start")
            + N(118, 48, "P(y*|x)(1 − P(y*|x′))", 6.5, "start") + N(118, 60, "+ P(y*|x′)(1 − P(y*|x))", 6.5, "start")
            + N(118, 76, "≤ (1 − P(y*|x′)) + (1 − P(y*|x))", 6.5, "start")
            + N(118, 90, "= 2(1 − P(y*|x)) = 2 ε of Bayes", 6.8, "start")
            + N(120, 126, "1-NN error ≤ twice the Bayes error", 7))

def d6():
    out = R(22, 30, 70, 70, "#ffffff", 1) + R(22 + 70 - 22, 30, 22, 22, MID, 0.9) + N(57, 112, "ℓᵈ ≈ k / n", 7)
    out += N(57, 24, "unit cube [0, 1]ᵈ", 6.5) + N(80, 62, "ℓ", 7)
    rows = [("d", "ℓ for k = 10, n = 1000"), ("2", "0.1"), ("10", "0.63"), ("100", "0.955"), ("1000", "0.9954")]
    for i, (a, b) in enumerate(rows):
        y = 40 + i * 14
        out += N(118, y, a, 6.5, "start") + N(146, y, b, 6.5, "start")
    out += L(114, 43, 226, 43, 0.6)
    return out + N(170, 118, "ℓ ≈ (k / n)^(1/d) → 1", 6.8) + N(120, 134, "the 10 “nearest” mangoes fill almost the whole cube", 6.5)

def d7():
    return (L(30, 92, 210, 92, 1) + N(212, 88, "hyperplane", 6.5, "end")
            + C(70, 60, 2.2, "#000") + C(150, 66, 2.2, "#000") + dash(70, 60, 150, 66, 0.8)
            + dash(70, 60, 70, 92, 0.8) + dash(150, 66, 150, 92, 0.8)
            + N(110, 54, "pairwise distance √(Δx² + Δy² + Δz² + …)", 6.3) + N(74, 80, "unchanged", 6, "start")
            + N(120, 110, "a new feature adds to the distance between mangoes", 6.5)
            + N(120, 121, "but not to their distance from the boundary", 6.5)
            + N(120, 136, "so in high d almost every mango sits near the boundary", 6.5))

CARDS = {
1: dict(cat="ALGORITHM", title="k-Nearest Neighbours: Ask the Most Similar Mangoes", d=d1, kind="DEFINITION",
  stmt=st("k-nearest-neighbour classifier.", [
      "Assumption: similar inputs have similar labels.",
      "For a test input $\\mathbf x$, let $S_{\\mathbf x}\\subseteq D$ with $|S_{\\mathbf x}|=k$ such that for all $(\\mathbf x',y')\\in D\\setminus S_{\\mathbf x}$,",
      "> $\\operatorname{dist}(\\mathbf x,\\mathbf x')\\ge\\max_{(\\mathbf x'',y'')\\in S_{\\mathbf x}}\\operatorname{dist}(\\mathbf x,\\mathbf x'')$.",
      "Then $h(\\mathbf x)=\\operatorname{mode}(\\{y'':(\\mathbf x'',y'')\\in S_{\\mathbf x}\\})$.",
      "On a tie, return the result of k-NN with a smaller $k$."], "CS 4780 lecture 2; ESL 13.3"),
  hint="A new mango in your hand: which of the mangoes you remember do you compare it with, and how do they vote?",
  bd=["<strong>$S_{\\mathbf x}$ = the $k$ remembered mangoes closest to this one.</strong> Every mango outside $S_{\\mathbf x}$ is at least as far as the farthest one inside.",
      "<strong>$\\operatorname{dist}$ = what “similar” means.</strong> The whole method stands or falls on how well distance reflects taste.",
      "<strong>$\\operatorname{mode}$ = majority vote.</strong> $k=1$ copies the nearest mango; $k=n$ always predicts the most common label."],
  conn="<strong>Judging by the look-alikes.</strong> You pick up a yellowish, slightly soft mango and recall the three you tasted that looked and felt most like it. Two were sweet, one sour, so you bet on sweet. No rule is ever written down: the basket is the rule.",
  cap="Tasted mangoes in the colour–softness plane. The new mango x (black dot) has three nearest neighbours Sₓ inside the dashed circle: two sweet and one sour, so h(x) = mode = sweet.",
  core=["<strong>Lazy learner:</strong> no training; all work happens at test time, which is slow for large $n$.",
        "<strong>Choice of $k$:</strong> small $k$ follows noise, large $k$ smooths; $k=n$ is the best constant.",
        "<strong>Metric matters:</strong> often learned (LMNN, triplet loss, FaceNet)."],
  math="$$h(\\mathbf x)=\\operatorname{mode}\\{y'':(\\mathbf x'',y'')\\in S_{\\mathbf x}\\},\\quad |S_{\\mathbf x}|=k$$",
  trap="With $k$ even and two classes, ties happen; break them with a smaller $k$. Features on different scales (grams vs a 0–1 colour score) make the distance meaningless unless you rescale."),
2: dict(cat="DISTANCE", title="Minkowski Distance: Manhattan, Euclidean, Max", d=d2, kind="DEFINITION",
  stmt=st("Minkowski distance.", [
      "For $\\mathbf x,\\mathbf z\\in\\mathbb R^d$ and $p\\ge1$, $\\operatorname{dist}(\\mathbf x,\\mathbf z)=\\Big(\\sum_{r=1}^d|x_r-z_r|^p\\Big)^{1/p}$.",
      "$p=1$: Manhattan distance $\\sum_r|x_r-z_r|$.",
      "$p=2$: Euclidean distance $\\sqrt{\\sum_r(x_r-z_r)^2}$.",
      "$p\\to\\infty$: maximum distance $\\max_r|x_r-z_r|$."], "CS 4780 lecture 2"),
  hint="Two mangoes differ a little in colour and a lot in softness. How far apart are they?",
  bd=["<strong>$|x_r-z_r|$ = the difference in one feature.</strong> Colour, softness, smell, weight, one coordinate at a time.",
      "<strong>$p$ = how the differences are combined.</strong> $p=1$ adds them, $p=2$ is straight-line distance, large $p$ lets the biggest difference dominate.",
      "<strong>$p\\to\\infty$ = only the worst feature counts.</strong> Two mangoes are as far apart as their most different feature."],
  conn="<strong>How unlike are two mangoes?</strong> Manhattan adds up the differences in colour, softness and smell; Euclidean takes the straight line through feature space; the max distance says “they differ most in softness, and that is all that counts”.",
  cap="The unit balls of the Minkowski distance: a diamond for p = 1, a circle for p = 2, a square (dashed) for p → ∞. Which mango is nearest depends on p and on how the features are scaled.",
  core=["<strong>General family:</strong> $(\\sum_r|x_r-z_r|^p)^{1/p}$ contains the three common distances.",
        "<strong>Unit balls:</strong> diamond ($p=1$), circle ($p=2$), square ($p=\\infty$).",
        "<strong>Learned metrics:</strong> k-NN becomes truly competitive when the metric is learned from data."],
  math="$$\\operatorname{dist}(\\mathbf x,\\mathbf z)=\\Big(\\sum_{r=1}^d|x_r-z_r|^p\\Big)^{1/p}$$",
  trap="For $p\\lt1$ the formula is not a metric (the triangle inequality fails). And $p\\to\\infty$ gives the max, not the sum."),
3: dict(cat="BENCHMARK", title="The Bayes Optimal Classifier", d=d3, kind="DEFINITION",
  stmt=st("Bayes optimal classifier.", [
      "If $P(y\\mid\\mathbf x)$ were known, predict $y^*=h_{opt}(\\mathbf x)=\\operatorname{argmax}_yP(y\\mid\\mathbf x)$.",
      "Its error rate at $\\mathbf x$ is $\\epsilon_{BayesOpt}=1-P(h_{opt}(\\mathbf x)\\mid\\mathbf x)=1-P(y^*\\mid\\mathbf x)$.",
      "With the same features, no classifier has a lower error.",
      "Example: $P(+1\\mid\\mathbf x)=0.8$, $P(-1\\mid\\mathbf x)=0.2$ gives $y^*=+1$ and $\\epsilon_{BayesOpt}=0.2$."], "CS 4780 lecture 2"),
  hint="If you knew exactly what fraction of mangoes that look like this one are sweet, what would you guess, and how often would you still be wrong?",
  bd=["<strong>$P(y\\mid\\mathbf x)$ = the truth about mangoes like this one.</strong> Of all mangoes with this colour and softness, 80 % are sweet.",
      "<strong>$\\operatorname{argmax}_y$ = bet on the likelier label.</strong> Saying “sweet” is the best any rule can do for this look.",
      "<strong>$1-P(y^*\\mid\\mathbf x)$ = the unavoidable error.</strong> One in five such mangoes is sour anyway; the features simply cannot tell."],
  conn="<strong>The perfect fruit seller.</strong> Even someone who knew the exact share of sweet mangoes for every look would be wrong whenever a sweet-looking mango is sour inside. That irreducible error is the floor every picking rule is measured against.",
  cap="For this mango x, P(sweet | x) = 0.8 and P(sour | x) = 0.2. The Bayes optimal rule says sweet and is still wrong with probability ε = 1 − P(y* | x) = 0.2.",
  core=["<strong>Lower bound:</strong> the Bayes error is the best possible error with these features.",
        "<strong>Not usable:</strong> $P(y|\\mathbf x)$ is unknown; it serves for analysis (e.g. of 1-NN).",
        "<strong>Generative idea:</strong> estimate $P(y|\\mathbf x)$ from data and plug it in (lectures 4–6)."],
  math="$$h_{opt}(\\mathbf x)=\\operatorname*{argmax}_yP(y|\\mathbf x),\\qquad \\epsilon_{BayesOpt}=1-P(y^*|\\mathbf x)$$",
  trap="The Bayes optimal classifier still makes mistakes; its error is 0 only if the label is a deterministic function of the features."),
4: dict(cat="BENCHMARK", title="The Best Constant Predictor", d=d4, kind="DEFINITION",
  stmt=st("Best constant predictor.", [
      "A constant classifier predicts the same value for every input.",
      "Classification: the best constant is the most common training label (k-NN with $k=n$).",
      "Regression: the best constant minimises the training loss:",
      "> the mean label for squared loss, the median label for absolute loss.",
      "A learned classifier should beat it clearly on the test set."], "CS 4780 lecture 2"),
  hint="What is the laziest rule that still uses your basket, and why should you always compare against it?",
  bd=["<strong>Most common label = always say “sweet”.</strong> If 70 % of your tasted mangoes were sweet, this rule is right 70 % of the time.",
      "<strong>Mean label = the best single °Brix guess.</strong> It minimises the squared loss over the basket.",
      "<strong>Median label = the robust single guess.</strong> It minimises the absolute loss and ignores the odd outlier."],
  conn="<strong>The lazy seller.</strong> A seller who says “sweet” about every mango is right as often as sweet mangoes are common. If your clever rule does not beat that, something is wrong with it.",
  cap="Left: with 7 sweet, 3 sour, the best constant always says sweet. Right: °Brix values with their mean (solid) and median (dashed), the best constants for squared and absolute loss.",
  core=["<strong>Upper bound on error:</strong> the constant predictor gives an error any useful classifier must beat.",
        "<strong>k-NN connection:</strong> with $k=n$ k-NN returns the most common label.",
        "<strong>Debugging:</strong> always report the best constant baseline next to your test error."],
  math="$$c^*=\\operatorname*{argmin}_c\\frac1n\\sum_i\\ell(c,y_i):\\ \\text{mode (0/1)},\\ \\bar y\\ \\text{(squared)},\\ \\operatorname{median}\\ \\text{(absolute)}$$",
  trap="With unbalanced classes (95 % sweet) a 95 % accuracy may be no better than the constant. Compare with the baseline, not with 50 %."),
5: dict(cat="THEOREM", title="Cover–Hart: 1-NN Is at Most Twice the Bayes Error", d=d5, kind="THEOREM",
  stmt=st("Cover and Hart (1967).", [
      "As $n\\to\\infty$, the 1-NN error is at most twice the Bayes optimal error.",
      "Proof sketch: as $n\\to\\infty$, $\\operatorname{dist}(\\mathbf x_{NN},\\mathbf x_t)\\to0$, so $P(y^*\\mid\\mathbf x_{NN})=P(y^*\\mid\\mathbf x_t)$, and",
      "> $\\epsilon_{NN}=P(y^*|\\mathbf x_t)(1-P(y^*|\\mathbf x_{NN}))+P(y^*|\\mathbf x_{NN})(1-P(y^*|\\mathbf x_t))$",
      "> $\\le(1-P(y^*|\\mathbf x_{NN}))+(1-P(y^*|\\mathbf x_t))=2(1-P(y^*|\\mathbf x_t))=2\\epsilon_{BayesOpt}$.",
      "Similar guarantees hold for $k\\gt1$."], "CS 4780 lecture 2; Cover & Hart (1967)"),
  hint="With infinitely many tasted mangoes, your nearest remembered mango looks exactly like the new one. When can copying its label still be wrong?",
  bd=["<strong>$\\mathbf x_{NN}\\to\\mathbf x_t$ = a perfect look-alike.</strong> With enough data the nearest mango has the same features, hence the same $P(y|\\mathbf x)$.",
      "<strong>Two terms = the two ways labels can differ.</strong> The test mango is sweet and its twin sour, or the other way round.",
      "<strong>$\\le2\\epsilon_{BayesOpt}$ = drop the factors that are at most 1.</strong> Each term is at most $1-P(y^*|\\cdot)$, the Bayes error."],
  conn="<strong>Copying a twin.</strong> Even an identical-looking mango can taste different from yours. 1-NN errs when the twin and yours disagree, which happens at most twice as often as the perfect seller errs.",
  cap="As n → ∞ the nearest neighbour x′ coincides with the test mango x. 1-NN is wrong when their labels differ, an event of probability at most 2(1 − P(y* | x)), twice the Bayes error.",
  core=["<strong>Good news:</strong> 1-NN is asymptotically within a factor 2 of the best possible classifier.",
        "<strong>Key step:</strong> $\\operatorname{dist}(\\mathbf x_{NN},\\mathbf x_t)\\to0$, so both points share $P(y^*|\\cdot)$.",
        "<strong>Bad news:</strong> “$n\\to\\infty$” is the catch; in high dimensions the neighbours never get close (the curse)."],
  math="$$\\epsilon_{NN}\\le(1-P(y^*|\\mathbf x_{NN}))+(1-P(y^*|\\mathbf x_t))=2\\,\\epsilon_{BayesOpt}$$",
  trap="This is an asymptotic statement ($n\\to\\infty$) and needs $\\operatorname{dist}(\\mathbf x_{NN},\\mathbf x_t)\\to0$, which fails badly when $d$ is large."),
6: dict(cat="CURSE", title="Curse of Dimensionality: Neighbours Stop Being Near", d=d6, kind="WORKED EXAMPLE",
  stmt=st("Curse of dimensionality.", [
      "Draw $n$ points uniformly in $[0,1]^d$ and let $\\ell$ be the edge of the smallest cube containing the $k$ nearest neighbours of a test point.",
      "Then $\\ell^d\\approx\\frac kn$, so $\\ell\\approx\\big(\\frac kn\\big)^{1/d}$.",
      "For $k=10$, $n=1000$: $\\ell\\approx0.1,\\ 0.63,\\ 0.955,\\ 0.9954$ for $d=2,10,100,1000$.",
      "Keeping $\\ell=0.1$ needs $n=k\\cdot10^d$ points: exponential in $d$."], "CS 4780 lecture 2"),
  hint="Describe each mango by a thousand numbers instead of four. How close are its ten nearest neighbours now?",
  bd=["<strong>$\\ell^d\\approx k/n$ = the neighbours' share of the volume.</strong> The small cube holds $k$ of the $n$ uniform points, so its volume is about $k/n$.",
      "<strong>$\\ell\\approx(k/n)^{1/d}$ = take the $d$-th root.</strong> For large $d$ any fixed share has edge close to 1.",
      "<strong>$n=k\\cdot10^d$ = the cost of staying local.</strong> More points than electrons in the universe for $d\\gt100$."],
  conn="<strong>A thousand measurements per mango.</strong> With colour and softness only, your ten closest mangoes really look alike. Measure a thousand things about each mango and the ten “closest” differ from it in almost every way, so their vote says little.",
  cap="In the unit cube the small cube with edge ℓ holds the k nearest neighbours, so ℓᵈ ≈ k/n. The table shows ℓ for k = 10, n = 1000: already 0.63 at d = 10 and almost 1 at d = 1000.",
  core=["<strong>Distances concentrate:</strong> in high $d$ all pairwise distances fall into a narrow range.",
        "<strong>k-NN breaks:</strong> the neighbours are not closer, hence not more similar, than any other point.",
        "<strong>More data does not save you:</strong> the required $n$ grows exponentially with $d$."],
  math="$$\\ell^d\\approx\\frac kn\\ \\Rightarrow\\ \\ell\\approx\\Big(\\frac kn\\Big)^{1/d}\\xrightarrow{d\\to\\infty}1$$",
  trap="The curse is about uniform data in the full space. Real data (faces, digits) often lies near a low-dimensional manifold, where k-NN can still work."),
7: dict(cat="CURSE", title="Distances to Hyperplanes and Low-Dimensional Structure", d=d7, kind="PROPOSITION",
  stmt=st("Distances to a hyperplane in high dimension.", [
      "Adding a dimension can only increase the distance between two points:",
      "> $\\sqrt{\\Delta x^2+\\Delta y^2}\\le\\sqrt{\\Delta x^2+\\Delta y^2+\\Delta z^2}$.",
      "The distance to a hyperplane depends only on the component along its normal;",
      "> in $d$ dimensions, $d-1$ directions are orthogonal to the normal and do not change it.",
      "Hence in high $d$ points are far from each other but close to hyperplanes.",
      "Data often lies on a low-dimensional subspace or manifold, where nearness is meaningful again."], "CS 4780 lecture 2"),
  hint="A new measurement makes two mangoes look less alike. Does it move either of them closer to the line between sweet and sour?",
  bd=["<strong>$\\sqrt{\\Delta x^2+\\Delta y^2+\\Delta z^2}$ = distances only grow.</strong> Every added feature adds a nonnegative term.",
      "<strong>$d-1$ directions orthogonal to the normal = free movement.</strong> Moving along them leaves the distance to the boundary unchanged.",
      "<strong>Low-dimensional structure = the escape.</strong> Faces in millions of pixels vary along fewer than 50 attributes."],
  conn="<strong>Near the line, far from each other.</strong> Each extra measurement spreads your mangoes further apart, but a sweet/sour boundary only cares about one direction. So in many dimensions most mangoes sit close to the boundary: a tiny change can flip the verdict, which is what adversarial examples exploit.",
  cap="Two mangoes and a hyperplane. Adding a feature increases their pairwise distance but leaves their distances to the hyperplane unchanged, so in high d almost every point sits near the boundary.",
  core=["<strong>Pairwise distances grow</strong> with $d$, distances to hyperplanes do not.",
        "<strong>Consequence:</strong> linear classifiers (Perceptron, SVM) work in high $d$; points lie close to the boundary (adversarial samples).",
        "<strong>Manifolds:</strong> natural data has intrinsic dimension far below $d$."],
  math="$$\\|\\mathbf x-\\mathbf z\\|\\ \\uparrow\\ \\text{with }d,\\qquad \\frac{|\\mathbf w^\\top\\mathbf x+b|}{\\|\\mathbf w\\|}\\ \\text{unchanged by directions}\\perp\\mathbf w$$",
  trap="Adversarial examples are often blamed on network complexity; the notes point to geometry: in high $d$ every point is near the decision hyperplane."),
}

STORY = {
50201: story("STORY 2 · STEP 1 · ASK THE LOOK-ALIKES", "The simplest learner turns <b>local smoothness</b> into a rule: copy the majority label of the k most similar mangoes.", [(50106, "the smoothness assumption")], [(50202, "what “similar” means"), (50205, "how good it gets")]),
50202: story("STORY 2 · STEP 2 · HOW FAR APART", "k-NN needs a <b>distance</b>; the Minkowski family covers Manhattan, Euclidean and max.", [(50201, "k-NN")], [(50203, "the best possible rule"), (51304, "kernels as similarities")]),
50203: story("STORY 2 · STEP 3 · THE PERFECT SELLER", "If $P(y|\\mathbf x)$ were known, the <b>Bayes optimal</b> rule would be best, and still err with probability $1-P(y^*|\\mathbf x)$.", [(50201, "k-NN")], [(50204, "the opposite benchmark"), (50401, "estimating P from data")]),
50204: story("STORY 2 · STEP 4 · THE LAZY SELLER", "The <b>best constant</b> is the floor every learned rule must beat: mode, mean or median.", [(50203, "Bayes optimal")], [(50205, "where 1-NN sits between them")]),
50205: story("STORY 2 · STEP 5 · TWICE THE BEST", "With infinite data, 1-NN is <b>at most twice the Bayes error</b>.", [(50203, "Bayes error"), (50201, "1-NN")], [(50206, "the catch: high dimensions")]),
50206: story("STORY 2 · STEP 6 · THE CURSE", "In high dimension the <b>nearest neighbours are not near</b>: $\\ell\\approx(k/n)^{1/d}\\to1$.", [(50205, "needs close neighbours")], [(50207, "hyperplanes behave differently")]),
50207: story("STORY 2 · STEP 7 · NEAR THE LINE", "Points drift apart but <b>stay close to hyperplanes</b>, which is why linear classifiers come next.", [(50206, "the curse")], [(50301, "the Perceptron's hyperplane"), (50901, "the margin of a hyperplane")]),
}
