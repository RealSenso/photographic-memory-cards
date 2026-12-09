"""PRNN topic 03: loss, risk and empirical risk minimisation (Week 3 L6, Week 6 L11).
Mango stall: the cost of a wrong call or a wrong sweetness guess, averaged over the orchard or over the crate."""
import math, random
from prnn_lib import *

T3 = 3
CARDS = []
def card(k, **kw): CARDS.append(make(T3, k, **kw))


# ---------- 3.01 loss functions ----------
card(1, cat="LOSS", title="Loss Functions: Squared Error & 0-1 Loss",
     parts=[axes(16, 100, 112, 16, "h(x) − y"), L(64, 100, 64, 16, 0.5, "2 2"),
            curve(lambda x: 100 - ((x - 64) / 44) ** 2 * 76, 22, 108, 1.1),
            N(64, 12, "squared: ‖h(x) − y‖²", 6.5), N(58, 121, "sweetness guess", 6.3),
            axes(134, 100, 230, 16), L(134, 100, 230, 100, 0.1),
            L(136, 46, 176, 46, 1.1), L(184, 46, 226, 46, 1.1), C(180, 100, 2, "#000"), C(180, 46, 2, "#fff"),
            N(182, 12, "0-1: mistake or not", 6.5), N(144, 42, "1", 6.5), N(180, 112, "h(x) = y", 6.3),
            N(155, 60, "wrong call", 6.3), N(206, 60, "wrong call", 6.3),
            N(120, 134, "L : Y × Y → ℝ⁺ prices one prediction for one mango", 6.8)],
     cap="Left: the squared loss grows with the gap between the guessed and the true sweetness. Right: the 0-1 loss "
         "charges 1 for any wrong ripe/raw call and 0 for a right one.",
     core=[r"<strong>Loss:</strong> $L:\mathcal Y\times\mathcal Y\to\mathbb R^+$, the cost $L(h(x),y)$ of predicting $h(x)$ when the truth is $y$.",
           r"<strong>Squared error:</strong> $L(h(x),y)=\|h(x)-y\|_2^2$, the usual regression loss.",
           r"<strong>0-1 loss:</strong> $L=0$ if $h(x)=y$, else $1$; its expectation is the probability of a mistake."],
     math_=r"$$L(h(x),y)=\|h(x)-y\|_2^2,\qquad L_{01}(h(x),y)=\begin{cases}0&h(x)=y\\1&h(x)\ne y\end{cases}$$",
     conn="<strong>What a mistake costs.</strong> Guessing a mango's sweetness 2 units off is worse than 1 unit off, and the squared "
          "loss says four times worse. Calling a ripe mango raw is simply one mistake: the 0-1 loss.",
     trap="Using the 0-1 loss with gradient methods: it is flat almost everywhere, so its gradient is zero. "
          "That is why classifiers are trained with smooth surrogates (cross-entropy, hinge).",
     kind="DEFINITION",
     statement=stmt("Loss function.",
                    ["A loss is a map $L:\\mathcal Y\\times\\mathcal Y\\to\\mathbb R^+$; $L(h(x),y)$ is the cost of predicting $h(x)$ when the label is $y$.",
                     "Examples:",
                     ("squared error $L(h(x),y)=\\|h(x)-y\\|_2^2$ (regression);", 1),
                     ("0-1 loss $L(h(x),y)=0$ if $h(x)=y$ and $1$ otherwise (classification).", 1)],
                    "Week 3, Lecture 6"),
     hint="You guessed a mango's sweetness, or called it ripe. How do you put a number on how wrong you were?",
     bd=[r"<strong>$h(x)$ = your call.</strong> The sorter's output for a mango with measurements $x$.",
         r"<strong>$\|h(x)-y\|_2^2$ = big misses cost more.</strong> Doubling the error quadruples the cost.",
         r"<strong>$\mathbb 1(h(x)\ne y)$ = right or wrong.</strong> Every wrong ripe/raw call costs the same 1."])

# ---------- 3.02 risk and ERM ----------
hx = lambda t: 22 + t * 200
Rt = lambda t: 98 - 64 * math.exp(-((t - 0.45) / 0.3) ** 2)
Re = lambda t: Rt(t) + 9 * math.sin(t * 19) - 4
tstar = 0.45
temp = min((i / 400 for i in range(401)), key=Re)
card(2, cat="RISK", title="True Risk, Empirical Risk & ERM",
     parts=[axes(22, 112, 228, 14, "hypothesis h", "risk"),
            curve(lambda x: Rt((x - 22) / 200), 22, 222, 1.1),
            curve(lambda x: Re((x - 22) / 200), 22, 222, 0.8, "4 2"),
            N(212, 50, "R(h): orchard", 6.5, "end"), N(46, 40, "R̂(h): crate", 6.5),
            L(hx(tstar), 112, hx(tstar), Rt(tstar), 0.6, "2 2"), tick(hx(tstar), 112, "h*"),
            L(hx(temp), 112, hx(temp), Re(temp), 0.6, "2 2"), tick(hx(temp), 112, "ĥ*"),
            N(120, 130, "R̂(h) → R(h) for each h, yet ĥ* need not approach h*", 6.8)],
     cap="The true risk R(h) averages the loss over the whole orchard; the empirical risk R̂(h) averages it over the crate "
         "(dashed). ERM picks ĥ*, the minimiser of R̂, which can differ from the best rule h*.",
     core=[r"<strong>Risk:</strong> $R(h)=\mathbb E_{P_{XY}}L(h(X),Y)$; the best rule is $h^*=\arg\min_{h\in\mathcal H}R(h)$, not computable.",
           r"<strong>Empirical risk:</strong> $\hat R(h)=\frac1n\sum_iL(h(x_i),y_i)$, and ERM is $\hat h^*=\arg\min_{h\in\mathcal H}\hat R(h)$.",
           r"<strong>Central question:</strong> $\hat R(h)\to R(h)$ by the LLN, but when does $\hat h^*\to h^*$?"],
     math_=r"$$R(h)=\mathbb E_{P_{XY}}L(h(X),Y),\qquad \hat R(h)=\frac1n\sum_{i=1}^nL(h(x_i),y_i),\qquad \hat h^*=\arg\min_{h\in\mathcal H}\hat R(h)$$",
     conn="<strong>The orchard and the crate.</strong> A sorting rule's real cost is its average mistake over every mango the "
          "orchard will ever send. You only have one crate, so you pick the rule that does best on the crate.",
     trap="Believing the ERM winner is automatically the best rule: the LLN holds for each fixed $h$, but $\\hat h^*$ is chosen "
          "using the same crate, so it can fit the crate's quirks (overfitting).",
     kind="DEFINITION",
     statement=stmt("Risk and empirical risk minimisation.",
                    ["Let $D=\\{(x_i,y_i)\\}_{i=1}^n\\overset{\\text{iid}}{\\sim}P_{XY}$, $\\mathcal H$ a set of rules $h:\\mathcal X\\to\\mathcal Y$ and $L$ a loss.",
                     "The (true) risk is $R(h)=\\mathbb E_{P_{XY}}L(h(X),Y)$, minimised by $h^*$.",
                     "Since $P_{XY}$ is unknown, use the empirical risk",
                     ("$\\hat R(h)=\\frac1n\\sum_{i=1}^nL(h(x_i),y_i)$ and $\\hat h^*=\\arg\\min_{h\\in\\mathcal H}\\hat R(h)$ (ERM).", 1)],
                    "Week 3, Lecture 6"),
     hint="You can't test a sorting rule on every mango the orchard will ever send. What do you minimise instead?",
     bd=[r"<strong>$R(h)$ = cost over the orchard.</strong> The average loss over all future mangoes; it needs the unknown $P_{XY}$.",
         r"<strong>$\hat R(h)$ = cost over the crate.</strong> The average loss on the $n$ mangoes you have; computable.",
         r"<strong>$\arg\min_{h\in\mathcal H}$ = the chosen rule.</strong> The family $\mathcal H$ you search over decides how far $\hat h^*$ can stray."])

# ---------- 3.03 ERM = MLE (least squares) ----------
rnd = random.Random(7)
line = lambda x: 104 - (x - 30) * 0.38
pts = [(x, line(x) + rnd.gauss(0, 7)) for x in (40, 58, 74, 92, 108, 126, 144, 160, 178, 196)]
xb = 150
card(3, cat="EQUIVALENCE", title="ERM with Squared Loss = MLE with Gaussian Noise",
     parts=[axes(26, 116, 226, 14, "colour x", "sweetness y"),
            L(30, line(30), 220, line(220), 1.1), N(220, line(220) - 6, "hθ(x)", 6.8, "end"),
            "".join(L(x, y, x, line(x), 0.6, "2 1.5") + m(x, y, True, 2.3) for x, y in pts),
            P(f"M {xb} {line(xb) - 24} " + " ".join(f"L {xb + 16 * math.exp(-0.5 * (t / 8) ** 2):.1f} {line(xb) + t:.1f}" for t in range(-24, 25, 3)), "none", 0.8),
            N(xb, line(xb) - 32, "N(y; hθ(x), 1)", 6.5),
            N(58, 34, "residual yᵢ − hθ(xᵢ)", 6.5), L(58, 37, pts[1][0], pts[1][1] - 4, 0.5),
            N(120, 132, "min (1/n) Σ (yᵢ − hθ(xᵢ))²  =  max Σ log N(yᵢ; hθ(xᵢ), 1)", 6.8)],
     cap="Sweetness against colour with a fitted line hθ(x). Assuming y = hθ(x) + Gaussian noise, the likelihood of each "
         "mango is the bell N(y; hθ(x), 1), and maximising it is minimising the squared residuals.",
     core=[r"<strong>Model:</strong> $p_\theta(y\mid x)=\mathcal N(y;h_\theta(x),I)$, i.e. $y=h_\theta(x)+\epsilon$, $\epsilon\sim\mathcal N(0,I)$.",
           r"<strong>NLL:</strong> $-\frac1n\sum_i\log p_\theta(y_i\mid x_i)=\frac1{2n}\sum_i\|y_i-h_\theta(x_i)\|^2+\text{const}$.",
           r"<strong>So:</strong> MLE with Gaussian noise $=$ ERM with squared loss (least squares); divergence minimisation and ERM solve the same problem."],
     math_=r"$$\arg\max_\theta\sum_{i=1}^n\log\mathcal N\big(y_i;h_\theta(x_i),I\big)=\arg\min_\theta\frac1n\sum_{i=1}^n\|y_i-h_\theta(x_i)\|^2$$",
     conn="<strong>Sweetness from colour.</strong> Suppose a mango's sweetness is a smooth function of its colour plus random "
          "noise. The line that makes the crate's sweetness readings most likely is exactly the least-squares line.",
     trap="Forgetting the noise assumption: least squares is MLE only for Gaussian noise with fixed variance. Laplace noise "
          "would give absolute error instead, and a categorical model gives cross-entropy.",
     kind="PROPOSITION",
     statement=stmt("ERM with squared loss is MLE with Gaussian noise.",
                    ["Let $D=\\{(x_i,y_i)\\}\\overset{\\text{iid}}{\\sim}P_{XY}$ and model $p_\\theta(y\\mid x)=\\mathcal N(y;h_\\theta(x),I)$.",
                     "Then $-\\frac1n\\sum_i\\log p_\\theta(y_i\\mid x_i)=\\frac1{2n}\\sum_i\\|y_i-h_\\theta(x_i)\\|^2+\\text{const}$,",
                     "so the MLE is",
                     ("$\\theta^*=\\arg\\min_\\theta\\frac1n\\sum_i\\|y_i-h_\\theta(x_i)\\|^2$,", 1),
                     "which is ERM with the squared loss (least squares)."],
                    "Week 3, Lecture 5; Week 6, Lecture 11"),
     hint="You assume sweetness = a function of colour + bell-shaped noise. Which line makes the crate's readings most likely?",
     bd=[r"<strong>$\mathcal N(y;h_\theta(x),I)$ = sweetness scatters around the curve.</strong> The model says $y=h_\theta(x)+\epsilon$ with Gaussian $\epsilon$.",
         r"<strong>$\log\mathcal N=-\frac12\|y-h_\theta(x)\|^2+\text{const}$ = log turns the bell into a square.</strong> The exponent of the Gaussian is the squared residual.",
         r"<strong>$\arg\min\frac1n\sum\|y_i-h_\theta(x_i)\|^2$ = ERM.</strong> The same $\theta$ wins both contests."])

# ---------- 3.04 E[Y|X] is the optimal regressor ----------
mean = lambda x: 98 - 52 / (1 + math.exp(-(x - 120) / 22))
cols = [50, 85, 120, 155, 190]
cloud = ""
for x in cols:
    for k in range(-2, 3):
        cloud += m(x + (k % 2) * 3 - 1.5, mean(x) + k * 6.5, True, 2.1)
xc = 155
card(4, cat="THEOREM", title="The Best Regressor Under Squared Loss is E[Y | X]",
     parts=[axes(26, 118, 226, 14, "colour x", "sweetness y"),
            cloud, curve(mean, 30, 220, 1.1),
            N(34, 30, "h*(x) = E[Y | X = x]", 6.5, "start"), L(80, 34, 108, mean(108) - 3, 0.5),
            P(f"M {xc + 8} {mean(xc) - 20} " + " ".join(f"L {xc + 8 + 13 * math.exp(-0.5 * (t / 7) ** 2):.1f} {mean(xc) + t:.1f}" for t in range(-20, 21, 3)), "none", 0.7),
            N(xc + 26, mean(xc) + 26, "p(y | x)", 6.5, "start"),
            N(120, 138, "R(h) = E(h(X) − Y)² is smallest for h(x) = ∫ y p(y | x) dy", 6.8)],
     cap="At each colour the sweetness readings scatter (dots, with the spread p(y | x) drawn at one colour). The curve "
         "through their averages, E[Y | X = x], has the smallest expected squared error of any rule.",
     core=[r"<strong>Claim:</strong> under $L=\|h(x)-y\|^2$ the risk minimiser is $h^*(x)=\mathbb E[Y\mid X=x]=\int y\,p(y\mid x)\,dy$.",
           r"<strong>Why:</strong> $\mathbb E[(h(x)-Y)^2\mid x]=(h(x)-\mathbb E[Y\mid x])^2+\operatorname{Var}(Y\mid x)$, minimised pointwise.",
           r"<strong>Classification analogue:</strong> under 0-1 loss the minimiser is the Bayes classifier (topic 04)."],
     math_=r"$$h^*(x)=\arg\min_h\mathbb E\big[(h(X)-Y)^2\big]=\mathbb E[Y\mid X=x]=\int y\,p_{Y|X}(y\mid x)\,dy$$",
     conn="<strong>The fair sweetness guess.</strong> Mangoes of the same colour are not all equally sweet. If you must name one "
          "number for that colour and pay the squared error, name their average sweetness.",
     trap="Thinking the best regressor has zero risk: $\\operatorname{Var}(Y\\mid X)$ remains (the irreducible noise of topic 10). "
          "And the median, not the mean, is optimal for absolute loss.",
     kind="THEOREM",
     statement=stmt("Optimal regressor for squared loss.",
                    ["Let $(X,Y)\\sim P_{XY}$ with $\\mathbb E[Y^2]\\lt\\infty$ and $R(h)=\\mathbb E\\|h(X)-Y\\|^2$.",
                     "For every $x$, $\\mathbb E[(h(x)-Y)^2\\mid X=x]=(h(x)-\\mathbb E[Y\\mid X=x])^2+\\operatorname{Var}(Y\\mid X=x)$.",
                     "Hence $R$ is minimised over all measurable $h$ by",
                     ("$h^*(x)=\\mathbb E[Y\\mid X=x]=\\int y\\,p_{Y|X}(y\\mid x)\\,dy$.", 1)],
                    "Week 3, Lecture 6; Week 6, Lecture 12"),
     hint="Mangoes of one colour differ in sweetness. If you must guess one sweetness for that colour, which guess minimises the squared error?",
     bd=[r"<strong>$p_{Y|X}(y\mid x)$ = sweetness spread at one colour.</strong> The best rule must work with the whole spread, not one mango.",
         r"<strong>$(h(x)-\mathbb E[Y\mid x])^2$ = the part you control.</strong> It vanishes when you guess the conditional mean.",
         r"<strong>$\operatorname{Var}(Y\mid x)$ = the part you can't.</strong> Even the best guess pays this noise."])

# ---------- 3.05 cross-entropy loss = categorical NLL ----------
pr = [0.2, 0.7, 0.1]
nm = ["raw", "ripe", "overripe"]
bars = ""
for i, (p, n) in enumerate(zip(pr, nm)):
    x = 30 + i * 40
    bars += R(x, 108 - p * 84, 24, p * 84, G3 if n == "ripe" else G2, 0.8) + N(x + 12, 118, n, 6.5) + N(x + 12, 104 - p * 84, f"{p}", 6.5)
card(5, cat="EQUIVALENCE", title="Cross-Entropy Loss = Categorical Negative Log-Likelihood",
     parts=[L(24, 108, 150, 108, 0.9), bars, N(84, 18, "hθ(x) = softmax output", 6.8),
            N(196, 36, "true label: ripe", 6.5), N(196, 47, "y = (0, 1, 0)", 6.5),
            N(196, 66, "L = −Σₖ yᵏ log hθ(x)ᵏ", 6.5), N(196, 77, "= −log 0.7 ≈ 0.36", 6.5),
            N(196, 96, "only the true class's", 6.3), N(196, 105, "bar counts", 6.3),
            N(120, 132, "ERM with cross-entropy = MLE with p(y | x) = Πₖ (hθ(x)ᵏ)^yᵏ", 6.8)],
     cap="The sorter gives the chances 0.2, 0.7, 0.1 for raw, ripe and overripe. With the true label ripe, the cross-entropy "
         "loss is −log 0.7: the negative log-likelihood of a categorical model.",
     core=[r"<strong>Loss:</strong> $L_{CE}(h_\theta(x),y)=-\sum_ky^k\log h_\theta(x)^k$ with one-hot $y$ and $h_\theta(x)\in[0,1]^K$.",
           r"<strong>Model:</strong> $p_\theta(y\mid x)=\prod_k\big(h_\theta(x)^k\big)^{y^k}$, a categorical distribution with probabilities $h_\theta(x)$.",
           r"<strong>So:</strong> $-\log p_\theta(y\mid x)=L_{CE}$; choose $h$ and the loss, and ERM and MLE coincide."],
     math_=r"$$L_{CE}\big(h_\theta(x),y\big)=-\sum_{k=1}^Ky^k\log h_\theta(x)^k=-\log p_\theta(y\mid x),\quad p_\theta(y\mid x)=\prod_k\big(h_\theta(x)^k\big)^{y^k}$$",
     conn="<strong>Grading the sorter's confidence.</strong> If the sorter said 70% ripe and the mango was ripe, it pays −log 0.7. "
          "Had it said 1% ripe, it would pay −log 0.01 ≈ 4.6: confident mistakes are punished hard.",
     trap="Plugging the class index instead of the one-hot vector, or adding terms for the wrong classes: with one-hot $y$ only "
          "the true class's log-probability survives.",
     kind="PROPOSITION",
     statement=stmt("Cross-entropy loss is the categorical NLL.",
                    ["Let $y\\in\\{0,1\\}^K$ be one-hot and $h_\\theta(x)\\in[0,1]^K$ with $\\sum_kh_\\theta(x)^k=1$.",
                     "Model $p_\\theta(y\\mid x)=\\prod_{k=1}^K\\big(h_\\theta(x)^k\\big)^{y^k}$. Then",
                     ("$-\\log p_\\theta(y\\mid x)=-\\sum_ky^k\\log h_\\theta(x)^k=L_{CE}(h_\\theta(x),y)$,", 1),
                     "so ERM with the cross-entropy loss is MLE for this categorical model."],
                    "Week 6, Lecture 11"),
     hint="The sorter says 20% raw, 70% ripe, 10% overripe, and the mango is ripe. What should it pay, and which model makes that the log-likelihood?",
     bd=[r"<strong>$y^k$ = one-hot truth.</strong> It switches on only the true class's term.",
         r"<strong>$-\log h_\theta(x)^k$ = surprise at the truth.</strong> Small if the sorter gave the truth a high chance, huge if it was confidently wrong.",
         r"<strong>$\prod_k(h_\theta(x)^k)^{y^k}$ = the matching model.</strong> A categorical distribution whose NLL is exactly this loss."])

STORY = {
    60301: ("STORY 3 · STEP 1 · PRICING MISTAKES", "A <b>loss</b> prices one prediction: squared error for numbers, 0-1 for labels.",
            [[60206, "the probabilistic route so far"]], [[60302, "average it: risk"]]),
    60302: ("STORY 3 · STEP 2 · ERM", "The <b>risk</b> is the loss averaged over the orchard; <b>ERM</b> minimises its average over the crate.",
            [[60301, "losses"], [60104, "iid data"]], [[60303, "ERM meets MLE"], [61001, "when ERM generalises"]]),
    60303: ("STORY 3 · STEP 3 · TWO ROADS MEET", "With Gaussian noise, <b>least squares is maximum likelihood</b>: the risk view and the divergence view agree.",
            [[60302, "ERM"], [60203, "MLE"]], [[60304, "the best possible regressor"], [60901, "solving least squares"]]),
    60304: ("STORY 3 · STEP 4 · THE TARGET", "Under squared loss the best rule of all is the <b>conditional mean</b> $\\mathbb E[Y\\mid X]$.",
            [[60303, "squared loss"]], [[60305, "the classification version"], [61003, "what is left: noise"]]),
    60305: ("STORY 3 · STEP 5 · CLASSES", "For labels, <b>cross-entropy</b> is the NLL of a categorical model, so ERM and MLE agree again.",
            [[60304, "regression target"], [60205, "categorical MLE"]], [[60401, "the best classifier"], [60904, "softmax outputs"]]),
}
