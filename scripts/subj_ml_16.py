"""ML topic 16 (lecture note 19): boosting. Weak to strong learners, functional gradient descent, gradient boosted
regression trees, AdaBoost (exponential loss, step size, re-weighting) and its training-error bound.
Mango picture: a team of quick rules of thumb, each new one focusing on the mangoes the team still gets wrong."""
from ml_lib import *

TOPIC = 16

def d1():
    out = ""
    for k in range(3):
        x = 24 + k * 58
        out += R(x, 24, 46, 40, "#fff", 0.8) + L(x + 12 + k * 10, 26, x + 12 + k * 10, 62, 1)
        out += N(x + 23, 74, f"α{'₁₂₃'[k]} h{'₁₂₃'[k]}", 6.5) + (N(x + 52, 46, "+", 8) if k < 2 else "")
    out += N(206, 46, "=", 8)
    out += R(24, 84, 192, 30, "#fff", 0.8) + P("M 40 86 L 40 96 L 70 96 L 70 104 L 110 104 L 110 92 L 160 92 L 160 112", w=1.2)
    return (out + N(120, 124, "H = ∑ₜ αₜhₜ: many crude cuts make a fine boundary", 6.3)
            + N(120, 138, "each hₜ only slightly better than chance", 6.3))

def d2():
    out = L(20, 72, 220, 72, 0.6) + N(220, 104, "training points", 6.2, "end")
    xs = [36, 62, 88, 114, 140, 166, 192]
    r = [-18, 10, -24, 14, 20, -8, -16]
    for x, v in zip(xs, r):
        out += arrow(x, 72, x, 72 - v * 1.2, 0.8)
    return (out + N(120, 22, "rᵢ = ∂ℓ/∂H(xᵢ): how each prediction should move", 6.3)
            + N(120, 120, "pick h with ∑ rᵢ h(xᵢ) < 0, step H ← H + α h", 6.3)
            + N(120, 136, "gradient descent where the steps are functions", 6.3))

def d3():
    out = ax(24, 112, 226, 18)
    pts = [(36, 84), (52, 70), (68, 78), (84, 56), (100, 62), (116, 44), (132, 52), (148, 38), (164, 46), (180, 30), (196, 40), (212, 32)]
    H = lambda x: 84 - 0.24 * (x - 36)
    out += curve(H, 30, 220, w=0.8, d="4 2")
    for x, y in pts:
        out += C(x, y, 1.6, "#000") + L(x, y, x, H(x), 0.6)
    return (out + N(222, 124, "yellowness", 6.3, "end") + N(30, 18, "°Brix", 6.3, "start")
            + N(160, 98, "current H (dashed)", 6.2) + N(70, 34, "residuals tᵢ = yᵢ − H(xᵢ)", 6.2, "start")
            + N(120, 136, "fit the next tree to the residuals", 6.3))

def d4():
    out = plane(xl="colour", yl="softness")
    pts = [(40, 40, True, 1), (64, 32, True, 1), (90, 50, True, 1), (150, 92, False, 1), (190, 84, False, 1), (176, 40, True, 2.2), (70, 90, False, 2.2), (130, 60, False, 1), (110, 30, True, 1)]
    for x, y, sw, s in pts:
        out += mango(x, y, sw, s)
    out += dash(120, 112, 120, 18, 0.9)
    return (out + N(176, 26, "missed → heavier", 6.2) + N(70, 106, "missed → heavier", 6.2)
            + N(120, 136, "next stump minimises the weighted error ε", 6.3) + legend(30, 126))

def d5():
    out = ax(24, 112, 226, 18)
    eps = lambda x: (x - 24) / 202 * 0.5
    out += curve(lambda x: 112 - 15 * math.log((1 - eps(x)) / eps(x)), 28, 226)
    return (out + N(226, 124, "ε (0 to ½)", 6.3, "end") + N(30, 18, "α", 6.5, "start")
            + N(120, 50, "α = ½ ln((1 − ε)/ε)", 6.8) + N(120, 64, "ε → ½: α → 0", 6.3)
            + N(120, 136, "then wᵢ ← wᵢ e^(−α h(xᵢ) yᵢ) / (2√(ε(1 − ε)))", 6))

def d6():
    out = ax(24, 112, 226, 18)
    out += curve(lambda x: 112 - 86 * math.exp(-(x - 24) / 40), 26, 222)
    out += poly([(26, 80), (44, 80), (44, 94), (64, 94), (64, 104), (90, 104), (90, 112), (222, 112)], 1, "3 2")
    return (out + N(222, 124, "boosting rounds T", 6.3, "end") + N(30, 18, "training", 6.3, "start")
            + N(120, 40, "exponential loss ≤ n(1 − 4c²)^(T/2) (solid)", 6.2)
            + N(160, 104, "0/1 error (dashed)", 6.2) + N(120, 136, "zero training error after O(log n) rounds", 6.3))

CARDS = {
1: dict(cat="IDEA", title="Boosting: Weak Learners Make a Strong One", d=d1, kind="DEFINITION",
  stmt=st("Boosting.", [
      "Question (Kearns, Valiant): can weak learners, only slightly better than chance, be combined into a strong learner?",
      "Answer (Schapire): yes, by an ensemble $H_T(\\mathbf x)=\\sum_{t=1}^T\\alpha_th_t(\\mathbf x)$ built iteratively,",
      "> each $h_t$ trained to fix what $H_{t-1}$ still gets wrong.",
      "Boosting reduces bias (bagging reduces variance); typical weak learners are shallow trees or stumps."], "CS 4780 lecture 19"),
  hint="One quick rule of thumb is barely better than guessing. Can a team of them pick mangoes well?",
  bd=["<strong>$h_t$ = a weak rule.</strong> “Yellow → sweet”: right a bit more than half the time.",
      "<strong>$\\alpha_t$ = its vote.</strong> Better rules get louder votes.",
      "<strong>iterative = each fixes the last.</strong> Unlike bagging, the rules are built in sequence."],
  conn="<strong>A team of rules of thumb.</strong> “Yellow means sweet” is a crude rule. Add “unless it is rock-hard”, then “or it smells strongly”, each rule focusing on the mangoes the team still gets wrong. Together the crude cuts trace out a fine boundary.",
  cap="Three crude stumps α₁h₁, α₂h₂, α₃h₃, each a single cut, add up to H_T = ∑αₜhₜ, whose boundary is a fine staircase. Each hₜ is only slightly better than chance.",
  core=["<strong>Additive model</strong> built greedily.",
        "<strong>Bias reduction:</strong> simple learners, complex ensemble.",
        "<strong>Sequential,</strong> unlike the parallel bagging."],
  math="$$H_T(\\mathbf x)=\\sum_{t=1}^T\\alpha_t\\,h_t(\\mathbf x)$$",
  trap="Boosting targets bias; bagging targets variance. Boosting deep trees can overfit."),
2: dict(cat="FRAMEWORK", title="Boosting as Gradient Descent in Function Space", d=d2, kind="PROPOSITION",
  stmt=st("Functional gradient descent.", [
      "Minimise $\\ell(H)=\\frac1n\\sum_i\\ell(H(\\mathbf x_i),y_i)$ over functions $H$ by steps $H_{t+1}=H_t+\\alpha h_{t+1}$.",
      "First-order Taylor: $\\ell(H+\\alpha h)\\approx\\ell(H)+\\alpha\\sum_ir_ih(\\mathbf x_i)$ with $r_i=\\frac{\\partial\\ell}{\\partial H(\\mathbf x_i)}$.",
      "So pick $h_{t+1}=\\operatorname{argmin}_{h\\in\\mathbb H}\\sum_ir_ih(\\mathbf x_i)$ (the weak learner, given the $r_i$),",
      "> and stop when $\\sum_ir_ih(\\mathbf x_i)\\ge0$: no weak learner decreases the loss."], "CS 4780 lecture 19"),
  hint="Each tasted mango tells you which way its prediction should move. Which rule of thumb best follows those wishes?",
  bd=["<strong>$r_i$ = gradient at point $i$.</strong> How the loss changes if $H(\\mathbf x_i)$ grows.",
      "<strong>$\\sum_ir_ih(\\mathbf x_i)\\lt0$ = a descent direction.</strong> $h$ points against the gradient.",
      "<strong>$\\alpha$ = step size.</strong> Constant, or by line search."],
  conn="<strong>Steps that are rules.</strong> In ordinary gradient descent each step moves the weights; here each step adds a new rule of thumb. Every mango says “predict me higher” or “lower”, and the next rule is the one that best agrees with those wishes.",
  cap="Each training point's gradient rᵢ = ∂ℓ/∂H(xᵢ) says how its prediction should move (arrows). The next weak learner h is chosen with ∑rᵢh(xᵢ) < 0, and H ← H + αh.",
  core=["<strong>Generic:</strong> any differentiable loss, any weak learner.",
        "<strong>The weak learner</strong> solves a weighted fitting problem.",
        "<strong>Special cases:</strong> GBRT (squared loss), AdaBoost (exponential loss)."],
  math="$$h_{t+1}=\\operatorname*{argmin}_{h\\in\\mathbb H}\\sum_{i=1}^nr_i\\,h(\\mathbf x_i),\\qquad r_i=\\frac{\\partial\\ell}{\\partial H(\\mathbf x_i)}$$",
  trap="The gradient is with respect to the predictions $H(\\mathbf x_i)$, not with respect to any parameter vector."),
3: dict(cat="ALGORITHM", title="Gradient Boosted Regression Trees (GBRT)", d=d3, kind="ALGORITHM",
  stmt=st("GBRT.", [
      "Squared loss $\\ell(H)=\\frac12\\sum_i(H(\\mathbf x_i)-y_i)^2$ gives $r_i=H(\\mathbf x_i)-y_i$.",
      "If $\\sum_ih(\\mathbf x_i)^2$ is constant, minimising $\\sum_ir_ih(\\mathbf x_i)$ is fitting $h$ to the residuals $t_i=y_i-H(\\mathbf x_i)$:",
      "> $h=\\operatorname{argmin}_{h\\in\\mathbb H}\\sum_i(h(\\mathbf x_i)-t_i)^2$, a CART regression tree of limited depth.",
      "Update $H\\leftarrow H+\\alpha h$ with a small constant step $\\alpha$ (e.g. 0.1)."], "CS 4780 lecture 19"),
  hint="Your current °Brix predictions are off by different amounts. What should the next small tree try to predict?",
  bd=["<strong>$t_i=y_i-H(\\mathbf x_i)$ = the residuals.</strong> What is still unexplained.",
      "<strong>CART on residuals = weak learner.</strong> A shallow regression tree.",
      "<strong>small $\\alpha$ = shrinkage.</strong> Many small steps generalise better."],
  conn="<strong>Fixing the leftovers.</strong> After a first rough °Brix rule, write down how far off it is for each tasted mango. Fit a small tree to those errors, add a little of it, recompute the errors, and repeat.",
  cap="The current prediction H (dashed) misses each mango's °Brix by its residual tᵢ = yᵢ − H(xᵢ) (vertical lines). The next regression tree is fitted to these residuals.",
  core=["<strong>Residual fitting</strong> = functional gradient for squared loss.",
        "<strong>Shallow trees</strong> (depth 3–6) as weak learners.",
        "<strong>Strong in practice</strong> on tabular data."],
  math="$$t_i=y_i-H(\\mathbf x_i),\\qquad h=\\operatorname*{argmin}_{h}\\sum_i(h(\\mathbf x_i)-t_i)^2,\\qquad H\\leftarrow H+\\alpha h$$",
  trap="The trees are fitted to residuals (the negative gradient), not to the original labels."),
4: dict(cat="ALGORITHM", title="AdaBoost: Exponential Loss and Weighted Error", d=d4, kind="ALGORITHM",
  stmt=st("AdaBoost (binary $y_i\\in\\{-1,+1\\}$, $h(\\mathbf x)\\in\\{-1,+1\\}$).", [
      "Exponential loss $\\ell(H)=\\sum_ie^{-y_iH(\\mathbf x_i)}$; gradient $r_i=-y_ie^{-y_iH(\\mathbf x_i)}$.",
      "Weights $w_i=\\frac1Z e^{-y_iH(\\mathbf x_i)}$ with $Z=\\sum_ie^{-y_iH(\\mathbf x_i)}$, so $\\sum_iw_i=1$.",
      "Then $\\operatorname{argmin}_h\\sum_ir_ih(\\mathbf x_i)=\\operatorname{argmin}_h\\sum_{i:h(\\mathbf x_i)\\ne y_i}w_i$:",
      "> the weak learner minimises the weighted classification error $\\epsilon=\\sum_{i:h(\\mathbf x_i)\\ne y_i}w_i$.",
      "Requires $\\epsilon\\lt\\frac12$; otherwise stop."], "CS 4780 lecture 19"),
  hint="The team keeps miscalling two mangoes. How should the next rule of thumb treat them?",
  bd=["<strong>$e^{-y_iH(\\mathbf x_i)}$ = how badly point $i$ is handled.</strong> Large when wrong and confident.",
      "<strong>$w_i$ = its weight.</strong> Hard mangoes count more for the next rule.",
      "<strong>$\\epsilon$ = weighted error.</strong> The only thing the weak learner must minimise."],
  conn="<strong>Focus on the hard cases.</strong> Mangoes the team already calls correctly lose weight; mangoes it keeps getting wrong grow heavier. The next rule of thumb is the one with the smallest weighted error, so it is pushed to get the hard ones right.",
  cap="Mangoes the current team misclassifies grow heavier (drawn larger). The next stump (dashed cut) is the one with the smallest weighted error ε.",
  core=["<strong>Exponential loss</strong> ⇒ weights $\\propto e^{-y_iH(\\mathbf x_i)}$.",
        "<strong>Weak learner</strong> sees a re-weighted data set.",
        "<strong>Condition:</strong> $\\epsilon\\lt\\frac12$ (better than chance)."],
  math="$$w_i\\propto e^{-y_iH(\\mathbf x_i)},\\qquad \\epsilon=\\sum_{i:\\,h(\\mathbf x_i)\\ne y_i}w_i$$",
  trap="Because the exponential loss explodes on confident mistakes, AdaBoost is very sensitive to label noise: mislabelled points get huge weights."),
5: dict(cat="ALGORITHM", title="AdaBoost: Step Size and Re-Weighting", d=d5, kind="THEOREM",
  stmt=st("AdaBoost step size and update.", [
      "Line search $\\alpha=\\operatorname{argmin}_\\alpha\\sum_ie^{-y_i(H(\\mathbf x_i)+\\alpha h(\\mathbf x_i))}$ has the closed form $\\alpha=\\frac12\\ln\\frac{1-\\epsilon}{\\epsilon}$.",
      "Weight update: $w_i\\leftarrow w_i\\,\\dfrac{e^{-\\alpha h(\\mathbf x_i)y_i}}{2\\sqrt{\\epsilon(1-\\epsilon)}}$;",
      "> before normalising, correct points are multiplied by $e^{-\\alpha}=\\sqrt{\\epsilon/(1-\\epsilon)}$ and wrong ones by $e^{\\alpha}=\\sqrt{(1-\\epsilon)/\\epsilon}$; after dividing by $2\\sqrt{\\epsilon(1-\\epsilon)}$ the net factors are $\\frac1{2(1-\\epsilon)}$ and $\\frac1{2\\epsilon}$, and the weights sum to 1.",
      "After the update, $h$ has weighted error exactly $\\frac12$, so the next learner must differ from it."], "CS 4780 lecture 19"),
  hint="How loud should a rule of thumb's vote be, given its weighted error?",
  bd=["<strong>$\\frac12\\ln\\frac{1-\\epsilon}{\\epsilon}$ = vote.</strong> 0 at $\\epsilon=\\frac12$, large for small $\\epsilon$.",
      "<strong>$2\\sqrt{\\epsilon(1-\\epsilon)}$ = normaliser $Z$ ratio.</strong> Keeps $\\sum_iw_i=1$.",
      "<strong>weighted error ½ afterwards.</strong> The same rule is useless next round."],
  conn="<strong>Louder for better rules.</strong> A rule that is right on 90% of the weighted mangoes gets a strong vote; one barely above 50% gets almost none. Then the mangoes it got right are down-weighted just enough that it looks like a coin flip, forcing the next rule to be new.",
  cap="The vote α = ½ ln((1 − ε)/ε) against the weighted error ε: large for accurate stumps, zero at ε = ½. Weights are then updated by e^(−αh(xᵢ)yᵢ) and normalised by 2√(ε(1 − ε)).",
  core=["<strong>Closed-form line search</strong> for exponential loss.",
        "<strong>Multiplicative weights:</strong> after normalising, wrong ×$\\frac1{2\\epsilon}$, right ×$\\frac1{2(1-\\epsilon)}$ (before it, ×$\\sqrt{(1-\\epsilon)/\\epsilon}$ and ×$\\sqrt{\\epsilon/(1-\\epsilon)}$).",
        "<strong>No hyperparameter</strong> for the step size."],
  math="$$\\alpha=\\frac12\\ln\\frac{1-\\epsilon}{\\epsilon},\\qquad w_i\\leftarrow\\frac{w_i\\,e^{-\\alpha h(\\mathbf x_i)y_i}}{2\\sqrt{\\epsilon(1-\\epsilon)}}$$",
  trap="The normaliser is $2\\sqrt{\\epsilon(1-\\epsilon)}$, not $\\epsilon(1-\\epsilon)$; without it the weights would not sum to 1."),
6: dict(cat="THEOREM", title="AdaBoost Drives Training Error to Zero", d=d6, kind="THEOREM",
  stmt=st("Training error bound.", [
      "Each round multiplies the exponential loss by $2\\sqrt{\\epsilon_t(1-\\epsilon_t)}$: $\\ell(H_T)=n\\prod_{t=1}^T2\\sqrt{\\epsilon_t(1-\\epsilon_t)}$.",
      "If every weak learner has $\\epsilon_t\\le\\frac12-c$ for some $c\\gt0$, then $\\ell(H_T)\\le n(1-4c^2)^{T/2}$.",
      "The 0/1 training error is at most the exponential loss, and is a multiple of $\\frac1n$,",
      "> so once $n(1-4c^2)^{T/2}\\lt1$ the training error is zero: after $T=O(\\log n)$ rounds."], "CS 4780 lecture 19"),
  hint="If every rule of thumb is a little better than chance, how fast does the team's mistake count fall?",
  bd=["<strong>$2\\sqrt{\\epsilon_t(1-\\epsilon_t)}\\lt1$ = loss shrinks each round.</strong> Strictly, when $\\epsilon_t\\lt\\frac12$.",
      "<strong>$(1-4c^2)^{T/2}$ = exponential decay.</strong> A fixed edge $c$ suffices.",
      "<strong>$O(\\log n)$ rounds = zero training error.</strong> Since 0/1 loss ≤ exponential loss."],
  conn="<strong>Steady progress.</strong> Every rule that beats a coin flip on the weighted basket shrinks the team's total “badness” by a fixed factor, so after a number of rounds that grows only with the logarithm of the basket size, no tasted mango is miscalled.",
  cap="Training exponential loss (solid) falls at least like n(1 − 4c²)^(T/2); the 0/1 training error (dashed staircase) lies below it and reaches zero after O(log n) rounds.",
  core=["<strong>Exponential convergence</strong> of the training loss.",
        "<strong>Upper bound:</strong> exponential loss ≥ 0/1 loss.",
        "<strong>Test error</strong> often keeps improving after training error hits 0."],
  math="$$\\ell(H_T)=n\\prod_{t=1}^T2\\sqrt{\\epsilon_t(1-\\epsilon_t)}\\le n(1-4c^2)^{T/2}$$",
  trap="Zero training error is about the training set only; AdaBoost can still overfit, especially with noisy labels."),
}

STORY = {
51601: story("STORY 16 · STEP 1 · WEAK TO STRONG", "Add up <b>weak rules</b>, each fixing the last: boosting reduces bias.", [(51105, "high bias"), (51505, "bagging, for variance")], [(51602, "the gradient view")]),
51602: story("STORY 16 · STEP 2 · FUNCTIONAL GD", "Boosting is <b>gradient descent where each step is a function</b>.", [(51601, "boosting"), (50702, "gradient descent")], [(51603, "squared loss: GBRT"), (51604, "exponential loss: AdaBoost")]),
51603: story("STORY 16 · STEP 3 · GBRT", "Squared loss: fit each tree to the <b>residuals</b>.", [(51602, "functional GD"), (51406, "regression trees")], [(51604, "AdaBoost")]),
51604: story("STORY 16 · STEP 4 · ADABOOST", "Exponential loss ⇒ <b>re-weight</b> the hard points, minimise weighted error.", [(51602, "functional GD"), (51002, "exponential loss")], [(51605, "step size and update")]),
51605: story("STORY 16 · STEP 5 · VOTE AND UPDATE", "<b>α = ½ ln((1 − ε)/ε)</b>, then re-weight and normalise.", [(51604, "weighted error")], [(51606, "how fast training error falls")]),
51606: story("STORY 16 · STEP 6 · BOUND", "Training error hits <b>zero after O(log n)</b> rounds.", [(51605, "update")], [(51701, "learning the features: neural nets")]),
}
