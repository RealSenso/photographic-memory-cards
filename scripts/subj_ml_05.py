"""ML topic 05 (lecture notes 5–6): Bayes classifier by counting, naive Bayes, categorical / multinomial / Gaussian NB,
and naive Bayes as a linear classifier. Mango picture: given sweet, colour and smell are independent clues."""
from ml_lib import *

TOPIC = 5

def gauss(mu, s):
    return lambda x: math.exp(-0.5 * ((x - mu) / s) ** 2)

def d1():
    return (R(20, 22, 200, 96, "#f8fafc", 0.8, 3) + N(26, 32, "all tasted mangoes", 6.3, "start")
            + E(110, 72, 64, 34, 0, LIGHT, 0.9) + N(110, 58, "B: exactly this look x", 6.3)
            + E(110, 84, 44, 12, 0, MID, 0.9) + N(110, 86.5, "C: this look and sweet", 6.3)
            + N(120, 132, "P̂(y | x) = |C| / |B|, and in high d |B| → 0", 6.5))

def d2():
    return (node(120, 26, 70, 18, "y: sweet?", fill=MID)
            + arrow(104, 35, 50, 64, 0.9) + arrow(116, 35, 100, 64, 0.9) + arrow(124, 35, 140, 64, 0.9) + arrow(136, 35, 190, 64, 0.9)
            + node(44, 74, 50, 18, "colour") + node(96, 74, 50, 18, "smell") + node(148, 74, 50, 18, "softness") + node(200, 74, 46, 18, "weight")
            + N(120, 104, "P(x | y) = ∏ₐ P(xₐ | y): clues independent given the label", 6.5)
            + N(120, 120, "h(x) = argmax over y of ∑ₐ log P(xₐ | y) + log P(y)", 6.8)
            + N(120, 136, "no arrows between the clues", 6.3))

def d3():
    out = ""
    for j, (lab, ps) in enumerate([("y = sweet", [0.1, 0.3, 0.6]), ("y = sour", [0.6, 0.3, 0.1])]):
        x0 = 30 + j * 104
        out += N(x0 + 40, 26, lab, 6.5) + bars(ps, x0 + 14, 96, 26, 80, 18, SWEET if j == 0 else LIGHT, ["green", "mixed", "yellow"], 5.8)
    return (out + N(120, 120, "[θⱼc]ₐ = (#c with xₐ = j + l) / (#c + l Kₐ)", 6.5)
            + N(120, 134, "one die per feature and label; l = 1: Laplace smoothing", 6.3))

def d4():
    words = ["sticky", "fragrant", "bruised", "fibrous"]
    out = N(120, 22, "count features: how often each word appears in a stall note", 6.3)
    for j, (lab, ps) in enumerate([("sweet", [0.35, 0.4, 0.1, 0.15]), ("sour", [0.1, 0.15, 0.35, 0.4])]):
        x0 = 26 + j * 104
        out += N(x0 + 46, 34, "θₐc for " + lab, 6.3) + bars(ps, x0 + 10, 96, 24, 130, 16, SWEET if j == 0 else LIGHT, [w[:5] for w in words], 5.6)
    return out + N(120, 120, "θₐc = (words α in class c + l) / (all words in c + l d)", 6.3) + N(120, 134, "P(x | c) ∝ ∏ₐ θₐc^(xₐ)", 6.5)

def d5():
    g1, g2 = gauss(140, 18), gauss(86, 22)
    return (ax(24, 112, 224, 20) + curve(lambda x: 112 - g1(x) * 70, 30, 220) + curve(lambda x: 112 - g2(x) * 60, 30, 220, d="4 2")
            + L(140, 112, 140, 42, 0.5, "2 2") + L(86, 112, 86, 52, 0.5, "2 2")
            + N(150, 36, "sweet: N(μₐ,sweet, σ²)", 6.3, "start") + N(30, 46, "sour: N(μₐ,sour, σ²)", 6.3, "start")
            + N(222, 124, "softness xₐ", 6.3, "end")
            + N(120, 136, "μ = class mean of xₐ, σ² = class variance of xₐ", 6.3))

def d6():
    return (plane(24, 112, 226, 16, "colour", "softness") + E(80, 82, 34, 20, 0, "none", 0.8, "3 2") + E(160, 46, 34, 20, 0, "none", 0.8, "3 2")
            + mangoes([(70, 84, False), (90, 78, False), (80, 92, False), (150, 46, True), (168, 40, True), (162, 54, True)])
            + L(56, 34, 186, 108, 1) + N(62, 28, "P(+1 | x) = P(−1 | x)", 6.3, "start")
            + N(120, 136, "equal shared variances: P(y | x) = 1 / (1 + e^(−y(wᵀx + b)))", 6.3))

CARDS = {
1: dict(cat="MOTIVATION", title="Bayes Classifier by Counting, and Why It Fails", d=d1, kind="PROPOSITION",
  stmt=st("Estimating $P(y\\mid\\mathbf x)$ by counting.", [
      "Since $P(D)=\\prod_{i}P(\\mathbf x_i,y_i)$, MLE by counting gives",
      "> $\\hat P(y\\mid\\mathbf x)=\\frac{\\hat P(y,\\mathbf x)}{\\hat P(\\mathbf x)}=\\frac{\\sum_i I(\\mathbf x_i=\\mathbf x\\wedge y_i=y)}{\\sum_iI(\\mathbf x_i=\\mathbf x)}=\\frac{|C|}{|B|}$.",
      "This is only good if many training points share exactly the features $\\mathbf x$.",
      "In high dimensions or with continuous $\\mathbf x$ this never happens: $|B|\\to0$, $|C|\\to0$."], "CS 4780 lecture 5"),
  hint="To guess whether this exact mango is sweet, how many identical-looking mangoes would you need to have tasted?",
  bd=["<strong>$|B|$ = tasted mangoes with exactly this look.</strong> Same colour, softness, smell and weight.",
      "<strong>$|C|$ = those among them that were sweet.</strong> The ratio is the observed share.",
      "<strong>$|B|\\to0$ = no exact twins.</strong> With many or continuous features no tasted mango matches exactly."],
  conn="<strong>Waiting for a twin.</strong> Counting works if you have tasted dozens of mangoes with exactly this colour, softness and smell. With four continuous features you have tasted none, so the count says nothing.",
  cap="Among all tasted mangoes, B holds those with exactly this look x and C those that were also sweet. P̂(y | x) = |C|/|B|, but in high dimensions B is empty.",
  core=["<strong>Counting = MLE</strong> for a giant die with one side per $(\\mathbf x,y)$.",
        "<strong>Fails</strong> without many exact repeats of $\\mathbf x$.",
        "<strong>Fix:</strong> estimate $P(y)$ and $P(\\mathbf x|y)$ instead, with an extra assumption."],
  math="$$\\hat P(y|\\mathbf x)=\\frac{\\sum_iI(\\mathbf x_i=\\mathbf x\\wedge y_i=y)}{\\sum_iI(\\mathbf x_i=\\mathbf x)}=\\frac{|C|}{|B|}$$",
  trap="The counting estimate is not wrong, it is undefined or wildly noisy when $|B|$ is 0 or tiny; this is the curse of dimensionality again."),
2: dict(cat="ASSUMPTION", title="The Naive Bayes Assumption and Classifier", d=d2, kind="DEFINITION",
  stmt=st("Naive Bayes.", [
      "By Bayes' rule $P(y\\mid\\mathbf x)=\\frac{P(\\mathbf x\\mid y)P(y)}{P(\\mathbf x)}$; estimate $P(y)$ by counting, $\\hat\\pi_c=\\frac1n\\sum_iI(y_i=c)$.",
      "Naive Bayes assumption: $P(\\mathbf x\\mid y)=\\prod_{\\alpha=1}^dP(x_\\alpha\\mid y)$ (features independent given the label).",
      "Classifier: $h(\\mathbf x)=\\operatorname{argmax}_yP(\\mathbf x\\mid y)P(y)$",
      "> $=\\operatorname{argmax}_y\\sum_{\\alpha=1}^d\\log P(x_\\alpha\\mid y)+\\log P(y)$."], "CS 4780 lecture 5"),
  hint="If you already know a mango is sweet, does its colour tell you anything more about its smell?",
  bd=["<strong>$\\prod_\\alpha P(x_\\alpha\\mid y)$ = clues taken one at a time.</strong> Each feature needs only a one-dimensional estimate.",
      "<strong>$P(\\mathbf x)$ dropped = same for every label.</strong> It does not change the argmax.",
      "<strong>$\\sum\\log$ = add the evidence.</strong> Logs turn the product into a sum of clue scores and avoid underflow."],
  conn="<strong>Clues judged separately.</strong> You know how sweet mangoes usually look, smell and feel, one clue at a time. For a new mango you multiply how typical each clue is for a sweet mango, then for a sour one, and go with the bigger product, pretending the clues are unrelated once the taste is known.",
  cap="The label y (sweet?) points to each clue, with no arrows between the clues: P(x | y) = ∏ P(xₐ | y). The classifier adds log P(xₐ | y) over the clues plus log P(y).",
  core=["<strong>Bold assumption:</strong> clearly false for words in an email, yet the classifier often works well.",
        "<strong>Generative:</strong> it models $P(\\mathbf x|y)$ and $P(y)$.",
        "<strong>Three cases:</strong> categorical, multinomial and Gaussian features."],
  math="$$h(\\mathbf x)=\\operatorname*{argmax}_y\\ \\sum_{\\alpha=1}^d\\log P(x_\\alpha|y)+\\log P(y)$$",
  trap="Naive Bayes assumes independence given the label, not plain independence of the features. Colour and smell can be strongly correlated overall."),
3: dict(cat="MODEL", title="Categorical Naive Bayes and Laplace Smoothing", d=d3, kind="PROPOSITION",
  stmt=st("Categorical naive Bayes.", [
      "Features $x_\\alpha\\in\\{f_1,\\ldots,f_{K_\\alpha}\\}$. Model $P(x_\\alpha=j\\mid y=c)=[\\theta_{jc}]_\\alpha$ with $\\sum_j[\\theta_{jc}]_\\alpha=1$.",
      "Estimate: $[\\hat\\theta_{jc}]_\\alpha=\\frac{\\sum_iI(y_i=c)I(x_{i\\alpha}=j)+l}{\\sum_iI(y_i=c)+lK_\\alpha}$.",
      "$l=0$ gives MLE, $l\\gt0$ MAP; $l=1$ is Laplace smoothing.",
      "Prediction: $\\operatorname{argmax}_c\\hat\\pi_c\\prod_{\\alpha=1}^d[\\hat\\theta_{jc}]_\\alpha$ with $j=x_\\alpha$."], "CS 4780 lecture 5"),
  hint="For sweet mangoes, what share were green, mixed or yellow? What if you never saw a green sweet one?",
  bd=["<strong>$[\\theta_{jc}]_\\alpha$ = a die per feature and label.</strong> For sweet mangoes, the colour die lands green, mixed or yellow with these chances.",
      "<strong>Counts ratio = the observed share.</strong> Sweet mangoes with colour $j$ over all sweet mangoes.",
      "<strong>$+l$, $+lK_\\alpha$ = imagined mangoes.</strong> No zero probability just because a combination was never seen."],
  conn="<strong>A colour die for sweet mangoes.</strong> Picture the stall as first deciding a mango is sweet, then rolling a “colour die” and a “softness die” made for sweet mangoes. You estimate each die from your basket, adding one imagined mango per face so that no face has chance zero.",
  cap="Estimated colour dice for sweet (grey) and sour (white) mangoes. [θⱼc]ₐ is the smoothed share of class c with value j; l = 1 adds one imagined mango per face.",
  core=["<strong>$d\\times C$ dice</strong> are estimated; each example rolls $d$ of them.",
        "<strong>Smoothing</strong> is MAP with a Dirichlet prior; it prevents a single unseen value from zeroing the product.",
        "<strong>Binary features</strong> are the special case $K_\\alpha=2$."],
  math="$$[\\hat\\theta_{jc}]_\\alpha=\\frac{\\sum_iI(y_i=c)I(x_{i\\alpha}=j)+l}{\\sum_iI(y_i=c)+lK_\\alpha}$$",
  trap="Without smoothing ($l=0$), one feature value never seen with class $c$ makes $P(\\mathbf x|c)=0$ no matter how strong the other clues are."),
4: dict(cat="MODEL", title="Multinomial Naive Bayes for Counts", d=d4, kind="PROPOSITION",
  stmt=st("Multinomial naive Bayes.", [
      "Features are counts $x_\\alpha\\in\\{0,1,\\ldots,m\\}$ with $m=\\sum_\\alpha x_\\alpha$ (e.g. word counts, vocabulary size $d$).",
      "Model: $P(\\mathbf x\\mid m,y=c)=\\frac{m!}{x_1!\\cdots x_d!}\\prod_{\\alpha=1}^d\\theta_{\\alpha c}^{x_\\alpha}$, $\\sum_\\alpha\\theta_{\\alpha c}=1$.",
      "Estimate: $\\hat\\theta_{\\alpha c}=\\frac{\\sum_iI(y_i=c)x_{i\\alpha}+l}{\\sum_iI(y_i=c)m_i+l\\,d}$, $m_i=\\sum_\\beta x_{i\\beta}$.",
      "Prediction: $\\operatorname{argmax}_c\\hat\\pi_c\\prod_\\alpha\\hat\\theta_{\\alpha c}^{x_\\alpha}$."], "CS 4780 lecture 5"),
  hint="The stall owner writes a short note on each crate. Which words show up more often in notes on sweet crates?",
  bd=["<strong>$\\theta_{\\alpha c}$ = chance a word slot holds word $\\alpha$.</strong> One die with $d$ sides per class.",
      "<strong>$x_\\alpha$ as exponent = repeated evidence.</strong> “Fragrant” written three times counts three times.",
      "<strong>$\\hat\\theta_{\\alpha c}$ = word frequency in class $c$.</strong> Times word $\\alpha$ appears in all sweet notes over all words in them."],
  conn="<strong>Reading the crate notes.</strong> Words like “fragrant” and “sticky” turn up in notes on sweet crates, “fibrous” and “bruised” on sour ones. Counting how often each word appears in each kind of note gives the dice; a note that repeats a sweet word is more convincing each time.",
  cap="Word-frequency dice θₐc for notes on sweet (grey) and sour (white) crates. A note's counts xₐ enter as exponents: P(x | c) ∝ ∏ θₐc^(xₐ).",
  core=["<strong>Counts, not categories:</strong> monotone in the counts and no need to have seen the exact count before.",
        "<strong>Generative story:</strong> pick the class, then draw $m$ words independently from its die.",
        "<strong>Classic use:</strong> spam filtering with bag-of-words features."],
  math="$$\\hat\\theta_{\\alpha c}=\\frac{\\sum_iI(y_i=c)\\,x_{i\\alpha}+l}{\\sum_iI(y_i=c)\\,m_i+l\\,d},\\qquad P(\\mathbf x|c)\\propto\\prod_\\alpha\\theta_{\\alpha c}^{x_\\alpha}$$",
  trap="Categorical NB has one die per feature; multinomial NB has one die per class with $d$ sides. The smoothing denominator adds $l\\,d$, not $l\\,K_\\alpha$."),
5: dict(cat="MODEL", title="Gaussian Naive Bayes", d=d5, kind="PROPOSITION",
  stmt=st("Gaussian naive Bayes.", [
      "Features $x_\\alpha\\in\\mathbb R$. Model $P(x_\\alpha\\mid y=c)=\\mathcal N(\\mu_{\\alpha c},\\sigma_{\\alpha c}^2)=\\frac1{\\sqrt{2\\pi}\\sigma_{\\alpha c}}e^{-\\frac12\\left(\\frac{x_\\alpha-\\mu_{\\alpha c}}{\\sigma_{\\alpha c}}\\right)^2}$.",
      "So $P(\\mathbf x\\mid y)=\\mathcal N(\\boldsymbol\\mu_y,\\Sigma_y)$ with diagonal $\\Sigma_y$, $[\\Sigma_y]_{\\alpha\\alpha}=\\sigma_{\\alpha y}^2$.",
      "Estimate with $n_c=\\sum_iI(y_i=c)$:",
      "> $\\mu_{\\alpha c}=\\frac1{n_c}\\sum_iI(y_i=c)x_{i\\alpha}$, $\\sigma^2_{\\alpha c}=\\frac1{n_c}\\sum_iI(y_i=c)(x_{i\\alpha}-\\mu_{\\alpha c})^2$."], "CS 4780 lecture 5"),
  hint="Sweet mangoes are around one softness, sour ones around another. How would you describe each spread with two numbers?",
  bd=["<strong>$\\mu_{\\alpha c}$ = typical softness of class $c$.</strong> The average over the tasted sweet (or sour) mangoes.",
      "<strong>$\\sigma^2_{\\alpha c}$ = how much it varies.</strong> The variance of that feature within the class.",
      "<strong>Diagonal $\\Sigma_y$ = no correlations.</strong> The naive Bayes assumption for continuous features."],
  conn="<strong>A bell curve per clue.</strong> Sweet mangoes are typically fairly soft, give or take a little; sour ones are firmer. Each class gets its own bell curve for softness, another for weight, and the classifier compares how well a new mango fits each set of bells.",
  cap="Softness of sweet mangoes (solid) and sour mangoes (dashed), each a Gaussian with its own class mean μ and variance σ². Gaussian NB fits one such curve per feature and class.",
  core=["<strong>Two parameters per feature and class:</strong> the mean and the variance.",
        "<strong>Estimation</strong> is separate for each dimension and class.",
        "<strong>Shared variance</strong> across classes makes the boundary linear (next card)."],
  math="$$P(x_\\alpha|y=c)=\\mathcal N(\\mu_{\\alpha c},\\sigma^2_{\\alpha c}),\\qquad P(\\mathbf x|y)=\\mathcal N(\\boldsymbol\\mu_y,\\operatorname{diag}(\\sigma^2_{\\alpha y}))$$",
  trap="Gaussian NB is not a full Gaussian classifier: its covariance is diagonal. Correlated features (weight and size) are double-counted."),
6: dict(cat="THEOREM", title="Naive Bayes Is a Linear Classifier", d=d6, kind="THEOREM",
  stmt=st("Naive Bayes gives a linear classifier.", [
      "Let $y\\in\\{-1,+1\\}$ and features be multinomial with $P(x_\\alpha\\mid y=\\pm1)\\propto\\theta_{\\alpha\\pm}^{x_\\alpha}$.",
      "Set $[\\mathbf w_\\pm]_\\alpha=\\log\\theta_{\\alpha\\pm}$, $b_\\pm=\\log P(Y=\\pm1)$, $\\mathbf w=\\mathbf w_+-\\mathbf w_-$, $b=b_+-b_-$.",
      "Then $\\log P(\\mathbf x\\mid\\pm1)=\\mathbf x^\\top\\mathbf w_\\pm$ (+ const) and by Bayes' rule",
      "> $P(y\\mid\\mathbf x)=\\frac1{1+e^{-y(\\mathbf w^\\top\\mathbf x+b)}}$.",
      "The same holds for Gaussian NB with $\\sigma_{\\alpha,+1}=\\sigma_{\\alpha,-1}$ for all $\\alpha$."], "CS 4780 lectures 5–6"),
  hint="Adding up log-evidence clue by clue: what shape is the border where sweet and sour are equally likely?",
  bd=["<strong>$\\mathbf w_\\pm=\\log\\theta_{\\alpha\\pm}$ = log-evidence per unit of a clue.</strong> Each count adds its log-probability.",
      "<strong>$\\mathbf w=\\mathbf w_+-\\mathbf w_-$ = how much more a clue favours sweet.</strong> Only differences between the classes matter.",
      "<strong>$1/(1+e^{-y(\\mathbf w^\\top\\mathbf x+b)})$ = the logistic form.</strong> Its level set $P(+1|\\mathbf x)=\\frac12$ is the hyperplane $\\mathbf w^\\top\\mathbf x+b=0$."],
  conn="<strong>Evidence adds up linearly.</strong> Each clue adds a fixed amount of log-evidence for sweet; the mango is called sweet when the total crosses a threshold. The border between sweet and sour calls is therefore a straight line in feature space.",
  cap="Two Gaussian classes with equal variances (dashed ellipses). The border where P(+1 | x) = P(−1 | x) is a straight line, and P(y | x) = 1/(1 + e^(−y(wᵀx + b))).",
  core=["<strong>Generative → linear:</strong> multinomial NB and Gaussian NB with shared variances.",
        "<strong>$\\mathbf w$ fixed by the model:</strong> NB chooses $\\mathbf w$ through its distributional assumptions.",
        "<strong>Bridge:</strong> logistic regression learns the same form directly."],
  math="$$P(y|\\mathbf x)=\\frac{e^{y(\\mathbf x^\\top\\mathbf w_y+b_y)}}{\\sum_{y'}e^{\\mathbf x^\\top\\mathbf w_{y'}+b_{y'}}}=\\frac1{1+e^{-y(\\mathbf w^\\top\\mathbf x+b)}}$$",
  trap="If the Gaussian variances differ between classes, the boundary is quadratic, not linear."),
}

STORY = {
50501: story("STORY 5 · STEP 1 · NO TWINS", "Counting exact look-alikes estimates $P(y|\\mathbf x)$ only if <b>identical mangoes repeat</b>, which never happens in high d.", [(50401, "estimate P(X, Y)"), (50206, "the curse again")], [(50502, "estimate P(x|y) per clue")]),
50502: story("STORY 5 · STEP 2 · CLUE BY CLUE", "Assume the clues are <b>independent given the label</b>; then $d$ one-dimensional estimates suffice.", [(50501, "counting fails"), (50407, "MLE and MAP")], [(50503, "categorical clues"), (50504, "count clues"), (50505, "real-valued clues")]),
50503: story("STORY 5 · STEP 3 · DICE", "Categorical NB: <b>a die per feature and class</b>, smoothed with imagined mangoes.", [(50502, "naive Bayes"), (50405, "MAP")], [(50504, "counts instead of categories")]),
50504: story("STORY 5 · STEP 4 · WORD COUNTS", "Multinomial NB: <b>one d-sided die per class</b>, ideal for counts such as words.", [(50503, "categorical NB")], [(50505, "continuous features")]),
50505: story("STORY 5 · STEP 5 · BELL CURVES", "Gaussian NB: <b>a bell curve per feature and class</b>.", [(50504, "multinomial NB")], [(50506, "the boundary is linear")]),
50506: story("STORY 5 · STEP 6 · A LINE AFTER ALL", "Naive Bayes ends in <b>$P(y|\\mathbf x)=1/(1+e^{-y(\\mathbf w^\\top\\mathbf x+b)})$</b>: a linear classifier.", [(50505, "Gaussian NB"), (50504, "multinomial NB")], [(50601, "learn w directly: logistic regression")]),
}
