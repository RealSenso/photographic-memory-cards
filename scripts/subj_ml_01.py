"""ML topic 01 (lecture note 1): the supervised learning setup, label spaces, losses, splits, generalization, no free lunch.
Mango picture: the basket of mangoes you tasted is D, your picking rule is h, a sour buy is the loss."""
from ml_lib import *

TOPIC = 1

def d1():
    pts = [(48, 52, True), (62, 40, True), (78, 58, True), (56, 70, False), (40, 84, False), (70, 88, False)]
    return (basket(28, 96, 64, 18) + mangoes(pts) + N(60, 126, "D = {(xᵢ, yᵢ)}: tasted mangoes", 6.5)
            + N(60, 24, "the stall's season P(X, Y)", 6.5) + R(22, 30, 76, 66, "none", 0.7, 6, "3 2")
            + arrow(104, 66, 134, 66, 1) + N(119, 60, "learn", 6.5)
            + node(162, 66, 52, 26, "picking rule", "h: ℝᵈ → C")
            + arrow(190, 66, 206, 66, 1) + mango(218, 66, True, 1.1) + N(218, 82, "next mango x", 6.5)
            + N(218, 92, "h(x) = y ?", 6.5) + N(162, 106, "xᵢ ∈ ℝᵈ = (colour, softness, smell, …)", 6.5)
            + N(162, 116, "yᵢ ∈ C = {sweet +1, sour −1}", 6.5))

def d2():
    return (node(42, 30, 70, 22, "binary", "C = {−1, +1}") + mango(26, 52, True) + N(34, 54.5, "+1", 6.5, "start")
            + mango(56, 52, False) + N(64, 54.5, "−1", 6.5, "start")
            + node(120, 30, 70, 22, "multi-class", "C = {1, …, K}") + N(120, 56, "Alphonso · Kesar · Totapuri", 6)
            + node(198, 30, 70, 22, "regression", "C = ℝ") + N(198, 56, "sweetness 14.2 °Brix", 6)
            + R(20, 72, 200, 22, LIGHT, 0.8, 3) + N(26, 81, "dense x: colour, softness, weight, smell", 6.5, "start")
            + N(26, 90, "d ≈ 4, almost every entry nonzero", 6.2, "start")
            + R(20, 100, 200, 22, "#ffffff", 0.8, 3) + N(26, 109, "photo x: 3 numbers (R, G, B) per pixel", 6.5, "start")
            + N(26, 118, "d ≈ 3 × #pixels, in the millions", 6.2, "start")
            + N(120, 136, "x ∈ ℝᵈ: one number per feature", 6.5))

def d3():
    base, x0 = 118, 124
    sq = curve(lambda x: base - ((x - x0) / 40) ** 2 * 40, 64, 184)
    ab = curve(lambda x: base - abs(x - x0) / 40 * 40, 44, 204, d="4 2")
    z1 = L(30, 78, 112, 78, 1) + L(136, 78, 218, 78, 1) + C(x0, base, 1.6, "#000")
    return (ax(24, base, 224, 18) + sq + ab + z1 + N(224, base + 10, "h(x) − y", 6.5, "end")
            + N(186, 30, "squared (h − y)²", 6.5) + N(208, 64, "absolute |h − y|", 6.5, "end")
            + N(32, 72, "0/1: 1 if h(x) ≠ y", 6.5, "start") + N(124, 132, "0 at a perfect pick", 6.5)
            + N(30, 24, "L(h) = (1/n) ∑ ℓ(h(xᵢ), yᵢ)", 6.8, "start"))

def d4():
    return (R(20, 26, 140, 20, MID, 0.9) + N(90, 39, "training set 80 %: learn h", 6.8)
            + R(160, 26, 30, 20, LIGHT, 0.9) + N(175, 39, "valid.", 6.3)
            + R(190, 26, 30, 20, "#ffffff", 0.9) + N(205, 39, "test", 6.3)
            + N(175, 20, "10 %", 6) + N(205, 20, "10 %", 6)
            + arrow(175, 48, 175, 64, 1) + N(175, 72, "tune, re-fit", 6.5)
            + arrow(205, 48, 205, 84, 1) + N(205, 92, "touch once", 6.5)
            + N(20, 66, "split by time if the data is in time:", 6.5, "start")
            + N(20, 76, "taste June's mangoes, judge July's", 6.5, "start")
            + R(20, 98, 200, 30, "#ffffff", 0.8, 3, "3 2")
            + N(26, 109, "memorizer: h(x) = yᵢ if x = xᵢ, else 0", 6.5, "start")
            + N(26, 121, "0 % training error, useless on a new mango", 6.5, "start"))

def d5():
    xs = [20 + i * 10 for i in range(21)]
    ys = [92 - 34 * (1 - math.exp(-i / 4)) + (10 if i % 3 == 0 else -6 if i % 3 == 1 else 3) * math.exp(-i / 7) for i in range(21)]
    pts = list(zip([30 + 9 * i for i in range(21)], ys))
    return (ax(24, 118, 226, 18) + poly(pts, 1) + dash(24, 58, 222, 58)
            + N(222, 52, "ε = 𝔼₍ₓ,ᵧ₎∼P[ℓ(x, y | h)]", 6.5, "end") + N(150, 84, "test error: average loss on the held-out mangoes", 6.5)
            + N(226, 128, "number of test mangoes →", 6.5, "end") + N(30, 26, "loss", 6.5, "start")
            + N(120, 140, "law of large numbers: test error → ε", 6.8))

def d6():
    pts = [(40 + 30 * i, 112 - 18 * i) for i in range(5)]
    out = ax(24, 124, 226, 14) + "".join(C(x, y, 2.2, "#000") for x, y in pts)
    smooth = poly([(30, 124 - 6), (226 - 10, 124 - 6 - 18 * 6.0)], 1, "4 2")
    wild = poly([(40 + 30 * t / 8, 112 - 18 * t / 8 + 14 * math.sin(t * math.pi / 8)) for t in range(0, 33)], 0.9)
    return (out + smooth + wild + L(85, 128, 85, 20, 0.6, "2 2") + N(85, 16, "x = 2.5 ?", 6.5)
            + N(110, 112, "smooth guess: y = 2.5", 6.5, "start") + N(170, 50, "wiggly fit", 6.5, "start") + N(120, 138, "both curves fit the 5 tasted mangoes", 6.5)
            + N(222, 120, "x", 6.5, "end"))

CARDS = {
1: dict(cat="SETUP", title="Supervised Learning: Learn a Rule from Labelled Pairs", d=d1, kind="DEFINITION",
  stmt=st("Supervised learning.", [
      "The training data is $D=\\{(\\mathbf x_1,y_1),\\ldots,(\\mathbf x_n,y_n)\\}\\subseteq\\mathbb R^d\\times\\mathcal C$,",
      "> where $\\mathbb R^d$ is the feature space and $\\mathcal C$ the label space.",
      "The pairs $(\\mathbf x_i,y_i)$ are drawn i.i.d. from an unknown distribution $P(X,Y)$.",
      "Goal: learn $h:\\mathbb R^d\\to\\mathcal C$ such that for a new $(\\mathbf x,y)\\sim P$,",
      "> $h(\\mathbf x)=y$ with high probability (or $h(\\mathbf x)\\approx y$)."], "CS 4780 lecture 1"),
  hint="You have tasted a basket of mangoes and noted which were sweet. What exactly do you want to learn from that basket?",
  bd=["<strong>$(\\mathbf x_i,y_i)$ = one tasted mango.</strong> $\\mathbf x_i$ is what you can see and feel before buying; $y_i$ is what you only learn after the first bite.",
      "<strong>$P(X,Y)$ = the stall's whole season.</strong> Unknown to you; your basket is a random sample from it, each mango drawn independently.",
      "<strong>$h(\\mathbf x)=y$ on a new pair = the real goal.</strong> Being right on the basket is easy; being right on the next mango you have not tasted is the point."],
  conn="<strong>The basket teaches the rule.</strong> Nobody writes the rule “yellow and slightly soft means sweet” by hand. You taste mangoes, remember how each looked and felt, and let the pairs shape your rule. Next week the rule picks for you.",
  cap="The stall's season P(X, Y) gives the basket D of tasted mangoes (xᵢ, yᵢ). Learning turns D into a picking rule h, which is judged on the next mango x: is h(x) = y?",
  core=["<strong>Data:</strong> $n$ i.i.d. pairs $(\\mathbf x_i,y_i)\\sim P(X,Y)$, features $\\mathbf x_i\\in\\mathbb R^d$, labels $y_i\\in\\mathcal C$.",
        "<strong>Program from data:</strong> instead of hand-written rules (spam filters that spammers reverse-engineer), the classifier $h$ is learned from labelled examples.",
        "<strong>Target:</strong> predict well on new draws from the same $P$, not just on $D$."],
  math="$$D=\\{(\\mathbf x_i,y_i)\\}_{i=1}^n\\subseteq\\mathbb R^d\\times\\mathcal C,\\qquad (\\mathbf x_i,y_i)\\overset{\\text{iid}}{\\sim}P,\\qquad h(\\mathbf x)\\approx y$$",
  trap="$P(X,Y)$ is never known: you only ever see the sample $D$. And i.i.d. is an assumption; if next month's mangoes come from a different farm, the guarantee is gone."),
2: dict(cat="SETUP", title="Label Spaces and Feature Vectors", d=d2, kind="DEFINITION",
  stmt=st("Label spaces and feature vectors.", [
      "Binary classification: $\\mathcal C=\\{0,1\\}$ or $\\mathcal C=\\{-1,+1\\}$.",
      "Multi-class classification: $\\mathcal C=\\{1,2,\\ldots,K\\}$ with $K\\ge2$.",
      "Regression: $\\mathcal C=\\mathbb R$.",
      "A feature vector $\\mathbf x_i=(x_{i1},\\ldots,x_{id})\\in\\mathbb R^d$ has one coordinate per feature;",
      "> it is dense if most coordinates are nonzero, sparse if most are zero (e.g. bag-of-words)."], "CS 4780 lecture 1"),
  hint="Sweet or sour, which variety, or how sweet exactly: what changes when the answer you want changes?",
  bd=["<strong>$\\{-1,+1\\}$ = sweet or sour.</strong> Two answers; the ±1 coding makes later formulas like $y\\,\\mathbf w^\\top\\mathbf x$ work.",
      "<strong>$\\{1,\\ldots,K\\}$ = which variety.</strong> Exactly one of $K$ classes, such as Alphonso, Kesar or Totapuri.",
      "<strong>$\\mathbb R$ = how sweet.</strong> A number such as 14.2 °Brix: regression, where “close” matters, not just right or wrong."],
  conn="<strong>Three questions about one mango.</strong> “Will it be sweet?” is binary, “which variety is it?” is multi-class, “how many °Brix?” is regression. The features you write down are the same: colour, softness, smell, weight; a photo of the mango gives millions of pixel features instead.",
  cap="The three label spaces: binary (sweet +1 / sour −1), multi-class (variety) and regression (°Brix). Below, a dense feature vector of a few measurements and a photo with three numbers per pixel.",
  core=["<strong>Binary, multi-class, regression:</strong> $\\mathcal C=\\{-1,+1\\}$, $\\{1,\\ldots,K\\}$ or $\\mathbb R$.",
        "<strong>Dense features:</strong> patient records, $d\\lesssim100$, most entries nonzero.",
        "<strong>Sparse or huge features:</strong> bag-of-words counts ($d\\sim10^5$–$10^7$, mostly zero; TF-IDF, feature hashing) and images (3 colour values per pixel)."],
  math="$$\\mathcal C\\in\\{\\{-1,+1\\},\\ \\{1,\\ldots,K\\},\\ \\mathbb R\\},\\qquad \\mathbf x_i\\in\\mathbb R^d$$",
  trap="With $\\{0,1\\}$ labels the trick $y_i\\mathbf w^\\top\\mathbf x_i\\gt0\\iff$ correct does not work; the Perceptron and SVM need $\\{-1,+1\\}$."),
3: dict(cat="LOSS", title="Loss Functions: 0/1, Squared, Absolute", d=d3, kind="DEFINITION",
  stmt=st("Loss functions.", [
      "Fix a hypothesis class $\\mathcal H$. A loss scores $h\\in\\mathcal H$ on $D$; higher is worse, 0 is perfect.",
      "Zero-one loss: $L_{0/1}(h)=\\frac1n\\sum_{i=1}^n\\delta_{h(\\mathbf x_i)\\ne y_i}$ (the training error).",
      "Squared loss: $L_{sq}(h)=\\frac1n\\sum_{i=1}^n(h(\\mathbf x_i)-y_i)^2$;",
      "> its best prediction is the mean $h(\\mathbf x)=\\mathbb E_{P(y|\\mathbf x)}[y]$.",
      "Absolute loss: $L_{abs}(h)=\\frac1n\\sum_{i=1}^n|h(\\mathbf x_i)-y_i|$;",
      "> its best prediction is the median of $P(y|\\mathbf x)$.",
      "Learning: $h=\\operatorname{argmin}_{h\\in\\mathcal H}L(h)$."], "CS 4780 lecture 1"),
  hint="A slightly-off sweetness guess and a wildly-off one: how much should each cost you?",
  bd=["<strong>$\\delta_{h(\\mathbf x_i)\\ne y_i}$ = one wrong pick costs 1.</strong> Counts mistakes; flat everywhere else, so it gives no slope to follow.",
      "<strong>$(h-y)^2$ = big misses cost a lot.</strong> A guess 4 °Brix off costs 16, one 0.1 off costs only 0.01; the best constant is the mean.",
      "<strong>$|h-y|$ = misses cost in proportion.</strong> Less swayed by a few freak mangoes; the best constant is the median."],
  conn="<strong>What a bad pick costs.</strong> For sweet or sour you just count the sour mangoes you bought. For guessing °Brix, squared loss punishes the one awful guess, absolute loss treats every °Brix of error the same and shrugs off the odd rotten mango.",
  cap="Loss against the error h(x) − y: the 0/1 loss is a step (0 at a correct pick, 1 otherwise), the squared loss a parabola, the absolute loss (dashed) a V. All are 0 at a perfect pick.",
  core=["<strong>Hypothesis class $\\mathcal H$:</strong> the set of rules you allow (linear, trees, networks); choosing it encodes assumptions.",
        "<strong>Normalised loss:</strong> divide by $n$ to get an average loss per example, independent of $n$.",
        "<strong>Squared vs absolute:</strong> squared is differentiable and estimates the mean; absolute is robust to noise and estimates the median."],
  math="$$L_{0/1}=\\tfrac1n\\sum_i\\delta_{h(\\mathbf x_i)\\ne y_i},\\quad L_{sq}=\\tfrac1n\\sum_i(h(\\mathbf x_i)-y_i)^2,\\quad L_{abs}=\\tfrac1n\\sum_i|h(\\mathbf x_i)-y_i|$$",
  trap="The 0/1 loss is used to evaluate classifiers but rarely to train them: it is not continuous or differentiable. Mean goes with squared loss, median with absolute loss; do not swap them."),
4: dict(cat="PROTOCOL", title="Train, Validation and Test Splits", d=d4, kind="ALGORITHM",
  stmt=st("Train / validation / test protocol.", [
      "Split $D$ into $D_{TR}$, $D_{VA}$, $D_{TE}$ (typically 80 %, 10 %, 10 %).",
      "Learning: $h^*=\\operatorname{argmin}_{h\\in\\mathcal H}\\frac1{|D_{TR}|}\\sum_{(\\mathbf x,y)\\in D_{TR}}\\ell(\\mathbf x,y\\mid h)$.",
      "Use $D_{VA}$ to detect overfitting and choose among models; revise $h$ and re-validate.",
      "Evaluation: $\\epsilon_{TE}=\\frac1{|D_{TE}|}\\sum_{(\\mathbf x,y)\\in D_{TE}}\\ell(\\mathbf x,y\\mid h^*)$, computed once.",
      "Split by time if the data has a temporal component; uniformly at random only if it is i.i.d."], "CS 4780 lecture 1"),
  hint="If you judge your picking rule on the very mangoes it was built from, what can go wrong?",
  bd=["<strong>$D_{TR}$ = mangoes you learn from.</strong> The rule is fitted to these; its error here is optimistic.",
      "<strong>$D_{VA}$ = mangoes to compare rules on.</strong> Used again and again while you tune, so it is slowly used up as a fair judge.",
      "<strong>$\\epsilon_{TE}$ on $D_{TE}$ = the honest final grade.</strong> Looked at once, after every choice is made."],
  conn="<strong>Keep some mangoes aside.</strong> Of a crate of 100 you build your rule on 80, compare rule variants on 10, and keep 10 untouched until the end. If the crates came week by week, learn on June and test on July, because the rule will be used on future mangoes.",
  cap="The training set (80 %) learns h, the validation set (10 %) is used to tune and re-fit, the test set (10 %) is touched once. The memorizer has 0 % training error and is useless on a new mango.",
  core=["<strong>Memorizer:</strong> $h(\\mathbf x)=y_i$ if $\\mathbf x=\\mathbf x_i$, else 0: zero training error, terrible on new data (overfitting).",
        "<strong>Validation trade-off:</strong> a larger $D_{TR}$ trains better; a larger $D_{VA}$ gives a less noisy validation estimate.",
        "<strong>How to split:</strong> by time if temporal, uniformly at random if i.i.d.; never alphabetically or by feature value."],
  math="$$h^*=\\operatorname*{argmin}_{h\\in\\mathcal H}\\frac1{|D_{TR}|}\\sum_{D_{TR}}\\ell(\\mathbf x,y|h),\\qquad \\epsilon_{TE}=\\frac1{|D_{TE}|}\\sum_{D_{TE}}\\ell(\\mathbf x,y|h^*)$$",
  trap="Tuning on the test set makes $\\epsilon_{TE}$ optimistic: it is then a validation set. A random split of time-ordered data leaks the future into training."),
5: dict(cat="GENERALIZATION", title="Generalization Error and the Test Error", d=d5, kind="PROPOSITION",
  stmt=st("Test error estimates generalization error.", [
      "The generalization error of $h^*$ is $\\epsilon=\\mathbb E_{(\\mathbf x,y)\\sim P}[\\ell(\\mathbf x,y\\mid h^*)]$.",
      "If the test pairs are drawn i.i.d. from $P$ independently of $h^*$, then",
      "> $\\epsilon_{TE}=\\frac1{|D_{TE}|}\\sum_{D_{TE}}\\ell(\\mathbf x,y\\mid h^*)$ is an unbiased estimator of $\\epsilon$,",
      "> and $\\epsilon_{TE}\\to\\epsilon$ as $|D_{TE}|\\to\\infty$ (weak law of large numbers)."], "CS 4780 lecture 1"),
  hint="Your rule's true error is over the whole season. How can ten untasted mangoes tell you about it?",
  bd=["<strong>$\\epsilon=\\mathbb E_P[\\ell]$ = error over the whole season.</strong> The number you care about and can never compute exactly.",
      "<strong>$\\epsilon_{TE}$ = average over the held-out mangoes.</strong> Each held-out mango is a fresh draw from $P$, so its loss has mean $\\epsilon$.",
      "<strong>$|D_{TE}|\\to\\infty$ = the estimate settles.</strong> The law of large numbers: an average of i.i.d. losses converges to their mean."],
  conn="<strong>A fair sample of the season.</strong> Ten mangoes you never used for building the rule behave like ten random mangoes from the stall. The share of them your rule gets wrong is an honest guess of how often it will fail all season, and it gets sharper the more you hold back.",
  cap="The running test error ε-test (average loss over the held-out mangoes) wobbles and settles on the dashed line ε = 𝔼[ℓ(x, y | h)] as the number of test mangoes grows: the law of large numbers.",
  core=["<strong>Unbiased:</strong> $\\mathbb E[\\epsilon_{TE}]=\\epsilon$ because each test loss has mean $\\epsilon$ and the test set is independent of $h^*$.",
        "<strong>Consistent:</strong> the weak law of large numbers gives $\\epsilon_{TE}\\to\\epsilon$ in probability.",
        "<strong>Training error is biased:</strong> $h^*$ was chosen to make it small, so it underestimates $\\epsilon$."],
  math="$$\\epsilon=\\mathbb E_{(\\mathbf x,y)\\sim P}[\\ell(\\mathbf x,y|h^*)],\\qquad \\mathbb E[\\epsilon_{TE}]=\\epsilon,\\qquad \\epsilon_{TE}\\xrightarrow{|D_{TE}|\\to\\infty}\\epsilon$$",
  trap="Unbiasedness needs independence of the test set from $h^*$. The training error and a re-used validation error are not unbiased estimates of $\\epsilon$."),
6: dict(cat="ASSUMPTIONS", title="No Free Lunch: Every Learner Must Assume", d=d6, kind="THEOREM",
  stmt=st("No free lunch (informal).", [
      "Without assumptions on $P$, no learning algorithm is better than any other on unseen inputs:",
      "> every successful algorithm must make assumptions, encoded by its hypothesis class $\\mathcal H$.",
      "Example: from $(1,1),(2,2),(3,3),(4,4),(5,5)$ the label at $x=2.5$ cannot be known without an assumption.",
      "The most common assumption: the function to learn is locally smooth."], "CS 4780 lecture 1; Wolpert (1996)"),
  hint="Five tasted mangoes fit a straight line perfectly. Why should the sixth fall on it too?",
  bd=["<strong>$\\mathcal H$ = the assumption you make.</strong> Choosing lines, trees or networks is choosing what kind of world you expect.",
      "<strong>$x=2.5$ = an input between the data.</strong> Infinitely many functions pass through the five points and disagree there.",
      "<strong>Local smoothness = similar mangoes taste similar.</strong> The assumption behind k-NN, kernels and most of ML."],
  conn="<strong>Five mangoes, two stories.</strong> A smooth story says sweetness rises steadily with yellowness; a wild story wiggles between your five tastings. Both fit what you tasted. Only your belief that similar-looking mangoes taste similar lets you pick one.",
  cap="Five tasted points on a line. The dashed smooth guess predicts 2.5 at x = 2.5; the wiggly curve fits the same five points and predicts something else. Only an assumption decides.",
  core=["<strong>No universal learner:</strong> no single $\\mathcal H$ or algorithm is best for every problem.",
        "<strong>Assumptions are unavoidable:</strong> the choice of $\\mathcal H$ depends on, and encodes beliefs about, $P$.",
        "<strong>Typical assumption:</strong> local smoothness; others are linearity, sparsity, conditional independence."],
  math="$$\\{(1,1),\\ldots,(5,5)\\}\\ \\Rightarrow\\ y(2.5)=\\ ?\\qquad\\text{(needs an assumption on }\\mathcal H)$$",
  trap="No free lunch does not say learning is impossible; it says a method that works well does so because its assumptions match the data."),
}

STORY = {
50101: story("STORY 1 · STEP 1 · THE BASKET", "Machine learning replaces hand-written rules by a rule <b>learned from labelled pairs</b>: the basket of tasted mangoes.", [], [(50102, "what labels and features can be"), (50103, "how to score a rule")]),
50102: story("STORY 1 · STEP 2 · WHAT WE PREDICT", "The answer can be <b>sweet or sour, a variety, or a number</b>; the features can be a few measurements or millions of pixels.", [(50101, "the setup")], [(50103, "a loss for each kind of answer"), (50201, "k-NN uses any features")]),
50103: story("STORY 1 · STEP 3 · WHAT A MISTAKE COSTS", "A <b>loss</b> turns “how good is this rule” into a number we can minimise over the class $\\mathcal H$.", [(50102, "label spaces")], [(50104, "do not judge on the training data"), (51001, "the whole loss zoo")]),
50104: story("STORY 1 · STEP 4 · KEEP SOME ASIDE", "Low loss on the basket is cheap (the memorizer); <b>held-out mangoes</b> show whether the rule generalises.", [(50103, "training loss")], [(50105, "why the test error is honest"), (51201, "choosing hyperparameters")]),
50105: story("STORY 1 · STEP 5 · THE HONEST GRADE", "Held-out losses are i.i.d. draws, so their average is an <b>unbiased estimate</b> of the season-long error.", [(50104, "the test split")], [(50106, "why assumptions are needed"), (51101, "splitting the error")]),
50106: story("STORY 1 · STEP 6 · NO FREE LUNCH", "Data alone cannot fill the gaps between tasted mangoes: <b>every learner assumes</b>, most often local smoothness.", [(50105, "generalization error")], [(50201, "k-NN: the smoothness assumption"), (50301, "the Perceptron: a linear assumption")]),
}
