"""PRNN topic 02: information, entropy, KL divergence and maximum likelihood (Week 3-4, Tutorials 7 and 10).
Mango stall: how surprising a mango is, how far a fitted weight curve is from the crate, and fitting it by MLE."""
import math
from prnn_lib import *

T2 = 2
CARDS = []
def card(k, **kw): CARDS.append(make(T2, k, **kw))


# ---------- 2.01 information and entropy ----------
px = lambda p: 26 + p * 196
py = lambda p: 112 - (-math.log(p)) * 22
card(1, cat="INFORMATION", title="Self-Information & Entropy",
     parts=[axes(26, 112, 228, 14, "ℙ(A)", "I(A) = −log ℙ(A)"),
            curve(lambda x: py((x - 26) / 196), px(0.022), px(1.0)),
            C(px(0.06), py(0.06), 2, "#000"), N(px(0.06) + 6, py(0.06) + 3, "a 600 g mango: ℙ = 0.06, big surprise", 6.5, "start"),
            C(px(0.8), py(0.8), 2, "#000"), N(px(0.8), py(0.8) - 7, "ripe in May: ℙ = 0.8", 6.5, "middle"),
            C(px(1.0), py(1.0), 2, "#fff"), N(px(1.0) - 5, 106, "I(Ω) = 0", 6.3, "end"),
            N(px(0.03) + 4, 26, "→ ∞ as ℙ → 0", 6.3, "start"),
            N(120, 134, "H(P) = E[−log p(X)] = the average surprise per mango", 6.8)],
     cap="The surprise I(A) = −log ℙ(A) is zero for a sure event, small for a common one (ripe in May) and large for a rare one "
         "(a 600 g mango). The entropy H(P) is the surprise averaged over the pile.",
     core=[r"<strong>Information:</strong> $I(A)=-\log\mathbb P(A)$: zero for $\Omega$, infinite for a null event, additive over independent events.",
           r"<strong>Entropy:</strong> $H(P)=\mathbb E_P[-\log p(X)]=-\sum_ip(x_i)\log p(x_i)$, the average information in $P$.",
           r"<strong>Bits:</strong> with $\log_2$, $I(A)$ is the number of bits needed to report that $A$ happened."],
     math_=r"$$I(A)=-\log\mathbb P(A),\qquad H(P)=\mathbb E_{P}\big[-\log p(X)\big]=-\sum_i p(x_i)\log p(x_i)$$",
     conn="<strong>News from the crate.</strong> \"This mango is ripe\" in May tells you little: you expected it. \"This one weighs "
          "600 g\" is real news. Entropy is how much news, on average, one mango from the pile carries.",
     trap="Writing $H(P)=-\\sum p\\log p$ with a plus sign, or forgetting that $-\\log$ is what makes independent information add: "
          "$-\\log(\\mathbb P(A)\\mathbb P(B))=I(A)+I(B)$.",
     kind="DEFINITION",
     statement=stmt("Self-information and entropy.",
                    ["For an event $A\\in\\mathcal F$, its information is $I(A)=-\\log\\mathbb P(A)$:",
                     ("$I(\\Omega)=0$, $I(\\emptyset)=\\infty$, and $I(A\\cap B)=I(A)+I(B)$ if $A,B$ are independent.", 1),
                     "For a discrete random variable $X\\sim P$ the entropy is the expected surprise",
                     ("$H(P)=\\mathbb E_P[-\\log p(X)]=-\\sum_ip(x_i)\\log p(x_i)$.", 1)],
                    "Week 3, Lecture 5"),
     hint="Which tells you more: hearing that a mango in May is ripe, or hearing that it weighs 600 grams? Why?",
     bd=[r"<strong>$-\log\mathbb P(A)$ = surprise.</strong> Likely news carries little information, rare news a lot; a sure event carries none.",
         r"<strong>$\log$ = adding up.</strong> For independent events the chances multiply, so their surprises add.",
         r"<strong>$\mathbb E_P[-\log p(X)]$ = average surprise.</strong> Weight each outcome's surprise by how often it happens."])

# ---------- 2.02 cross-entropy and KL divergence ----------
gx = lambda w: 20 + (w - 150) * 0.62
fp = bell(gx(240), 22, 62, 108)
fq = bell(gx(275), 26, 52, 108)
card(2, cat="DIVERGENCE", title="Cross-Entropy & KL Divergence",
     parts=[axes(16, 108, 150, 16, "weight"),
            curve(fp, 18, 148, 1.1), curve(fq, 30, 150, 0.9, "4 2"),
            N(40, 44, "P: true", 6.5), N(138, 52, "Q: model", 6.5),
            R(176, 62, 18, 46, G2, 0.8), R(204, 40, 18, 68, G3, 0.8),
            N(185, 118, "H(P)", 6.5), N(213, 118, "H(P,Q)", 6.5),
            L(176, 62, 230, 62, 0.6, "2 2"),
            P("M 226 40 L 230 40 L 230 62 L 226 62", "none", 0.8), N(232, 34, "KL ≥ 0", 6.5, "end"),
            N(120, 132, "KL(P‖Q) = H(P,Q) − H(P),  and KL(P‖Q) ≠ KL(Q‖P)", 6.8)],
     cap="P is the true weight curve and Q a guessed one. Coding mangoes from P with Q's code costs the cross-entropy "
         "H(P,Q), more than the entropy H(P); the extra cost is the KL divergence, never negative.",
     core=[r"<strong>Cross-entropy:</strong> $H(P,Q)=\mathbb E_P[-\log q(X)]$, the information $Q$ assigns to samples from $P$.",
           r"<strong>KL:</strong> $D_{KL}(P\|Q)=H(P,Q)-H(P)=\sum p\log\frac pq$ (an integral for densities).",
           r"<strong>Properties:</strong> $D_{KL}\ge0$, $=0$ iff $P=Q$; not symmetric, no triangle inequality, so not a metric."],
     math_=r"$$D_{KL}(P\|Q)=\mathbb E_P\Big[\log\frac{p(X)}{q(X)}\Big]=H(P,Q)-H(P)\ \ge 0$$",
     conn="<strong>Labelling with the wrong chart.</strong> If you price mangoes using last year's weight chart Q while this year's "
          "crop follows P, you are surprised more often than necessary. KL measures that wasted surprise.",
     trap="Swapping the arguments: $D_{KL}(P\\|Q)\\ne D_{KL}(Q\\|P)$ in general. In MLE the data distribution comes first, "
          "$D_{KL}(p_X\\|p_\\theta)$.",
     kind="THEOREM",
     statement=stmt("Cross-entropy and KL divergence.",
                    ["Let $P,Q$ be distributions on the same sample space with densities $p,q$.",
                     "The cross-entropy is $H(P,Q)=\\mathbb E_P[-\\log q(X)]$ and the KL divergence is",
                     ("$D_{KL}(P\\|Q)=H(P,Q)-H(P)=\\int p(x)\\log\\dfrac{p(x)}{q(x)}\\,dx$.", 1),
                     "Then $D_{KL}(P\\|Q)\\ge0$, with equality iff $P=Q$,",
                     ("and in general $D_{KL}(P\\|Q)\\ne D_{KL}(Q\\|P)$; so $D_{KL}$ is not a metric.", 1)],
                    "Week 3, Lecture 5"),
     hint="You use last year's weight chart to judge this year's mangoes. How do you measure how much the old chart costs you?",
     bd=[r"<strong>$H(P,Q)$ = surprise under the wrong chart.</strong> Samples come from $P$, but you judge them with $Q$.",
         r"<strong>$-H(P)$ = remove the unavoidable part.</strong> Even the right chart leaves $H(P)$ of surprise; KL keeps only the excess.",
         r"<strong>$\ge0$, $=0$ iff $P=Q$ = a divergence, not a distance.</strong> It is zero only for a perfect chart, but it is lopsided."])

# ---------- 2.03 MLE = minimum KL ----------
fth = bell(130, 34, 70, 108)
xs = [72, 98, 112, 126, 140, 150, 168, 190]
card(3, cat="ESTIMATION", title="Maximum Likelihood = Minimum KL",
     parts=[axes(18, 108, 228, 16, "weight"),
            curve(fth, 20, 226, 1.1), N(196, 50, "pθ, a candidate", 6.5),
            "".join(L(x, 108, x, fth(x), 0.7, "2 1.5") + C(x, 108, 1.6, "#000") for x in xs),
            N(70, 118, "xᵢ from the crate", 6.5, "middle"),
            N(86, 40, "height pθ(xᵢ)", 6.5, "end"), L(88, 42, 110, 62, 0.6),
            N(120, 130, "argmin KL(pₓ ‖ pθ) = argmax (1/n) Σ log pθ(xᵢ)", 6.8),
            N(120, 140, "the −∫ pₓ log pₓ part does not depend on θ", 6.3)],
     cap="Each crate weight xᵢ gets the height pθ(xᵢ) under a candidate curve. Making the average log-height as large as "
         "possible is the same as making KL(pₓ ‖ pθ) as small as possible.",
     core=[r"<strong>Split KL:</strong> $D_{KL}(p_X\|p_\theta)=\int p_X\log p_X-\int p_X\log p_\theta$; the first term is free of $\theta$.",
           r"<strong>LLN:</strong> $\mathbb E_{p_X}[\log p_\theta(X)]\approx\frac1n\sum_i\log p_\theta(x_i)$ for iid $x_i$.",
           r"<strong>MLE:</strong> $\theta^*=\arg\max_\theta\sum_i\log p_\theta(x_i)=\arg\min_\theta$ NLL; same as maximising $\prod_ip_\theta(x_i)$."],
     math_=r"$$\theta^*=\arg\min_\theta D_{KL}(p_X\|p_\theta)=\arg\max_\theta\,\mathbb E_{p_X}\log p_\theta(X)\approx\arg\max_\theta\frac1n\sum_{i=1}^n\log p_\theta(x_i)$$",
     conn="<strong>The curve that expected this crate.</strong> Try a weight curve, look up how plausible it found each mango you "
          "actually weighed, and add the logs. The curve that found your crate most plausible is the MLE.",
     trap="Writing $\\arg\\min_\\theta D_{KL}(p_\\theta\\|p_X)$: that reversed KL cannot be estimated from samples of $p_X$. "
          "The minus sign matters too: minimise the negative log-likelihood.",
     kind="THEOREM",
     statement=stmt("Maximum likelihood is minimum KL.",
                    ["Let $x_1,\\dots,x_n\\overset{\\text{iid}}{\\sim}p_X$ and let $\\{p_\\theta\\}$ be a model.",
                     "Since $D_{KL}(p_X\\|p_\\theta)=-H(p_X)-\\mathbb E_{p_X}[\\log p_\\theta(X)]$ and $H(p_X)$ does not depend on $\\theta$,",
                     ("$\\arg\\min_\\theta D_{KL}(p_X\\|p_\\theta)=\\arg\\max_\\theta\\mathbb E_{p_X}[\\log p_\\theta(X)]$.", 1),
                     "By the law of large numbers the expectation is estimated by the sample mean, giving",
                     ("$\\theta_{ML}=\\arg\\max_\\theta\\sum_{i=1}^n\\log p_\\theta(x_i)=\\arg\\max_\\theta\\prod_{i=1}^np_\\theta(x_i)$.", 1)],
                    "Week 3, Lecture 5; Week 4, Lecture 7"),
     hint="Among all bell curves you could draw over the crate's weights, which one 'expected' your crate the most?",
     bd=[r"<strong>$D_{KL}(p_X\|p_\theta)$ = misfit to the truth.</strong> We cannot compute it, because $p_X$ is unknown.",
         r"<strong>$\mathbb E_{p_X}\log p_\theta(X)$ = the only part that moves.</strong> The entropy of the truth is a constant and drops out.",
         r"<strong>$\frac1n\sum_i\log p_\theta(x_i)$ = the crate's estimate.</strong> The law of large numbers lets the crate stand in for the truth."])

# ---------- 2.04 Gaussian MLE ----------
import random
rnd = random.Random(4)
pts = []
for _ in range(16):
    u, v = rnd.gauss(0, 1), rnd.gauss(0, 1)
    pts.append((120 + 34 * u + 6 * v, 70 - 16 * u * 0.6 + 12 * v))
card(4, cat="ESTIMATION", title="MLE of a Gaussian: Sample Mean & Covariance",
     parts=[axes(24, 120, 226, 12, "colour", "firmness"),
            "".join(m(x, y, True, 2.3) for x, y in pts),
            E(120, 70, 62, 26, -18, "none", 0.9, "4 2"),
            L(114, 70, 126, 70, 1), L(120, 64, 120, 76, 1),
            N(134, 66, "μ̂", 7.5, "start"),
            N(196, 30, "Σ̂ sets the tilted spread", 6.5, "middle"),
            N(120, 131, "μ̂ = (1/n) Σ xᵢ    Σ̂ = (1/n) Σ (xᵢ − μ̂)(xᵢ − μ̂)ᵀ", 6.8),
            N(120, 141, "1-D: σ̂² = (1/n) Σ (xᵢ − μ̂)²   (divide by n, not n − 1)", 6.3)],
     cap="Ripe mangoes plotted by colour and firmness. The MLE of a Gaussian puts its centre μ̂ at the sample mean and its "
         "spread Σ̂ at the average outer product of the deviations (dashed ellipse).",
     core=[r"<strong>1-D:</strong> $\ell=-n\ln\sigma-\frac n2\ln2\pi-\sum_j\frac{(x_j-\mu)^2}{2\sigma^2}$ gives $\hat\mu=\bar x$, $\hat\sigma^2=\frac1n\sum(x_j-\hat\mu)^2$.",
           r"<strong>$d$-dim:</strong> $\nabla_\mu\ell=\sum_j\Sigma^{-1}(x_j-\mu)=0$ gives $\hat\mu=\frac1n\sum_jx_j$.",
           r"<strong>Covariance:</strong> with $\Lambda=\Sigma^{-1}$, $\partial_A\ln|A|=A^{-T}$ and $\partial_Az^TAz=zz^T$ give $\hat\Sigma=\frac1n\sum_j(x_j-\hat\mu)(x_j-\hat\mu)^T$."],
     math_=r"$$\hat\mu=\frac1n\sum_{j=1}^nx_j,\qquad \hat\Sigma=\frac1n\sum_{j=1}^n(x_j-\hat\mu)(x_j-\hat\mu)^T$$",
     conn="<strong>The typical ripe mango.</strong> Average the colour and firmness of every ripe mango in the crate: that is μ̂. "
          "How colour and firmness wander around it together, averaged over the crate, is Σ̂.",
     trap="Dividing by $n-1$: that is the unbiased estimator, not the MLE. And the derivative is taken with respect to "
          "$\\Lambda=\\Sigma^{-1}$ (or $\\Sigma$) using $\\partial\\ln|A|/\\partial A=(A^{-1})^T$, not entry by entry.",
     kind="PROPOSITION",
     statement=stmt("MLE of a Gaussian.",
                    ["Let $x_1,\\dots,x_n\\overset{\\text{iid}}{\\sim}\\mathcal N(\\mu,\\Sigma)$ in $\\mathbb R^d$. The log-likelihood is",
                     ("$\\ell(\\mu,\\Sigma)=-\\frac{nd}2\\ln2\\pi-\\frac n2\\ln|\\Sigma|-\\frac12\\sum_j(x_j-\\mu)^T\\Sigma^{-1}(x_j-\\mu)$.", 1),
                     "Setting the gradients to zero gives",
                     ("$\\hat\\mu=\\frac1n\\sum_jx_j$ and $\\hat\\Sigma=\\frac1n\\sum_j(x_j-\\hat\\mu)(x_j-\\hat\\mu)^T$.", 1),
                     "For $d=1$: $\\hat\\sigma^2=\\frac1n\\sum_j(x_j-\\hat\\mu)^2$."],
                    "Week 4, Lecture 7; Tutorial 7"),
     hint="You want the bell shape that best fits the ripe mangoes in the crate. Where do you put its centre, and how wide do you make it?",
     bd=[r"<strong>$\hat\mu=\frac1n\sum_jx_j$ = the average mango.</strong> The gradient $\sum_j\Sigma^{-1}(x_j-\mu)$ vanishes only at the sample mean.",
         r"<strong>$(x_j-\hat\mu)(x_j-\hat\mu)^T$ = how one mango deviates.</strong> Its diagonal is squared deviations, its off-diagonal the colour-firmness link.",
         r"<strong>$\frac1n$ = maximum likelihood.</strong> The MLE divides by $n$; it slightly underestimates the spread for small crates."])

# ---------- 2.05 categorical MLE ----------
cnt = [3, 5, 2]
names = ["small", "medium", "large"]
bars = ""
for i, (cn, nm) in enumerate(zip(cnt, names)):
    x = 34 + i * 42
    bars += R(x, 108 - cn * 14, 26, cn * 14, G2, 0.8) + N(x + 13, 118, nm, 6.5) + N(x + 13, 104 - cn * 14, f"{cn}/10", 6.5)
card(5, cat="ESTIMATION", title="MLE of a Categorical Distribution",
     parts=[L(26, 108, 160, 108, 0.9), bars,
            N(86, 22, "grades of 10 mangoes", 6.8),
            N(198, 40, "one-hot zᵢ:", 6.5), N(198, 52, "small → (1, 0, 0)", 6.3), N(198, 62, "medium → (0, 1, 0)", 6.3),
            N(198, 72, "large → (0, 0, 1)", 6.3),
            N(198, 92, "p̂ⱼ = nⱼ / n", 7), N(198, 103, "= (0.3, 0.5, 0.2)", 6.5),
            N(120, 132, "max Σᵢ Σⱼ zᵢʲ log pⱼ  subject to Σⱼ pⱼ = 1  ⇒  λ = n", 6.8)],
     cap="Ten mangoes graded small, medium or large. Writing each grade as a one-hot vector zᵢ and maximising the likelihood with "
         "the constraint Σⱼ pⱼ = 1 gives the plain frequencies p̂ⱼ = nⱼ / n.",
     core=[r"<strong>One-hot:</strong> $v\in\{a_1,\dots,a_m\}$ becomes $z\in\{0,1\}^m$ with $z^j=1$ iff $v=a_j$; then $p_\theta(v)=\prod_jp_j^{z^j}$.",
           r"<strong>Constrained MLE:</strong> maximise $\sum_i\sum_jz_i^j\log p_j$ subject to $\sum_jp_j=1$, $0\le p_j\le1$.",
           r"<strong>Lagrange:</strong> $\sum_iz_i^j/p_j=\lambda$ and $\sum_jp_j=1$ give $\lambda=n$ and $p_j^*=\frac1n\sum_iz_i^j$."],
     math_=r"$$\max_{p}\sum_{i=1}^n\sum_{j=1}^mz_i^j\log p_j\ \ \text{s.t.}\ \sum_jp_j=1\quad\Longrightarrow\quad p_j^*=\frac1n\sum_{i=1}^nz_i^j=\frac{n_j}n$$",
     conn="<strong>Grading the crate.</strong> Out of ten mangoes, three are small, five medium and two large. The most likely "
          "grade probabilities are just 0.3, 0.5 and 0.2: the crate's own frequencies.",
     trap="Dropping the constraint $\\sum_jp_j=1$: without it the log-likelihood grows without bound by sending every $p_j\\to1$. "
          "The multiplier $\\lambda$ is what turns counts into frequencies.",
     kind="PROPOSITION",
     statement=stmt("MLE of a categorical distribution.",
                    ["Let $v\\in\\{a_1,\\dots,a_m\\}$ with $\\mathbb P(v=a_j)=p_j$, written one-hot as $z\\in\\{0,1\\}^m$, so $p(z)=\\prod_jp_j^{z^j}$.",
                     "Given iid $z_1,\\dots,z_n$, maximise $\\sum_i\\sum_jz_i^j\\log p_j$ subject to $\\sum_jp_j=1$.",
                     "The Lagrangian $\\sum_i\\sum_jz_i^j\\log p_j+\\lambda(1-\\sum_jp_j)$ gives $p_j=\\frac1\\lambda\\sum_iz_i^j$,",
                     ("and the constraint gives $\\lambda=n$, so $p_j^*=\\frac1n\\sum_iz_i^j=\\frac{n_j}n$.", 1)],
                    "Week 4, Lecture 7; Tutorial 7"),
     hint="Three of ten mangoes are small, five medium, two large. What grade probabilities make this crate most likely, and why?",
     bd=[r"<strong>$z_i^j$ = one-hot grade.</strong> It is 1 only for mango $i$'s own grade, so $\prod_jp_j^{z_i^j}$ picks out that grade's chance.",
         r"<strong>$\lambda(1-\sum_jp_j)$ = the grades must share 1.</strong> The multiplier keeps the probabilities a distribution.",
         r"<strong>$\frac{n_j}n$ = the crate's frequency.</strong> Summing $p_j=n_j/\lambda$ over $j$ forces $\lambda=n$."])

# ---------- 2.06 worked: uniform [0, theta] ----------
tx = lambda t: 26 + t * 48
Lf = lambda t: 110 - 82 * (2.2 / t) ** 3
card(6, cat="WORKED EXAMPLE", title="Worked: MLE of Uniform[0, θ] Sits on the Boundary",
     parts=[axes(26, 110, 228, 14, "θ (days)", "L(θ)"),
            L(tx(0.1), 110, tx(2.2), 110, 1.1),
            L(tx(2.2), 110, tx(2.2), Lf(2.2), 0.7, "2 2"),
            curve(lambda x: Lf((x - 26) / 48), tx(2.2), tx(4.1), 1.1),
            C(tx(2.2), Lf(2.2), 2.2, "#000"),
            N(tx(2.2) + 6, Lf(2.2) + 2, "max at θ = max xᵢ = 2.2", 6.5, "start"),
            N(tx(1.1), 102, "L = 0: a sample exceeds θ", 6.3),
            tick(tx(0.5), 110, "0.5"), tick(tx(1.75), 110, "1.75"), tick(tx(2.2), 110, "2.2"),
            N(tx(3.6), 92, "L = θ⁻³", 6.5),
            N(120, 130, "L(10) = 10⁻³,  L(1.9) = 0,  θ̂ = max{xᵢ}", 6.8),
            N(120, 140, "dℓ/dθ = −n/θ < 0: no zero, so the max is at the edge", 6.3)],
     cap="Days a raw mango takes to ripen, uniform on [0, θ], with samples 0.5, 1.75 and 2.2. The likelihood is θ⁻³ for "
         "θ ≥ 2.2 and 0 below, so it peaks at the boundary θ̂ = 2.2.",
     core=[r"<strong>Likelihood:</strong> $L(\theta)=\prod_i\frac1\theta\mathbb 1(0\le x_i\le\theta)=\theta^{-n}$ if $\theta\ge\max_ix_i$, else $0$.",
           r"<strong>Values:</strong> for $x=(1.75,0.5,2.2)$: $L(10)=10^{-3}$, $L(1.9)=0$.",
           r"<strong>MLE:</strong> $\theta^{-n}$ decreases in $\theta$, so $\hat\theta=\max_ix_i=2.2$, at the edge of the allowed set."],
     math_=r"$$L(\theta)=\theta^{-n}\,\mathbb 1\big(\theta\ge\max_ix_i\big),\qquad \hat\theta_{ML}=\max_ix_i$$",
     conn="<strong>How long until ripe?</strong> Three raw mangoes ripened after 0.5, 1.75 and 2.2 days. Any guess θ below 2.2 "
          "is impossible, and every guess above it spreads the chance thinner. So the best guess is 2.2 days.",
     trap="Setting $d\\ell/d\\theta=0$: here $d\\ell/d\\theta=-n/\\theta\\lt0$ never vanishes. The maximum sits on the boundary "
          "$\\theta=\\max_ix_i$; and $L(\\theta)=0$, not small, for $\\theta\\lt\\max_ix_i$.",
     kind="WORKED EXAMPLE",
     statement=stmt("MLE of $\\mathrm{Uniform}[0,\\theta]$.",
                    ["Let $x_1,\\dots,x_n\\overset{\\text{iid}}{\\sim}\\mathrm U[0,\\theta]$, $\\theta\\gt0$, with data $1.75,\\,0.5,\\,2.2$.",
                     "The likelihood is $L(\\theta)=\\theta^{-n}\\prod_i\\mathbb 1(0\\le x_i\\le\\theta)$, so",
                     ("$L(\\theta)=\\theta^{-3}$ for $\\theta\\ge2.2$ and $0$ otherwise; $L(10)=10^{-3}$, $L(1.9)=0$.", 1),
                     "Since $\\theta^{-n}$ decreases on $[\\max_ix_i,\\infty)$,",
                     ("$\\hat\\theta_{ML}=\\max_ix_i=2.2$.", 1)],
                    "Tutorial 10, Problem 2"),
     hint="Three raw mangoes ripened after 0.5, 1.75 and 2.2 days, uniformly on [0, θ]. Why can't θ be 1.9, and why not 10?",
     bd=[r"<strong>$\mathbb 1(\theta\ge\max_ix_i)$ = every mango must fit.</strong> One sample beyond $\theta$ makes the whole likelihood zero.",
         r"<strong>$\theta^{-n}$ = thinner spread, higher density.</strong> Each sample has density $1/\theta$, so a smaller $\theta$ is better while allowed.",
         r"<strong>$\max_ix_i$ = the edge.</strong> The best allowed $\theta$ is the smallest one, the largest sample."])

STORY = {
    60201: ("STORY 2 · STEP 1 · SURPRISE", "Rare news is big news: <b>information</b> is $-\\log$ of a chance, and <b>entropy</b> its average.",
            [[60102, "chances of events"]], [[60202, "surprise under the wrong model"]]),
    60202: ("STORY 2 · STEP 2 · THE WRONG CHART", "Judging $P$ with $Q$ costs <b>cross-entropy</b>; the excess over $H(P)$ is the <b>KL divergence</b>.",
            [[60201, "entropy"], [60105, "the recipe needs a divergence"]], [[60203, "minimise it: MLE"], [60603, "KL closes the ELBO gap"]]),
    60203: ("STORY 2 · STEP 3 · MLE", "Minimising $D_{KL}(p_X\\|p_\\theta)$ is <b>maximising the average log-likelihood</b> of the crate.",
            [[60202, "the KL divergence"], [60105, "step 3 of the recipe"]], [[60204, "Gaussian case"], [60303, "MLE equals ERM"]]),
    60204: ("STORY 2 · STEP 4 · GAUSSIAN", "For a Gaussian the MLE is the <b>sample mean</b> and the <b>average outer product</b> of the deviations.",
            [[60203, "MLE"]], [[60205, "discrete case"], [60405, "Gaussian class densities in a classifier"]]),
    60205: ("STORY 2 · STEP 5 · COUNTING", "For a categorical variable the MLE, with a <b>Lagrange multiplier</b>, is the plain <b>frequency</b>.",
            [[60204, "continuous MLE"]], [[60206, "when calculus fails"], [60606, "the same counting inside EM"]]),
    60206: ("STORY 2 · STEP 6 · ON THE EDGE", "When the support depends on $\\theta$ the likelihood has no zero derivative: the MLE sits on the <b>boundary</b>.",
            [[60205, "MLE by calculus"]], [[60701, "small samples need priors"], [60301, "from densities to losses"]]),
}
