"""PRNN topic 01: the probabilistic framework (Week 1-2). Mango stall: a crate of sorted mangoes is the data."""
import math
from prnn_lib import *

T1 = 1
CARDS = []
def card(k, **kw): CARDS.append(make(T1, k, **kw))


# ---------- 1.01 learning a function from data ----------
card(1, cat="SETTING", title="Learning a Rule from a Crate of Examples",
     parts=[N(46, 18, "X: colour, firmness ∈ ℝᵈ", 6.8),
            crate(14, 50, 64, 30, 6, [True, False, True, True, False, True]),
            N(46, 96, "D = {(xᵢ, yᵢ)}, i = 1…n", 6.8),
            N(46, 106, "the crate, already sorted", 6.3),
            A(82, 64, 104, 64),
            box(106, 50, 56, 30, "f : X → Y", 7, G2, "unknown"),
            A(164, 64, 184, 64),
            mango(204, 62, 9, True),
            N(204, 86, "y = f(x)", 6.8), N(204, 96, "Y = {0, 1}", 6.8), N(204, 106, "raw 0 · ripe 1", 6.3),
            N(120, 132, "guess f, then refine the guess with the crate", 6.8)],
     cap="The crate D holds pairs (xᵢ, yᵢ): each mango's measurements xᵢ ∈ X and its label yᵢ. "
         "The unknown rule f : X → Y sends a new mango to ripe (1) or raw (0).",
     core=[r"<strong>Data:</strong> $D=\{(x_i,y_i)\}_{i=1}^n$, pairs of an input $x_i\in\mathcal X$ and an output $y_i\in\mathcal Y$.",
           r"<strong>Target:</strong> an unknown $f:\mathcal X\to\mathcal Y$ with $f(x_i)=y_i$; learning = estimating $f$ from $D$.",
           r"<strong>Why statistics:</strong> $f$ is too complex to derive from the physics (e.g. an x-ray $\in\mathbb R^{pq}$), so we observe many examples."],
     math_=r"$$D=\{(x_i,y_i)\}_{i=1}^n,\qquad f:\mathcal X\to\mathcal Y\ \text{unknown},\qquad f(x_i)=y_i$$",
     conn="<strong>The vendor's eye.</strong> An experienced vendor glances at a mango and says ripe or raw. Nobody can write that "
          "rule down, but a crate she has already sorted holds it. Learning means recovering her rule from that crate.",
     trap="Thinking of f as a fixed formula to be found exactly. In PRNN the inputs and labels are random, so two mangoes with the "
          "same measurements can carry different labels: the real target is a distribution such as $P_{Y|X}$.",
     kind="DEFINITION",
     statement=stmt("Learning from data (function approximation).",
                    ["Let $\\mathcal X$ be the input (domain) set and $\\mathcal Y$ the output (range) set.",
                     "We are given pairs $D=\\{(x_1,y_1),\\dots,(x_n,y_n)\\}$ of observations.",
                     "Assume there is an unknown $f:\\mathcal X\\to\\mathcal Y$ with $f(x_i)=y_i$.",
                     ("Task: given $D$, estimate $f$: start from a guess and refine it using $D$.", 1)],
                    "Week 1, Lecture 1"),
     hint="You have a crate of mangoes already marked ripe or raw. What exactly are you trying to learn from it?",
     bd=[r"<strong>$\mathcal X\subseteq\mathbb R^d$ = what you measure.</strong> Each mango becomes a vector: colour score, firmness, weight. A $p\times q$ photo becomes a vector in $\mathbb R^{pq}$.",
         r"<strong>$\mathcal Y$ = the answer.</strong> $\{0,1\}$ for raw or ripe (classification), or a number such as sweetness (regression).",
         r"<strong>$f$ unknown = the rule you want.</strong> It is too complex to write from the biology, so it is estimated from the examples in $D$."])

# ---------- 1.02 probability space, random variable, distribution function ----------
cdf = lambda x: 108 - 78 / (1 + math.exp(-(x - 168) / 11))
x0 = 182
card(2, cat="PROBABILITY", title="Random Variables & Distribution Functions",
     parts=[E(42, 66, 32, 28, 0, G1, 0.9), N(42, 30, "Ω: all mangoes", 6.8),
            mango(30, 56, 5, True), mango(52, 54, 5, False), mango(36, 78, 5, False), mango(58, 76, 5, True),
            I(64, 47, "ω", 7.5),
            A(76, 66, 104, 66), I(90, 61, "X", 8),
            N(42, 108, "ℙ(A) ≥ 0, ℙ(Ω) = 1,", 6.3), N(42, 117, "adds over disjoint A", 6.3),
            axes(112, 108, 228, 18, "colour x", "ℙ(X ≤ x)"),
            curve(cdf, 114, 226),
            L(112, 30, 226, 30, 0.6, "2 2"), N(108, 32, "1", 6.3, "end"),
            L(x0, 108, x0, cdf(x0), 0.7, "3 2"), L(112, cdf(x0), x0, cdf(x0), 0.7, "3 2"),
            tick(x0, 108, "x"), N(150, cdf(x0) - 3, "Pₓ(x)", 6.8),
            N(120, 134, "we work with (ℝᵈ, B, Pₓ), not with Ω itself", 6.8)],
     cap="Each outcome ω in Ω is one mango; the random variable X reads its colour score. The distribution function "
         "Pₓ(x) = ℙ(X ≤ x) rises from 0 to 1 and is all we keep of (Ω, F, ℙ).",
     core=[r"<strong>Probability triplet:</strong> $(\Omega,\mathcal F,\mathbb P)$ with $\mathbb P:\mathcal F\to[0,1]$, $\mathbb P(\Omega)=1$, additive over disjoint events.",
           r"<strong>Random variable:</strong> $X:\Omega\to\mathbb R$ (or $\mathbb R^d$); its distribution function is $P_X(x)=\mathbb P(X^{-1}(-\infty,x])$.",
           r"<strong>Density:</strong> when it exists, $P_X(x)=\int_{-\infty}^xp_X(t)\,dt$; $p_X(x)$ itself is not a probability."],
     math_=r"$$P_X(x)=\mathbb P\big(\{\omega:X(\omega)\le x\}\big),\qquad P_X(x)=\int_{-\infty}^{x}p_X(t)\,dt$$",
     conn="<strong>A number per mango.</strong> Picking a mango from the pile is the random experiment. Reading its colour score turns "
          "the mango into a number, and $P_X(x)$ is the share of the pile whose colour is at most $x$.",
     trap="Calling $p_X(x)$ a probability. A density can exceed 1; only its integral over a set is a probability. "
          "For a vector $X\\in\\mathbb R^d$ the event is a product of half-lines, not a single half-line.",
     kind="DEFINITION",
     statement=stmt("Random variable and distribution function.",
                    ["A probability space is $(\\Omega,\\mathcal F,\\mathbb P)$ with $\\mathbb P:\\mathcal F\\to[0,1]$,",
                     ("$\\mathbb P(A)\\ge0$, $\\mathbb P(\\Omega)=1$, $\\mathbb P(A\\cup B)=\\mathbb P(A)+\\mathbb P(B)$ if $A\\cap B=\\emptyset$.", 1),
                     "A random variable is a map $X:\\Omega\\to\\mathbb R^d$; its distribution function is",
                     ("$P_X(x)=\\mathbb P\\big(X^{-1}((-\\infty,x_1]\\times\\cdots\\times(-\\infty,x_d])\\big)$.", 1),
                     "If a density exists, $P_X(x)=\\int_{-\\infty}^xp_X$, and we work with $(\\mathbb R^d,\\mathcal B,P_X)$."],
                    "Week 1, Lecture 2"),
     hint="You pick a mango at random and read its colour score. What function tells you how likely that score is to be at most x?",
     bd=[r"<strong>$(\Omega,\mathcal F,\mathbb P)$ = the pile and its chances.</strong> $\Omega$ is every mango you could pick; $\mathbb P$ gives each set of mangoes a chance.",
         r"<strong>$X(\omega)$ = the reading.</strong> It turns an abstract mango into a number (or a vector of colour, firmness, weight).",
         r"<strong>$P_X(x)$ = share at most $x$.</strong> The chance of the set of mangoes whose reading is $\le x$; it carries everything ML needs."])

# ---------- 1.03 joint, marginal, conditional ----------
base = 112
fraw = bell(78, 20, 38, base)
fripe = bell(160, 22, 50, base)
fmarg = lambda x: base - (base - fraw(x)) - (base - fripe(x))
fcond = bell(160, 22, 74, base)
card(3, cat="PROBABILITY", title="Joint, Marginal & Conditional Distributions",
     parts=[axes(16, base, 228, 14, "colour x"),
            curve(fraw, 18, 150, 1), curve(fripe, 92, 224, 1),
            curve(fmarg, 18, 224, 0.8, "4 2"), curve(fcond, 110, 210, 0.8, "1.5 1.5"),
            N(36, 82, "p(x, raw)", 6.5, "middle"), N(212, 76, "p(x, ripe)", 6.5, "middle"),
            N(76, 60, "p(x) = Σᵧ p(x, y)", 6.5, "middle"),
            N(226, 28, "p(x | ripe) = p(x, ripe) / p(ripe)", 6.5, "end"),
            L(168, 31, 163, 37, 0.6),
            N(120, 132, "marginal: add over y · conditional: one slice, rescaled", 6.8)],
     cap="Solid curves are the joint p(x, y) for raw and ripe mangoes. Adding them gives the marginal p(x) (dashed); "
         "dividing the ripe slice by p(ripe) gives the conditional p(x | ripe) (dotted).",
     core=[r"<strong>Joint:</strong> $P_{X_1X_2}(a,b)=\mathbb P(X_1\le a,\,X_2\le b)$, the inverse images intersected.",
           r"<strong>Conditional:</strong> $\mathbb P(A\mid B)=\mathbb P(A\cap B)/\mathbb P(B)$ and $p_{X|Y}(x\mid y)=p_{XY}(x,y)/p_Y(y)$ for a fixed $y$.",
           r"<strong>Marginal:</strong> $p_X(x)=\int p_{XY}(x,y)\,dy$ (a sum when $Y$ is discrete)."],
     math_=r"$$p_X(x)=\int_{\mathcal Y}p_{XY}(x,y)\,dy,\qquad p_{X|Y}(x\mid y)=\frac{p_{XY}(x,y)}{p_Y(y)}$$",
     conn="<strong>Colour and label together.</strong> Over the whole pile, colour and ripeness come in pairs: the joint. Ignore the label "
          "and you get the colour spread of all mangoes: the marginal. Look only at ripe ones and rescale: the conditional.",
     trap="Forgetting to divide by $p_Y(y)$: the slice $p_{XY}(x,y)$ at a fixed $y$ does not integrate to 1. "
          "Also, $X$ and $Y$ may live in spaces of different dimension ($\\mathbb R^d$ and $\\mathbb R^k$).",
     kind="DEFINITION",
     statement=stmt("Joint, marginal and conditional distributions.",
                    ["Let $X:\\Omega\\to\\mathbb R^d$ and $Y:\\Omega\\to\\mathbb R^k$ be defined on the same $\\Omega$.",
                     "Their joint distribution is $P_{XY}(a,b)=\\mathbb P(X\\le a,\\,Y\\le b)$, with density $p_{XY}$.",
                     "The marginal of $X$ is",
                     ("$p_X(x)=\\int_{\\mathcal Y}p_{XY}(x,y)\\,dy$.", 1),
                     "For a fixed $y$ with $p_Y(y)\\gt0$, the conditional is",
                     ("$p_{X|Y}(x\\mid y)=p_{XY}(x,y)/p_Y(y)$.", 1)],
                    "Week 2, Lecture 3"),
     hint="You know how colour and ripeness occur together in the pile. How do you get the colour spread of only the ripe ones?",
     bd=[r"<strong>$p_{XY}(x,y)$ = colour and label together.</strong> How often a mango of colour $x$ also carries label $y$.",
         r"<strong>$\int p_{XY}\,dy$ = forget the label.</strong> Adding over every label leaves the colour spread of the whole pile.",
         r"<strong>$/\,p_Y(y)$ = rescale one slice.</strong> Keeping only ripe mangoes shrinks the world; dividing by $p(\text{ripe})$ makes it total 1 again."])

# ---------- 1.04 iid data and the fundamental problem ----------
card(4, cat="SETTING", title="IID Data & the Fundamental Problem of ML",
     parts=[E(40, 56, 30, 22, 0, G1, 0.9, "3 2"), N(40, 52, "orchard supply", 6.5), I(40, 64, "Pₓᵧ unknown", 6.8),
            A(70, 50, 98, 38), A(70, 56, 98, 56), A(70, 62, 98, 74),
            mango(108, 38, 5, True), mango(108, 56, 5, False), mango(108, 74, 5, True),
            N(120, 41, "(x₁, y₁)", 6.3, "start"), N(120, 59, "(x₂, y₂)", 6.3, "start"), N(120, 77, "(xₙ, yₙ)", 6.3, "start"),
            N(84, 92, "each draw independent", 6.3),
            box(160, 26, 74, 24, "classify: Pᵧ|ₓ", 6.5, G2, "Y ∈ {raw, ripe}"),
            box(160, 58, 74, 24, "regress: Pᵧ|ₓ", 6.5, G2, "Y = sweetness ∈ ℝ"),
            N(120, 118, "estimate Pₓᵧ, Pₓ or Pᵧ|ₓ from D, then sample or decide", 6.8),
            N(120, 132, "independence is across mangoes, not across colour and firmness", 6.3)],
     cap="The crate D is n independent draws (xᵢ, yᵢ) from the unknown supply Pₓᵧ. Every task is estimating a distribution "
         "from D: Pᵧ|ₓ for sorting (classification) or for sweetness (regression).",
     core=[r"<strong>iid:</strong> $D=\{(x_i,y_i)\}_{i=1}^n\overset{\text{iid}}{\sim}P_{XY}$; independence across data points, not across the coordinates of one $x_i$.",
           r"<strong>Fundamental problem:</strong> given $D$ from an unknown distribution, (1) estimate it or its conditionals, (2) sample from it.",
           r"<strong>Tasks:</strong> classification estimates $P_{Y|X}$ with $Y\in\{1,\dots,K\}$; regression with $Y\in\mathbb R^k$ (e.g. a bounding box)."],
     math_=r"$$D=\{(x_i,y_i)\}_{i=1}^n\overset{\text{iid}}{\sim}P_{XY},\qquad \text{estimate }P_{XY},\ P_X,\ P_{Y|X}$$",
     conn="<strong>A fair crate.</strong> Each mango in the crate is picked from the same orchard supply, and picking one tells you nothing "
          "about the next. Colour and firmness of one mango can still be linked: that is allowed.",
     trap="Assuming the coordinates of one $x_i$ are independent. iid is about different data points. And estimating a joint or "
          "marginal is not the same as building a generative model.",
     kind="DEFINITION",
     statement=stmt("IID data and the fundamental problem.",
                    ["Let $X\\in\\mathbb R^d$ (features) and $Y\\in\\mathbb R^k$ or $\\{1,\\dots,K\\}$ (labels) be random variables on one $\\Omega$.",
                     "A dataset is $D=\\{(x_i,y_i)\\}_{i=1}^n\\overset{\\text{iid}}{\\sim}P_{XY}$ with $P_{XY}$ unknown.",
                     "The fundamental problem of ML: given $D$,",
                     ("(1) estimate the distribution ($P_{XY}$, $P_X$ or $P_{Y|X}$), and", 1),
                     ("(2) sample from it.", 1)],
                    "Week 2, Lectures 3-4"),
     hint="Why does it matter that the mangoes in your crate were picked one by one, from the same supply?",
     bd=[r"<strong>$\overset{\text{iid}}{\sim}$ = same supply, separate picks.</strong> Every mango comes from $P_{XY}$, and one pick does not affect another.",
         r"<strong>$P_{XY}$ unknown = the orchard's habits.</strong> You never see it; you only see the crate it produced.",
         r"<strong>$P_{Y|X}$ = the sorting question.</strong> Given this colour and firmness, how likely is ripe? That one conditional is all a sorter needs."])

# ---------- 1.05 the density-estimation recipe ----------
xs = [150, 180, 210, 240, 270, 300, 330]
hs = [4, 14, 30, 38, 26, 12, 4]
gx = lambda w: 22 + (w - 135) * 0.85
fit = bell(gx(242), 30, 66, 112)
bars = "".join(R(gx(w) - 12, 112 - h * 1.9, 25.5, h * 1.9, G2, 0.6) for w, h in zip(xs, hs))
card(5, cat="ALGORITHM", title="The Density-Estimation Recipe",
     parts=[axes(18, 112, 226, 16, "weight (g)"), bars,
            curve(fit, 24, 222, 1.1),
            N(204, 50, "pθ: Gaussian guess", 6.5, "middle"),
            N(56, 40, "crate histogram ≈ pₓ", 6.5, "middle"),
            tick(gx(150), 112, "150"), tick(gx(240), 112, "240"),
            N(120, 128, "1 choose pθ  ·  2 measure D(pₓ ‖ pθ)  ·  3 θ* = argmin", 6.8),
            N(120, 139, "θ = (μ, σ²) are the knobs; turning them is training", 6.3)],
     cap="The bars are the crate's mango weights, a sample of the unknown pₓ. The curve is the guess pθ (a Gaussian with "
         "θ = (μ, σ²)); training turns θ to make the divergence D(pₓ ‖ pθ) as small as possible.",
     core=[r"<strong>Step 1, model:</strong> assume a parametric form $p_\theta$, e.g. $\mathcal N(x;\mu,\Sigma)$ with $\theta=\{\mu,\Sigma\}$ (a huge assumption).",
           r"<strong>Step 2, divergence:</strong> a measure $D(p_X\,\|\,p_\theta)\ge0$ of how far the guess is from the truth.",
           r"<strong>Step 3, training:</strong> $\theta^*=\arg\min_\theta D(p_X\,\|\,p_\theta)$, solved numerically."],
     math_=r"$$\theta^*=\arg\min_{\theta}\;D\big(p_X\,\|\,p_\theta\big)$$",
     conn="<strong>Fitting the weight curve.</strong> Weigh every mango in the crate and you get a lumpy histogram. Pick a bell shape, "
          "slide its centre and width until it hugs the histogram as closely as possible: that is the whole recipe.",
     trap="Forgetting that step 1 limits everything: if the true weights have two humps (two varieties), no setting of a single "
          "Gaussian can fit them, however well step 3 is solved.",
     kind="ALGORITHM",
     statement=stmt("Parametric density estimation.",
                    ["Given $D=\\{x_i\\}_{i=1}^n\\overset{\\text{iid}}{\\sim}p_X$ with $p_X$ unknown:",
                     ("1. Assume a parametric family $p_\\theta$, e.g. $p_\\theta=\\mathcal N(x;\\mu,\\Sigma)$, $\\theta=\\{\\mu,\\Sigma\\}$.", 1),
                     ("2. Choose a divergence $D(p_X\\,\\|\\,p_\\theta)\\ge0$ between the truth and the model.", 1),
                     ("3. Train: $\\theta^*=\\arg\\min_\\theta D(p_X\\,\\|\\,p_\\theta)$.", 1)],
                    "Week 2, Lecture 4"),
     hint="You weigh every mango in a crate. What three choices turn that pile of numbers into a smooth weight curve?",
     bd=[r"<strong>$p_\theta$ = the shape you allow.</strong> A bell curve with knobs $\theta=(\mu,\sigma^2)$; the choice of family is the big assumption.",
         r"<strong>$D(p_X\,\|\,p_\theta)$ = how badly it fits.</strong> Zero only when the guess equals the truth; the next topic picks the KL divergence.",
         r"<strong>$\arg\min_\theta$ = training.</strong> Turn the knobs until the misfit is smallest; usually done by a numerical optimiser."])

STORY = {
    60101: ("STORY 1 · STEP 1 · THE TASK", "Learning starts from a <b>crate of sorted examples</b> and an unknown rule that produced them.",
            [], [[60102, "make the setting random"], [60104, "what the crate is"]]),
    60102: ("STORY 1 · STEP 2 · A NUMBER PER MANGO", "A <b>random variable</b> turns each mango into numbers, and its <b>distribution function</b> is all we keep.",
            [[60101, "the task"]], [[60103, "two readings at once"]]),
    60103: ("STORY 1 · STEP 3 · TWO READINGS", "Features and label have a <b>joint</b>; forgetting the label gives a <b>marginal</b>, fixing it a <b>conditional</b>.",
            [[60102, "one random variable"]], [[60104, "data drawn from the joint"], [60401, "the Bayes classifier uses these"]]),
    60104: ("STORY 1 · STEP 4 · THE CRATE", "The crate is <b>iid</b> from an unknown $P_{XY}$, and every ML task is <b>estimating a distribution</b> from it.",
            [[60103, "joint and conditional"]], [[60105, "how to estimate one"], [60302, "the risk view of the same task"]]),
    60105: ("STORY 1 · STEP 5 · THE RECIPE", "Estimation is three choices: a <b>model</b>, a <b>divergence</b> and an <b>optimiser</b>.",
            [[60104, "what we estimate"]], [[60202, "the divergence: KL"], [60203, "the optimiser's target: MLE"]]),
}
