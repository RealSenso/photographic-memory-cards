"""ML topic 11 (lecture note 11): the bias–variance tradeoff. Expected label, expected classifier, the decomposition
of the expected test error, and how to diagnose high bias / high variance. Mango picture: many friends each learn
a °Brix rule from their own basket from the same stall."""
from ml_lib import *

TOPIC = 11

def d1():
    out = ax(24, 112, 226, 16)
    ybar = lambda x: 100 - 60 * math.sin((x - 24) / 202 * math.pi / 1.3)
    out += curve(ybar, 30, 220, w=1.2)
    for k, off in enumerate([-12, 8, 3, -6]):
        out += curve(lambda x, off=off, k=k: ybar(x) + off * math.cos((x - 24) / (18 + 6 * k)), 30, 220, w=0.5, d="2 2")
    out += curve(lambda x: ybar(x) + 1.5, 30, 220, w=0.9, d="6 2")
    pts = [(60, 66), (60, 84), (60, 74), (150, 40), (150, 54), (150, 46)]
    out += "".join(C(x, y, 1.6, "#000") for x, y in pts)
    return (out + N(222, 124, "yellowness x", 6.3, "end") + N(32, 24, "°Brix", 6.3, "start")
            + N(66, 96, "ȳ(x) = 𝔼[y | x]", 6.3, "start") + N(160, 30, "hᴅ for four baskets (dotted)", 6.2, "start")
            + N(120, 136, "h̄(x) = 𝔼ᴅ[hᴅ(x)], the average rule (dashed)", 6.3))

def d2():
    segs = [("variance", 70, SWEET), ("bias²", 50, MID), ("noise", 40, LIGHT)]
    out, x = "", 30
    for lab, w, fill in segs:
        out += R(x, 40, w, 26, fill, 0.9) + N(x + w / 2, 56, lab, 6.5)
        x += w
    return (out + N(110, 30, "expected test error 𝔼[(hᴅ(x) − y)²]", 6.5)
            + N(65, 80, "𝔼[(hᴅ − h̄)²]", 6.3) + N(125, 80, "𝔼[(h̄ − ȳ)²]", 6.3) + N(175, 80, "𝔼[(ȳ − y)²]", 6.3)
            + N(65, 96, "basket luck", 6.2) + N(125, 96, "rule too rigid", 6.2) + N(175, 96, "mango-to-mango", 6.2)
            + N(120, 126, "only noise survives infinite data and a perfect model", 6.3))

def d3():
    return (N(120, 22, "add and subtract h̄(x), then ȳ(x)", 6.5)
            + N(20, 42, "(hᴅ − y)² = (hᴅ − h̄)² + (h̄ − y)² + 2(hᴅ − h̄)(h̄ − y)", 6.3, "start")
            + N(30, 56, "𝔼ᴅ[hᴅ − h̄] = 0  ⇒ cross term vanishes", 6.3, "start")
            + N(20, 78, "(h̄ − y)² = (h̄ − ȳ)² + (ȳ − y)² + 2(h̄ − ȳ)(ȳ − y)", 6.3, "start")
            + N(30, 92, "𝔼[ȳ − y | x] = 0  ⇒ cross term vanishes", 6.3, "start")
            + R(20, 106, 200, 20, LIGHT, 0.8, 3) + N(120, 119, "error = variance + noise + bias²", 7))

def d4():
    out = ax(24, 112, 226, 16)
    var = lambda x: 108 - 4 - 80 * ((x - 24) / 200) ** 2.2
    bias = lambda x: 108 - 4 - 80 * ((226 - x) / 200) ** 2.2
    tot = lambda x: var(x) + bias(x) - 108
    out += curve(var, 30, 222, d="4 2") + curve(bias, 30, 222, d="1 2") + curve(tot, 30, 222, w=1.2)
    xm = max(range(30, 222), key=tot)
    return (out + L(xm, 112, xm, tot(xm), 0.5, "2 2") + N(xm + 3, tot(xm) + 11, "sweet spot", 6.2, "start")
            + N(224, 124, "rule complexity →", 6.3, "end") + N(70, 82, "bias² (dotted)", 6.2)
            + N(172, 82, "variance (dashed)", 6.2) + N(120, 138, "simple rules underfit, complex rules overfit", 6.3))

def d5():
    out = ""
    for k, (lab, tr, te) in enumerate([("high variance", lambda t: 100 - 14 * (1 - math.exp(-t / 40)), lambda t: 28 + 34 * (1 - math.exp(-t / 50))),
                                        ("high bias", lambda t: 96 - 34 * (1 - math.exp(-t / 30)), lambda t: 40 + 18 * (1 - math.exp(-t / 30)))]):
        x0 = 14 + k * 112
        out += L(x0, 104, x0 + 100, 104, 0.8, ar=True) + L(x0, 104, x0, 20, 0.8, ar=True) + dash(x0, 78, x0 + 100, 78, 0.6, "3 2")
        out += poly([(x0 + t, tr(t)) for t in range(2, 97, 4)], 1, "4 2")
        out += poly([(x0 + t, te(t)) for t in range(2, 97, 4)], 1)
        out += N(x0 + 50, 116, lab, 6.5) + N(x0 + 98, 74, "ε", 6.3, "end")
    return (out + N(120, 128, "solid: test error · dashed: training error · x: training set size", 6) +
            N(64, 138, "more data, simpler model, bagging", 6) + N(176, 138, "more features, kernels, boosting", 6))

CARDS = {
1: dict(cat="SETUP", title="Expected Label, Expected Classifier", d=d1, kind="DEFINITION",
  stmt=st("Ingredients of the decomposition (regression, squared loss).", [
      "Expected label: $\\bar y(\\mathbf x)=\\mathbb E_{y|\\mathbf x}[Y]=\\int y\\Pr(y\\mid\\mathbf x)\\,dy$.",
      "An algorithm $\\mathcal A$ maps a training set $D\\sim P^n$ to $h_D=\\mathcal A(D)$; $h_D$ is a random variable.",
      "Expected test error given $h_D$: $\\mathbb E_{(\\mathbf x,y)\\sim P}[(h_D(\\mathbf x)-y)^2]$.",
      "Expected classifier: $\\bar h=\\mathbb E_{D\\sim P^n}[h_D]=\\int h_D\\Pr(D)\\,dD$.",
      "Expected test error given $\\mathcal A$: $\\mathbb E_{(\\mathbf x,y)\\sim P,\\,D\\sim P^n}[(h_D(\\mathbf x)-y)^2]$."], "CS 4780 lecture 11"),
  hint="Ten friends each buy their own basket at the same stall and fit a °Brix rule. What is the “average rule”, and what is the “average sweetness” of a given look?",
  bd=["<strong>$\\bar y(\\mathbf x)$ = typical sweetness for this look.</strong> Two equally yellow mangoes differ; $\\bar y$ is their average.",
      "<strong>$h_D$ = the rule from one basket.</strong> A different basket gives a different rule.",
      "<strong>$\\bar h$ = the average over all possible baskets.</strong> What the method learns “on average”."],
  conn="<strong>Many friends, many baskets.</strong> Each friend buys twenty mangoes and fits a °Brix line. Their lines differ because their baskets differ. Average all their lines and you get the method's typical rule, which you can compare with the true average sweetness ȳ(x).",
  cap="The true average sweetness ȳ(x) = 𝔼[y | x] (solid), rules hᴅ from four different baskets (dotted), and their average h̄(x) = 𝔼ᴅ[hᴅ(x)] (dashed). Dots are individual mangoes scattering around ȳ.",
  core=["<strong>Three random things:</strong> the training set $D$, the test input $\\mathbf x$, and its label $y$.",
        "<strong>Quality of an algorithm</strong> is the expected test error averaged over $D$ too.",
        "<strong>Squared loss</strong> makes the decomposition clean."],
  math="$$\\bar y(\\mathbf x)=\\mathbb E_{y|\\mathbf x}[y],\\qquad \\bar h=\\mathbb E_{D\\sim P^n}[h_D],\\qquad \\mathbb E_{\\mathbf x,y,D}[(h_D(\\mathbf x)-y)^2]$$",
  trap="$\\bar h$ averages classifiers over training sets; $\\bar y$ averages labels over the noise. They are different averages."),
2: dict(cat="THEOREM", title="Bias–Variance Decomposition", d=d2, kind="THEOREM",
  stmt=st("Bias–variance decomposition.", [
      "For squared loss,",
      "> $\\underbrace{\\mathbb E_{\\mathbf x,y,D}[(h_D(\\mathbf x)-y)^2]}_{\\text{expected test error}}=\\underbrace{\\mathbb E_{\\mathbf x,D}[(h_D(\\mathbf x)-\\bar h(\\mathbf x))^2]}_{\\text{variance}}+\\underbrace{\\mathbb E_{\\mathbf x}[(\\bar h(\\mathbf x)-\\bar y(\\mathbf x))^2]}_{\\text{bias}^2}+\\underbrace{\\mathbb E_{\\mathbf x,y}[(\\bar y(\\mathbf x)-y)^2]}_{\\text{noise}}$.",
      "Variance: how much the classifier changes with the training set (overfitting).",
      "Bias: the error even with infinite data, from the classifier's built-in assumptions.",
      "Noise: data-intrinsic ambiguity; no classifier can beat it."], "CS 4780 lecture 11; ESL 7.3"),
  hint="Your °Brix predictions are off. How much is bad luck with your basket, how much a too-rigid rule, and how much just mango-to-mango variation?",
  bd=["<strong>$(h_D-\\bar h)^2$ = variance.</strong> How far your basket's rule is from the average rule.",
      "<strong>$(\\bar h-\\bar y)^2$ = bias².</strong> How far the average rule is from the truth: the method's built-in error.",
      "<strong>$(\\bar y-y)^2$ = noise.</strong> Equally yellow mangoes really differ; nothing can predict that."],
  conn="<strong>Three reasons a °Brix guess misses.</strong> Your basket happened to contain odd mangoes (variance). Your rule is a straight line but sweetness curves (bias). And two mangoes that look identical simply taste different (noise). Only the first two are yours to fix.",
  cap="The expected test error splits into variance 𝔼[(hᴅ − h̄)²], bias² 𝔼[(h̄ − ȳ)²] and noise 𝔼[(ȳ − y)²]: basket luck, a too-rigid rule, and mango-to-mango variation.",
  core=["<strong>Variance:</strong> sensitivity to the training set; reduced by more data, simpler models, bagging.",
        "<strong>Bias:</strong> inherent to the model class; reduced by richer models, features, boosting.",
        "<strong>Noise:</strong> fixed by the data and the features."],
  math="$$\\mathbb E[(h_D(\\mathbf x)-y)^2]=\\mathbb E[(h_D-\\bar h)^2]+\\mathbb E[(\\bar h-\\bar y)^2]+\\mathbb E[(\\bar y-y)^2]$$",
  trap="The middle term is the squared bias. And the decomposition as stated holds for squared loss; for 0/1 loss there is no such clean split."),
3: dict(cat="PROOF", title="Proof of the Decomposition: Two Vanishing Cross Terms", d=d3, kind="PROPOSITION",
  stmt=st("Proof sketch.", [
      "Add and subtract $\\bar h(\\mathbf x)$: $(h_D-y)^2=(h_D-\\bar h)^2+(\\bar h-y)^2+2(h_D-\\bar h)(\\bar h-y)$.",
      "> $\\mathbb E_{\\mathbf x,y,D}[(h_D-\\bar h)(\\bar h-y)]=\\mathbb E_{\\mathbf x,y}[(\\mathbb E_D[h_D]-\\bar h)(\\bar h-y)]=0$.",
      "Add and subtract $\\bar y(\\mathbf x)$: $(\\bar h-y)^2=(\\bar h-\\bar y)^2+(\\bar y-y)^2+2(\\bar h-\\bar y)(\\bar y-y)$.",
      "> $\\mathbb E_{\\mathbf x,y}[(\\bar h-\\bar y)(\\bar y-y)]=\\mathbb E_{\\mathbf x}[(\\bar h-\\bar y)(\\bar y-\\mathbb E_{y|\\mathbf x}[y])]=0$."], "CS 4780 lecture 11"),
  hint="Which two averages make the cross terms disappear?",
  bd=["<strong>$\\mathbb E_D[h_D]=\\bar h$ = first cross term dies.</strong> $D$ is independent of the test pair, so average over $D$ first.",
      "<strong>$\\mathbb E_{y|\\mathbf x}[y]=\\bar y$ = second cross term dies.</strong> Average the label noise first, with $\\mathbf x$ fixed.",
      "<strong>Add and subtract = the whole trick.</strong> Twice, once with $\\bar h$, once with $\\bar y$."],
  conn="<strong>Errors that cancel on average.</strong> Your basket's rule is sometimes above the average rule, sometimes below, and on average exactly on it; mangoes are sometimes sweeter, sometimes less sweet than typical, and on average typical. Those two facts kill the cross terms.",
  cap="Insert h̄(x), expand, and the cross term vanishes because 𝔼ᴅ[hᴅ − h̄] = 0; insert ȳ(x), expand, and the cross term vanishes because 𝔼[ȳ − y | x] = 0.",
  core=["<strong>Step 1:</strong> split off the variance using $\\bar h$.",
        "<strong>Step 2:</strong> split the rest into bias² and noise using $\\bar y$.",
        "<strong>Independence:</strong> the training set is independent of the test point."],
  math="$$\\mathbb E_D[h_D(\\mathbf x)-\\bar h(\\mathbf x)]=0,\\qquad \\mathbb E_{y|\\mathbf x}[\\bar y(\\mathbf x)-y]=0$$",
  trap="The first cross term needs the training set $D$ to be independent of the test pair $(\\mathbf x,y)$; on training points it does not vanish."),
4: dict(cat="TRADEOFF", title="The Tradeoff with Model Complexity", d=d4, kind="PROPOSITION",
  stmt=st("Bias and variance against model complexity.", [
      "As model complexity grows, bias decreases and variance increases.",
      "Simple models underfit (high bias); complex models overfit (high variance).",
      "The expected test error is smallest at an intermediate complexity: the sweet spot."], "CS 4780 lectures 11–12"),
  hint="A straight °Brix line, a gentle curve, or a wiggly curve through every tasted mango: which predicts the next mango best?",
  bd=["<strong>bias falls = richer rules fit the truth.</strong> A curve can follow how sweetness really rises.",
      "<strong>variance rises = richer rules follow the basket.</strong> A wiggly curve changes completely with a new basket.",
      "<strong>sum is U-shaped = a sweet spot.</strong> Pick the complexity where the total is lowest."],
  conn="<strong>Not too rigid, not too eager.</strong> A straight line misses how sweetness levels off for the yellowest mangoes; a curve through every tasted mango changes wildly with each new basket. In between is a rule that captures the trend without memorising the basket.",
  cap="Against rule complexity: bias² falls (dotted), variance rises (dashed), and their sum, the test error (solid), is lowest at the sweet spot.",
  core=["<strong>Underfitting:</strong> training and test error both high.",
        "<strong>Overfitting:</strong> training error low, test error high.",
        "<strong>Complexity knobs:</strong> λ, C, k in k-NN, tree depth, number of features."],
  math="$$\\text{complexity}\\uparrow:\\ \\text{bias}^2\\downarrow,\\ \\text{variance}\\uparrow$$",
  trap="Regularization strength runs the other way: larger λ means lower complexity (more bias, less variance)."),
5: dict(cat="DIAGNOSIS", title="Detecting High Variance vs High Bias", d=d5, kind="PROPOSITION",
  stmt=st("Diagnosing a poor classifier (target error $\\epsilon$).", [
      "High variance: training error much lower than test error; training error below $\\epsilon$, test error above $\\epsilon$.",
      "> Remedies: more training data, a less complex model, bagging.",
      "High bias: training error above $\\epsilon$ (test error close to it).",
      "> Remedies: a more complex model (kernels, non-linear models), more features, boosting."], "CS 4780 lecture 11"),
  hint="Your rule nails the basket but fails at the stall, or fails at both. What do you change in each case?",
  bd=["<strong>train ≪ test = variance.</strong> The rule memorised the basket.",
      "<strong>train already above $\\epsilon$ = bias.</strong> The rule cannot even fit what it has seen.",
      "<strong>remedies differ.</strong> More data helps variance but not bias; more features help bias but can hurt variance."],
  conn="<strong>What to fix.</strong> If your rule is perfect on the basket and poor on new mangoes, taste more mangoes or simplify the rule. If it is poor even on the basket, no amount of tasting helps: give it more clues or a more flexible shape.",
  cap="Training (dashed) and test (solid) error against training set size, with the target ε (dotted). Left, high variance: a big gap. Right, high bias: both curves above ε and close together.",
  core=["<strong>Look at both errors</strong> before choosing a fix.",
        "<strong>Variance cures:</strong> data, simplicity, bagging.",
        "<strong>Bias cures:</strong> complexity, features, boosting."],
  math="$$\\text{variance: }\\epsilon_{TR}\\ll\\epsilon_{TE};\\qquad \\text{bias: }\\epsilon_{TR}\\gt\\epsilon$$",
  trap="Adding training data does not fix high bias: both curves converge to a level above ε."),
}

STORY = {
51101: story("STORY 11 · STEP 1 · MANY BASKETS", "Treat the learned rule as random: average over <b>labels</b> (ȳ) and over <b>baskets</b> (h̄).", [(51006, "why regularize"), (50105, "expected test error")], [(51102, "split the error")]),
51102: story("STORY 11 · STEP 2 · THREE PARTS", "Expected test error = <b>variance + bias² + noise</b>.", [(51101, "ȳ and h̄")], [(51103, "the proof"), (51104, "the tradeoff")]),
51103: story("STORY 11 · STEP 3 · THE PROOF", "Add and subtract h̄ then ȳ: <b>both cross terms vanish</b>.", [(51102, "the decomposition")], [(51104, "what it means for model choice")]),
51104: story("STORY 11 · STEP 4 · SWEET SPOT", "More complexity lowers bias and raises variance: aim for the <b>bottom of the U</b>.", [(51102, "decomposition")], [(51105, "diagnose which side you are on"), (51201, "find the sweet spot")]),
51105: story("STORY 11 · STEP 5 · DIAGNOSIS", "A big train–test gap means <b>variance</b>; high training error means <b>bias</b>.", [(51104, "the tradeoff")], [(51501, "bagging cuts variance"), (51601, "boosting cuts bias")]),
}
