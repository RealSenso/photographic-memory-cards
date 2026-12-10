"""PRNN topic 10: generalisation and the bias-variance decomposition (Week 6 L12).
Mango stall: a sweetness rule fitted to one crate, judged on the next crate; hᴅ is the rule learned from crate D."""
import math, random
from prnn_lib import *

T10 = 10
CARDS = []
def card(k, **kw): CARDS.append(make(T10, k, **kw))


def legend(y, items, sz=6.3):
    out = ""
    for x, d, lab in items:
        out += L(x, y, x + 12, y, 1.0, d) + N(x + 15, y + 2.5, lab, sz, "start")
    return out


# ---------- 10.01 generalisation ----------
rnd = random.Random(5)
ft = lambda x: 66 - 26 * math.sin((x - 30) / 34)
trx = [36, 62, 88, 114, 140, 166, 192, 218]
tr = [(x, ft(x) + rnd.gauss(0, 10)) for x in trx]
tex = [50, 76, 101, 127, 153, 179, 205]
te = [(x, ft(x) + rnd.gauss(0, 10)) for x in tex]
look = lambda x: next(y0 + (y1 - y0) * (x - x0) / (x1 - x0) for (x0, y0), (x1, y1) in zip(tr, tr[1:]) if x0 <= x <= x1)
card(1, cat="GENERALISATION", title="Generalisation: Training Error Is Not the Goal",
     parts=[axes(26, 112, 226, 14, "colour x", "sweetness"),
            curve(ft, 30, 222, 0.7, "1 2"),
            P("M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in tr), "none", 1.1),
            "".join(L(x, y, x, look(x), 0.6, "2 1.5") for x, y in te),
            "".join(m(x, y, True, 2.6) for x, y in tr), "".join(m(x, y, False, 2.6) for x, y in te),
            legend(127, [(28, None, "ĥ fitted to crate 1"), (118, "1 2", "true E[Y | x]")]),
            N(120, 141, "grey: crate 1 (train), error 0;  white: crate 2 (test), misses dashed", 6.3)],
     cap="A rule that joins every training mango (grey) has zero training error, yet misses the next crate's mangoes "
         "(white) by the dashed gaps. ERM's minimiser need not minimise the true risk.",
     core=[r"<strong>Gap:</strong> ERM minimises $\hat R(h)$ on $D$; the goal is the true risk $R(h)=\mathbb E\,L(h(X),Y)$, and $\arg\min\hat R$ need not minimise $R$.",
           r"<strong>Protocol:</strong> train on $D_{train}$, measure on an independent $D_{test}$, both iid from $P_{XY}$; the test error estimates $R(h_D)$.",
           r"<strong>Learned rule:</strong> $h_D$ depends on the random sample $D$, so its error is itself random; we study $\mathbb E_D$ of it."],
     math_=r"$$\hat h=\arg\min_{h\in\mathcal H}\frac1n\sum_{(x_i,y_i)\in D_{train}}L(h(x_i),y_i),\qquad R(\hat h)\approx\frac1{m}\sum_{(x_j,y_j)\in D_{test}}L(\hat h(x_j),y_j)$$",
     conn="<strong>Memorising one crate.</strong> A rule that remembers every mango in today's crate scores perfectly on it. "
          "Tomorrow's crate comes from the same orchard but different trees, and the memorised wiggles are wrong there.",
     trap="Reporting training error as performance: it is biased low, often to zero for flexible models. Only error "
          "on data not used for fitting estimates the true risk.",
     kind="DEFINITION",
     statement=stmt("Generalisation.",
                    ["Let $D_{train},D_{test}\\overset{\\text{iid}}{\\sim}P_{XY}$ be independent, and $h_D=\\arg\\min_{h\\in\\mathcal H}\\hat R_{D_{train}}(h)$.",
                     "The quantity of interest is the true risk $R(h_D)=\\mathbb E_{P_{XY}}L(h_D(X),Y)$,",
                     ("estimated by the test error $\\hat R_{D_{test}}(h_D)$, not by $\\hat R_{D_{train}}(h_D)$.", 1),
                     "$h_D$ is random through $D$; its expected error $\\mathbb E_D R(h_D)$ is analysed next."],
                    "Week 6, Lecture 12"),
     hint="A rule scores perfectly on the crate it was tuned on. Why doesn't that tell you how it will do tomorrow?",
     bd=[r"<strong>$\hat R_{D_{train}}$ = score on the tuning crate.</strong> Optimistic: the rule has seen these mangoes.",
         r"<strong>$\hat R_{D_{test}}$ = score on a fresh crate.</strong> An honest estimate of $R$.",
         r"<strong>$h_D$ = depends on the crate.</strong> A different crate gives a different rule."])

# ---------- 10.02 average hypothesis ----------
hs = lambda x: 36 + 0.0055 * (x - 125) ** 2
fits = [(62, 0.12), (56, -0.10), (68, 0.05), (60, -0.05), (64, -0.02)]
cbar = sum(c for c, _ in fits) / 5
sbar = sum(s for _, s in fits) / 5
card(2, cat="GENERALISATION", title="The Average Hypothesis h̄ = E over Crates of hᴅ",
     parts=[axes(26, 112, 226, 14, "colour x", "sweetness"),
            curve(hs, 30, 222, 1.0, "1 2"),
            "".join(L(30, c + s * (30 - 125), 222, c + s * (222 - 125), 0.6, "3 2") for c, s in fits),
            L(30, cbar + sbar * (30 - 125), 222, cbar + sbar * (222 - 125), 1.2),
            N(126, 28, "h*(x) = E[Y | x]", 6.5),
            legend(127, [(28, "3 2", "hᴅ: one crate each"), (110, None, "h̄ = their average")]),
            N(120, 141, "h̄(x) = E over D of hᴅ(x);  straight lines cannot reach the curve", 6.4)],
     cap="Five straight-line rules, each fitted to a different crate (dashed). Their average h̄ (solid) is still a straight "
         "line, so it differs from the best possible rule h* (dotted) however many crates you average.",
     core=[r"<strong>Learned rule:</strong> $h_D$ is the hypothesis ERM returns on dataset $D$; it varies with $D$.",
           r"<strong>Average hypothesis:</strong> $\bar h(x)=\mathbb E_D[h_D(x)]$, the rule you would get on average over datasets of size $n$.",
           r"<strong>Target:</strong> for squared loss the best rule is $h^*(x)=\mathbb E[Y\mid x]$; $\bar h-h^*$ is the bias, $h_D-\bar h$ the fluctuation."],
     math_=r"$$\bar h(x)=\mathbb E_D\big[h_D(x)\big],\qquad h^*(x)=\mathbb E[Y\mid X=x]$$",
     conn="<strong>Many vendors, many crates.</strong> Give a straight-line sorter to a hundred vendors, each with their own "
          "crate, and average the rules they end up with. That average is still a line; the real trend is a curve.",
     trap="Confusing $\\bar h$ with $h^*$: averaging over datasets removes the scatter, not the limitation of the "
          "hypothesis class. $\\bar h$ lies in (the convex hull of) $\\mathcal H$; $h^*$ need not.",
     kind="DEFINITION",
     statement=stmt("Average hypothesis.",
                    ["Let $h_D$ be the hypothesis learned from a dataset $D$ of $n$ iid samples.",
                     "The average hypothesis is $\\bar h(x)=\\mathbb E_D[h_D(x)]$.",
                     "Under squared loss the optimal rule is $h^*(x)=\\mathbb E[Y\\mid x]$."],
                    "Week 6, Lecture 12"),
     hint="Every crate gives a slightly different line. What do you get if you average the lines?",
     bd=[r"<strong>$h_D$ = one crate's rule.</strong> Random, because the crate is.",
         r"<strong>$\mathbb E_D[h_D(x)]$ = the average rule.</strong> Removes crate-to-crate scatter.",
         r"<strong>$h^*=\mathbb E[Y\mid x]$ = the best rule.</strong> What we would like $\bar h$ to be."])

# ---------- 10.03 the decomposition ----------
dx = [70, 78, 84, 90, 95, 101, 108]
card(3, cat="THEOREM", title="Bias–Variance Decomposition",
     parts=[L(20, 108, 228, 108, 0.9), N(228, 120, "prediction at one x", 6.3, "end"),
            "".join(C(x, 52, 2.4, G3, 0.8) for x in dx), N(44, 55, "hᴅ(x)", 6.5, "end"),
            brace_h(70, 108, 40, "variance", 6.5),
            curve(bell(160, 14, 40, 108), 120, 200, 1.0, "4 2"), N(196, 84, "p(y | x)", 6.3, "start"),
            brace_h(146, 174, 62, "noise", 6.5),
            L(89, 82, 89, 108, 0.5, "1 2"), L(160, 82, 160, 108, 0.5, "1 2"),
            P("M 89 86 L 89 82 L 160 82 L 160 86", "none", 0.8), N(124.5, 79, "bias", 6.5),
            tick(89, 108, "h̄(x)"), tick(160, 108, "h*(x)"),
            N(120, 131, "E(hᴅ(x) − y)² = E(hᴅ − h̄)² + (h̄ − h*)² + E(h* − y)²", 6.6),
            N(120, 142, "variance + bias² + noise   (the cross terms vanish)", 6.5)],
     cap="At one colour x: the predictions of rules from different crates (dots) scatter around their mean h̄ (variance); "
         "h̄ sits away from the best h* (bias); and the true sweetness scatters around h* (noise).",
     core=[r"<strong>Split:</strong> $h_D-y=(h_D-\bar h)+(\bar h-h^*)+(h^*-y)$; square and take $\mathbb E_D\mathbb E_{XY}$.",
           r"<strong>Cross terms vanish:</strong> $\mathbb E_D[h_D-\bar h]=0$, and $\mathbb E_{Y\mid x}[h^*-Y]=0$ since $h^*=\mathbb E[Y\mid x]$.",
           r"<strong>Result:</strong> expected test error $=$ variance $+$ bias$^2$ $+$ noise; only the first two depend on the model."],
     math_=r"$$\mathbb E_D\mathbb E_{XY}(h_D-y)^2=\underbrace{\mathbb E_D\mathbb E_X(h_D-\bar h)^2}_{\text{variance}}+\underbrace{\mathbb E_X(\bar h-h^*)^2}_{\text{bias}^2}+\underbrace{\mathbb E_{XY}(h^*-y)^2}_{\text{noise}}$$",
     conn="<strong>Three reasons a guess is off.</strong> Your rule depends on which crate you got (variance); even the "
          "average rule is the wrong shape (bias); and two mangoes of the same colour differ in sweetness anyway (noise).",
     trap="Hoping more data removes all error: more data shrinks variance, a richer model shrinks bias, but the noise "
          "$\\mathbb E(h^*-y)^2$ is irreducible.",
     kind="THEOREM",
     statement=stmt("Bias–variance decomposition (squared loss).",
                    ["Let $\\bar h(x)=\\mathbb E_D[h_D(x)]$ and $h^*(x)=\\mathbb E[Y\\mid x]$. Then",
                     ("$\\mathbb E_D\\mathbb E_{XY}(h_D(X)-Y)^2=\\mathbb E_D\\mathbb E_X(h_D-\\bar h)^2+\\mathbb E_X(\\bar h-h^*)^2+\\mathbb E_{XY}(h^*-Y)^2$,", 1),
                     "i.e. variance $+$ bias$^2$ $+$ noise.",
                     "The cross terms vanish because $\\mathbb E_D[h_D-\\bar h]=0$ and $\\mathbb E[h^*(X)-Y\\mid X]=0$."],
                    "Week 6, Lecture 12"),
     hint="Insert h̄ and h* between your prediction and the truth. Which products average to zero?",
     bd=[r"<strong>$\mathbb E_D(h_D-\bar h)^2$ = variance.</strong> Sensitivity to the crate; independent of $h^*$.",
         r"<strong>$(\bar h-h^*)^2$ = bias².</strong> How far the average rule is from the best; set by the hypothesis class.",
         r"<strong>$\mathbb E(h^*-y)^2$ = noise.</strong> Label scatter at fixed $x$; no model removes it."])

# ---------- 10.04 worked: constant vs lookup table ----------
rnd = random.Random(9)
q = lambda u: 96 - 0.007 * u ** 2
lu = [15, 40, 65, 90]
lpts = [(14 + u, q(u) + rnd.gauss(0, 6)) for u in lu]
A_ = [(126 + u, q(u) + rnd.gauss(0, 8)) for u in (8, 33, 58, 83)]
B_ = [(126 + u, q(u) + rnd.gauss(0, 8)) for u in (20, 45, 70, 95)]
card(4, cat="WORKED EXAMPLE", title="Worked: Constant Rule vs Lookup Table",
     parts=[L(14, 100, 114, 100, 0.9), L(126, 100, 226, 100, 0.9),
            curve(lambda x: q(x - 14), 14, 114, 0.6, "1 2"), curve(lambda x: q(x - 126), 126, 226, 0.6, "1 2"),
            L(14, 68, 114, 68, 1.1), "".join(m(x, y, True, 2.4) for x, y in lpts),
            P("M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in A_), "none", 1.0),
            P("M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in B_), "none", 1.0, "4 2"),
            "".join(m(x, y, True, 2.4) for x, y in A_), "".join(m(x, y, False, 2.4) for x, y in B_),
            N(64, 16, "h₁(x) = 2 (constant)", 6.5), N(176, 16, "h₂ = lookup table", 6.5),
            N(64, 112, "bias high, variance 0", 6.3), N(176, 112, "bias 0, variance high", 6.3),
            N(120, 129, "data: y = a x² + b + ε  (dotted: the true curve)", 6.5),
            N(120, 141, "h₂ from two crates (solid, dashed) disagree everywhere", 6.4)],
     cap="Sweetness follows a quadratic in colour plus noise. Left: a constant guess ignores the data: same rule for every "
         "crate, but wrong shape. Right: a lookup table copies each crate: right on average, but crate-to-crate it swings.",
     core=[r"<strong>Data:</strong> $y=ax^2+b+\epsilon$, $\epsilon$ zero-mean noise.",
           r"<strong>$h_1(x)=2$:</strong> does not depend on $D$, so variance $=0$; but $\bar h=2\ne h^*$, so bias is high.",
           r"<strong>$h_2$ = lookup table:</strong> returns the stored $y$ for each $x$; on average $\bar h=h^*$ (bias $0$) but it copies the noise, so variance is high."],
     math_=r"$$h_1:\ \mathbb E_D(h_1-\bar h_1)^2=0,\ (\bar h_1-h^*)^2\text{ large};\qquad h_2:\ \bar h_2=h^*,\ \mathbb E_D(h_2-\bar h_2)^2=\sigma^2_\epsilon$$",
     conn="<strong>Two lazy vendors.</strong> One quotes the same sweetness for every mango, whatever the crate. The other "
          "quotes exactly what the last mango of that colour tasted like. One never changes, the other never settles.",
     trap="Thinking zero training error means zero bias and therefore a good model: the lookup table has zero bias and "
          "zero training error, yet its variance (it copies every noise draw) makes its test error large.",
     kind="WORKED EXAMPLE",
     statement=stmt("Two extreme hypotheses.",
                    ["Let $y=ax^2+b+\\epsilon$ with $\\mathbb E\\epsilon=0$, $\\mathrm{Var}\\,\\epsilon=\\sigma^2$.",
                     "$h_1(x)=2$: variance $0$, bias$^2=\\mathbb E_X(2-ax^2-b)^2$, large unless $ax^2+b\\approx2$.",
                     "$h_2$ (lookup table returning the stored $y$): $\\bar h_2=h^*$, bias $0$,",
                     ("but variance $=\\sigma^2$, since it reproduces the noise of each dataset.", 1)],
                    "Week 6, Lecture 12"),
     hint="One rule ignores the crate entirely; the other copies it exactly. Which error term does each make zero?",
     bd=[r"<strong>$h_1=2$ = ignores the data.</strong> No variance, all bias.",
         r"<strong>$h_2$ = memorises the data.</strong> No bias, all variance.",
         r"<strong>$ax^2+b$ = the truth.</strong> A good model class bends like it without copying the noise."])

# ---------- 10.05 complexity U-curve ----------
bias2 = lambda x: 60 * math.exp(-(x - 30) / 35)
var = lambda x: 3 * math.exp((x - 30) / 60)
noise = 12
test = lambda x: bias2(x) + var(x) + noise
train = lambda x: 72 * math.exp(-(x - 30) / 45)
xmin = min(range(30, 222), key=test)
card(5, cat="MODEL SELECTION", title="Underfitting, Overfitting and the U-Shaped Test Error",
     parts=[axes(26, 110, 226, 14, "model complexity", "error"),
            curve(lambda x: 110 - test(x), 30, 220, 1.1),
            curve(lambda x: 110 - train(x), 30, 220, 1.0, "4 2"),
            curve(lambda x: 110 - bias2(x), 30, 220, 0.8, "1 2"),
            curve(lambda x: 110 - var(x), 30, 220, 0.8, "6 2 1 2"),
            L(30, 110 - noise, 220, 110 - noise, 0.4, "1 3"), N(222, 95, "noise", 6.0, "end"),
            L(xmin, 110, xmin, 110 - test(xmin), 0.5, "1 2"),
            N(70, 24, "underfit", 6.5), N(xmin, 24, "best", 6.5), N(194, 24, "overfit", 6.5),
            legend(127, [(26, None, "test"), (70, "4 2", "train"), (118, "1 2", "bias²"), (170, "6 2 1 2", "variance")]),
            N(120, 141, "bias falls and variance rises with complexity", 6.4)],
     cap="As the sweetness rule gets more flexible, training error (dashed) keeps falling; bias² falls and variance rises, "
         "so test error (solid) falls then rises. Work near the bottom of the U.",
     core=[r"<strong>Low complexity:</strong> high bias, low variance: train and test error both high (underfitting).",
           r"<strong>High complexity:</strong> low bias, high variance: train error near 0, test error rising (overfitting).",
           r"<strong>Practice:</strong> pick complexity at the bottom of the test-error U; a common recipe is to start over-parametrised (low bias) and add regularisation."],
     math_=r"$$\underbrace{\mathbb E\,(\text{test error})}_{\text{U-shaped}}=\underbrace{\text{bias}^2}_{\downarrow\text{ complexity}}+\underbrace{\text{variance}}_{\uparrow\text{ complexity}}+\text{noise}$$",
     conn="<strong>How fancy should the rule be?</strong> A one-number rule misses the trend; a rule with a dial for every "
          "mango chases the crate's quirks. The best sorter for tomorrow is somewhere in between.",
     trap="Choosing complexity by training error: it always prefers the most complex model. Use held-out error, where "
          "the U shows up.",
     kind="PROPOSITION",
     statement=stmt("Model complexity trade-off.",
                    ["As the hypothesis class grows, bias$^2$ decreases and variance increases.",
                     "Training error decreases monotonically; test error $=$ bias$^2+$ variance $+$ noise is typically U-shaped.",
                     "Underfitting: high bias, low variance. Overfitting: low bias, high variance.",
                     "Operate at the minimum of the test error."],
                    "Week 6, Lecture 12"),
     hint="Make the sweetness rule more and more flexible. What happens to the error on the crate, and on the next crate?",
     bd=[r"<strong>$\text{bias}^2\downarrow$ = more flexible shapes.</strong> The average rule can reach the truth.",
         r"<strong>$\text{variance}\uparrow$ = more sensitivity.</strong> Each crate's quirks get copied.",
         r"<strong>$\min(\text{bias}^2+\text{variance})$ = the sweet spot.</strong> Found on held-out data, not training data."])

STORY = {
    61001: ("STORY 10 · STEP 1 · TOMORROW'S CRATE", "Zero training error is not the goal; the <b>true risk</b> on new data is.",
            [[60906, "a fitted line"], [60302, "ERM vs risk"]], [[61002, "average over crates"]]),
    61002: ("STORY 10 · STEP 2 · THE AVERAGE RULE", "Average the learned rule over crates: <b>h̄</b>, still in the model class.",
            [[61001, "generalisation"], [60304, "h* = E[Y | x]"]], [[61003, "split the error"]]),
    61003: ("STORY 10 · STEP 3 · THREE PARTS", "Expected error = <b>variance + bias² + noise</b>; the cross terms vanish.",
            [[61002, "h̄ and h*"]], [[61004, "two extremes"]]),
    61004: ("STORY 10 · STEP 4 · WORKED", "A constant has only bias; a <b>lookup table</b> has only variance.",
            [[61003, "the decomposition"]], [[61005, "the trade-off curve"]]),
    61005: ("STORY 10 · STEP 5 · THE U", "Complexity trades bias for variance; test error is <b>U-shaped</b>.",
            [[61004, "extremes"], [60803, "the bandwidth trade-off"]], [[61101, "next: regularisation"]]),
}
