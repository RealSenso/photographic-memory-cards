"""ML topic 06 (lecture note 6): logistic regression. Mango picture: the chance a mango is sweet, σ(wᵀx),
learned directly from the basket."""
from ml_lib import *

TOPIC = 6

def sig(z): return 1 / (1 + math.exp(-z))

def d1():
    f_ = lambda x: 112 - 84 * sig((x - 124) / 16)
    pts = [(46, 112, False), (66, 112, False), (88, 112, False), (112, 112, True), (104, 112, False), (136, 28, False), (150, 28, True), (172, 28, True), (196, 28, True), (212, 28, True)]
    return (ax(24, 112, 226, 16) + curve(f_, 30, 220) + dash(24, 70, 220, 70, 0.5, "2 2") + L(124, 112, 124, 66, 0.5, "2 2")
            + mangoes([(x, 120 if y == 112 else 22, s) for x, y, s in pts], 0.7)
            + N(28, 66, "½", 6.5, "start") + N(128, 106, "wᵀx = 0", 6.3, "start") + N(222, 104, "wᵀx (sweetness score)", 6.3, "end")
            + N(60, 44, "P(y = +1 | x) = σ(wᵀx)", 6.5, "start") + N(60, 54, "= 1 / (1 + e^(−wᵀx))", 6.5, "start"))

def d2():
    f_ = lambda x: 112 - 70 * math.log(1 + math.exp(-(x - 124) / 20)) / math.log(1 + math.exp(94 / 20))
    return (ax(24, 112, 226, 16) + curve(f_, 30, 220) + L(124, 116, 124, 24, 0.5, "2 2")
            + N(124, 126, "0", 6.3) + N(222, 124, "yᵢ wᵀxᵢ", 6.3, "end")
            + N(40, 26, "ℓ(w) = ∑ᵢ log(1 + e^(−yᵢ wᵀxᵢ))", 6.5, "start")
            + N(34, 96, "confidently wrong:", 6.3, "start") + N(34, 105, "loss grows linearly", 6.3, "start")
            + N(170, 96, "right and sure: → 0", 6.3, "start") + N(120, 138, "no closed form: minimise by gradient descent", 6.3))

def d3():
    out = ax(24, 112, 226, 16)
    for lam, dd in [(0, None), (1, "4 2")]:
        out += curve(lambda x: 112 - 84 * sig((x - 124) / (16 + 18 * lam)), 30, 220, d=dd)
    return (out + N(140, 88, "λ = 0 (solid): steep, overconfident", 6.3, "start") + N(140, 98, "λ > 0 (dashed): smaller ‖w‖,", 6.3, "start")
            + N(140, 107, "gentler probabilities", 6.3, "start")
            + N(120, 130, "MAP with w ∼ N(0, σ²I): add λ wᵀw, λ = 1/(2σ²)", 6.5))

def d4():
    return (plane() + mangoes([(60, 40, True), (90, 34, True), (130, 30, True), (150, 46, True), (56, 84, False), (86, 98, False), (130, 92, False), (176, 76, False)])
            + L(30, 84, 220, 52, 1) + mango(108, 62, True) + circ(108, 62, 9, "none", 0.7, "2 2")
            + arrow(108, 62, 116, 44, 0.9) + N(120, 40, "pull w toward yᵢxᵢ", 6.3, "start")
            + N(120, 132, "∇ℓ = −∑ᵢ σ(−yᵢ wᵀxᵢ) yᵢ xᵢ: the less sure, the harder the pull", 6.3))

def d5():
    out = ax(24, 112, 226, 16) + curve(lambda x: 112 - 70 * math.exp(-(x - 24) / 30) - 22, 30, 220) + curve(lambda x: 112 - 85 * math.exp(-(x - 24) / 70) - 10, 30, 220, d="4 2")
    return (out + N(222, 124, "number of tasted mangoes n", 6.3, "end") + N(30, 24, "test error", 6.3, "start")
            + N(222, 30, "solid: naive Bayes, wins with little data", 6.3, "end")
            + N(222, 108, "dashed: logistic regression, wins with lots", 6.3, "end") + N(120, 138, "if NB's assumptions hold exactly, both reach the same limit", 6.2))

CARDS = {
1: dict(cat="MODEL", title="Logistic Regression: the Chance a Mango Is Sweet", d=d1, kind="DEFINITION",
  stmt=st("Logistic regression.", [
      "Discriminative model, bias absorbed into $\\mathbf w$, labels $y\\in\\{-1,+1\\}$:",
      "> $P(y\\mid\\mathbf x)=\\frac1{1+e^{-y\\mathbf w^\\top\\mathbf x}}=\\sigma(y\\mathbf w^\\top\\mathbf x)$.",
      "Few assumptions on $P(\\mathbf x\\mid y)$ (Gaussian, multinomial, any exponential family);",
      "> $\\mathbf w$ is estimated directly by MLE or MAP of the conditional likelihood."], "CS 4780 lecture 6; Bishop PRML ch. 4"),
  hint="A sweetness score tells you more than sweet-or-sour. How do you turn the score into a probability?",
  bd=["<strong>$\\mathbf w^\\top\\mathbf x$ = the sweetness score.</strong> The same linear score as the Perceptron.",
      "<strong>$\\sigma(z)=1/(1+e^{-z})$ = squash to $(0,1)$.</strong> Score 0 gives ½; large positive scores give nearly 1.",
      "<strong>$y$ in the exponent = one formula for both labels.</strong> $P(-1|\\mathbf x)=1-P(+1|\\mathbf x)=\\sigma(-\\mathbf w^\\top\\mathbf x)$."],
  conn="<strong>“80 % sure it is sweet.”</strong> Instead of a flat yes or no, the score passes through an S-curve: a deep yellow, soft mango gets 0.95, a borderline one 0.5, a hard green one 0.05. You buy when the chance is high enough for you.",
  cap="Sour mangoes sit low and sweet ones high along the score axis. P(y = +1 | x) = σ(wᵀx) rises from 0 to 1 and crosses ½ at wᵀx = 0, the linear boundary.",
  core=["<strong>Discriminative counterpart of naive Bayes:</strong> same functional form, but $\\mathbf w$ is fitted directly.",
        "<strong>Linear boundary:</strong> $P(+1|\\mathbf x)=\\frac12\\iff\\mathbf w^\\top\\mathbf x=0$.",
        "<strong>Calibrated outputs:</strong> well-behaved probabilities, not just labels."],
  math="$$P(y|\\mathbf x)=\\frac1{1+e^{-y\\,\\mathbf w^\\top\\mathbf x}}$$",
  trap="Despite the name, logistic regression is a classifier. With $y\\in\\{0,1\\}$ the formula is written $\\sigma(\\mathbf w^\\top\\mathbf x)^y(1-\\sigma(\\mathbf w^\\top\\mathbf x))^{1-y}$ instead."),
2: dict(cat="ESTIMATION", title="MLE for Logistic Regression: the Log-Loss", d=d2, kind="PROPOSITION",
  stmt=st("Maximum likelihood for logistic regression.", [
      "Assume the $y_i$ are independent given the $\\mathbf x_i$ and $\\mathbf w$:",
      "> $\\hat{\\mathbf w}_{MLE}=\\operatorname{argmax}_{\\mathbf w}\\prod_{i=1}^nP(y_i\\mid\\mathbf x_i;\\mathbf w)$",
      "> $=\\operatorname{argmin}_{\\mathbf w}\\sum_{i=1}^n\\log\\big(1+e^{-y_i\\mathbf w^\\top\\mathbf x_i}\\big)$.",
      "The equation $\\nabla_{\\mathbf w}\\sum_i\\log(1+e^{-y_i\\mathbf w^\\top\\mathbf x_i})=0$ has no closed-form solution;",
      "> minimise the negative log-likelihood by gradient descent (it is convex)."], "CS 4780 lecture 6"),
  hint="Which weights make the tastes in your basket most likely, and what does that cost per mango?",
  bd=["<strong>$\\prod_iP(y_i\\mid\\mathbf x_i;\\mathbf w)$ = conditional likelihood.</strong> Only the labels are modelled, given the features.",
      "<strong>$\\log(1+e^{-y_i\\mathbf w^\\top\\mathbf x_i})$ = log-loss per mango.</strong> Near 0 when $y_i\\mathbf w^\\top\\mathbf x_i$ is large and positive, roughly linear when it is very negative.",
      "<strong>No closed form = iterate.</strong> The loss is convex, so gradient descent reaches the global minimum."],
  conn="<strong>Paying for surprises.</strong> Each tasted mango costs $-\\log$ of the chance your model gave its real taste. A sweet mango you called 90 % sweet costs little; one you called 5 % sweet costs a lot. The best weights make the basket least surprising.",
  cap="The log-loss log(1 + e^(−yᵢwᵀxᵢ)) against the margin yᵢwᵀxᵢ: it vanishes for confident correct calls and grows linearly for confident wrong ones. No closed form, so use gradient descent.",
  core=["<strong>Negative log-likelihood = log-loss</strong> (the cross-entropy).",
        "<strong>Convex and smooth:</strong> gradient descent or Newton's method.",
        "<strong>Separable data:</strong> MLE drives $\\|\\mathbf w\\|\\to\\infty$; regularization fixes it."],
  math="$$\\hat{\\mathbf w}_{MLE}=\\operatorname*{argmin}_{\\mathbf w}\\sum_{i=1}^n\\log\\big(1+e^{-y_i\\mathbf w^\\top\\mathbf x_i}\\big)$$",
  trap="On linearly separable data the MLE does not exist: scaling $\\mathbf w$ up always lowers the loss. Use MAP (a prior) or early stopping."),
3: dict(cat="ESTIMATION", title="MAP for Logistic Regression: Adding λwᵀw", d=d3, kind="PROPOSITION",
  stmt=st("MAP for logistic regression.", [
      "Prior $\\mathbf w\\sim\\mathcal N(\\mathbf 0,\\sigma^2I)$, i.e. $P(\\mathbf w)\\propto e^{-\\mathbf w^\\top\\mathbf w/(2\\sigma^2)}$.",
      "$\\hat{\\mathbf w}_{MAP}=\\operatorname{argmax}_{\\mathbf w}\\log P(\\mathbf y\\mid X,\\mathbf w)+\\log P(\\mathbf w)$",
      "> $=\\operatorname{argmin}_{\\mathbf w}\\sum_{i=1}^n\\log(1+e^{-y_i\\mathbf w^\\top\\mathbf x_i})+\\lambda\\mathbf w^\\top\\mathbf w$, with $\\lambda=\\frac1{2\\sigma^2}$.",
      "Again no closed form; use gradient descent on the negative log posterior."], "CS 4780 lecture 6"),
  hint="Before tasting, you believe no single clue should matter enormously. How does that belief enter the fit?",
  bd=["<strong>$\\mathcal N(\\mathbf 0,\\sigma^2I)$ = small weights expected.</strong> Every clue matters a bit, none overwhelmingly.",
      "<strong>$\\lambda\\mathbf w^\\top\\mathbf w$ = the log prior as a penalty.</strong> Large weights cost extra.",
      "<strong>$\\lambda=1/(2\\sigma^2)$ = how strong the belief is.</strong> A narrow prior (small $\\sigma$) means a big penalty."],
  conn="<strong>No clue is magic.</strong> Without a prior, a perfectly separated basket makes the model swear that a tiny bit more yellow means certainly sweet. The penalty keeps the weights modest, so the probabilities stay believable.",
  cap="The fitted chance of sweet without a prior (λ = 0, steep) and with the Gaussian prior (λ > 0, dashed, gentler). MAP adds λwᵀw with λ = 1/(2σ²).",
  core=["<strong>MAP = MLE + log prior:</strong> the Gaussian prior gives the $\\ell_2$ penalty.",
        "<strong>Effect:</strong> smaller $\\|\\mathbf w\\|$, softer probabilities, a unique solution even on separable data.",
        "<strong>Same pattern:</strong> ridge regression (lecture 8), soft-margin SVM (lecture 9)."],
  math="$$\\hat{\\mathbf w}_{MAP}=\\operatorname*{argmin}_{\\mathbf w}\\sum_i\\log(1+e^{-y_i\\mathbf w^\\top\\mathbf x_i})+\\lambda\\,\\mathbf w^\\top\\mathbf w$$",
  trap="A larger prior variance $\\sigma^2$ means a smaller $\\lambda$, i.e. weaker regularization; do not invert the relation."),
4: dict(cat="DERIVATION", title="The Gradient of the Log-Loss", d=d4, kind="PROPOSITION",
  stmt=st("Gradient of the logistic loss.", [
      "For $\\ell(\\mathbf w)=\\sum_{i=1}^n\\log(1+e^{-y_i\\mathbf w^\\top\\mathbf x_i})$,",
      "> $\\nabla\\ell(\\mathbf w)=\\sum_{i=1}^n\\frac{-y_i\\mathbf x_i\\,e^{-y_i\\mathbf w^\\top\\mathbf x_i}}{1+e^{-y_i\\mathbf w^\\top\\mathbf x_i}}=-\\sum_{i=1}^n\\sigma(-y_i\\mathbf w^\\top\\mathbf x_i)\\,y_i\\mathbf x_i$.",
      "Gradient step: $\\mathbf w\\leftarrow\\mathbf w+\\alpha\\sum_i\\sigma(-y_i\\mathbf w^\\top\\mathbf x_i)\\,y_i\\mathbf x_i$;",
      "> with the prior add $2\\lambda\\mathbf w$ to the gradient."], "CS 4780 lectures 6–7"),
  hint="Like the Perceptron, a descent step adds yᵢxᵢ. How much of each mango does it add?",
  bd=["<strong>$\\sigma(-y_i\\mathbf w^\\top\\mathbf x_i)$ = how wrong or unsure the model is.</strong> The probability given to the wrong label.",
      "<strong>$y_i\\mathbf x_i$ = the Perceptron direction.</strong> Pull the weights toward the mango's features, signed by its taste.",
      "<strong>Weighted sum = soft Perceptron.</strong> Every mango pulls, but confident correct ones barely; misclassified ones pull hardest."],
  conn="<strong>Every mango gets a vote.</strong> The Perceptron only learned from outright mistakes. Here each mango nudges the weights in proportion to how unsure the model was about it: an obvious sweet mango barely nudges, a borderline one nudges a lot.",
  cap="A borderline sweet mango pulls w toward yᵢxᵢ. The pull of mango i is weighted by σ(−yᵢwᵀxᵢ), the chance the model gave the wrong label.",
  core=["<strong>Derivative:</strong> $\\frac{d}{dz}\\log(1+e^{-z})=-\\sigma(-z)$, then the chain rule with $z=y_i\\mathbf w^\\top\\mathbf x_i$.",
        "<strong>Weights in $[0,1]$:</strong> no mango is ignored entirely, unlike the Perceptron.",
        "<strong>Convexity:</strong> the Hessian $\\sum_i\\sigma(z_i)\\sigma(-z_i)\\mathbf x_i\\mathbf x_i^\\top$ is PSD."],
  math="$$\\nabla\\ell(\\mathbf w)=-\\sum_{i=1}^n\\sigma(-y_i\\mathbf w^\\top\\mathbf x_i)\\,y_i\\,\\mathbf x_i$$",
  trap="Watch the sign: the gradient of the loss is $-\\sum\\sigma(\\cdot)y_i\\mathbf x_i$, so a descent step adds $\\sigma(\\cdot)y_i\\mathbf x_i$."),
5: dict(cat="COMPARISON", title="Naive Bayes vs Logistic Regression", d=d5, kind="PROPOSITION",
  stmt=st("Generative vs discriminative in practice.", [
      "Naive Bayes models $P(\\mathbf x\\mid y)$ and derives the boundary; logistic regression models $P(y\\mid\\mathbf x)$ directly.",
      "Both use $P(y\\mid\\mathbf x)=1/(1+e^{-y(\\mathbf w^\\top\\mathbf x+b)})$; LR makes no assumption on $P(\\mathbf x\\mid y)$.",
      "With little data and correct assumptions, naive Bayes tends to win; with much data, logistic regression often wins.",
      "If the NB assumptions hold exactly, both converge to the same classifier (NB faster)."], "CS 4780 lecture 6"),
  hint="With only a handful of tasted mangoes, should you trust a model with strong assumptions or a flexible one?",
  bd=["<strong>NB's assumptions = extra information.</strong> They help when data is scarce and hurt when they are wrong.",
      "<strong>LR's flexibility = needs more data.</strong> It fits $\\mathbf w$ freely, so it overfits small baskets.",
      "<strong>Same limit if the model is true.</strong> Both estimate the same $P(y|\\mathbf x)$."],
  conn="<strong>A rule-of-thumb seller vs a careful learner.</strong> Early in the season, a seller with firm beliefs about how sweet mangoes look beats one who learns everything from scratch. By the end of the season the careful learner has caught up, and wins wherever the rules of thumb were a bit wrong.",
  cap="Test error against the number of tasted mangoes: naive Bayes (solid) falls fast but levels off higher; logistic regression (dashed) starts worse and wins with lots of data.",
  core=["<strong>NB:</strong> generative, closed-form counts, strong assumptions, fast.",
        "<strong>LR:</strong> discriminative, iterative optimisation, fewer assumptions, needs more data.",
        "<strong>Same form,</strong> different ways of choosing $\\mathbf w$."],
  math="$$\\text{NB: }\\mathbf w\\text{ from }P(\\mathbf x|y),P(y)\\qquad\\text{LR: }\\mathbf w=\\operatorname*{argmax}\\textstyle\\prod_iP(y_i|\\mathbf x_i;\\mathbf w)$$",
  trap="“Logistic regression is always better” is false: with small data or correct NB assumptions, naive Bayes often has lower test error."),
}

STORY = {
50601: story("STORY 6 · STEP 1 · A PROBABILITY", "Take naive Bayes' formula and <b>fit $\\mathbf w$ directly</b>: logistic regression gives $P(y|\\mathbf x)=\\sigma(y\\mathbf w^\\top\\mathbf x)$.", [(50506, "NB is linear"), (50301, "the linear score")], [(50602, "fit by maximum likelihood")]),
50602: story("STORY 6 · STEP 2 · LOG-LOSS", "MLE turns into minimising the <b>log-loss</b>; it has no closed form.", [(50601, "the model"), (50402, "MLE")], [(50603, "add a prior"), (50701, "gradient descent")]),
50603: story("STORY 6 · STEP 3 · A PRIOR ON w", "A Gaussian prior adds <b>λwᵀw</b>: MAP logistic regression.", [(50602, "log-loss"), (50405, "MAP")], [(50604, "the gradient"), (50804, "the same prior in ridge")]),
50604: story("STORY 6 · STEP 4 · THE GRADIENT", "The gradient is a <b>soft Perceptron</b>: every mango pulls, weighted by how unsure the model is.", [(50603, "the objective"), (50303, "the Perceptron update")], [(50605, "NB vs LR"), (50702, "taking the step")]),
50605: story("STORY 6 · STEP 5 · WHO WINS", "Naive Bayes wins with <b>little data</b>, logistic regression with <b>lots of data</b>.", [(50604, "fitting LR"), (50502, "naive Bayes")], [(50701, "how to minimise a loss")]),
}
