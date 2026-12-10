"""ML topic 04 (lecture note 4): estimating probabilities from data. MLE, hallucinated counts, the Bayesian view,
Beta prior, MAP, the posterior predictive. Mango picture: θ = the share of sweet mangoes in a crate; you taste a few."""
from ml_lib import *

TOPIC = 4

def beta_pdf(a, b):
    c = math.gamma(a + b) / (math.gamma(a) * math.gamma(b))
    return lambda t: c * t ** (a - 1) * (1 - t) ** (b - 1) if 0 < t < 1 else 0

def plot(fn_, x0=30, x1=210, base=112, sy=18, n=60, w=1.2, d=None):
    return curve(lambda x: base - fn_((x - x0) / (x1 - x0)) * sy, x0 + 0.5, x1 - 0.5, n, w, d)

def d1():
    return (node(64, 44, 92, 30, "generative", "model P(X, Y) = P(X|Y) P(Y)") + node(176, 44, 92, 30, "discriminative", "model P(Y | X) only")
            + N(64, 74, "how sweet and sour", 6.3) + N(64, 83, "mangoes look", 6.3) + N(176, 74, "where the sweet/sour", 6.3) + N(176, 83, "border runs", 6.3)
            + mangoes([(40, 104, True), (52, 112, True), (46, 98, True), (84, 106, False), (92, 98, False)])
            + E(46, 105, 14, 11, 0, "none", 0.7, "2 2") + E(88, 103, 12, 10, 0, "none", 0.7, "2 2")
            + mangoes([(158, 104, True), (166, 114, True), (196, 102, False), (204, 112, False)]) + L(180, 92, 182, 124, 1)
            + N(120, 136, "both aim at argmax over y of P(y | x)", 6.5))

def d2():
    L_ = lambda t: t ** 4 * (1 - t) ** 6 / (0.4 ** 4 * 0.6 ** 6)
    return (ax(30, 112, 220, 18) + plot(L_, sy=80) + L(30 + 0.4 * 180, 112, 30 + 0.4 * 180, 32, 0.6, "3 2")
            + tick(30, 112, "0") + tick(210, 112, "1") + tick(102, 112, "0.4")
            + N(108, 28, "θ̂ = n_H / (n_H + n_T) = 4/10", 6.5, "start") + N(36, 24, "P(D | θ) ∝ θ⁴(1 − θ)⁶", 6.5, "start")
            + N(222, 124, "θ = share sweet", 6.3, "end") + N(120, 138, "4 sweet, 6 sour in 10 tasted mangoes", 6.5))

def d3():
    return (mangoes([(40 + 14 * i, 40, True, ) for i in range(5)]) + N(70, 28, "5 tasted, all sweet", 6.5)
            + N(70, 60, "MLE: θ̂ = 5/5 = 1", 6.8) + N(70, 72, "“never a sour mango”", 6.3)
            + L(120, 24, 120, 120, 0.5, "2 2")
            + mangoes([(150 + 12 * i, 40, True) for i in range(5)] + [(150, 54, True), (162, 54, False)]) + N(182, 28, "+ m = 1 imagined of each", 6.3)
            + N(182, 76, "(n_H + m) / (n + 2m)", 6.8) + N(182, 88, "= 6/7 ≈ 0.86", 6.8)
            + N(120, 134, "small n: hallucinated counts pull θ̂ toward ½", 6.5))

def d4():
    pr, li = beta_pdf(3, 3), beta_pdf(5, 7)
    po = beta_pdf(7, 9)
    return (ax(30, 112, 220, 18) + plot(pr, sy=18, d="4 2") + plot(li, sy=18, w=0.8, d="1 2") + plot(po, sy=18)
            + tick(30, 112, "0") + tick(210, 112, "1") + N(222, 124, "θ", 6.5, "end")
            + N(58, 74, "prior Beta(α, β)", 6.3, "end") + N(150, 30, "posterior", 6.3, "start") + N(170, 70, "likelihood", 6.3, "start")
            + N(120, 136, "P(θ | D) ∝ P(D | θ) P(θ) ∝ θ^(n_H+α−1)(1 − θ)^(n_T+β−1)", 6.3))

def d5():
    po = beta_pdf(7, 9)
    mode = 6 / 14
    return (ax(30, 112, 220, 18) + plot(po, sy=18) + L(30 + mode * 180, 112, 30 + mode * 180, 36, 0.7, "3 2")
            + L(30 + 0.4 * 180, 112, 30 + 0.4 * 180, 60, 0.7, "1 2")
            + tick(30, 112, "0") + tick(210, 112, "1")
            + N(112, 30, "θ̂_MAP = peak of the posterior", 6.5, "start") + N(66, 56, "θ̂_MLE", 6.3, "end")
            + N(160, 74, "(n_H + α − 1) /", 6.5, "start") + N(160, 84, "(n + α + β − 2)", 6.5, "start")
            + N(120, 136, "α − 1 imagined sweet, β − 1 imagined sour", 6.5))

def d6():
    po = beta_pdf(7, 9)
    mean = 7 / 16
    return (ax(30, 112, 220, 18) + area(lambda x: 112 - po((x - 30) / 180) * 18, 30.5, 209.5, 112) + plot(po, sy=18)
            + L(30 + mean * 180, 112, 30 + mean * 180, 34, 0.8)
            + N(30 + mean * 180 + 4, 30, "𝔼[θ | D] = (n_H + α) / (n + α + β)", 6.5, "start")
            + N(160, 80, "average over every θ,", 6.3, "start") + N(160, 90, "weighted by belief", 6.3, "start")
            + N(120, 136, "P(next mango sweet | D) = ∫ θ P(θ | D) dθ", 6.5))

def d7():
    rows = [("MLE", "θ = argmax P(D; θ)", "θ a fixed number"),
            ("MAP", "θ = argmax P(D | θ) P(θ)", "+ log P(θ): a regularizer"),
            ("Bayes", "∫ P(y | x, θ) P(θ | D) dθ", "average over all θ")]
    out = ""
    for i, (a, b, c) in enumerate(rows):
        y = 34 + 30 * i
        out += R(20, y - 12, 200, 24, LIGHT if i != 1 else MID, 0.8, 3) + N(28, y + 2, a, 6.8, "start") + N(64, y - 2, b, 6.5, "start") + N(64, y + 8, c, 6.2, "start")
    return out + N(120, 128, "learning θ from the basket, predicting the next mango", 6.5)

CARDS = {
1: dict(cat="FRAMEWORK", title="Generative vs Discriminative Learning", d=d1, kind="DEFINITION",
  stmt=st("Generative and discriminative learning.", [
      "The Bayes optimal classifier needs $P(y\\mid\\mathbf x)$; we may try to estimate it from $D$.",
      "Generative learning estimates $P(X,Y)=P(X\\mid Y)P(Y)$.",
      "Discriminative learning estimates only $P(Y\\mid X)$.",
      "Either estimate is then plugged into $h(\\mathbf x)=\\operatorname{argmax}_yP(y\\mid\\mathbf x)$."], "CS 4780 lecture 4"),
  hint="Would you rather learn what sweet mangoes look like, or only where the line between sweet and sour runs?",
  bd=["<strong>$P(X\\mid Y)$ = what each kind of mango looks like.</strong> A model of the colour and softness of sweet mangoes, and of sour ones.",
      "<strong>$P(Y)$ = how common each kind is.</strong> The share of sweet mangoes at the stall.",
      "<strong>$P(Y\\mid X)$ = the verdict only.</strong> Discriminative models skip the looks and model the chance of sweet given the looks."],
  conn="<strong>Two kinds of mango expert.</strong> One can describe a typical sweet mango and a typical sour one, and could even imagine new ones: generative. The other cannot describe either, but given a mango tells you how likely it is sweet: discriminative.",
  cap="Generative (left): model how sweet and sour mangoes are spread, P(X | Y) P(Y). Discriminative (right): model only where the boundary runs, P(Y | X). Both feed the Bayes optimal rule argmax P(y | x).",
  core=["<strong>Goal:</strong> approximate the Bayes optimal classifier from data.",
        "<strong>Generative:</strong> naive Bayes (lecture 5); can sample new data.",
        "<strong>Discriminative:</strong> logistic regression (lecture 6); fewer assumptions about $X$."],
  math="$$\\text{generative: }P(X,Y)=P(X|Y)P(Y),\\qquad \\text{discriminative: }P(Y|X)$$",
  trap="Generative does not mean “better at generating predictions”; it means the model can generate inputs $\\mathbf x$. Both kinds are used for classification."),
2: dict(cat="ESTIMATION", title="Maximum Likelihood: the Share of Sweet Mangoes", d=d2, kind="DEFINITION",
  stmt=st("Maximum likelihood estimation.", [
      "Model assumption: the data comes from a family $P(D;\\theta)$. MLE: $\\hat\\theta_{MLE}=\\operatorname{argmax}_\\theta P(D;\\theta)$.",
      "Coin example: $n_H$ heads and $n_T$ tails, $P(D\\mid\\theta)=\\binom{n_H+n_T}{n_H}\\theta^{n_H}(1-\\theta)^{n_T}$.",
      "Log-likelihood: $n_H\\log\\theta+n_T\\log(1-\\theta)+\\text{const}$; set the derivative to 0:",
      "> $\\frac{n_H}\\theta=\\frac{n_T}{1-\\theta}\\Rightarrow\\hat\\theta_{MLE}=\\frac{n_H}{n_H+n_T}$."], "CS 4780 lecture 4"),
  hint="You tasted 10 mangoes from a crate and 4 were sweet. Which share of sweet mangoes makes what you tasted most likely?",
  bd=["<strong>$P(D;\\theta)$ = how likely your tasting was.</strong> For each possible share $\\theta$ of sweet mangoes, the chance of exactly this result.",
      "<strong>$\\log$ = products become sums.</strong> Same maximiser, since $\\log$ is increasing; easier to differentiate.",
      "<strong>$n_H/(n_H+n_T)$ = the observed share.</strong> 4 of 10 gives $\\hat\\theta=0.4$, always inside $[0,1]$."],
  conn="<strong>Guessing the crate from a handful.</strong> You bite into 10 mangoes from a crate and 4 are sweet. The share that makes this outcome most likely is 40 %, exactly the share you saw. MLE trusts the tasting completely.",
  cap="The likelihood P(D | θ) ∝ θ⁴(1 − θ)⁶ for 4 sweet and 6 sour mangoes peaks at θ̂ = 4/10 = 0.4, the observed share of sweet mangoes.",
  core=["<strong>Two steps:</strong> choose a model family, then pick the parameter that makes the data most likely.",
        "<strong>Recipe:</strong> take logs, differentiate, set to zero (check it is a maximum).",
        "<strong>Large $n$:</strong> if the model is right, MLE finds the true parameter."],
  math="$$\\hat\\theta_{MLE}=\\operatorname*{argmax}_\\theta\\,n_H\\log\\theta+n_T\\log(1-\\theta)=\\frac{n_H}{n_H+n_T}$$",
  trap="The binomial coefficient does not depend on $\\theta$ and drops out. Remember to check the second derivative (here negative), and that MLE is only as good as the assumed family."),
3: dict(cat="ESTIMATION", title="When MLE Overfits: Hallucinated Counts", d=d3, kind="PROPOSITION",
  stmt=st("MLE with little data; hallucinated counts.", [
      "MLE can overfit when $n$ is small: five heads give $\\hat\\theta_{MLE}=1$.",
      "If you believe $\\theta\\approx0.5$, add $m$ imaginary heads and $m$ imaginary tails:",
      "> $\\hat\\theta=\\frac{n_H+m}{n_H+n_T+2m}$.",
      "For large $n$ the change is insignificant; for small $n$ it adds a prior belief."], "CS 4780 lecture 4"),
  hint="The first five mangoes from a crate were all sweet. Would you bet that the crate holds no sour mango at all?",
  bd=["<strong>$\\hat\\theta_{MLE}=1$ = overconfidence.</strong> Five sweet bites claim sour mangoes are impossible.",
      "<strong>$+m$ = imagined mangoes.</strong> Pretend you also tasted $m$ sweet and $m$ sour ones, encoding “about half are sweet”.",
      "<strong>$n\\to\\infty$ = imagination fades.</strong> With hundreds of real tastings the $m$ imagined ones barely matter."],
  conn="<strong>A lucky first handful.</strong> Five sweet mangoes in a row would make MLE swear the whole crate is sweet. Adding one imagined sweet and one imagined sour mango gives 6/7 instead: still optimistic, but not certain.",
  cap="Left: five sweet mangoes give θ̂ = 1. Right: one imagined sweet and one imagined sour mango (m = 1) give (n_H + m)/(n + 2m) = 6/7 ≈ 0.86, pulled toward ½.",
  core=["<strong>Problem:</strong> MLE can be terribly wrong for small $n$.",
        "<strong>Fix:</strong> smoothing by imagined counts; Laplace smoothing is $m=1$.",
        "<strong>Question:</strong> can this be derived? Yes: it is MAP with a Beta prior."],
  math="$$\\hat\\theta=\\frac{n_H+m}{n_H+n_T+2m}\\xrightarrow{n\\to\\infty}\\frac{n_H}{n_H+n_T}$$",
  trap="Imagined counts help only if the belief is reasonable; a wrong prior with small $n$ can mislead just as badly."),
4: dict(cat="BAYESIAN", title="The Bayesian View: Prior, Likelihood, Posterior", d=d4, kind="DEFINITION",
  stmt=st("Bayesian estimation with a Beta prior.", [
      "Treat $\\theta$ as a random variable with prior $P(\\theta)$; by Bayes' rule $P(\\theta\\mid D)=\\frac{P(D\\mid\\theta)P(\\theta)}{P(D)}$.",
      "Beta prior: $P(\\theta)=\\frac{\\theta^{\\alpha-1}(1-\\theta)^{\\beta-1}}{B(\\alpha,\\beta)}$, $B(\\alpha,\\beta)=\\frac{\\Gamma(\\alpha)\\Gamma(\\beta)}{\\Gamma(\\alpha+\\beta)}$.",
      "It is conjugate to the binomial likelihood:",
      "> $P(\\theta\\mid D)\\propto\\theta^{n_H+\\alpha-1}(1-\\theta)^{n_T+\\beta-1}$, again a Beta."], "CS 4780 lecture 4; Bishop PRML ch. 2"),
  hint="Before tasting, you have a hunch about the crate from last season. How do you combine that hunch with what you taste?",
  bd=["<strong>$P(\\theta)$ = the hunch before tasting.</strong> Last season's crates were around half sweet; the Beta curve encodes that.",
      "<strong>$P(D\\mid\\theta)$ = what the tasting says.</strong> The same likelihood as in MLE.",
      "<strong>$P(\\theta\\mid D)$ = the updated belief.</strong> Its exponents just add the counts: $n_H+\\alpha-1$ and $n_T+\\beta-1$."],
  conn="<strong>Last season meets this crate.</strong> From experience you think crates are about half sweet. You taste 4 sweet and 6 sour; your belief shifts toward fewer sweet ones, but last season still holds it back. Bayes' rule does exactly this bookkeeping.",
  cap="Prior Beta(α, β) (dashed), the likelihood of the tasting (dotted) and the posterior (solid). With a Beta prior the posterior is Beta(n_H + α, n_T + β), lying between prior and data.",
  core=["<strong>Bayesian statistics:</strong> parameters may be random; forbidden in frequentist statistics.",
        "<strong>Why Beta:</strong> lives on $[0,1]$ and is conjugate to the binomial, so the posterior stays Beta.",
        "<strong>Multivariate version:</strong> the Dirichlet prior for categorical outcomes."],
  math="$$P(\\theta|D)\\propto P(D|\\theta)P(\\theta)\\propto\\theta^{n_H+\\alpha-1}(1-\\theta)^{n_T+\\beta-1}$$",
  trap="The posterior exponents are $n_H+\\alpha-1$, not $n_H+\\alpha$; the posterior is $\\mathrm{Beta}(n_H+\\alpha,\\,n_T+\\beta)$."),
5: dict(cat="ESTIMATION", title="Maximum a Posteriori (MAP)", d=d5, kind="PROPOSITION",
  stmt=st("MAP estimate for the coin.", [
      "$\\hat\\theta_{MAP}=\\operatorname{argmax}_\\theta P(\\theta\\mid D)=\\operatorname{argmax}_\\theta\\log P(D\\mid\\theta)+\\log P(\\theta)$.",
      "With a $\\mathrm{Beta}(\\alpha,\\beta)$ prior:",
      "> $\\operatorname{argmax}_\\theta(n_H+\\alpha-1)\\log\\theta+(n_T+\\beta-1)\\log(1-\\theta)$,",
      "> $\\hat\\theta_{MAP}=\\frac{n_H+\\alpha-1}{n_H+n_T+\\alpha+\\beta-2}$.",
      "This is MLE with $\\alpha-1$ hallucinated heads and $\\beta-1$ tails; $\\hat\\theta_{MAP}\\to\\hat\\theta_{MLE}$ as $n\\to\\infty$."], "CS 4780 lecture 4"),
  hint="After combining hunch and tasting, which single share of sweet mangoes do you now believe most?",
  bd=["<strong>$\\log P(\\theta)$ = the extra term.</strong> MAP is MLE plus the log prior; $P(D)$ does not depend on $\\theta$.",
      "<strong>$\\alpha-1,\\ \\beta-1$ = imagined mangoes.</strong> The prior acts like that many extra sweet and sour tastings.",
      "<strong>$n\\to\\infty$ = data wins.</strong> The imagined counts become irrelevant against many real ones."],
  conn="<strong>Your best single guess.</strong> With a hunch worth two imagined sweet and two imagined sour mangoes, 4 sweet of 10 tasted gives (4 + 2)/(10 + 4) ≈ 0.43 rather than 0.40. The hunch nudges, the data decides.",
  cap="The posterior over θ with its peak θ̂_MAP = (n_H + α − 1)/(n + α + β − 2), slightly right of θ̂_MLE = 0.4 (dotted), pulled by α − 1 imagined sweet and β − 1 imagined sour mangoes.",
  core=["<strong>MAP = mode of the posterior.</strong>",
        "<strong>Great</strong> when an accurate, tractable prior is available.",
        "<strong>Risk:</strong> with small $n$ and a wrong prior, MAP can be very wrong."],
  math="$$\\hat\\theta_{MAP}=\\frac{n_H+\\alpha-1}{n_H+n_T+\\alpha+\\beta-2}$$",
  trap="MAP with $\\alpha=\\beta=1$ (a flat prior) equals MLE. The Laplace estimate $(n_H+1)/(n+2)$ is MAP with $\\alpha=\\beta=2$, not with $\\alpha=\\beta=1$."),
6: dict(cat="BAYESIAN", title="The True Bayesian Way: Posterior Predictive", d=d6, kind="PROPOSITION",
  stmt=st("Posterior predictive.", [
      "Instead of one estimate, average over all $\\theta$:",
      "> $P(Y\\mid D,X)=\\int_\\theta P(Y\\mid\\theta,D,X)P(\\theta\\mid D)\\,d\\theta$.",
      "For the coin with a Beta prior, $P(\\text{heads}\\mid D)=\\int\\theta P(\\theta\\mid D)d\\theta=\\mathbb E[\\theta\\mid D]$",
      "> $=\\frac{n_H+\\alpha}{n_H+\\alpha+n_T+\\beta}$.",
      "In general the integral is intractable (use Monte Carlo); Gaussian processes are an exception."], "CS 4780 lecture 4"),
  hint="Instead of committing to one share of sweet mangoes, can you ask directly how likely the next mango is to be sweet?",
  bd=["<strong>$P(\\theta\\mid D)$ = every share you still find plausible.</strong> The whole posterior, not just its peak.",
      "<strong>$\\int\\cdots d\\theta$ = average the predictions.</strong> Each share $\\theta$ predicts “sweet” with chance $\\theta$; weight by belief.",
      "<strong>$(n_H+\\alpha)/(n+\\alpha+\\beta)$ = the posterior mean.</strong> Differs from MAP by the $-1$s."],
  conn="<strong>The next mango, not the crate.</strong> You never need to name the crate's exact share. Each plausible share votes on whether the next mango is sweet, weighted by how much you believe it. For a Beta posterior the vote is the posterior mean.",
  cap="The posterior P(θ | D) (shaded) and its mean 𝔼[θ | D] = (n_H + α)/(n + α + β): the probability that the next mango is sweet, averaged over every θ.",
  core=["<strong>MLE:</strong> $\\theta$ a fixed parameter; <strong>MAP:</strong> mode of a random $\\theta$; <strong>Bayes:</strong> integrate $\\theta$ out.",
        "<strong>Coin:</strong> predictive = posterior mean.",
        "<strong>Cost:</strong> usually needs sampling; closed form for conjugate pairs and Gaussian processes."],
  math="$$P(\\text{sweet}|D)=\\int_0^1\\theta\\,P(\\theta|D)\\,d\\theta=\\frac{n_H+\\alpha}{n_H+n_T+\\alpha+\\beta}$$",
  trap="The posterior mean $(n_H+\\alpha)/(n+\\alpha+\\beta)$ and the MAP $(n_H+\\alpha-1)/(n+\\alpha+\\beta-2)$ are different numbers."),
7: dict(cat="SUMMARY", title="MLE, MAP and Bayes in Machine Learning", d=d7, kind="DEFINITION",
  stmt=st("Estimation in supervised learning.", [
      "MLE: learn $\\theta=\\operatorname{argmax}_\\theta P(D;\\theta)$, predict $P(y\\mid\\mathbf x_t;\\theta)$; $\\theta$ is a model parameter.",
      "MAP: learn $\\theta=\\operatorname{argmax}_\\theta P(\\theta\\mid D)\\propto P(D\\mid\\theta)P(\\theta)$; $\\theta$ is a random variable.",
      "True Bayesian: predict $P(y\\mid\\mathbf x_t,D)=\\int_\\theta P(y\\mid\\theta)P(\\theta\\mid D)d\\theta$; all models count.",
      "MAP only adds $\\log P(\\theta)$ to the MLE objective: a data-independent penalty,",
      "> later read as a regularizer measuring model complexity."], "CS 4780 lecture 4"),
  hint="Three ways to turn a tasted basket into a prediction for the next mango: what does each one keep about θ?",
  bd=["<strong>$\\operatorname{argmax}P(D;\\theta)$ = trust the data.</strong> One best parameter, no prior.",
      "<strong>$+\\log P(\\theta)$ = penalise strange parameters.</strong> Independent of the data; the seed of regularization.",
      "<strong>$\\int_\\theta$ = keep every model.</strong> Predict by averaging; most principled, usually most expensive."],
  conn="<strong>Three sellers.</strong> One trusts only the mangoes tasted today (MLE). One also remembers last season and refuses outlandish guesses (MAP). One never settles on a single guess and asks every plausible guess to vote (Bayes).",
  cap="MLE maximises P(D; θ); MAP adds log P(θ), a regularizer; the Bayesian prediction averages P(y | x, θ) over the posterior P(θ | D).",
  core=["<strong>Same recipe everywhere:</strong> naive Bayes, logistic and linear regression all come in MLE and MAP versions.",
        "<strong>Regularization:</strong> a Gaussian prior on $\\mathbf w$ gives an $\\ell_2$ penalty (ridge, regularized LR).",
        "<strong>Bayes:</strong> integrates parameters out, e.g. Gaussian processes."],
  math="$$\\hat\\theta_{MAP}=\\operatorname*{argmax}_\\theta\\,\\log P(D|\\theta)+\\log P(\\theta)$$",
  trap="MLE writes $P(D;\\theta)$ ($\\theta$ not random), MAP writes $P(D\\mid\\theta)$ ($\\theta$ random). The notation signals the philosophy."),
}

STORY = {
50401: story("STORY 4 · STEP 1 · ESTIMATE P", "To use the Bayes optimal rule we must <b>estimate probabilities</b>: the full $P(X,Y)$ or only $P(Y|X)$.", [(50203, "the Bayes optimal classifier")], [(50402, "the simplest estimate"), (50501, "a generative classifier")]),
50402: story("STORY 4 · STEP 2 · MOST LIKELY θ", "<b>MLE</b> picks the share of sweet mangoes that makes the tasting most likely: $n_H/n$.", [(50401, "what to estimate")], [(50403, "its weakness with few mangoes"), (50802, "MLE gives least squares")]),
50403: story("STORY 4 · STEP 3 · TOO SURE", "With few tastings MLE is overconfident; <b>imagined counts</b> soften it.", [(50402, "MLE")], [(50404, "deriving it from a prior")]),
50404: story("STORY 4 · STEP 4 · A PRIOR", "Make θ random: <b>prior × likelihood ∝ posterior</b>, and a Beta prior keeps everything Beta.", [(50403, "imagined counts")], [(50405, "the posterior's peak"), (50406, "the posterior's mean")]),
50405: story("STORY 4 · STEP 5 · MAP", "The <b>peak of the posterior</b>: MLE with α − 1 and β − 1 imagined mangoes.", [(50404, "the posterior")], [(50503, "Laplace smoothing in naive Bayes"), (50603, "MAP logistic regression")]),
50406: story("STORY 4 · STEP 6 · AVERAGE EVERYTHING", "The Bayesian prediction <b>integrates θ out</b>; for the coin it is the posterior mean.", [(50404, "the posterior")], [(50407, "the three views side by side")]),
50407: story("STORY 4 · STEP 7 · THREE VIEWS", "MLE, MAP, Bayes: MAP's <b>log prior is a regularizer</b>, a theme for the rest of the course.", [(50405, "MAP"), (50406, "posterior predictive")], [(50502, "naive Bayes estimates"), (51001, "regularizers in ERM")]),
}
