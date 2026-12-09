"""PRNN topic 05: minimax, Neyman-Pearson and the ROC (Tutorials 4, 5, 6).
Mango stall: the season's mix of raw and ripe is unknown, or a cap is set on raw mangoes sold as ripe."""
import math
from prnn_lib import *

T5 = 5
CARDS = []
def card(k, **kw): CARDS.append(make(T5, k, **kw))

Phi = lambda t: 0.5 * (1 + math.erf(t / math.sqrt(2)))


def Phi_inv(p):
    a, b = -8.0, 8.0
    for _ in range(60):
        c = (a + b) / 2
        if Phi(c) < p: a = c
        else: b = c
    return (a + b) / 2


def cross(f1, f2, a, b):
    for _ in range(60):
        c = (a + b) / 2
        if (f1(a) - f2(a)) * (f1(c) - f2(c)) <= 0: b = c
        else: a = c
    return (a + b) / 2


# risk-vs-prior plot
px = lambda p: 30 + p * 190
Rs = lambda p: 0.28 * 4 * p * (1 - p)
py = lambda r: 112 - r * 220

# ---------- 5.01 risk is linear in the prior ----------
t0 = 0.25
tan = lambda p: Rs(t0) + 0.28 * 4 * (1 - 2 * t0) * (p - t0)
card(1, cat="RISK", title="Risk Is Linear in the Prior; Bayes Risk Is Concave",
     parts=[axes(30, 112, 228, 14, "p₀ (share raw)", "risk"),
            curve(lambda x: py(Rs((x - 30) / 190)), 30, 220, 1.1),
            L(px(0), py(tan(0)), px(0.63), py(tan(0.63)), 0.9, "4 2"),
            C(px(t0), py(Rs(t0)), 2, "#000"),
            L(px(t0), 112, px(t0), py(Rs(t0)), 0.5, "1 2"),
            tick(px(0.25), 112, "¼"), tick(px(0.5), 112, "½"),
            N(154, 22, "h tuned at p₀ = ¼", 6.5, "start"),
            N(200, 78, "R*(p₀)", 6.5, "start"),
            N(126, 136, "R(h) = L(0,1) e₁(h) + p₀ [L(1,0) e₀(h) − L(0,1) e₁(h)]", 6.6)],
     cap="Solid: the Bayes risk R*(p₀) as the share of raw mangoes changes; it is concave. Dashed: one fixed rule, tuned "
         "for p₀ = ¼. Its risk is a straight line in p₀, touching the curve only at ¼ and above it elsewhere.",
     core=[r"<strong>Fixed rule:</strong> with $e_0(h)=\int_{S_1}p_{x\mid0}$ (raw called ripe) and $e_1(h)=\int_{S_0}p_{x\mid1}$, and $p_1=1-p_0$,",
           r"<strong>Linear:</strong> $R(h)=L(0,1)\,e_1+p_0\big[L(1,0)\,e_0-L(0,1)\,e_1\big]$, a straight line in the prior $p_0$.",
           r"<strong>Concave:</strong> $R^*(p_0)=\min_hR(h;p_0)$ is a minimum of lines, so it is concave; each fixed rule's line is tangent to it."],
     math_=r"$$R(h;p_0)=L(0,1)\!\int_{S_0}\!p_{x\mid1}+p_0\Big[L(1,0)\!\int_{S_1}\!p_{x\mid0}-L(0,1)\!\int_{S_0}\!p_{x\mid1}\Big]$$",
     conn="<strong>The season changes the mix.</strong> A sorting rule tuned in early season, when a quarter of the mangoes "
          "are raw, keeps its two error rates fixed. As the raw share moves, its cost slides along a straight line.",
     trap="Expecting a rule designed for one prior to stay optimal: its line touches $R^*$ only at that prior, and it can "
          "be far above $R^*$ at the other end.",
     kind="PROPOSITION",
     statement=stmt("Risk as a function of the prior.",
                    ["Let $Y\\in\\{0,1\\}$, $p_1=1-p_0$, and fix $h$ with regions $S_0,S_1$.",
                     "Then $R(h)=L(0,1)\\int_{S_0}p_{x\\mid1}+p_0\\big[L(1,0)\\int_{S_1}p_{x\\mid0}-L(0,1)\\int_{S_0}p_{x\\mid1}\\big]$,",
                     ("which is linear in $p_0$.", 1),
                     "The Bayes risk $R^*(p_0)=\\min_hR(h;p_0)$ is concave in $p_0$."],
                    "Tutorial 4, Problem 1"),
     hint="Freeze the sorting rule, then change only how many raw mangoes arrive. How does the expected cost move?",
     bd=[r"<strong>$e_0,e_1$ = the rule's two error rates.</strong> They depend on $h$ and the densities, not on the prior.",
         r"<strong>$p_0[\cdot]$ = the slope.</strong> The prior multiplies a fixed bracket, so the risk is a line.",
         r"<strong>$\min_h$ of lines = concave.</strong> The lower envelope of straight lines bends downward."])

# ---------- 5.02 minimax ----------
t2 = 0.85
tan2 = lambda p: Rs(t2) + 0.28 * 4 * (1 - 2 * t2) * (p - t2)
ymx = py(Rs(0.5))
card(2, cat="CLASSIFIER", title="The Minimax Classifier: Equalise the Two Errors",
     parts=[axes(30, 112, 228, 14, "p₀ (share raw)", "risk"),
            curve(lambda x: py(Rs((x - 30) / 190)), 30, 220, 1.1),
            L(px(0), py(tan(0)), px(0.63), py(tan(0.63)), 0.8, "4 2"),
            L(px(0.5), py(tan2(0.5)), px(1), py(tan2(1)), 0.8, "4 2"),
            L(px(0), ymx, px(1), ymx, 1.0),
            C(px(0.5), ymx, 2, "#000"),
            N(px(0.5), ymx + 12, "minimax: flat", 6.5),
            N(40, 30, "tuned at ¼", 6.3, "start"), N(222, 30, "tuned at 0.85", 6.3, "end"),
            tick(px(0.5), 112, "½"),
            N(126, 136, "minimax h: L(1,0) ∫S₁ p(x|0) = L(0,1) ∫S₀ p(x|1)", 6.8)],
     cap="Rules tuned for one season (dashed) get worse and worse as the raw share moves away. The minimax rule makes "
         "the bracket zero, so its risk is flat, at the peak of the Bayes-risk curve: the best worst case.",
     core=[r"<strong>Unknown prior:</strong> choose $h$ to minimise the worst-case risk $\max_{p_0}R(h;p_0)$.",
           r"<strong>Condition:</strong> make the slope zero: $L(1,0)\int_{S_1}p_{x\mid0}=L(0,1)\int_{S_0}p_{x\mid1}$.",
           r"<strong>Result:</strong> the risk is then independent of $p_0$ and equals $\max_{p_0}R^*(p_0)$, the peak of the Bayes-risk curve."],
     math_=r"$$h_{mm}=\arg\min_h\max_{p_0}R(h;p_0)\quad\Longleftarrow\quad L(1,0)\!\int_{S_1}\!p_{x\mid0}\,dx=L(0,1)\!\int_{S_0}\!p_{x\mid1}\,dx$$",
     conn="<strong>You don't know the season.</strong> If you can't tell how many raw mangoes the next truck brings, pick the "
          "rule whose cost doesn't care: equal expected costs of selling raw as ripe and of holding ripe as raw.",
     trap="Thinking minimax minimises the risk: it minimises the worst-case risk. For any known prior other than the "
          "peak, the Bayes rule for that prior does strictly better.",
     kind="DEFINITION",
     statement=stmt("Minimax classifier.",
                    ["Let the prior $p_0$ be unknown. The minimax classifier minimises $\\max_{p_0}R(h;p_0)$.",
                     "It is obtained by choosing the regions so that",
                     ("$L(1,0)\\int_{S_1}p_{x\\mid0}(x)\\,dx=L(0,1)\\int_{S_0}p_{x\\mid1}(x)\\,dx$;", 1),
                     "then $R(h)$ does not depend on $p_0$ and equals $\\max_{p_0}R^*(p_0)$."],
                    "Tutorial 4, Problem 1"),
     hint="Every rule's cost is a straight line in the raw share. Which line has the lowest highest point?",
     bd=[r"<strong>$\max_{p_0}$ = the worst season.</strong> Guard against the mix that hurts you most.",
         r"<strong>$L(1,0)e_0=L(0,1)e_1$ = zero slope.</strong> The bracket that multiplies $p_0$ vanishes.",
         r"<strong>$\max R^*$ = where it lands.</strong> A flat line tangent to a concave curve touches at its peak."])

# ---------- 5.03 worked: minimax cut for two Gaussians ----------
m0, s0, m1, s1 = 90, 26, 160, 14
b0 = bell(m0, s0, 30, 108)
b1 = bell(m1, s1, 30 * s0 / s1, 108)
am = (m0 * s1 + m1 * s0) / (s0 + s1)
ab = cross(b0, b1, 110, 160)
card(3, cat="WORKED EXAMPLE", title="Worked: Minimax Threshold for Two Gaussians",
     parts=[L(22, 108, 230, 108, 0.9),
            area(b0, am, 222, 108, G3), area(b1, 110, am, 108, G3),
            curve(b0, 22, 222, 1.1, "4 2"), curve(b1, 110, 210, 1.1),
            L(am, 108, am, 26, 0.9), N(am, 22, "a (minimax)", 6.5),
            L(ab, 108, ab, 44, 0.6, "1 2"), N(ab - 3, 40, "Bayes, p₀ = ½", 6.3, "end"),
            tick(m0, 108, "μ₀"), tick(m1, 108, "μ₁"),
            N(52, 70, "raw: σ₀ wide", 6.5), N(230, 72, "ripe: σ₁ narrow", 6.5, "end"),
            N(120, 128, "1 − Φ((a − μ₀)/σ₀) = Φ((a − μ₁)/σ₁)  ⇒  (a − μ₀)/σ₀ = (μ₁ − a)/σ₁", 6.4),
            N(120, 140, "a = (μ₀σ₁ + μ₁σ₀) / (σ₀ + σ₁)", 6.8)],
     cap="Raw sweetness is wide, ripe sweetness narrow. The minimax cut a makes the two shaded tails equal, which puts it "
         "the same number of standard deviations from each mean. The Bayes cut for equal priors (dotted) differs.",
     core=[r"<strong>Setting:</strong> $p(x\mid i)=\mathcal N(\mu_i,\sigma_i^2)$, $\mu_0\lt\mu_1$, equal losses; rule: class 0 iff $x\lt a$.",
           r"<strong>Equalise:</strong> $\int_a^\infty p_{x\mid0}=\int_{-\infty}^ap_{x\mid1}$, i.e. $1-\Phi\big(\frac{a-\mu_0}{\sigma_0}\big)=\Phi\big(\frac{a-\mu_1}{\sigma_1}\big)$, so $\frac{a-\mu_0}{\sigma_0}=\frac{\mu_1-a}{\sigma_1}$.",
           r"<strong>Answer:</strong> $a=\frac{\mu_0\sigma_1+\mu_1\sigma_0}{\sigma_0+\sigma_1}$: a linear rule, while Bayes is quadratic; if $\sigma_0=\sigma_1$ it is the midpoint."],
     math_=r"$$\frac{a-\mu_0}{\sigma_0}=\frac{\mu_1-a}{\sigma_1}\quad\Longrightarrow\quad a=\frac{\mu_0\sigma_1+\mu_1\sigma_0}{\sigma_0+\sigma_1}$$",
     conn="<strong>A sweetness cut for any season.</strong> Raw mangoes vary a lot in sweetness, ripe ones little. The cut "
          "that errs equally on both sits closer to the ripe mean, the same number of spreads from each.",
     trap="Writing $a=\\frac{\\mu_0\\sigma_0+\\mu_1\\sigma_1}{\\sigma_0+\\sigma_1}$: each mean is weighted by the other "
          "class's $\\sigma$, so the cut moves toward the narrower class.",
     kind="WORKED EXAMPLE",
     statement=stmt("Minimax threshold for two Gaussians.",
                    ["Let $p(x\\mid i)=\\mathcal N(\\mu_i,\\sigma_i^2)$, $\\mu_0\\lt\\mu_1$, equal losses, and $h(x)=0$ iff $x\\lt a$.",
                     "The minimax condition $\\int_a^\\infty p_{x\\mid0}=\\int_{-\\infty}^ap_{x\\mid1}$ gives",
                     ("$1-\\Phi\\big(\\frac{a-\\mu_0}{\\sigma_0}\\big)=\\Phi\\big(\\frac{a-\\mu_1}{\\sigma_1}\\big)$, so $\\frac{\\mu_0-a}{\\sigma_0}=\\frac{a-\\mu_1}{\\sigma_1}$,", 1),
                     ("$a=\\dfrac{\\mu_0\\sigma_1+\\mu_1\\sigma_0}{\\sigma_0+\\sigma_1}$.", 1),
                     "If $\\sigma_0=\\sigma_1$, $a=\\frac{\\mu_0+\\mu_1}2$, the Bayes cut for equal priors."],
                    "Tutorial 4, Problem 2"),
     hint="Equal tail areas of two bells means equal distances to the cut, measured in each bell's own σ.",
     bd=[r"<strong>$1-\Phi(\cdot)=\Phi(\cdot)$ = equal tails.</strong> The minimax condition with equal losses.",
         r"<strong>$1-\Phi(t)=\Phi(-t)$ = symmetry.</strong> Turns the equation into equal standardized distances.",
         r"<strong>$\mu_0\sigma_1+\mu_1\sigma_0$ = cross-weighting.</strong> Each mean is weighted by the other spread."])

# ---------- 5.04 Neyman-Pearson ----------
n0, n1 = bell(92, 22, 60, 108), bell(156, 22, 60, 108)
tau = 128
card(4, cat="THEOREM", title="Neyman–Pearson: Fewest Misses for a Capped False-Alarm Rate",
     parts=[L(22, 108, 230, 108, 0.9),
            area(n0, tau, 200, 108, G4), area(n1, 60, tau, 108, G2),
            curve(n0, 26, 200, 1.1, "4 2"), curve(n1, 62, 226, 1.1),
            L(tau, 108, tau, 34, 0.9), N(tau, 30, "τ: ℓ(x) = k", 6.5),
            N(58, 58, "p(x | raw)", 6.5, "end"), N(190, 58, "p(x | ripe)", 6.5, "start"),
            N(170, 121, "α: raw sold as ripe", 6.3), L(150, 117, tau + 6, 104, 0.5),
            N(70, 121, "β: ripe held back", 6.3), L(92, 117, tau - 8, 104, 0.5),
            N(126, 137, "fix α; then hNP has the least β among all h with type I ≤ α", 6.6)],
     cap="Call ripe when the likelihood ratio passes k, i.e. sweetness above τ. τ is set so that exactly a share α of "
         "raw mangoes is sold as ripe (dark tail). No other rule with that cap holds back fewer ripe ones (light tail).",
     core=[r"<strong>Errors:</strong> type I $=P[h=1\mid C_0]$ (false positive), type II $=P[h=0\mid C_1]$ (false negative).",
           r"<strong>Rule:</strong> $h_{NP}(x)=1$ iff $\frac{p_{x\mid1}(x)}{p_{x\mid0}(x)}\gt k$, with $k$ chosen so that type I $=\alpha$.",
           r"<strong>Proof:</strong> $\int(h_{NP}-h)(p_{x\mid1}-kp_{x\mid0})\,dx\ge0$ pointwise, so $P[h_{NP}=1\mid C_1]-P[h=1\mid C_1]\ge k(\alpha-P[h=1\mid C_0])\ge0$."],
     math_=r"$$h_{NP}(x)=\mathbb 1\!\left[\frac{p_{x\mid1}(x)}{p_{x\mid0}(x)}\gt k\right],\qquad P\Big[\tfrac{p_{x\mid1}}{p_{x\mid0}}\le k\;\Big|\;C_0\Big]=1-\alpha$$",
     conn="<strong>A cap on sour sales.</strong> The stall promises that at most 5% of raw mangoes get sold as ripe. Within "
          "that promise, the ratio test sells the most ripe ones; any other rule keeping the promise holds back more.",
     trap="Choosing $k$ from priors and costs as in the Bayes rule: in Neyman–Pearson no priors or costs appear; $k$ is "
          "fixed by the allowed type I error $\\alpha$.",
     kind="THEOREM",
     statement=stmt("Neyman–Pearson lemma.",
                    ["Let $h_{NP}(x)=1$ iff $p_{x\\mid1}(x)/p_{x\\mid0}(x)\\gt k$, with $k$ such that $P[h_{NP}=1\\mid C_0]=\\alpha$.",
                     "Then for every $h$ with $P[h=1\\mid C_0]\\le\\alpha$:",
                     ("$P[h_{NP}=0\\mid C_1]\\le P[h=0\\mid C_1]$.", 1),
                     "Proof: $(h_{NP}-h)(p_{x\\mid1}-kp_{x\\mid0})\\ge0$ for every $x$, so integrating,",
                     ("$P[h_{NP}=1\\mid C_1]-P[h=1\\mid C_1]\\ge k\\big(\\alpha-P[h=1\\mid C_0]\\big)\\ge0$.", 1)],
                    "Tutorial 5, Problem 1"),
     hint="You may sell at most 5% of raw mangoes as ripe. Which mangoes should use up that 5% budget first?",
     bd=[r"<strong>$p_{x\mid1}/p_{x\mid0}\gt k$ = best value for money.</strong> Spend the false-alarm budget where ripe is most likely relative to raw.",
         r"<strong>$P[h=1\mid C_0]=\alpha$ = the cap.</strong> $k$ is tuned until exactly $\alpha$ of the raw class is called ripe.",
         r"<strong>$(h_{NP}-h)(p_1-kp_0)\ge0$ = the proof.</strong> Where $h_{NP}=1$ both factors are $\ge0$; where $h_{NP}=0$ both are $\le0$."])

# ---------- 5.05 ROC and d' ----------
sx = lambda fpr: 34 + fpr * 96
sy = lambda tpr: 118 - tpr * 96
roc = lambda d: "M " + " L ".join(
    f"{sx(fp):.1f} {sy(Phi(Phi_inv(fp) + d)):.1f}" for fp in [0.0005] + [i / 40 for i in range(1, 40)] + [0.9995])
card(5, cat="EVALUATION", title="The ROC Curve and Discriminability d′",
     parts=[A(34, 118, 136, 118, 0.9), A(34, 118, 34, 16, 0.9),
            N(136, 128, "false-positive rate e₁", 6.3, "end"), N(37, 14, "true-positive rate 1 − e₀", 6.3, "start"),
            L(sx(0), sy(0), sx(1), sy(1), 0.6, "2 2"),
            P(roc(1.0), "none", 1.0, "4 2"), P(roc(2.2), "none", 1.1),
            C(sx(0.16), sy(Phi(Phi_inv(0.16) + 2.2)), 2, "#000"),
            N(46, 49, "d′ = 2.2", 6.0, "start"), N(96, 44, "d′ = 1", 6.3),
            N(sx(0.78), sy(0.62) + 6, "chance", 6.3),
            N(148, 30, "lower τ: up and right", 6.3, "start"),
            N(148, 48, "d′ = |μ₁ − μ₀| / σ", 6.6, "start"),
            N(148, 58, "same for every τ", 6.3, "start"),
            N(148, 80, "precision", 6.3, "start"), N(160, 90, "= TP / (TP + FP)", 6.3, "start"),
            N(148, 104, "recall = TPR", 6.3, "start"), N(160, 114, "= TP / (TP + FN)", 6.3, "start")],
     cap="Each threshold τ on sweetness gives one point (false-positive rate, true-positive rate); sweeping τ traces the "
         "ROC curve (dot: one threshold). Better separated classes (larger d′) bow the curve toward the top-left corner.",
     core=[r"<strong>Rates:</strong> decide ripe if $x\gt\tau$; $e_1=P[x\gt\tau\mid C_0]$ (false-positive rate), $e_0=P[x\le\tau\mid C_1]$; TPR $=1-e_0$.",
           r"<strong>ROC:</strong> as $\tau$ varies, $(e_1,1-e_0)$ traces a curve; pick the operating point. Precision $=\frac{TP}{TP+FP}$, recall $=\frac{TP}{TP+FN}$.",
           r"<strong>Gaussian, equal $\sigma$:</strong> $\Phi^{-1}(1-e_1)=\frac{\tau-\mu_0}\sigma$, $\Phi^{-1}(e_0)=\frac{\tau-\mu_1}\sigma$; their difference $d'=\frac{|\mu_1-\mu_0|}\sigma$ does not depend on $\tau$."],
     math_=r"$$d'=\Big|\Phi^{-1}(1-e_1)-\Phi^{-1}(e_0)\Big|=\frac{|\mu_1-\mu_0|}{\sigma}$$",
     conn="<strong>Strict or lenient sorter.</strong> A high sweetness bar rarely sells a raw mango but holds back many "
          "ripe ones; a low bar does the opposite. The ROC shows every such trade at once; d′ says how good the trades can get.",
     trap="Reading a single point as the classifier's quality: one point is one threshold. Discriminability $d'$ (or the "
          "whole curve) is the threshold-free measure; recall is the TPR, not the precision.",
     kind="DEFINITION",
     statement=stmt("ROC curve and discriminability.",
                    ["Decide $C_1$ iff $x\\gt\\tau$. Let $e_1=P[x\\gt\\tau\\mid C_0]$ and $e_0=P[x\\le\\tau\\mid C_1]$.",
                     "The ROC curve is $\\{(e_1(\\tau),\\,1-e_0(\\tau)):\\tau\\in\\mathbb R\\}$.",
                     "For $p(x\\mid C_i)=\\mathcal N(\\mu_i,\\sigma^2)$:",
                     ("$e_1=1-\\Phi\\big(\\frac{\\tau-\\mu_0}\\sigma\\big)$, $e_0=\\Phi\\big(\\frac{\\tau-\\mu_1}\\sigma\\big)$,", 1),
                     ("and $d'=\\big|\\Phi^{-1}(1-e_1)-\\Phi^{-1}(e_0)\\big|=\\frac{|\\mu_1-\\mu_0|}\\sigma$ for every $\\tau$.", 1)],
                    "Tutorial 6, Problems 1–2"),
     hint="Slide the sweetness bar from very strict to very lenient and plot both error rates. What stays fixed?",
     bd=[r"<strong>$e_1$ = raw sold as ripe.</strong> The false-positive rate, on the horizontal axis.",
         r"<strong>$1-e_0$ = ripe correctly sold.</strong> The true-positive rate (recall), on the vertical axis.",
         r"<strong>$d'$ = separation in $\sigma$ units.</strong> One number for the whole curve; larger is better."])

STORY = {
    60501: ("STORY 5 · STEP 1 · THE MIX MOVES", "Freeze a rule and vary the prior: its risk is a <b>straight line</b>, tangent to the concave Bayes-risk curve.",
            [[60407, "Bayes with known priors"], [60403, "costs"]], [[60502, "guard against the worst mix"]]),
    60502: ("STORY 5 · STEP 2 · MINIMAX", "With the prior unknown, make the line <b>flat</b>: equal weighted errors, the best worst case.",
            [[60501, "risk is linear in the prior"]], [[60503, "two Gaussians, worked"]]),
    60503: ("STORY 5 · STEP 3 · WORKED", "For two Gaussians the minimax cut is <b>a = (μ₀σ₁ + μ₁σ₀)/(σ₀ + σ₁)</b>.",
            [[60502, "minimax condition"], [60405, "the Bayes boundary"]], [[60504, "cap one error instead"]]),
    60504: ("STORY 5 · STEP 4 · A CAP", "Cap the false alarms at α; the <b>likelihood-ratio test</b> then misses least.",
            [[60404, "the same ratio in Bayes"], [60503, "minimax"]], [[60505, "every threshold at once"]]),
    60505: ("STORY 5 · STEP 5 · ROC", "Sweep the threshold to get the <b>ROC curve</b>; d′ measures separation independent of the threshold.",
            [[60504, "one threshold"], [60406, "Bayes error"]], [[60601, "next: hidden varieties"]]),
}
