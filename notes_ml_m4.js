/* ML notebook notes rewritten from the Manim lectures, group 4 (overrides notes_ml_a/b/c by card id) */
window.NOTES_ML = Object.assign(window.NOTES_ML || {}, {

/* ---------- Topic 10 · ERM: losses and regularizers ---------- */
51001: {
  t: 'Empirical risk minimization', src: 'CS 4780 L10 · video T10 part 1, 0:00',
  for: 'ERM is the one template behind OLS, ridge, the lasso, logistic regression and the SVM: each is a choice of loss and regularizer.',
  idea: [
    '**Empirical risk minimization** picks 𝐰 by adding two bills. The **empirical risk** is the average **loss** ℓ over the tasted basket and charges for training error. The **regularizer** r(𝐰) charges for a complicated rule, with large or many nonzero weights. The **hyperparameter** λ ≥ 0 is the exchange rate between them.',
    'The soft-margin SVM is ERM with hinge loss, r = ‖𝐰‖² and λ = 1/(Cn). In the **MAP** view the loss is a negative log-likelihood and r a negative log-prior: Gaussian noise with a Gaussian prior gives ridge with λ = σ²/(nτ²), a Laplace prior gives the lasso.'
  ],
  box: '\\min_{\\mathbf w}\\ \\frac1n\\sum_{i=1}^{n}\\ell\\big(h_{\\mathbf w}(\\mathbf x_i),y_i\\big)+\\lambda\\,r(\\mathbf w)',
  syms: [['\\ell', 'the loss: the price of one bad pick'], ['h_{\\mathbf w}(\\mathbf x_i),\\ y_i', 'the prediction for mango i and its label'], ['\\lambda', 'the price of complexity, tuned on validation data'], ['r(\\mathbf w)', 'the regularizer: complexity of the rule']],
  ex: 'Rule A (wiggly) makes 0 errors on the basket and has complexity r = 6. Rule B (straight) gets 1 of 11 mangoes wrong and has r = 1. Which does ERM pick at λ = 0.05, and where do the bills cross?',
  steps: ['A: 0 + 6 × 0.05 = 0.30.', 'B: 1/11 + 1 × 0.05 = 0.091 + 0.05 = 0.141, so B is cheaper.', 'Crossover: 6λ = 1/11 + λ gives 5λ = 1/11, so λ = 1/55 ≈ 0.018.', 'At λ = 0 the bills are 0 and 0.091: pure ERM always picks the wiggly rule.'],
  ans: 'At λ = 0.05 ERM picks the straight rule (0.141 < 0.30); below λ ≈ 0.018 it picks the wiggly one.',
  wrong: 'Minimising the empirical risk alone (λ = 0) rewards the memoriser. And λ must be tuned on validation data: on training data the answer is always λ = 0.',
  sum: ['ERM = average loss + λ × regularizer.', 'λ is the price of complexity; choose it on validation data.'],
  sticker: 'Rule A (wiggly, 0 errors, r = 6) and rule B (straight, 1 error in 11, r = 1), with their stacked bills at λ = 0.05: 0.30 against 0.141.'
},
51002: {
  t: 'Classification losses', src: 'CS 4780 L10 · video T10 part 2, 1:50',
  for: 'Every classifier in the course is defined by how it prices a call. This page puts those prices on one axis, the margin z.',
  idea: [
    'With y ∈ {−1, +1}, the margin z = y 𝐰ᵀ𝐱 is the **signed confidence**: positive when the call is right, large when it is sure. The **0/1 loss** counts mistakes, but it is a step: not continuous, with zero gradient, and NP-hard to minimise.',
    'Three convex **surrogates** replace it. The **hinge** (SVM) is zero once z ≥ 1 and linear below. The **log-loss** (logistic regression) is never zero and is calibrated: its best score satisfies σ(f*) = p. The **exponential loss** (AdaBoost) explodes on mistakes: one mislabelled mango at z = −5 costs e⁵ = 148, more than 100 clean ones at z = 2 together (13.5). Hinge, exp and base-2 log are **upper bounds** of the 0/1 loss.'
  ],
  box: '\\begin{aligned}\\ell_{0/1}(z)&=\\mathbb 1[z\\le 0] &&\\text{(counts mistakes)}\\\\ \\ell_{hinge}(z)&=\\max[1-z,\\,0] &&\\text{(SVM)}\\\\ \\ell_{log}(z)&=\\log\\big(1+e^{-z}\\big) &&\\text{(logistic regression)}\\\\ \\ell_{exp}(z)&=e^{-z} &&\\text{(AdaBoost)}\\end{aligned}\\qquad z=y\\,\\mathbf w^\\top\\mathbf x',
  syms: [['z', 'the margin, the signed confidence of the call'], ['y', 'the true label, −1 (sour) or +1 (sweet)'], ['\\mathbf w^\\top\\mathbf x', 'the score of the classifier'], ['\\ell_{0/1}', 'the zero-one loss: 1 on a wrong sign, 0 otherwise'], ['\\ell_{hinge}', 'the SVM loss, zero once z ≥ 1'], ['\\ell_{log}', 'the logistic loss, never exactly zero'], ['\\ell_{exp}', 'the AdaBoost loss, exploding for z < 0']],
  ex: 'Four mangoes with labels y = (+1, +1, −1, −1) and scores 𝐰ᵀ𝐱 = (2, −0.5, −1, 0.3). Compute the average of each loss.',
  steps: ['Margins: z = y × score = (2, −0.5, 1, −0.3); mangoes 2 and 4 are on the wrong side.', '0/1: 0, 1, 0, 1, average 0.5. Hinge: 0, 1.5, 0, 1.3, average 0.7.', 'Log (ln): 0.127, 0.974, 0.313, 0.854, average 0.567; in base 2, average 0.818.', 'Exp: 0.135, 1.649, 0.368, 1.350, average 0.875.'],
  ans: 'Risks 0.5, 0.7, 0.567, 0.818 and 0.875; hinge, base-2 log and exp each stay above the 0/1 entry on every mango.',
  wrong: 'In natural log the log-loss is not an upper bound of the 0/1 loss: at z = 0 it is ln 2 = 0.693 < 1 (and 0.854 < 1 at z = −0.3). In base 2 it is, since log₂ 2 = 1.',
  sum: ['A classification loss is a price tag on the margin z.', 'Hinge: free past the margin; log: a little for every call; exp: wild for confident mistakes.'],
  sticker: 'The 0/1 step, hinge, log and exponential losses against the margin z from −3 to 3, with the four example margins marked on the axis.'
},
51003: {
  t: 'Regression losses', src: 'CS 4780 L10 · video T10 part 4, 4:57',
  for: 'The regression loss decides how hard one rotten mango drags the fit, and which summary of the labels the model estimates.',
  idea: [
    'With residual z = h(𝐱) − y, the **squared loss** z² is differentiable and estimates the **mean**, but a miss of 10 costs 100. Seven mangoes with °Brix rising by one per day: when mango 6 turns rotten (15.8 → 3), the least-squares slope falls from 0.99 to 0.08. The **absolute loss** |z| estimates the **median**, keeps the slope at 1.00, but has a kink at 0.',
    'The **Huber loss** is ½z² for |z| < δ and linear beyond, so it is robust (slope 0.91 here) and once differentiable; its curvature jumps from 1 to 0 at δ. The **log-cosh loss** has slope tanh z, is twice differentiable, and behaves like ½z² near 0 and |z| − log 2 far out.'
  ],
  box: '\\begin{aligned}\\ell_{sq}(z)&=z^2 &&\\text{(mean)}\\\\ \\ell_{abs}(z)&=|z| &&\\text{(median)}\\\\ \\ell_{Huber}(z)&=\\begin{cases}\\tfrac12z^2 & |z|<\\delta\\\\ \\delta\\big(|z|-\\tfrac{\\delta}{2}\\big) & \\text{otherwise}\\end{cases} &&\\text{(robust, }C^1)\\\\ \\ell_{lc}(z)&=\\log\\cosh z &&\\text{(robust, }C^2)\\end{aligned}',
  syms: [['z', 'the residual h(x) − y'], ['\\ell_{sq}', 'the squared loss, which estimates the mean'], ['\\ell_{abs}', 'the absolute loss, which estimates the median'], ['\\delta', 'the joint between the parabola and the straight lines'], ['\\ell_{Huber}', 'the Huber loss: squared near 0, absolute far out'], ['\\ell_{lc}', 'the log-cosh loss: ½z² near 0, |z| − log 2 far out']],
  ex: 'A basket in °Brix: 12, 13, 14, 15, 16 and a rotten 3. Find the best constant prediction c under squared, absolute and Huber loss.',
  steps: ['Squared: 2Σ(c − yᵢ) = 0 gives the mean 73/6 ≈ 12.17; without the rotten mango it is 14, so it moved by 1.83.', 'Absolute: the slope #{yᵢ < c} − #{yᵢ > c} is zero at the median (13 + 14)/2 = 13.5, which moved by only 0.5.', 'Huber: solve Σψ_δ(c − yᵢ) = 0, where ψ_δ clips each residual to [−δ, δ].', 'δ = 1 gives c = 13.5, δ = 5 gives 13.0, and δ → ∞ gives the mean 12.17.'],
  ans: 'Mean 12.17, median 13.5, Huber 13.5 (δ = 1) or 13.0 (δ = 5): only the squared loss follows the rotten mango.',
  wrong: 'Squared loss estimates the mean and absolute loss the median, not the other way round: for labels {1, 2, 9} they give 4 and 2.',
  sum: ['Squared loss chases the rotten mango; absolute loss ignores how far away it is.', 'Huber is squared near 0 and absolute far out; log-cosh is its fully smooth twin.'],
  sticker: 'Seven mangoes, °Brix against days, with mango 6 rotten at 3: the least-squares line flattens to slope 0.08, absolute stays at 1.00, Huber at 0.91.'
},
51004: {
  t: 'Regularizers', src: 'CS 4780 L10 · video T10 part 5, 6:40',
  for: 'The regularizer says what kind of weight vector we expect: small everywhere, or mostly zero.',
  idea: [
    'The **ℓ2** penalty ‖𝐰‖₂² is strictly convex and smooth, and its ball is round: loss contours touch it at a **dense** point such as (0.90, 0.44). The **ℓ1** penalty ‖𝐰‖₁ = Σ|wⱼ| is convex but not strictly, with a kink at 0, and its diamond has corners on the axes: contours usually touch a corner such as (1, 0), so the solution is **sparse**.',
    'ℓ2 is a Gaussian prior and ℓ1 a Laplace prior. The **elastic net** α‖𝐰‖₁ + (1 − α)‖𝐰‖₂² is sparse and strictly convex; ℓp with p < 1 is sparser but non-convex. For one weight with loss ½(w − a)², ridge divides by 1 + λ, while the lasso moves a towards 0 by λ and stops there (**soft-thresholding**).'
  ],
  box: 'w^*_{\\text{ridge}}=\\frac{a}{1+\\lambda},\\qquad w^*_{\\text{lasso}}=\\operatorname{sign}(a)\\,\\max\\big(|a|-\\lambda,\\,0\\big)',
  syms: [['a', 'the unregularized best weight'], ['\\lambda', 'the regularization strength'], ['w^*', 'the regularized weight'], ['\\operatorname{sign}(a)', 'the sign of a, ±1']],
  ex: 'With orthonormal features the unregularized weights are ŵ = (3, −0.5, 1.2). Apply ridge and the lasso with λ = 1, then test a duplicated feature.',
  steps: ['Ridge divides every weight by 1 + λ = 2: (1.5, −0.25, 0.6).', 'Lasso shrinks each size by 1: 3 → 2, 1.2 → 0.2, and |−0.5| ≤ 1 gives exactly 0.', 'At w = 0 the subgradient of |w| is [−1, 1], so 0 is optimal whenever |a| ≤ λ.', 'Duplicate feature x₁ = x₂ with best w₁ + w₂ = 2: ℓ1 ties (2, 0), (1, 1), (0, 2) at penalty 2; ℓ2 picks (1, 1), penalty 2 against 4.'],
  ans: 'Ridge (1.5, −0.25, 0.6) keeps every weight; the lasso (2, 0, 0.2) sets the small one exactly to zero.',
  wrong: 'ℓ1 is convex but not strictly convex, so the lasso may have many solutions (the duplicate-feature tie), and at w = 0 it needs subgradients, not a derivative.',
  sum: ['ℓ2 is a round ball that shrinks every weight; ℓ1 is a diamond whose corners give exact zeros.', 'The elastic net is sparse like ℓ1 and unique like ℓ2.'],
  sticker: 'The ℓ2 circle and ℓ1 diamond with loss ellipses touching them at (0.90, 0.44) and at the corner (1, 0), beside the ridge and soft-threshold maps.'
},
51005: {
  t: 'Penalized and constrained forms', src: 'CS 4780 L10 · video T10 part 6, 8:31',
  for: 'Charging a fine per unit of complexity or giving a fixed allowance leads to the same rules; this is the geometric picture of regularization.',
  idea: [
    'The **penalized** form minimises ℓ(𝐰) + λ r(𝐰); the **constrained** form minimises ℓ(𝐰) subject to r(𝐰) ≤ B. (⇒) The penalized solution 𝐰_λ solves the constrained problem with B = r(𝐰_λ): for feasible 𝐰, ℓ(𝐰) ≥ ℓ(𝐰_λ) + λ(B − r(𝐰)) ≥ ℓ(𝐰_λ). This half needs no convexity.',
    '(⇐) For convex ℓ and r, the **KKT** conditions ∇ℓ + λ*∇r = 0, λ* ≥ 0, λ*(r − B) = 0 say 𝐰* minimises ℓ + λ*r. An unused budget means λ* = 0; a binding one puts 𝐰* on the boundary, where contour and ball are tangent. On an ℓ1 diamond, w₂ stays exactly 0 until B ≈ 1.2 and the constraint stops mattering at B = ‖ŵ‖₁ = 2.2.'
  ],
  box: '\\min_{\\mathbf w}\\ \\ell(\\mathbf w)+\\lambda\\,r(\\mathbf w)\\quad\\Longleftrightarrow\\quad\\min_{\\mathbf w}\\ \\ell(\\mathbf w)\\ \\ \\text{s.t.}\\ \\ r(\\mathbf w)\\le B',
  syms: [['\\ell(\\mathbf w)', 'the training loss'], ['r(\\mathbf w)', 'the regularizer'], ['\\lambda', 'the fine per unit of complexity'], ['B', 'the complexity budget']],
  ex: 'One weight, ℓ(w) = (w − a)², r(w) = w². Find the budget B that matches λ = 1 for a = 2 and for a = 4, and λ = 3 for a = 2.',
  steps: ['Penalized: 2(w − a) + 2λw = 0 gives w_λ = a/(1 + λ).', 'Constrained: w² ≤ B keeps a if a² ≤ B, otherwise clips it to ±√B.', 'They agree on the edge: √B = |a|/(1 + λ), so B = a²/(1 + λ)².', 'λ = 1: a = 2 gives w = 1, B = 1; a = 4 gives w = 2, B = 4. λ = 3, a = 2: w = 0.5, B = 0.25.'],
  ans: 'The same λ = 1 matches B = 1 or B = 4, depending on the data; a bigger fine λ = 3 matches a smaller budget, 0.25.',
  wrong: 'No fixed formula converts λ into B: the match depends on the data (λ = 1 gave B = 1 for a = 2 but B = 4 for a = 4).',
  sum: ['A fine λ and a budget B trace the same path of solutions.', 'A bigger fine is a smaller budget, but the conversion depends on the data.'],
  sticker: 'The ℓ1 diamond budget B = 1.2 under loss ellipses around ŵ = (1.6, 0.6), with the solution path along the w₁-axis and then up to ŵ.'
},
51006: {
  t: 'Special cases of ERM', src: 'CS 4780 L10 · video T10 part 7, 10:06',
  for: 'Most methods of the course are one loss plus one regularizer, and the two pieces also decide how the problem is solved.',
  idea: [
    'Squared loss family: **OLS** (no penalty), **ridge** (ℓ2), **lasso** (ℓ1), **elastic net** (both). Classification family: **logistic regression** (log-loss, usually ℓ2) and the **SVM** (hinge + ℓ2). The first four differ only in the regularizer, the last two only in the loss.',
    'Squared loss + ℓ2 is quadratic: with the points as columns of X, the gradient 2X(Xᵀ𝐰 − 𝐲ᵀ) + 2λ𝐰 = 0 gives a **closed form**. For λ > 0, 𝐯ᵀ(XXᵀ + λI)𝐯 = ‖Xᵀ𝐯‖² + λ‖𝐯‖² > 0, so the matrix is invertible even when d > n. The lasso’s kink at 0 needs coordinate descent, logistic regression’s gradient is nonlinear (gradient descent or Newton), and the SVM is a quadratic program or subgradient descent.'
  ],
  box: '\\mathbf w_{\\text{ridge}}=\\big(XX^\\top+\\lambda I\\big)^{-1}X\\mathbf y^\\top,\\qquad \\lambda=0:\\ \\mathbf w_{\\text{OLS}}',
  syms: [['X', 'the d × n matrix whose columns are the mangoes'], ['\\mathbf y', 'the 1 × n row of labels'], ['\\lambda', 'the ridge penalty'], ['I', 'the d × d identity']],
  ex: 'One feature, 𝐱 = (1, 2, 3), 𝐲 = (2, 3, 5): find w_OLS and w_ridge with λ = 1. Then one mango 𝐱 = (1, 1)ᵀ with y = 2 and two features.',
  steps: ['XXᵀ = 1 + 4 + 9 = 14 and X𝐲ᵀ = 2 + 6 + 15 = 23.', 'OLS: 23/14 ≈ 1.643; ridge: 23/(14 + 1) ≈ 1.533, shrunk.', 'Two features, one mango: XXᵀ = [[1, 1], [1, 1]] has determinant 0, so OLS has infinitely many answers.', 'Ridge: ⅓[[2, −1], [−1, 2]](2, 2)ᵀ = (0.667, 0.667), predicting 1.33.'],
  ans: 'w_OLS = 1.643 and w_ridge = 1.533; with d > n ridge still returns the unique (0.667, 0.667).',
  wrong: 'The lasso has no closed form, unlike ridge, because ‖𝐰‖₁ is not differentiable at 0; only for orthonormal features does it reduce to soft-thresholding.',
  sum: ['One loss plus one regularizer cooks every method.', 'Quadratic + ℓ2 has a formula; ℓ1 or hinge need iterative solvers.'],
  sticker: 'A table of OLS, ridge, lasso, elastic net, LR and SVM by loss, regularizer and solver, with the ridge numbers 23/14 and 23/15.'
},

/* ---------- Topic 11 · Bias–variance tradeoff ---------- */
51101: {
  t: 'Expected label and expected classifier', src: 'CS 4780 L11 · video T11 part 1, 0:00',
  for: 'These two averages are the reference points for splitting the test error into bias, variance and noise.',
  idea: [
    'Three things are random: the basket D of n mangoes, the test look 𝐱 and its sweetness y. In the lecture’s mango world the true average sweetness is ȳ(x) = 6 + 10 tanh 4x and a real mango adds noise with σ = 1.5. The **expected label** ȳ(𝐱) = E[y | 𝐱] is the typical sweetness of one look: two equally yellow mangoes still taste different.',
    'An algorithm turns each basket into a rule h_D, so the rule is a **random function**. Four friends with 20 mangoes each fit four different lines; averaging over all baskets gives the **expected classifier** h̄ ≈ 10.73 + 7.21x, which depends on P, n and the algorithm. The error of the **algorithm** averages over 𝐱, y and D.'
  ],
  box: '\\bar y(\\mathbf x)=\\mathbb E_{y\\mid\\mathbf x}[y],\\qquad \\bar h=\\mathbb E_{D\\sim P^n}[h_D],\\qquad \\mathbb E_{\\mathbf x,y,D}\\big[(h_D(\\mathbf x)-y)^2\\big]',
  syms: [['\\bar y(\\mathbf x)', 'the expected label: typical sweetness of this look'], ['h_D', 'the rule fitted on basket D'], ['\\bar h', 'the expected classifier: average over baskets'], ['P^n', 'the distribution of a basket of n mangoes'], ['\\mathbb E_{\\mathbf x,y,D}', 'the average over test mango and basket']],
  ex: 'In the mango world, compute ȳ at x = 0.5 and x = 0.1, and compare ȳ(0.1) with the average line h̄(0.1).',
  steps: ['ȳ(0.5) = 6 + 10 tanh 2 = 6 + 9.64 = 15.64: fourteen mangoes of this look scatter around it.', 'ȳ(0.1) = 6 + 10 tanh 0.4 = 6 + 3.80 = 9.80.', 'h̄(0.1) = 10.73 + 0.721 = 11.45, so the average line sits 1.65 above the truth.', 'A single friend’s line scatters around h̄(0.1) with s.d. 1.06, a variance of about 1.12.'],
  ans: 'ȳ(0.5) = 15.64; at x = 0.1 the gap h̄ − ȳ = 1.65 is the bias, and the spread 1.06 of single lines is the variance.',
  wrong: 'h̄ averages rules over training sets, ȳ averages labels over the noise. h̄ need not lie in the model class (an average of trees is not a tree), though an average of lines is a line.',
  sum: ['ȳ is the average label of one look; h̄ is the average rule over baskets.', 'An algorithm is judged by its error averaged over 𝐱, y and D.'],
  sticker: 'The true curve ȳ(x) = 6 + 10 tanh 4x, four friends’ lines and their dashed average h̄, with the bias gap 1.65 at x = 0.1 and mangoes scattered at x = 0.5.'
},
51102: {
  t: 'The bias–variance decomposition', src: 'CS 4780 L11 · ESL §7.3 · video T11 part 2, 1:50',
  for: 'This identity names the three reasons a °Brix guess misses, and so tells us which remedies can help.',
  idea: [
    '**Theorem.** For squared loss, with D independent of the test pair, the expected test error splits exactly into three non-negative terms. **Variance**: how much the rule jumps when you buy another basket, the price of overfitting. **Bias²**: the miss of the average rule h̄, which remains even with infinite data. **Noise**: identical-looking mangoes taste different; it is the Bayes error for squared loss.',
    'At a fixed 𝐱, h_D(𝐱) is a random number and the theorem is mean squared error = variance + bias² + Var(y | 𝐱). On a dartboard with bullseye ȳ(𝐱), bias is the distance from the centre of the shots to the bullseye and variance their spread. Better features can lower the noise; a better model cannot.'
  ],
  box: '\\mathbb E_{\\mathbf x,y,D}\\big[(h_D-y)^2\\big]=\\underbrace{\\mathbb E_{\\mathbf x,D}\\big[(h_D-\\bar h)^2\\big]}_{\\text{variance}}+\\underbrace{\\mathbb E_{\\mathbf x}\\big[(\\bar h-\\bar y)^2\\big]}_{\\text{bias}^2}+\\underbrace{\\mathbb E_{\\mathbf x,y}\\big[(\\bar y-y)^2\\big]}_{\\text{noise}}',
  syms: [['h_D', 'the rule fitted on basket D, evaluated at x'], ['\\bar h', 'the expected classifier'], ['\\bar y', 'the expected label at x'], ['y', 'the test label']],
  ex: 'Mango world, n = 20, σ² = 2.25. Algorithm 0 ignores the look and predicts the basket’s mean sweetness. Decompose its error and compare with least-squares lines.',
  steps: ['h̄ is flat at E[Y] = 14.27; Var(Y) = Var_x(ȳ) + σ² = 6.657 + 2.25 = 8.907.', 'Variance: Var(Y)/n = 8.907/20 = 0.445.', 'Bias²: E_x[(14.27 − ȳ(x))²] = Var_x(ȳ) = 6.657; noise 2.25. Total 0.445 + 6.657 + 2.25 = 9.35.', 'Lines: variance 0.59 + bias² 2.23 + noise 2.25 = 5.07; simulated test error 5.05.'],
  ans: 'Constant 9.35 against line 5.07: the line removes most of the bias for a little more variance, and the noise 2.25 is the same.',
  wrong: 'The middle term is the squared bias (a bias of −0.26 gives 0.067). The clean additive split holds for squared loss only; for 0/1 loss bias and variance combine multiplicatively.',
  sum: ['Expected test error = variance + bias² + noise.', 'Only variance and bias are yours to fix; noise needs better features.'],
  sticker: 'Stacked bars for the constant rule (2.25 + 6.66 + 0.45 = 9.35) and the line (2.25 + 2.23 + 0.59 = 5.07), beside four dartboards of low and high bias and variance.'
},
51103: {
  t: 'Proof of the decomposition', src: 'CS 4780 L11 · video T11 part 3, 4:06',
  for: 'The proof is one lemma used twice. Seeing why each cross term vanishes shows exactly which assumption it needs.',
  idea: [
    '**Lemma**: E[(Z − c)²] = Var Z + (EZ − c)² for a constant c, since the cross term carries Z − EZ, which averages to 0. **Step 1**: add and subtract h̄(𝐱). The cross term E[(h_D − h̄)(h̄ − y)] vanishes: D is **independent** of the test pair, so we average over D first, and E_D[h_D] − h̄ = 0. What is left is the variance plus E[(h̄ − y)²].',
    '**Step 2**: add and subtract ȳ(𝐱) in (h̄ − y)². By the **tower rule**, fix 𝐱 and average y first: h̄ − ȳ is then a constant and E[ȳ − y | 𝐱] = 0, so the second cross term dies too, leaving bias² + noise. In one picture: the blue gaps h_D − h̄ and the green gaps ȳ − y each average to zero and are independent.'
  ],
  box: '(h_D-y)^2=(h_D-\\bar h)^2+(\\bar h-y)^2+2\\,(h_D-\\bar h)(\\bar h-y)',
  syms: [['h_D', 'the prediction of the rule from basket D'], ['\\bar h', 'the average prediction over baskets'], ['y', 'the test label'], ['h_D-\\bar h', 'a gap with mean zero over D']],
  ex: '1-NN on fixed inputs, labels yᵢ = ȳ(xᵢ) + εᵢ with σ² = 2.25, scored on its own training points, where h_D(xᵢ) = yᵢ. Check the decomposition.',
  steps: ['Over baskets, h_D(xᵢ) = yᵢ has variance σ² = 2.25 and mean ȳ(xᵢ), so bias² = 0.', 'Noise is 2.25, so the three squares sum to 4.5.', 'But yᵢ is inside D, so step 1 fails: the cross term is −2 Cov(h_D(xᵢ), yᵢ) = −2σ² = −4.5.', 'Total 2.25 + 0 + 2.25 − 4.5 = 0, exactly the training error of 1-NN.'],
  ans: 'With the covariance term the books balance at 0; on a fresh test mango the cross term vanishes and the error is 4.5.',
  wrong: 'The first cross term needs D independent of the test pair; on training points it equals −2 Cov. The second needs ȳ = E[y | 𝐱] exactly, not just any target function.',
  sum: ['Add and subtract twice: first h̄, then ȳ.', 'Each cross term dies because a zero-mean gap meets an independent factor.'],
  sticker: 'A °Brix ruler at x = 0.1 with ȳ = 9.80 and h̄ = 11.45, nine basket predictions around h̄ and nine mangoes around ȳ, and both expansions with their cross terms struck out.'
},
51104: {
  t: 'The tradeoff with model complexity', src: 'CS 4780 L11–12 · video T11 part 4, 6:19',
  for: 'This explains why test error is U-shaped in complexity, and why training error can never pick the model.',
  idea: [
    'Fit polynomials to 20 mangoes. As the degree grows, **bias² falls** (2.19 for a line, 0.014 for a cubic) because the family can follow the curve, and **variance rises** (0.23, 0.46, then 1.65 at degree 9) because each coefficient is estimated from the same noisy basket. A line **underfits**; degree 11 **overfits**; degree 3 is the sweet spot.',
    'For least squares, ŷ = H𝐲 with hat matrix H, Cov(ŷ) = σ²H and tr H = p, which gives the box. Larger degree or C means more complexity; larger λ, k or kernel width means less. Bagging cuts variance, boosting cuts bias.'
  ],
  box: '\\frac1n\\sum_{i}\\mathrm{Var}(\\hat y_i)=\\frac{\\sigma^2p}{n},\\qquad \\mathbb E[\\epsilon_{TR}]=\\text{bias}^2_{in}+\\sigma^2\\Big(1-\\frac pn\\Big)',
  syms: [['\\hat y_i', 'the fitted value at training input i'], ['p,\\ n', 'the number of coefficients (degree + 1) and of mangoes'], ['\\sigma^2', 'the noise variance'], ['\\text{bias}^2_{in}', 'the squared bias at the training inputs']],
  ex: 'Mango world, n = 20 fixed shades, σ² = 2.25. Use the box for degree 3 (p = 4) and degree 11 (p = 12), and read off the test errors.',
  steps: ['Degree 3: variance at the shades 2.25 × 4/20 = 0.45 (0.456 over all x).', 'Degree 3: training error 0.014 + 2.25 × 16/20 = 1.814; test 0.014 + 0.456 + 2.25 = 2.72.', 'Degree 11: training error 0 + 2.25 × 8/20 = 0.90, but variance 4.42 gives test 6.67.', 'Degree 1: 2.19 + 0.23 + 2.25 = 4.67.'],
  ans: 'Test error 4.67, 2.72, 6.67 for degree 1, 3, 11, while training error only falls: the U bottoms out at degree 3.',
  wrong: 'Regularization runs the other way: larger λ (or k, or RBF width) means lower complexity, more bias and less variance; raising λ from 1 to 10 took bias² 0.14 → 1.87 and variance 0.33 → 0.16.',
  sum: ['More complexity: less bias², more variance, a U-shaped test error.', 'Pick the bottom of the U on held-out data, never by training error.'],
  sticker: 'Bias², variance, test and training error against polynomial degree 0 to 11 above the noise floor 2.25, with the minimum 2.72 at degree 3.'
},
51105: {
  t: 'Diagnosing high variance and high bias', src: 'CS 4780 L11 · video T11 part 6, 9:07',
  for: 'Before fixing a model that misses its target, find out why: the remedies for variance and bias are opposite.',
  idea: [
    'Fix a target error ε and plot **learning curves**, training and test error against basket size n. **High variance**: training error far below test error, ε_TR < ε < ε_TE. Remedies are **more data**, a **simpler model** (lower degree, larger λ or k) or **bagging**.',
    '**High bias**: even the training error exceeds ε, and the test error sits close to it. Remedies are a **richer model** (higher degree, kernels), **more features** or **boosting**. The test is sound because the expected training error lies below the test error (by about 2σ²p/n): if the optimistic number already misses ε, the honest one must too.'
  ],
  box: '\\text{high variance: }\\ \\epsilon_{TR}\\ll\\epsilon_{TE},\\ \\ \\epsilon_{TR}<\\epsilon<\\epsilon_{TE};\\qquad \\text{high bias: }\\ \\epsilon_{TR}>\\epsilon',
  syms: [['\\epsilon_{TR}', 'the training error'], ['\\epsilon_{TE}', 'the test error'], ['\\epsilon', 'the target error']],
  ex: 'Target ε = 3 °Brix² (noise floor 2.25), n = 20. Model A, degree 9: train 1.13, test 3.90. Model B, a line: train 4.18, test 4.67. Diagnose and treat both.',
  steps: ['A: 1.13 < 3 < 3.90 with a gap of 2.77, so high variance.', 'A: n = 40 gives test 2.85; degree 3 or ridge λ = 1 gives 2.72. All reach the target.', 'B: training error 4.18 is already above 3 and test 4.67 is close, so high bias.', 'B: n = 200 gives 4.42 / 4.47, converging to 2.19 + 2.25 = 4.44 > 3; degree 3 gives 2.72.'],
  ans: 'A has high variance (more data or a simpler model); B has high bias (a richer model, not more data).',
  wrong: 'More data does not fix high bias: the line’s curves meet at 4.44, above ε. The wrong medicine hurts: degree 9 → 11 raises A to 6.67, and line → constant raises B to 9.02.',
  sum: ['Train ≪ test means variance; train already above ε means bias.', 'Close curves are only good news if they sit below the target.'],
  sticker: 'Two learning-curve panels against n = 20…200: degree 9 with a wide train–test gap that drops below ε = 3, and a line whose curves meet at 4.44 above it.'
},

/* ---------- Topic 12 · Model selection and cross-validation ---------- */
51201: {
  t: 'Hyperparameters and the validation curve', src: 'CS 4780 L12 · video T12 part 1',
  for: 'λ, C, k and the number of steps are set before training starts. This page is how to choose them honestly.',
  idea: [
    'The optimiser learns the **parameters** 𝐰; a **hyperparameter** such as λ is fixed beforehand. Training error cannot choose it: for λ₁ < λ₂, adding the two optimality inequalities gives (λ₂ − λ₁)(r₂ − r₁) ≤ 0, so r₂ ≤ r₁, and then E₁ ≤ E₂. Training error never falls as λ grows, so it always votes for λ = 0.',
    '**Occam’s razor** prefers the simplest rule that explains the data. The hold-out recipe: split D into **training**, **validation** and **test** sets (60/20/20), fit 𝐰_λ on D_TR for λ = 10⁻⁵ … 10², pick the λ with the lowest ε_VA, refit on D_TR ∪ D_VA, and report ε_TE once.'
  ],
  box: '\\lambda^*=\\operatorname*{argmin}_{\\lambda}\\ \\epsilon_{VA}(\\mathbf w_\\lambda),\\qquad \\mathbf w_\\lambda=\\operatorname*{argmin}_{\\mathbf w}\\ \\epsilon_{TR}(\\mathbf w)+\\lambda\\,r(\\mathbf w)',
  syms: [['\\lambda^*', 'the chosen hyperparameter'], ['\\epsilon_{VA}', 'the error on the validation set'], ['\\mathbf w_\\lambda', 'the weights trained with this λ'], ['\\epsilon_{TR}', 'the training loss'], ['r(\\mathbf w)', 'the regularizer']],
  ex: 'Degree-9 ridge on 14 mangoes. At λ = 10⁻⁹, 10⁻⁵ and 1 the training errors are 0.049, 0.076, 0.347 and the validation errors 0.213, 0.073, 0.521. Choose λ and diagnose the others.',
  steps: ['Training error rises with λ, so it votes for 10⁻⁹, the most flexible curve.', 'Validation error is U-shaped and lowest at 10⁻⁵, so λ* = 10⁻⁵.', 'λ = 10⁻⁹: train 0.049 ≪ validation 0.213, so it overfits. λ = 1: both high, so it underfits.', 'Refit on training plus validation with λ*, then open the test set once.'],
  ans: 'λ* = 10⁻⁵ with ε_VA = 0.073; training error would have chosen the overfitting 10⁻⁹.',
  wrong: 'The chosen λ’s validation error is optimistic: 20 equally good settings with true error 30 % show a best score of about 18 % on 50 mangoes. Choosing on the test set makes the test score just as optimistic.',
  sum: ['Training error only rises with λ, so it always picks λ = 0.', 'Choose on validation data, report on untouched test data.'],
  sticker: 'Training error rising and validation error U-shaped against log₁₀ λ for degree-9 ridge, with the overfit, sweet-spot and underfit zones and λ* = 10⁻⁵.'
},
51202: {
  t: 'K-fold cross-validation', src: 'CS 4780 L12 · ESL §7.10 · video T12 part 3',
  for: 'One small validation pile gives a noisy verdict; cross-validation lets every mango take a turn at being held out.',
  idea: [
    'Shuffle and cut D into K **folds**. For each candidate λ and each fold k, train on D ∖ D_k and score on D_k. The **cross-validation error** ε_λ averages the K held-out errors, and their spread s_λ says how far to trust it. Pick the smallest ε_λ, then **retrain on all of D**. Cost: |Λ|K + 1 trainings.',
    'K = 5 or 10 is standard; K = 2 is pessimistic, and **LOOCV** (K = n) is nearly unbiased but noisy and costly, except for linear smoothers, where the leave-one-out residual is (yᵢ − ŷᵢ)/(1 − Sᵢᵢ). Stratify classes, keep groups together, and redo every data-driven step inside the folds: feature selection outside them claimed 1.7 % error on coin-flip labels, against an honest 51.8 %.'
  ],
  box: '\\epsilon_\\lambda=\\frac1K\\sum_{k=1}^{K}\\epsilon_{k,\\lambda},\\qquad \\lambda^*=\\operatorname*{argmin}_{\\lambda}\\ \\epsilon_\\lambda',
  syms: [['K', 'the number of folds'], ['\\epsilon_{k,\\lambda}', 'the error on fold k of the model trained without it'], ['\\epsilon_\\lambda', 'the cross-validation error of λ'], ['\\lambda^*', 'the chosen hyperparameter']],
  ex: 'Degree-12 ridge on 25 mangoes, 5 folds of 5. At λ = 10⁻⁶ the fold errors are 0.111, 0.126, 0.081, 0.188, 0.058. The CV means for λ = 10⁻¹², 10⁻⁹, 10⁻⁶, 10⁻³, 1 are 0.270, 0.171, 0.113, 0.148, 0.376.',
  steps: ['ε at 10⁻⁶ = 0.564/5 = 0.113, the smallest mean, so λ* = 10⁻⁶; training error (0.056) would pick 10⁻¹².', 'One-standard-error rule: 0.113 + 0.050/√5 = 0.135; the simpler 10⁻³ scores 0.148 > 0.135, so keep 10⁻⁶.', 'Retrain on all 25 mangoes with λ*: 5 × 5 + 1 = 26 trainings.', 'LOOCV (25 runs per λ) gives 0.107 and the same winner.'],
  ans: 'λ* = 10⁻⁶ with CV error 0.113; 20 000 fresh mangoes confirm it is the true best (test 0.113).',
  wrong: 'The test set stays outside cross-validation. The winning CV error 0.113 is the best of five and therefore optimistic; an honest score needs an untouched test set or nested CV.',
  sum: ['Every fold is held out once; average the held-out errors.', 'Pick λ*, then retrain on all the data; K = n is LOOCV.'],
  sticker: 'Five runs of five folds with a different fold held out each time, the fold errors at λ = 10⁻⁶ and their mean 0.113.'
},
51203: {
  t: 'Telescopic search', src: 'CS 4780 L12 · video T12 part 6',
  for: 'The right λ may lie anywhere from 10⁻⁵ to 10². Telescopic search finds the neighbourhood first, then the street.',
  idea: [
    '**Telescopic search** tunes one hyperparameter in two stages. The **coarse** stage tries one value per power of ten, 10⁻⁵, …, 10². The **fine** stage tries a linear grid around the coarse winner λ°: 0.2λ°, 0.4λ°, …, 1.8λ°. Each candidate is scored on a validation set or by cross-validation.',
    'Powers of ten suit λ because it acts by ratios: 0.001 → 0.002 changes the fit about as much as 10 → 20. If the coarse winner sits at the edge of the range, extend the range before zooming. The method assumes a smooth curve with one valley; a narrow dip between two coarse points can be missed.'
  ],
  box: '\\lambda\\in\\{10^{-5},\\ldots,10^{2}\\}\\ \\longrightarrow\\ \\lambda^{\\circ}\\ \\longrightarrow\\ \\lambda\\in\\lambda^{\\circ}\\cdot\\{0.2,0.4,\\ldots,1.8\\}',
  syms: [['\\lambda', 'the hyperparameter being tuned'], ['\\lambda^{\\circ}', 'the best value of the coarse stage']],
  ex: 'Ridge with 30 features and 40 mangoes. Coarse validation errors for λ = 10⁻⁵ … 10²: 13.97, 13.97, 13.96, 13.80, 12.53, 7.92, 4.28, 4.85. Run both stages.',
  steps: ['The curve falls to 4.275 at λ = 10 and rises to 4.846 at 100: a clear valley, so λ° = 10.', 'Fine grid λ = 2, 4, …, 18: 6.289, 5.031, 4.569, 4.368, 4.275, 4.234, 4.220, 4.221, 4.230.', 'The minimum is 4.220 at λ = 14.', 'Cost 8 + 9 = 17 trainings, against 9 per decade × 7 decades = 63 for a fine grid everywhere.'],
  ans: 'λ* = 14 with ε_VA = 4.220 (against 4.275 at 10) after only 17 trainings.',
  wrong: 'Zoom only once the coarse curve has a clear valley (here 7.92, 4.28, 4.85). If it is still falling at the last value, extend the range first; too few coarse values can miss a narrow optimum.',
  sum: ['First powers of ten, then multiples 0.2 to 1.8 of the winner.', 'Many scales covered with few trainings.'],
  sticker: 'Coarse validation errors on a log axis from 10⁻⁵ to 10² with 10 circled, telescoping into a linear axis from 2 to 18 with the best value 14.'
},
51204: {
  t: 'Grid search and random search', src: 'CS 4780 L12 · video T12 part 6',
  for: 'With several hyperparameters, where the candidates sit matters as much as how many there are.',
  idea: [
    '**Grid search** fixes a few values per hyperparameter and tries every combination, so it costs the product ∏mⱼ: 5 values for 4 knobs is already 625 trainings. When some knobs barely matter, the grid keeps re-trying the same few values of the important one.',
    '**Random search** draws each setting at random, so N runs test N distinct values of every knob (Bergstra and Bengio). Each draw misses the best 5 % of the space with probability 0.95, so N draws hit it with probability 1 − 0.95ᴺ, whatever the number of knobs. Draw scale knobs like λ **log-uniformly**, with the exponent uniform in [−5, 2].'
  ],
  box: '\\text{grid: }\\prod_{j=1}^{p}m_j\\ \\text{runs},\\qquad P(\\text{a random draw lands in the best }5\\%)\\ \\text{after }N:\\ 1-0.95^{N}',
  syms: [['p', 'the number of hyperparameters'], ['m_j', 'the number of grid values of hyperparameter j'], ['N', 'the number of random draws']],
  ex: 'Two knobs on [0, 1], and only a matters: ε_VA = 0.30 − 0.15·exp(−((a − 0.62)/0.08)²) + 0.01b. Compare a 3 × 3 grid with 9 random draws on the same budget.',
  steps: ['The grid tries only a ∈ {1/6, 1/2, 5/6}, each three times; its best is a = 1/2, b = 1/6: 0.30 − 0.15e^(−2.25) + 0.0017 ≈ 0.286.', 'Nine random draws try nine values of a; one lands at a = 0.60, inside the valley: 0.166.', 'For a top-5 % region, 60 draws give 1 − 0.95⁶⁰ = 0.954.', 'A 6 × 6 grid spends 36 runs on 6 values of a; 36 random runs test 36.'],
  ans: 'Random search finds 0.166 against the grid’s 0.286 on 9 runs; 60 draws hit the top 5 % with probability 0.95.',
  wrong: 'Random search is not worse for being random: on the same budget it explores each knob more densely. It is not guaranteed to win either; 9 random draws beat this grid 90 % of the time.',
  sum: ['Grid search is systematic but multiplies with every knob.', 'Random search tries a new value of every knob on every run.'],
  sticker: 'A 3 × 3 grid and nine random points in the (a, b) square, each projected onto the error curve in a with its narrow valley near 0.62: best 0.286 against 0.166.'
},
51205: {
  t: 'Early stopping', src: 'CS 4780 L12 · video T12 part 7',
  for: 'Early stopping regularizes iterative training without any penalty term; it is standard for neural networks and boosting.',
  idea: [
    '**Early stopping** starts gradient descent at 𝐰 = 0, checks the validation error after every step, and keeps the weights from the best step M*. The number of steps M is a **hyperparameter**. On the ridge data, training error keeps falling, but validation error is lowest after 11 steps (4.36, ‖𝐰‖ = 1.66); running on to OLS gives 13.97 with ‖𝐰‖ = 3.88. In practice stop after a **patience** of p steps with no gain.',
    'Why it regularizes: with A = XᵀX and 𝐰_LS the least-squares answer, each step is 𝐰 ← (I − ηA)𝐰 + ηA𝐰_LS, which gives the box. Along an eigenvector with eigenvalue s it keeps 1 − (1 − ηs)ᴹ of 𝐰_LS, while ridge keeps s/(s + λ). Strong directions survive and weak, noisy ones are cut, as for ridge with λ ≈ 1/(ηM).'
  ],
  box: 'M^*=\\operatorname*{argmin}_{M}\\ \\epsilon_{VA}\\big(\\mathbf w^{(M)}\\big),\\qquad \\mathbf w^{(M)}=\\big[I-(I-\\eta A)^M\\big]\\mathbf w_{LS}',
  syms: [['M', 'the number of gradient steps'], ['\\mathbf w^{(M)}', 'the weights after M steps from 0'], ['\\eta', 'the step size'], ['A', 'XᵀX, with eigenvalues s'], ['\\mathbf w_{LS}', 'the least-squares weights']],
  ex: 'Gradient descent with η = 0.1 and M = 50 steps. Compare its shrink factor 1 − (1 − ηs)ᴹ with ridge’s s/(s + λ) at λ = 1/(ηM), for s = 5, 1, 0.2 and 0.02.',
  steps: ['λ = 1/(0.1 × 50) = 0.2.', 's = 5: 1 − 0.5⁵⁰ ≈ 1.000 against 5/5.2 = 0.962. s = 1: 1 − 0.9⁵⁰ = 0.995 against 1/1.2 = 0.833.', 's = 0.2: 1 − 0.98⁵⁰ = 0.636 against 0.2/0.4 = 0.500.', 's = 0.02: 1 − 0.998⁵⁰ = 0.095 against 0.02/0.22 = 0.091.'],
  ans: 'Both keep the strong directions and cut the weak ones: not identical, same spirit, with more steps acting like a smaller λ.',
  wrong: 'M* is chosen on validation data, so ε_VA = 4.36 at M* is optimistic: it is the minimum of 120 noisy readings. Report the test error separately.',
  sum: ['Stop where the validation error is lowest; training error keeps falling.', 'Fewer steps keep 𝐰 small, like ridge with λ ≈ 1/(ηM).'],
  sticker: 'Training error falling and validation error turning up against gradient steps 0 to 120, with the stop at M* = 11 (4.36) and OLS at 13.97.'
}
});
