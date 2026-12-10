"""PRNN topic 07: Bayesian estimation and MAP (Week 5 L10, Tutorials 9 and 10).
Mango stall: a new supplier's ripe share θ, estimated from a few mangoes plus what you believed beforehand."""
import math
from prnn_lib import *

T7 = 7
CARDS = []
def card(k, **kw): CARDS.append(make(T7, k, **kw))

tx = lambda t: 30 + t * 186


def scaled(fn, top=70, base=110, n=200):
    """screen curve of a function of theta in [0,1], scaled so its maximum rises `top` px above base"""
    ts = [i / n for i in range(n + 1)]
    mx = max(fn(t) for t in ts)
    return "M " + " L ".join(f"{tx(t):.1f} {base - top * fn(t) / mx:.1f}" for t in ts)


def legend(y, items):
    """items: list of (x, dash, label)"""
    out = ""
    for x, d, lab in items:
        out += L(x, y, x + 12, y, 1.0, d) + N(x + 15, y + 2.5, lab, 6.3, "start")
    return out


# ---------- 7.01 prior, posterior, MAP ----------
card(1, cat="ESTIMATION", title="Bayesian Estimation: Prior, Posterior and MAP",
     parts=[axes(26, 110, 226, 14), N(232, 113, "θ", 7.5, "start"),
            P(scaled(lambda t: t * (1 - t), 50), "none", 0.9, "4 2"),
            P(scaled(lambda t: t ** 4, 72), "none", 0.9, "1 2"),
            P(scaled(lambda t: t ** 5 * (1 - t), 76), "none", 1.1),
            tick(tx(0.5), 110, "½"), tick(tx(5 / 6), 110, "MAP"), tick(tx(1), 110, "MLE"),
            legend(124, [(30, None, "posterior"), (92, "4 2", "prior"), (140, "1 2", "likelihood θ⁴")]),
            N(126, 139, "p(θ | D) ∝ p(D | θ) p(θ),   θMAP = argmaxθ p(θ | D)", 6.8)],
     cap="A new supplier sends 4 mangoes, all ripe. The likelihood θ⁴ (dotted) peaks at θ = 1, the MLE. A prior that "
         "expects about half ripe (dashed) pulls the posterior (solid) back, and its peak, the MAP, is 5/6.",
     core=[r"<strong>Problem with MLE:</strong> for small $n$ it overfits; Bernoulli data $\{1,1,1,1\}$ gives $\theta_{ML}=1$, though the true $\theta$ may be near $\frac12$.",
           r"<strong>Bayesian view:</strong> treat $\theta$ as a random variable with a prior $p(\theta)$ chosen before the data; the posterior is $p(\theta\mid D)\propto p(D\mid\theta)\,p(\theta)$.",
           r"<strong>MAP:</strong> the mode of the posterior, $\theta_{MAP}=\arg\max_\theta\big[\log p(D\mid\theta)+\log p(\theta)\big]$."],
     math_=r"$$p(\theta\mid D)=\frac{p(D\mid\theta)\,p(\theta)}{p(D)},\qquad \theta_{MAP}=\arg\max_\theta\Big[\sum_{i=1}^n\log p(x_i\mid\theta)+\log p(\theta)\Big]$$",
     conn="<strong>Four ripe mangoes prove little.</strong> A new supplier's first four mangoes are all ripe. MLE says every "
          "mango will be ripe. Your experience says suppliers run about half ripe, and the posterior blends the two.",
     trap="Calling the MAP 'the Bayesian answer': the full posterior is the answer; MAP keeps only its mode. Also, "
          "the evidence $p(D)$ does not depend on $\\theta$, so it never affects the argmax.",
     kind="DEFINITION",
     statement=stmt("Posterior and MAP estimate.",
                    ["Let $\\theta$ have prior $p(\\theta)$, independent of the data, and let $D=\\{x_i\\}_{i=1}^n$ be iid given $\\theta$.",
                     "The posterior is $p(\\theta\\mid D)\\propto p(\\theta)\\prod_ip(x_i\\mid\\theta)$ (prior × likelihood).",
                     "The MAP estimate is its mode:",
                     ("$\\theta_{MAP}=\\arg\\max_\\theta\\big[\\sum_i\\log p(x_i\\mid\\theta)+\\log p(\\theta)\\big]$.", 1)],
                    "Week 5, Lecture 10"),
     hint="Four mangoes from a new supplier, all ripe. Would you bet that every future mango will be ripe?",
     bd=[r"<strong>$p(\theta)$ = what you believed before.</strong> A distribution over the ripe share, chosen without the data.",
         r"<strong>$p(D\mid\theta)$ = what the crate says.</strong> The same likelihood MLE uses.",
         r"<strong>$\arg\max p(\theta\mid D)$ = MAP.</strong> The most probable $\theta$ after combining both."])

# ---------- 7.02 Beta-Bernoulli ----------
card(2, cat="CONJUGACY", title="Beta–Bernoulli: MAP as Pseudo-Counts",
     parts=[N(74, 20, "data: 4 ripe of n = 4", 6.6),
            "".join(mango(x, 40, 6.5, True) for x in (40, 62, 84, 106)),
            N(126, 43, "+", 9),
            E(148, 40, 8.1, 6.5, -25, RIPE, 0.8, "2 1.5"), E(172, 40, 8.1, 6.5, -25, RAW, 0.8, "2 1.5"),
            N(160, 20, "prior Beta(2, 2):", 6.6), N(160, 60, "α − 1 ripe, β − 1 raw", 6.3),
            N(120, 82, "θMAP = (Σxᵢ + α − 1) / (n + α + β − 2) = (4 + 1)/(4 + 2) = 5/6", 6.8),
            N(120, 97, "θMLE = Σxᵢ / n = 1", 6.8),
            N(120, 118, "posterior ∝ θ^(Σx + α − 1) (1 − θ)^(n − Σx + β − 1): a Beta again", 6.4),
            N(120, 132, "conjugate prior: posterior in the same family as the prior", 6.4)],
     cap="The four real mangoes, all ripe, plus the prior's imagined mangoes (dashed): α − 1 = 1 ripe and β − 1 = 1 raw. "
         "The MAP is simply the ripe share of the combined pile, 5/6.",
     core=[r"<strong>Likelihood:</strong> Bernoulli $p(x\mid\theta)=\theta^x(1-\theta)^{1-x}$; prior $\mathrm{Beta}(\alpha,\beta)\propto\theta^{\alpha-1}(1-\theta)^{\beta-1}$.",
           r"<strong>Posterior:</strong> $\propto\theta^{\sum x_i+\alpha-1}(1-\theta)^{n-\sum x_i+\beta-1}$, again a Beta: the prior is conjugate.",
           r"<strong>MAP:</strong> $\theta_{MAP}=\frac{\sum_ix_i+\alpha-1}{n+\alpha+\beta-2}$, versus $\theta_{ML}=\frac1n\sum_ix_i$."],
     math_=r"$$p(\theta\mid D)\propto\theta^{\sum_ix_i+\alpha-1}(1-\theta)^{n-\sum_ix_i+\beta-1},\qquad \theta_{MAP}=\frac{\sum_ix_i+\alpha-1}{n+\alpha+\beta-2}$$",
     conn="<strong>Imagined mangoes.</strong> A Beta(2, 2) prior acts like having already seen one ripe and one raw mango "
          "from this supplier. Add them to the real four and take the ripe share: 5 of 6.",
     trap="Using $\\alpha$ and $\\beta$ as the pseudo-counts in the MAP: the mode adds $\\alpha-1$ and $\\beta-1$; the "
          "posterior mean adds $\\alpha$ and $\\beta$, giving $\\frac{\\sum x_i+\\alpha}{n+\\alpha+\\beta}$.",
     kind="PROPOSITION",
     statement=stmt("Beta prior for a Bernoulli likelihood.",
                    ["Let $x_1,\\dots,x_n\\mid\\theta\\overset{\\text{iid}}{\\sim}\\mathrm{Bernoulli}(\\theta)$ and $\\theta\\sim\\mathrm{Beta}(\\alpha,\\beta)$.",
                     "Then $\\theta\\mid D\\sim\\mathrm{Beta}\\big(\\alpha+\\sum_ix_i,\\;\\beta+n-\\sum_ix_i\\big)$ (conjugacy),",
                     "and for $\\alpha,\\beta\\gt1$",
                     ("$\\theta_{MAP}=\\dfrac{\\sum_ix_i+\\alpha-1}{n+\\alpha+\\beta-2}$, while $\\theta_{ML}=\\frac1n\\sum_ix_i$.", 1)],
                    "Week 5, Lecture 10"),
     hint="Multiply θ⁴ by θ(1 − θ). What shape do you get, and where is its peak?",
     bd=[r"<strong>$\theta^{\alpha-1}(1-\theta)^{\beta-1}$ = imagined counts.</strong> The prior looks like $\alpha-1$ ripe and $\beta-1$ raw extra mangoes.",
         r"<strong>$\mathrm{Beta}(\alpha+\sum x,\beta+n-\sum x)$ = conjugate update.</strong> Just add the real counts.",
         r"<strong>$\frac{\sum x+\alpha-1}{n+\alpha+\beta-2}$ = the MAP.</strong> The ripe share of real plus imagined mangoes."])

# ---------- 7.03 MAP for a Gaussian mean ----------
s0, sl = 34, 14
sn = 1 / math.sqrt(1 / s0 ** 2 + 1 / sl ** 2)
mu0, xbar = 70, 170
mun = sn ** 2 * (mu0 / s0 ** 2 + xbar / sl ** 2)
card(3, cat="ESTIMATION", title="MAP for a Gaussian Mean: a Precision-Weighted Average",
     parts=[L(22, 108, 230, 108, 0.9),
            curve(bell(mu0, s0, 26, 108), 22, 228, 0.9, "4 2"),
            curve(bell(xbar, sl, 26 * s0 / sl, 108), 110, 228, 0.9, "1 2"),
            curve(bell(mun, sn, 26 * s0 / sn, 108), 100, 222, 1.1),
            tick(mu0, 108, "μ₀"), tick(mun, 108, "μₙ"), tick(xbar + 4, 108, "x̄"),
            legend(126, [(30, None, "posterior"), (92, "4 2", "prior"), (140, "1 2", "likelihood")]),
            N(126, 140, "1/σₙ² = 1/σ₀² + n/σ²,   μₙ = w x̄ + (1 − w) μ₀,   w = nσ₀² / (nσ₀² + σ²)", 6.3)],
     cap="Mean sweetness of a new batch. Last season's prior (dashed) is broad; the sample mean (dotted) is sharper. The "
         "posterior (solid) sits between them, nearer the sharper one, and is narrower than both.",
     core=[r"<strong>Model:</strong> $x_i\mid\mu\sim\mathcal N(\mu,\sigma^2)$, $\sigma$ known; prior $\mu\sim\mathcal N(\mu_0,\sigma_0^2)$ (conjugate).",
           r"<strong>Precision adds:</strong> the posterior is $\mathcal N(\mu_n,\sigma_n^2)$ with $\frac1{\sigma_n^2}=\frac1{\sigma_0^2}+\frac n{\sigma^2}$, i.e. $\sigma_n^2=\frac{\sigma^2\sigma_0^2}{\sigma^2+n\sigma_0^2}$.",
           r"<strong>Mean:</strong> $\mu_n=\frac{n\sigma_0^2}{n\sigma_0^2+\sigma^2}\bar x+\frac{\sigma^2}{n\sigma_0^2+\sigma^2}\mu_0$, a convex combination; MAP $=\mu_n$ (Gaussian: mode = mean)."],
     math_=r"$$\frac1{\sigma_n^2}=\frac1{\sigma_0^2}+\frac n{\sigma^2},\qquad \mu_n=\frac{n\sigma_0^2}{n\sigma_0^2+\sigma^2}\,\bar x+\frac{\sigma^2}{n\sigma_0^2+\sigma^2}\,\mu_0$$",
     conn="<strong>Last season versus this crate.</strong> You expected mean sweetness μ₀; the crate's average is x̄. Trust "
          "each by its precision: a vague memory counts little, a big crate counts a lot.",
     trap="Averaging the variances: precisions (inverse variances) add, so the posterior is narrower than both the "
          "prior and the likelihood, never in between.",
     kind="PROPOSITION",
     statement=stmt("Posterior for a Gaussian mean.",
                    ["Let $x_1,\\dots,x_n\\mid\\mu\\overset{\\text{iid}}{\\sim}\\mathcal N(\\mu,\\sigma^2)$ with $\\sigma$ known, and $\\mu\\sim\\mathcal N(\\mu_0,\\sigma_0^2)$.",
                     "Then $\\mu\\mid D\\sim\\mathcal N(\\mu_n,\\sigma_n^2)$ with",
                     ("$\\frac1{\\sigma_n^2}=\\frac1{\\sigma_0^2}+\\frac n{\\sigma^2}$ and $\\mu_n=\\frac{n\\sigma_0^2}{n\\sigma_0^2+\\sigma^2}\\bar x+\\frac{\\sigma^2}{n\\sigma_0^2+\\sigma^2}\\mu_0$,", 1),
                     "and $\\mu_{MAP}=\\mu_n$."],
                    "Tutorial 9, Problem 1"),
     hint="You have a vague guess of the batch's sweetness and a crate's average. How sure is each, and how do you blend them?",
     bd=[r"<strong>$\frac1{\sigma_0^2}+\frac n{\sigma^2}$ = precisions add.</strong> Each data point adds $1/\sigma^2$ of certainty.",
         r"<strong>$\frac{n\sigma_0^2}{n\sigma_0^2+\sigma^2}$ = weight on the data.</strong> Grows to 1 as $n$ grows.",
         r"<strong>$\mu_n$ = convex combination.</strong> Always between $\mu_0$ and $\bar x$."])

# ---------- 7.04 MAP -> MLE ----------
card(4, cat="LIMIT", title="As Data Grow, MAP Approaches MLE",
     parts=[L(22, 108, 230, 108, 0.9),
            P(scaled(lambda t: t * (1 - t), 12, 108), "none", 0.9, "4 2"),
            curve(bell(tx(8 / 12), 27, 18, 108), 30, 216, 0.9),
            curve(bell(tx(36 / 52), 12, 40, 108), 100, 216, 1.0),
            curve(bell(tx(141 / 202), 6, 82, 108), 130, 190, 1.1, n=120),
            L(tx(0.7), 108, tx(0.7), 18, 0.6, "1 2"), N(tx(0.7), 15, "MLE 0.7", 6.3),
            N(192, 96, "n = 10", 6.3, "start"), N(176, 70, "n = 50", 6.3, "start"), N(168, 34, "n = 200", 6.3, "start"),
            N(60, 94, "prior", 6.3),
            tick(tx(0.5), 108, "½"),
            N(120, 128, "θMAP = (Σxᵢ + 1)/(n + 2)  →  Σxᵢ / n = θMLE  as n → ∞", 6.8),
            N(120, 141, "the prior's two pseudo-counts are swamped by n real ones", 6.4)],
     cap="Posteriors for the ripe share after 10, 50 and 200 mangoes, 70% of them ripe, with a Beta(2, 2) prior (dashed). "
         "Each is narrower and its peak moves to the MLE 0.7: the data wash the prior out.",
     core=[r"<strong>Log-posterior:</strong> $\log p(\theta\mid D)=\sum_{i=1}^n\log p(x_i\mid\theta)+\log p(\theta)+\text{const}$.",
           r"<strong>Scaling:</strong> the likelihood term grows with $n$; the prior term stays fixed.",
           r"<strong>Limit:</strong> as $n\to\infty$, $\theta_{MAP}\to\theta_{ML}$; e.g. Beta–Bernoulli $\frac{\sum x_i+\alpha-1}{n+\alpha+\beta-2}\to\frac1n\sum x_i$."],
     math_=r"$$\theta_{MAP}=\arg\max_\theta\Big[\underbrace{\textstyle\sum_{i=1}^n\log p(x_i\mid\theta)}_{\text{grows with }n}+\underbrace{\log p(\theta)}_{\text{fixed}}\Big]\ \xrightarrow{n\to\infty}\ \theta_{ML}$$",
     conn="<strong>A supplier you know well.</strong> After a season of mangoes from one supplier, your first impression "
          "no longer matters: the counted ripe share speaks for itself.",
     trap="Claiming the prior never matters: it matters exactly when data are scarce, which is when MLE is least "
          "reliable. It is the large-$n$ limit, not small $n$, where MAP and MLE agree.",
     kind="PROPOSITION",
     statement=stmt("MAP approaches MLE.",
                    ["With a fixed prior $p(\\theta)\\gt0$ near the truth,",
                     ("$\\theta_{MAP}=\\arg\\max_\\theta\\big[\\sum_{i=1}^n\\log p(x_i\\mid\\theta)+\\log p(\\theta)\\big]$", 1),
                     "is dominated by the likelihood as $n\\to\\infty$, so $\\theta_{MAP}\\to\\theta_{ML}$.",
                     "Example: $\\frac{\\sum_ix_i+\\alpha-1}{n+\\alpha+\\beta-2}-\\frac1n\\sum_ix_i\\to0$ (Beta–Bernoulli)."],
                    "Week 5, Lecture 10"),
     hint="Two imagined mangoes against two hundred real ones. Which decides the estimate?",
     bd=[r"<strong>$\sum_{i=1}^n\log p(x_i\mid\theta)$ = grows with $n$.</strong> Each mango adds a term.",
         r"<strong>$\log p(\theta)$ = fixed.</strong> One term, however much data arrive.",
         r"<strong>$\theta_{MAP}\to\theta_{ML}$ = prior washed out.</strong> The limits agree; small samples differ."])

# ---------- 7.05 worked: coin with a two-point prior ----------
rx = lambda r: 30 + (r - 0.3) * 380
fy = lambda r: 70 - (r * math.log(1.5) + math.log(0.8)) * 250
rc = math.log(1.25) / math.log(1.5)
card(5, cat="WORKED EXAMPLE", title="Worked: MAP With a Two-Point Prior",
     parts=[axes(26, 112, 226, 14, "ripe share k/N", "log-ratio / N"),
            L(26, 70, 222, 70, 0.6, "4 2"),
            L(rx(0.3), fy(0.3), rx(0.8), fy(0.8), 1.1),
            L(rx(rc), 112, rx(rc), 70, 0.6, "1 2"), C(rx(rc), 70, 2, "#000"),
            tick(rx(0.5), 112, "0.5"), tick(rx(rc), 112, "0.55"),
            N(180, 34, "pick θ = 0.6", 6.5), N(70, 104, "pick θ = 0.5", 6.5),
            N(32, 66, "0", 6.3, "start"),
            N(120, 131, "posterior ratio = 1.2ᵏ · 0.8ᴺ⁻ᵏ  (equal prior weights cancel)", 6.6),
            N(120, 142, "> 1  ⇔  k/N > ln 1.25 / ln 1.5 ≈ 0.55, not 0.5", 6.8)],
     cap="The supplier's ripe share is either 0.5 or 0.6, equally likely beforehand. After k ripe out of N, the log "
         "posterior ratio per mango is a line in k/N; it crosses zero at about 0.55, the MAP switch point.",
     core=[r"<strong>Prior:</strong> $f(0.5)=f(0.6)=\frac12$, so the posterior ratio equals the likelihood ratio.",
           r"<strong>Ratio:</strong> $\frac{p(0.6\mid D)}{p(0.5\mid D)}=\frac{0.6^{N_H}0.4^{N-N_H}}{0.5^{N_H}0.5^{N-N_H}}=1.2^{N_H}0.8^{N-N_H}$.",
           r"<strong>Decision:</strong> $\gt1\iff N_H\ln1.5+N\ln0.8\gt0\iff\frac{N_H}N\gt\frac{\ln1.25}{\ln1.5}\approx0.55$; then $\theta_{MAP}=0.6$, else $0.5$."],
     math_=r"$$\theta_{MAP}=\begin{cases}0.6&\dfrac{N_H}{N}\gt\dfrac{\ln1.25}{\ln1.5}\approx0.55\\[4pt]0.5&\text{otherwise}\end{cases}$$",
     conn="<strong>Fifty or sixty percent?</strong> The supplier swears 60% ripe; the market average is 50%. You count k "
          "ripe in N. Side with the supplier only once more than about 55% of your mangoes are ripe.",
     trap="Switching at $\\frac{N_H}N\\gt0.5$: the threshold comes from the log-likelihood ratio, $\\ln1.25/\\ln1.5\\approx0.550$, "
          "close to the midpoint 0.55 here but not by design.",
     kind="WORKED EXAMPLE",
     statement=stmt("MAP with a discrete prior.",
                    ["Let $\\theta\\in\\{0.5,0.6\\}$ with $f(0.5)=f(0.6)=\\frac12$, and observe $N_H$ heads in $N$ tosses.",
                     "Then $\\frac{p(0.6\\mid D)}{p(0.5\\mid D)}=1.2^{N_H}0.8^{N-N_H}\\gt1$",
                     ("$\\iff N_H\\ln1.5+N\\ln0.8\\gt0\\iff\\frac{N_H}N\\gt\\frac{\\ln1.25}{\\ln1.5}\\approx0.55$.", 1),
                     "So $\\theta_{MAP}=0.6$ if $N_H/N\\gt0.55$ and $0.5$ otherwise."],
                    "Tutorial 10, Problem 3"),
     hint="With equal prior weights, the posterior ratio is just the likelihood ratio. Take its log and divide by N.",
     bd=[r"<strong>$f(0.5)=f(0.6)$ = prior cancels.</strong> Only the likelihoods compete.",
         r"<strong>$1.2^{N_H}0.8^{N-N_H}$ = evidence.</strong> Each ripe mango multiplies by 1.2, each raw one by 0.8.",
         r"<strong>$\ln1.25/\ln1.5$ = the switch point.</strong> Where the log-ratio per mango crosses zero."])

STORY = {
    60701: ("STORY 7 · STEP 1 · A PRIOR", "Small samples fool MLE; put a <b>prior</b> on θ and take the posterior's mode, the <b>MAP</b>.",
            [[60203, "MLE"], [60206, "MLE at the edge"]], [[60702, "a conjugate example"]]),
    60702: ("STORY 7 · STEP 2 · PSEUDO-COUNTS", "A Beta prior for a Bernoulli acts as <b>imagined counts</b>; the posterior is Beta again.",
            [[60701, "prior and posterior"]], [[60703, "a Gaussian mean"], [60704, "more data"]]),
    60703: ("STORY 7 · STEP 3 · PRECISION", "For a Gaussian mean, <b>precisions add</b> and μₙ is a weighted average of μ₀ and x̄.",
            [[60702, "conjugacy"], [60204, "Gaussian MLE"]], [[60704, "the large-n limit"]]),
    60704: ("STORY 7 · STEP 4 · WASHED OUT", "The prior is one fixed term; with enough data <b>MAP → MLE</b>.",
            [[60703, "precision-weighted mean"]], [[60705, "a worked decision"], [61103, "ridge is MAP"]]),
    60705: ("STORY 7 · STEP 5 · WORKED", "Two candidate θs, equal prior: the switch is where the <b>log-likelihood ratio</b> crosses zero.",
            [[60704, "MAP vs MLE"]], [[60801, "next: no parametric form at all"]]),
}
