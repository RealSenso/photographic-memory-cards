"""PRNN topic 06: mixtures, latent variables and EM (Week 4 L8, Week 5 L9, Tutorial 8).
Mango stall: a crate mixes two varieties (Alphonso, Totapuri) whose labels are lost; the variety is the hidden z."""
import math, random
from prnn_lib import *

T6 = 6
CARDS = []
def card(k, **kw): CARDS.append(make(T6, k, **kw))


# ---------- 6.01 mixtures and GMMs ----------
k1, k2 = bell(80, 18, 54, 110), bell(160, 24, 30, 110)
mix = lambda x: 110 - ((110 - k1(x)) + (110 - k2(x)))
card(1, cat="MODEL", title="Mixture Densities and the Gaussian Mixture Model",
     parts=[axes(26, 110, 226, 14, "weight (g)", "p(x)"),
            curve(k1, 30, 222, 0.8, "4 2"), curve(k2, 30, 222, 0.8, "4 2"), curve(mix, 30, 222, 1.1),
            N(80, 38, "Alphonso", 6.5), N(80, 48, "α₁ N(μ₁, σ₁²)", 6.5),
            N(172, 60, "Totapuri", 6.5), N(172, 70, "α₂ N(μ₂, σ₂²)", 6.5),
            N(120, 127, "p(x) = α₁ N(x; μ₁, σ₁²) + α₂ N(x; μ₂, σ₂²),   α₁ + α₂ = 1", 6.6),
            N(120, 139, "log-likelihood Σᵢ log Σⱼ αⱼ N(xᵢ; μⱼ, σⱼ²): no closed form", 6.4)],
     cap="Mango weights from a crate that mixes two varieties. Each variety is one bell (dashed), weighted by its share α; "
         "the crate's density (solid) is their sum and has two bumps that no single Gaussian could fit.",
     core=[r"<strong>Mixture:</strong> $p_\theta(x)=\sum_{j=1}^m\alpha_j\,p_{\theta_j}(x)$ with $\alpha_j\in[0,1]$, $\sum_j\alpha_j=1$; it can be multimodal.",
           r"<strong>GMM:</strong> $p_{\theta_j}=\mathcal N(\mu_j,\Sigma_j)$, $\theta=\{\alpha_j,\mu_j,\Sigma_j\}$; GMMs approximate any continuous density.",
           r"<strong>MLE:</strong> $\max_\theta\sum_i\log\sum_j\alpha_j\mathcal N(x_i;\mu_j,\Sigma_j)$: a log of a sum, so no closed form; solve iteratively (EM)."],
     math_=r"$$p_\theta(x)=\sum_{j=1}^m\alpha_j\,\mathcal N(x;\mu_j,\Sigma_j),\qquad \ell(\theta)=\sum_{i=1}^n\log\sum_{j=1}^m\alpha_j\,\mathcal N(x_i;\mu_j,\Sigma_j)$$",
     conn="<strong>Two varieties in one crate.</strong> Alphonso mangoes are lighter, Totapuri heavier, and the crate is a mix. "
          "Its weight histogram has two humps: one bell per variety, weighted by how many of each you got.",
     trap="Setting the gradient of the GMM log-likelihood to zero and expecting a formula as for one Gaussian: the "
          "log of a sum couples all components, so the equations have no closed-form solution.",
     kind="DEFINITION",
     statement=stmt("Mixture density; Gaussian mixture model.",
                    ["A mixture density is $p_\\theta(x)=\\sum_{j=1}^m\\alpha_jp_{\\theta_j}(x)$, $\\alpha_j\\in[0,1]$, $\\sum_j\\alpha_j=1$.",
                     "A GMM takes $p_{\\theta_j}=\\mathcal N(\\mu_j,\\Sigma_j)$, so $\\theta=\\{\\alpha_j,\\mu_j,\\Sigma_j\\}_{j=1}^m$.",
                     "Its MLE maximises $\\ell(\\theta)=\\sum_i\\log\\sum_j\\alpha_j\\mathcal N(x_i;\\mu_j,\\Sigma_j)$,",
                     ("which has no closed form; it is solved iteratively.", 1)],
                    "Week 4, Lecture 8"),
     hint="A crate mixes two varieties of different typical weight. What does the weight histogram look like, and what fits it?",
     bd=[r"<strong>$\alpha_j$ = share of variety $j$.</strong> The mixing weights, non-negative and summing to one.",
         r"<strong>$\mathcal N(x;\mu_j,\Sigma_j)$ = one variety's bell.</strong> Its own mean weight and spread.",
         r"<strong>$\log\sum_j$ = the obstacle.</strong> The log cannot pass inside the sum, so no closed form."])

# ---------- 6.02 latent variable models ----------
card(2, cat="MODEL", title="Latent Variable Models: the Hidden Variety",
     parts=[C(50, 40, 14, "#ffffff", 1.0, "3 2"), N(50, 43, "z", 8),
            C(50, 104, 14, RIPE, 1.0), N(50, 107, "x", 8),
            A(50, 55, 50, 88, 1.0), N(56, 74, "p(x | z)", 6.5, "start"),
            N(80, 36, "z: variety (Alphonso / Totapuri)", 6.3, "start"),
            N(80, 47, "hidden; p(z = j) = αⱼ", 6.3, "start"),
            N(80, 100, "x: weight and colour, observed", 6.3, "start"),
            N(80, 111, "p(x | z = j) = N(x; μⱼ, Σⱼ)", 6.3, "start"),
            N(170, 74, "p(x) = Σ p(z) p(x | z)  (sum over z)", 6.5),
            N(120, 134, "posterior p(z | x) = p(z) p(x | z) / p(x): which variety?", 6.6)],
     cap="The variety z (dashed: never seen) generates the measurements x (shaded: seen). Summing z out gives the mixture "
         "p(x); turning it round with Bayes gives p(z | x), the chance that a given mango is an Alphonso.",
     core=[r"<strong>Latent variable:</strong> an unobserved $z$ (often $z\in\mathbb R^k$, $k\ll d$) correlated with the observed $x$.",
           r"<strong>Marginal:</strong> $p_\theta(x)=\sum_zp_\theta(x,z)$ (or $\int$); the model is specified through $p(z)$ and $p(x\mid z)$.",
           r"<strong>GMM as one:</strong> $z\sim\text{Discrete}\{\alpha_1,\dots,\alpha_m\}$, $p(x\mid z=j)=\mathcal N(x;\mu_j,\Sigma_j)$; $p(z\mid x)$ is the posterior."],
     math_=r"$$p_\theta(x)=\sum_zp_\theta(z)\,p_\theta(x\mid z),\qquad p_\theta(z\mid x)=\frac{p_\theta(z)\,p_\theta(x\mid z)}{p_\theta(x)}$$",
     conn="<strong>Tags lost in transit.</strong> Every mango came from one of two trees, but the labels fell off. The "
          "variety is still there, shaping the weight; you just never see it, so you sum over the possibilities.",
     trap="Treating $z$ as a parameter to fit: $z$ is a random variable with its own distribution, one per data point, "
          "and it is summed (or integrated) out, not optimised.",
     kind="DEFINITION",
     statement=stmt("Latent variable model.",
                    ["Let $x$ be observed and $z$ unobserved, with joint $p_\\theta(x,z)=p_\\theta(z)\\,p_\\theta(x\\mid z)$.",
                     "The model density of $x$ is $p_\\theta(x)=\\sum_zp_\\theta(x,z)$ (or $\\int p_\\theta(x,z)\\,dz$).",
                     "A GMM is the case $z\\sim\\text{Discrete}\\{\\alpha_j\\}$, $p(x\\mid z=j)=\\mathcal N(x;\\mu_j,\\Sigma_j)$."],
                    "Week 4, Lecture 8; Week 5, Lecture 9"),
     hint="Each mango's variety tag fell off. How do you still write the chance of its weight?",
     bd=[r"<strong>$p_\theta(z)$ = how varieties are drawn.</strong> For a GMM, $p(z=j)=\alpha_j$.",
         r"<strong>$p_\theta(x\mid z)$ = what each variety looks like.</strong> One Gaussian per variety.",
         r"<strong>$\sum_z$ = average out the unknown.</strong> Gives $p_\theta(x)$, the mixture."])

# ---------- 6.03 ELBO by Jensen ----------
jx = lambda u: 30 + u * 30
jy = lambda u: 92 - 28 * math.log(u)
u1, u2 = 0.5, 6.0
um = (u1 + u2) / 2
ch = lambda u: jy(u1) + (jy(u2) - jy(u1)) * (u - u1) / (u2 - u1)
card(3, cat="BOUND", title="The Evidence Lower Bound (ELBO) via Jensen",
     parts=[axes(26, 112, 226, 14, "u = p(x, z) / q(z)", "log u"),
            curve(lambda x: jy((x - 30) / 30), jx(0.5), jx(6.4), 1.1),
            L(jx(u1), jy(u1), jx(u2), jy(u2), 0.8, "4 2"),
            C(jx(u1), jy(u1), 1.8, "#fff"), C(jx(u2), jy(u2), 1.8, "#fff"),
            C(jx(um), jy(um), 2, "#000"), C(jx(um), ch(um), 2, "#000"),
            L(jx(um), jy(um), jx(um), ch(um), 0.8),
            N(jx(um) - 6, 50, "log E[p/q] = log p(x)", 6.4, "end"),
            N(jx(um) + 6, 86, "E[log p/q] = F(q, θ)", 6.4, "start"),
            N(jx(um) - 4, 71, "KL", 6.4, "end"),
            N(120, 131, "log p(x) = log Σ q(z) p(x, z)/q(z)  ≥  Σ q(z) log p(x, z)/q(z)", 6.5),
            N(120, 142, "gap: log p(x) − F(q, θ) = KL(q ‖ pθ(z | x)) ≥ 0", 6.5)],
     cap="Log is concave, so the log of an average (on the curve) sits above the average of the logs (on the chord); "
         "averages are under any distribution q on the varieties. The lower one is the ELBO F; the gap is a KL divergence.",
     core=[r"<strong>Rewrite:</strong> $\ell(\theta)=\log p_\theta(x)=\log\sum_zq(z)\frac{p_\theta(x,z)}{q(z)}=\log\mathbb E_q\big[\frac{p_\theta(x,z)}{q(z)}\big]$ for any $q$.",
           r"<strong>Jensen:</strong> $\log$ is concave, so $\ell(\theta)\ge\mathbb E_q\big[\log\frac{p_\theta(x,z)}{q(z)}\big]=F_\theta(q)$, the ELBO.",
           r"<strong>Gap:</strong> $\ell(\theta)-F_\theta(q)=D_{KL}\big(q(z)\,\|\,p_\theta(z\mid x)\big)\ge0$, zero iff $q(z)=p_\theta(z\mid x)$."],
     math_=r"$$\log p_\theta(x)=\underbrace{\mathbb E_{q}\Big[\log\frac{p_\theta(x,z)}{q(z)}\Big]}_{F_\theta(q)}+D_{KL}\big(q(z)\,\|\,p_\theta(z\mid x)\big)$$",
     conn="<strong>A guess at the varieties.</strong> Any guess q of which mango is which gives a lower bound on how well "
          "the model explains the crate. The bound is exact when the guess equals the true posterior.",
     trap="Forgetting when the bound is tight: equality needs $q(z)=p_\\theta(z\\mid x)$ exactly, which makes $p/q$ "
          "constant in $z$; any other $q$ leaves a strictly positive KL gap.",
     kind="PROPOSITION",
     statement=stmt("Evidence lower bound.",
                    ["For any distribution $q(z)$ with $q\\gt0$ where $p_\\theta(x,z)\\gt0$,",
                     ("$\\ell(\\theta)=\\log p_\\theta(x)\\ge F_\\theta(q)=\\mathbb E_q\\big[\\log\\frac{p_\\theta(x,z)}{q(z)}\\big]$ (Jensen).", 1),
                     "Moreover $\\ell(\\theta)-F_\\theta(q)=D_{KL}\\big(q(z)\\,\\|\\,p_\\theta(z\\mid x)\\big)$,",
                     ("so the bound is tight iff $q(z)=p_\\theta(z\\mid x)$.", 1)],
                    "Week 4, Lecture 8"),
     hint="Multiply and divide by any guess q(z) inside the log. Which inequality moves the log inside the expectation?",
     bd=[r"<strong>$q(z)$ = a guess at the varieties.</strong> Any distribution over the hidden labels.",
         r"<strong>$\log\mathbb E\ge\mathbb E\log$ = Jensen.</strong> Concavity of log gives the lower bound $F_\theta(q)$.",
         r"<strong>$D_{KL}(q\,\|\,p_\theta(z\mid x))$ = the gap.</strong> Close it by setting $q$ to the posterior."])

# ---------- 6.04 the EM algorithm ----------
card(4, cat="ALGORITHM", title="The Expectation–Maximisation (EM) Algorithm",
     parts=[box(12, 48, 56, 28, "init θ¹", 6.8, G1, "(μ, Σ, α)"),
            box(92, 14, 138, 30, "E: qᵗ⁺¹(z) = pθᵗ(z | x)", 6.8, G2, "soft-label each mango's variety"),
            box(92, 76, 138, 30, "M: θᵗ⁺¹ = argmaxθ F(qᵗ⁺¹, θ)", 6.8, G2, "refit each variety's μ, Σ, α"),
            A(68, 56, 90, 34, 0.9),
            A(200, 45, 200, 74, 0.9), A(124, 75, 124, 46, 0.9),
            N(206, 63, "fix q", 6.3, "start"), N(118, 63, "t ← t + 1", 6.3, "end"),
            N(120, 124, "stop when ℓ(θᵗ⁺¹) − ℓ(θᵗ) < ε", 6.8),
            N(120, 137, "ℓ never decreases, but EM may stop at a local maximum", 6.4)],
     cap="EM alternates two easy steps. E: with the current weights fixed, work out each mango's chances of being "
         "each variety. M: with those chances fixed, refit each variety's bell. Repeat until the likelihood stops rising.",
     core=[r"<strong>E-step:</strong> $q^{t+1}(z)=p_{\theta^t}(z\mid x)$, which makes the ELBO tight at $\theta^t$.",
           r"<strong>M-step:</strong> $\theta^{t+1}=\arg\max_\theta F_\theta(q^{t+1})=\arg\max_\theta\mathbb E_{q^{t+1}}\big[\log p_\theta(x,z)\big]$ (the entropy of $q$ does not depend on $\theta$).",
           r"<strong>Loop:</strong> initialise $\theta^1$; repeat until the change in likelihood is small."],
     math_=r"$$\text{E: }q^{t+1}(z)=p_{\theta^t}(z\mid x),\qquad\text{M: }\theta^{t+1}=\arg\max_\theta\,\mathbb E_{q^{t+1}}\big[\log p_\theta(x,z)\big]$$",
     conn="<strong>Sort, refit, repeat.</strong> Guess the two varieties' typical weights. Then say how Alphonso-like each "
          "mango is. Then recompute each variety's weight from those soft labels. A few rounds and the two bells settle.",
     trap="Dropping the posterior and assigning each point wholly to one component in the E-step: that is hard EM "
          "(k-means-like); proper EM keeps the soft responsibilities $p_{\\theta^t}(z\\mid x)$.",
     kind="ALGORITHM",
     statement=stmt("EM algorithm.",
                    ["Initialise $\\theta^1$. For $t=1,2,\\dots$ until $\\ell(\\theta^{t+1})-\\ell(\\theta^t)\\lt\\varepsilon$:",
                     ("E-step: $q^{t+1}(z)=p_{\\theta^t}(z\\mid x)$;", 1),
                     ("M-step: $\\theta^{t+1}=\\arg\\max_\\theta F_\\theta(q^{t+1})$, $F_\\theta(q)=\\mathbb E_q\\big[\\log\\frac{p_\\theta(x,z)}{q(z)}\\big]$.", 1)],
                    "Week 4, Lecture 8"),
     hint="If you knew each mango's variety, fitting the bells would be easy. If you knew the bells, guessing varieties would be easy. So?",
     bd=[r"<strong>$p_{\theta^t}(z\mid x)$ = soft labels.</strong> The E-step fills in the hidden variety with probabilities.",
         r"<strong>$\arg\max_\theta F_\theta(q^{t+1})$ = refit.</strong> The M-step is a weighted MLE, often in closed form.",
         r"<strong>$\ell(\theta^{t+1})-\ell(\theta^t)\lt\varepsilon$ = stop.</strong> The likelihood rises every round, then levels off."])

# ---------- 6.05 EM never decreases the likelihood ----------
yl = lambda x: 118 - 90 * (1 - math.exp(-(x - 26) / 70))
yF = lambda x: yl(x) + 0.004 * (x - 70) ** 2
xm = min(range(70, 200), key=yF)
card(5, cat="THEOREM", title="EM Never Decreases the Likelihood",
     parts=[axes(26, 118, 226, 14, "θ"),
            curve(yl, 30, 222, 1.1), curve(yF, 40, 196, 0.9, "4 2"),
            C(70, yl(70), 2, "#000"), C(xm, yF(xm), 2, "#fff"), C(xm, yl(xm), 2, "#000"),
            tick(70, 118, "θᵗ"), tick(xm, 118, "θᵗ⁺¹"),
            N(64, yl(70) - 4, "ℓ(θᵗ)", 6.5, "end"),
            N(xm - 4, yl(xm) - 9, "ℓ(θᵗ⁺¹)", 6.5, "end"),
            N(xm, yF(xm) + 13, "F(qᵗ⁺¹, θᵗ⁺¹)", 6.5),
            N(222, 28, "ℓ(θ)", 6.5, "end"), N(202, 104, "F(qᵗ⁺¹, θ)", 6.3, "start"),
            N(126, 138, "ℓ(θᵗ) = F(qᵗ⁺¹, θᵗ) ≤ F(qᵗ⁺¹, θᵗ⁺¹) ≤ ℓ(θᵗ⁺¹)", 6.8)],
     cap="The likelihood ℓ (solid) and the ELBO built at θᵗ (dashed). The E-step makes the bound touch ℓ at θᵗ; the "
         "M-step climbs to the bound's top; the bound is below ℓ, so ℓ at the new point is at least as high.",
     core=[r"<strong>E-step equality:</strong> $q^{t+1}=p_{\theta^t}(z\mid x)$ makes the KL gap zero, so $\ell(\theta^t)=F_{\theta^t}(q^{t+1})$.",
           r"<strong>M-step:</strong> $\theta^{t+1}$ maximises $F_\theta(q^{t+1})$, so $F_{\theta^{t+1}}(q^{t+1})\ge F_{\theta^t}(q^{t+1})$.",
           r"<strong>Jensen:</strong> $F_{\theta^{t+1}}(q^{t+1})\le\ell(\theta^{t+1})$. Chaining gives $\ell(\theta^{t+1})\ge\ell(\theta^t)$."],
     math_=r"$$\ell(\theta^t)=F_{\theta^t}(q^{t+1})\le F_{\theta^{t+1}}(q^{t+1})\le\ell(\theta^{t+1})$$",
     conn="<strong>Each round can only help.</strong> Re-guessing varieties never hurts the fit, and refitting the bells "
          "never hurts it either. So the crate's likelihood climbs, round by round, until it stops moving.",
     trap="Concluding that EM finds the MLE: monotone increase only guarantees convergence to a stationary point, "
          "often a local maximum, so the result depends on $\\theta^1$.",
     kind="THEOREM",
     statement=stmt("Monotonicity of EM.",
                    ["Let $q^{t+1}=p_{\\theta^t}(z\\mid x)$ and $\\theta^{t+1}=\\arg\\max_\\theta F_\\theta(q^{t+1})$. Then $\\ell(\\theta^{t+1})\\ge\\ell(\\theta^t)$.",
                     "Proof:",
                     ("$\\ell(\\theta^t)=F_{\\theta^t}(q^{t+1})$, since the KL gap is zero;", 1),
                     ("$F_{\\theta^t}(q^{t+1})\\le F_{\\theta^{t+1}}(q^{t+1})$, by the M-step;", 1),
                     ("$F_{\\theta^{t+1}}(q^{t+1})\\le\\ell(\\theta^{t+1})$, by Jensen.", 1)],
                    "Week 5, Lecture 9"),
     hint="Three facts: the E-step makes the bound touch, the M-step climbs the bound, the bound is always below. Chain them.",
     bd=[r"<strong>$\ell(\theta^t)=F_{\theta^t}(q^{t+1})$ = touch.</strong> The E-step closes the gap at the current point.",
         r"<strong>$F_{\theta^t}\le F_{\theta^{t+1}}$ = climb.</strong> The M-step maximises the bound.",
         r"<strong>$F_{\theta^{t+1}}\le\ell(\theta^{t+1})$ = still below.</strong> The ELBO is a lower bound for every $\theta$."])

# ---------- 6.06 EM for GMM: the updates ----------
rnd = random.Random(11)
pts1 = [(64 + rnd.gauss(0, 13), 48 + rnd.gauss(0, 7)) for _ in range(9)]
pts2 = [(172 + rnd.gauss(0, 14), 76 + rnd.gauss(0, 8)) for _ in range(9)]
P0 = (120, 60)
card(6, cat="ALGORITHM", title="EM for a GMM: Responsibilities and Weighted Updates",
     parts=[axes(26, 104, 226, 14, "colour", "firmness"),
            E(64, 48, 32, 17, -10, "none", 0.8, "4 2"), E(172, 76, 34, 19, 12, "none", 0.8, "4 2"),
            "".join(m(x, y, False, 2.3) for x, y in pts1), "".join(m(x, y, True, 2.3) for x, y in pts2),
            L(P0[0], P0[1], 64, 48, 0.6, "2 2"), L(P0[0], P0[1], 172, 76, 0.6, "2 2"),
            E(P0[0], P0[1], 3.3, 2.6, -25, G4, 0.9),
            N(100, 32, "μ₁, Σ₁", 6.5, "start"), N(186, 52, "μ₂, Σ₂", 6.5),
            N(100, 72, "γ₁ = 0.7", 6.3), N(140, 52, "γ₂ = 0.3", 6.3),
            N(120, 118, "E: γᵢⱼ = αⱼ N(xᵢ; μⱼ, Σⱼ) / Σₖ αₖ N(xᵢ; μₖ, Σₖ),   nⱼ = Σᵢ γᵢⱼ", 6.3),
            N(120, 130, "M: αⱼ = nⱼ / n,   μⱼ = (1/nⱼ) Σᵢ γᵢⱼ xᵢ", 6.4),
            N(120, 141, "Σⱼ = (1/nⱼ) Σᵢ γᵢⱼ (xᵢ − μⱼ)(xᵢ − μⱼ)ᵀ", 6.4)],
     cap="Two varieties on the colour–firmness board. A mango between them (dark) is 70% variety 1 and 30% variety 2; "
         "it counts 0.7 toward refitting the first bell and 0.3 toward the second.",
     core=[r"<strong>E-step:</strong> responsibilities $\gamma_{ij}=p(z=j\mid x_i)=\frac{\alpha_j\mathcal N(x_i;\mu_j,\Sigma_j)}{\sum_k\alpha_k\mathcal N(x_i;\mu_k,\Sigma_k)}$, in closed form.",
           r"<strong>M-step:</strong> maximise $\sum_i\sum_j\gamma_{ij}\{\log\mathcal N(x_i;\mu_j,\Sigma_j)+\log\alpha_j\}$ with $\lambda(\sum_j\alpha_j-1)$: $\lambda=-n$, $\alpha_j=\frac{n_j}n$.",
           r"<strong>Weighted MLE:</strong> $\mu_j=\frac1{n_j}\sum_i\gamma_{ij}x_i$, $\Sigma_j=\frac1{n_j}\sum_i\gamma_{ij}(x_i-\mu_j)(x_i-\mu_j)^\top$, $n_j=\sum_i\gamma_{ij}$."],
     math_=r"$$\gamma_{ij}=\frac{\alpha_j\mathcal N(x_i;\mu_j,\Sigma_j)}{\sum_k\alpha_k\mathcal N(x_i;\mu_k,\Sigma_k)},\quad \alpha_j=\frac{n_j}{n},\quad \mu_j=\frac{\sum_i\gamma_{ij}x_i}{n_j},\quad \Sigma_j=\frac{\sum_i\gamma_{ij}(x_i-\mu_j)(x_i-\mu_j)^\top}{n_j}$$",
     conn="<strong>Partial votes.</strong> A mango that looks 70% Alphonso adds 0.7 of itself to the Alphonso average and "
          "0.3 to the Totapuri one. The shares, centres and spreads are ordinary averages with these fractional counts.",
     trap="Dividing by $n$ in $\\mu_j$ and $\\Sigma_j$: the denominator is the effective count $n_j=\\sum_i\\gamma_{ij}$; only "
          "$\\alpha_j=n_j/n$ divides by $n$.",
     kind="PROPOSITION",
     statement=stmt("EM updates for a GMM.",
                    ["E-step: $\\gamma_{ij}=\\dfrac{\\alpha_j\\mathcal N(x_i;\\mu_j,\\Sigma_j)}{\\sum_k\\alpha_k\\mathcal N(x_i;\\mu_k,\\Sigma_k)}$, and $n_j=\\sum_i\\gamma_{ij}$.",
                     "M-step (maximising $\\sum_{i,j}\\gamma_{ij}\\{\\log\\mathcal N(x_i;\\mu_j,\\Sigma_j)+\\log\\alpha_j\\}$ s.t. $\\sum_j\\alpha_j=1$):",
                     ("$\\alpha_j=\\frac{n_j}n$, $\\mu_j=\\frac1{n_j}\\sum_i\\gamma_{ij}x_i$,", 1),
                     ("$\\Sigma_j=\\frac1{n_j}\\sum_i\\gamma_{ij}(x_i-\\mu_j)(x_i-\\mu_j)^\\top$.", 1)],
                    "Tutorial 8, Problem 1"),
     hint="A mango is 70% one variety. How much should it count when you recompute that variety's average colour?",
     bd=[r"<strong>$\gamma_{ij}$ = how much mango $i$ belongs to $j$.</strong> Prior share times likelihood, normalised.",
         r"<strong>$n_j=\sum_i\gamma_{ij}$ = effective count.</strong> The soft number of mangoes of variety $j$.",
         r"<strong>$\frac1{n_j}\sum_i\gamma_{ij}(\cdot)$ = weighted average.</strong> Gaussian MLE with fractional counts."])

# ---------- 6.07 k-means as a limit ----------
gs = lambda s: (lambda x: 100 - 70 / (1 + math.exp((x - 125) / s)))
card(7, cat="SPECIAL CASE", title="k-Means as the Small-Variance Limit of EM",
     parts=[axes(26, 104, 226, 14, "weight x", "γ₁(x)"),
            curve(gs(18), 30, 222, 0.9, "4 2"), curve(gs(1.5), 30, 222, 1.1, n=200),
            L(23, 30, 29, 30, 0.8), N(19, 32.5, "1", 6.5),
            L(125, 104, 125, 26, 0.5, "1 2"),
            tick(90, 104, "μ₁"), tick(160, 104, "μ₂"),
            N(60, 46, "σ large: soft", 6.5), N(190, 90, "σ² → 0: hard", 6.5),
            N(120, 124, "γ₁ = α₁ exp(−‖x − μ₁‖²/2σ²) / Σⱼ αⱼ exp(−‖x − μⱼ‖²/2σ²)", 6.4),
            N(120, 137, "σ² → 0: γ = 1 for the nearest mean, 0 for the rest (k-means)", 6.5)],
     cap="The responsibility of variety 1 along the weight axis. With wide bells (dashed) it fades smoothly from 1 to 0; "
         "as the shared variance shrinks it becomes a step at the midpoint: each mango goes wholly to its nearest centre.",
     core=[r"<strong>Restriction:</strong> take $\Sigma_k=\sigma^2I$ for all $k$, so $\gamma_{ik}=\frac{\alpha_k\exp(-\|x_i-\mu_k\|^2/2\sigma^2)}{\sum_j\alpha_j\exp(-\|x_i-\mu_j\|^2/2\sigma^2)}$.",
           r"<strong>Limit:</strong> as $\sigma^2\to0$ the term with the smallest $\|x_i-\mu_j\|$ dominates the denominator.",
           r"<strong>Result:</strong> $\gamma_{ik}\to1$ for the nearest mean and $0$ otherwise: hard assignment, and the M-step becomes the cluster mean: k-means."],
     math_=r"$$\gamma_{ik}=\frac{\alpha_k e^{-\|x_i-\mu_k\|^2/2\sigma^2}}{\sum_j\alpha_je^{-\|x_i-\mu_j\|^2/2\sigma^2}}\ \xrightarrow{\ \sigma^2\to0\ }\ \mathbb 1\Big[k=\arg\min_j\|x_i-\mu_j\|\Big]$$",
     conn="<strong>Sort by nearest typical weight.</strong> If both varieties had almost no spread, a mango would simply "
          "belong to whichever typical weight it is closest to. That is k-means: EM with the doubt switched off.",
     trap="Thinking the mixing weights $\\alpha_j$ still matter in the limit: as $\\sigma^2\\to0$ the exponentials swamp "
          "the $\\alpha$'s, so assignment is by distance alone.",
     kind="PROPOSITION",
     statement=stmt("k-means as a limit of EM for GMMs.",
                    ["Let $\\Sigma_k=\\sigma^2I$ for every $k$. Then",
                     ("$\\gamma_{ik}=\\alpha_k\\exp(-\\|x_i-\\mu_k\\|^2/2\\sigma^2)\\big/\\sum_j\\alpha_j\\exp(-\\|x_i-\\mu_j\\|^2/2\\sigma^2)$.", 1),
                     "As $\\sigma^2\\to0$, $\\gamma_{ik}\\to1$ if $\\mu_k$ is the nearest mean to $x_i$ and $\\gamma_{ik}\\to0$ otherwise,",
                     "and the M-step $\\mu_k=\\frac1{n_k}\\sum_i\\gamma_{ik}x_i$ becomes the mean of the points assigned to $k$."],
                    "Tutorial 8, Problem 2"),
     hint="Shrink both varieties' spread to almost nothing. How sure are you about a mango slightly nearer one centre?",
     bd=[r"<strong>$\Sigma_k=\sigma^2I$ = round, equal bells.</strong> Distance alone decides the likelihood ratio.",
         r"<strong>$e^{-\|x-\mu\|^2/2\sigma^2}$ = sharpening.</strong> As $\sigma^2\to0$ the nearest term dwarfs the rest.",
         r"<strong>$\mathbb 1[k=\arg\min_j\|x_i-\mu_j\|]$ = hard labels.</strong> The k-means assignment step."])

STORY = {
    60601: ("STORY 6 · STEP 1 · TWO HUMPS", "A crate of two varieties needs a <b>mixture</b> of bells; its likelihood is a log of a sum.",
            [[60204, "one Gaussian"], [60205, "categorical MLE"]], [[60602, "the hidden variety"]]),
    60602: ("STORY 6 · STEP 2 · HIDDEN", "Treat the variety as a <b>latent variable</b> z: p(x) sums p(z)p(x | z) over it.",
            [[60601, "mixtures"]], [[60603, "a bound you can maximise"]]),
    60603: ("STORY 6 · STEP 3 · THE BOUND", "Jensen gives the <b>ELBO</b>; the gap is KL(q ‖ p(z | x)), zero at the posterior.",
            [[60602, "latent variables"], [60202, "KL ≥ 0"]], [[60604, "maximise it in turns"]]),
    60604: ("STORY 6 · STEP 4 · EM", "<b>E</b>: set q to the posterior. <b>M</b>: maximise the bound over θ. Repeat.",
            [[60603, "the ELBO"]], [[60605, "why it never gets worse"], [60606, "for a GMM"]]),
    60605: ("STORY 6 · STEP 5 · ALWAYS UP", "Touch, climb, stay below: the likelihood <b>never decreases</b>, though it may stop at a local maximum.",
            [[60604, "the two steps"]], [[60606, "the GMM updates"]]),
    60606: ("STORY 6 · STEP 6 · GMM", "Responsibilities γ, then <b>weighted MLE</b> with effective counts nⱼ = Σᵢ γᵢⱼ.",
            [[60605, "monotonicity"], [60204, "Gaussian MLE"]], [[60607, "the hard limit"]]),
    60607: ("STORY 6 · STEP 7 · HARD LIMIT", "With σ²I and σ² → 0, responsibilities turn 0/1: <b>k-means</b>.",
            [[60606, "soft EM"]], [[60701, "next: a prior on θ"]]),
}
