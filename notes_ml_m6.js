/* ML notebook notes rewritten from the Manim lectures, group 6 (overrides notes_ml_a/b/c by card id) */
window.NOTES_ML = Object.assign(window.NOTES_ML || {}, {

/* ---------- Topic 15 · Bagging and random forests (Manim topic_15) ---------- */
51501: {
  t: 'Averaging classifiers reduces variance', src: 'CS 4780 L18 · video T15 part 1',
  for: 'Averaging attacks only the variance term of the bias–variance decomposition; it is the idea behind bagging and random forests.',
  idea: [
    'Deep trees and 1-NN have tiny **bias** but huge **variance**: swap two mangoes in the basket and the rule changes. The **expected rule** h̄ averages h_D over all baskets. Five friends with five baskets fit five wildly different rules; their pointwise average, the **committee**, is already calmer, and with 60 friends it sits on h̄.',
    'Fix a test mango. With independent baskets the m predictions are i.i.d. with mean h̄(𝐱) and variance σ². By linearity the committee has mean h̄(𝐱), so the **bias is unchanged**; by independence its variance is σ²/m, and Chebyshev turns this into the **weak law of large numbers**. The catch: we own one basket, not m.'
  ],
  box: '\\hat h=\\frac1m\\sum_{i=1}^{m}h_{D_i}\\ \\xrightarrow{\\ m\\to\\infty\\ }\\ \\bar h,\\qquad \\mathbb E\\Big[\\big(\\hat h(\\mathbf x)-\\bar h(\\mathbf x)\\big)^2\\Big]=\\frac{\\sigma^2(\\mathbf x)}{m}',
  syms: [['\\hat h', 'the committee: the average of the m rules'], ['h_{D_i}', 'the rule learned from basket D_i ~ Pⁿ'], ['\\bar h', 'the expected rule, the average over all baskets'], ['\\sigma^2(\\mathbf x)', 'the variance of one rule’s prediction at 𝐱'], ['m', 'the number of independent baskets']],
  ex: 'Error budget at a test mango: noise 0.10, bias² 0.05, one rule’s variance 0.40. Find the expected test error of a committee of m = 1, 10 and 100 rules.',
  steps: ['The error is noise + bias² + variance/m = 0.15 + 0.40/m.', 'm = 1: 0.15 + 0.40 = 0.55.', 'm = 10: 0.15 + 0.04 = 0.19.', 'm = 100: 0.15 + 0.004 = 0.154.'],
  ans: 'The error falls 0.55 → 0.19 → 0.154 but never below the floor bias² + noise = 0.15.',
  wrong: 'Averaging removes variance, not bias: 1000 straight lines with bias² 2.0 average to a line that still has bias² 2.0.',
  sum: ['A committee of m independent rules has variance σ²/m and the same bias.', 'Use it on low-bias, high-variance learners such as deep trees.'],
  sticker: 'Stacked error bars for m = 1, 10, 100: noise 0.10 and bias² 0.05 fixed, the variance block 0.40/m shrinking to the floor 0.15.'
},
51502: {
  t: 'Bagging: bootstrap aggregating', src: 'CS 4780 L18 · video T15 parts 2–3',
  for: 'Bagging imitates many baskets by re-drawing the one basket we own, then averages the models trained on the bags.',
  idea: [
    'We cannot go back to the stall P, so the basket plays the stall: the **empirical distribution** Q gives each mango mass 1/n. A **bootstrap** bag is n draws from D **with replacement**; from A–E we got ACCDE, ABBDE and ACDDE, missing B, C and B. Train one model per bag, in **parallel**, and **aggregate**: the mean for regression, a vote for classes. On 30 mangoes bagged 1-NN cut the error from 0.26 to 0.14.',
    'Bags overlap, so the trees are **correlated** (ρ), and the M × M covariance grid leaves a **floor** ρσ².'
  ],
  box: 'h(\\mathbf x)=\\frac1M\\sum_{j=1}^{M}h_j(\\mathbf x),\\quad D_j\\sim Q^n;\\qquad \\mathrm{Var}\\big(h(\\mathbf x)\\big)=\\rho\\sigma^2+\\frac{1-\\rho}{M}\\,\\sigma^2',
  syms: [['h(\\mathbf x)', 'the bagged prediction'], ['M', 'the number of bags'], ['h_j', 'the model 𝒜(D_j) trained on bag j'], ['Q^n', 'n draws with replacement from the basket D'], ['\\sigma^2', 'the variance of one model’s prediction'], ['\\rho', 'the correlation between two models']],
  ex: 'M = 5 trees, each with variance σ² = 1 at a test mango, pairwise correlation ρ = 0.3. Find the variance of their average.',
  steps: ['The 5 × 5 covariance grid: 5 diagonal cells of 1, 20 off-diagonal cells of 0.3.', 'Their sum is 5 + 6 = 11; dividing by M² = 25 gives 0.44.', 'Check with the formula: 0.3 + 0.7/5 = 0.44.', 'Independent trees: 5/25 = 0.20; with ρ = 0.3, 100 trees still leave 0.307.'],
  ans: 'Var = 0.44, against 0.20 for independent trees; it never drops below 0.3.',
  wrong: 'Bags come from D, not from P, and share mangoes (bags 1 and 2 share A, D, E), so ρ > 0 and the variance never reaches 0.',
  sum: ['Bagging = bootstrap bags, then the mean or a vote, trained in parallel.', 'Correlated trees leave a floor ρσ²; more trees never hurt.'],
  sticker: 'The basket A B C D E with arrows to the bags ACCDE, ABBDE, ACDDE, each bag’s missing mango (B, C, B) noted.'
},
51503: {
  t: 'Each bag leaves out about 1/e of the data', src: 'CS 4780 L18 · video T15 part 4',
  for: 'This computes how much of the basket one bootstrap bag misses; those mangoes are a free test set for that tree.',
  idea: [
    'One draw misses a given mango with probability 1 − 1/n. The n draws are independent because each mango is put back, so it is **left out** of the bag with probability (1 − 1/n)ⁿ. Taking logs, n ln(1 − 1/n) = −1 − 1/(2n) − … → −1, so the limit is **1/e ≈ 0.368**; it is already 0.358 at n = 20.',
    'Count the **distinct** mangoes in a bag with one indicator per mango. Linearity of expectation works even though the indicators are dependent: E[U] ≈ 0.632n. So each tree sees about 63 % of the distinct data, and the other 37 % are **out of bag** for it.'
  ],
  box: 'P\\big[(\\mathbf x_i,y_i)\\notin D_j\\big]=\\Big(1-\\frac1n\\Big)^{n}\\xrightarrow{\\,n\\to\\infty\\,}\\frac1e\\approx0.368,\\qquad \\mathbb E[U]=n\\Big(1-\\big(1-\\tfrac1n\\big)^{n}\\Big)\\approx0.632\\,n',
  syms: [['(\\mathbf x_i,y_i)', 'a fixed mango of the basket'], ['D_j', 'one bootstrap bag'], ['n', 'the basket size, also the bag size'], ['U', 'the number of distinct mangoes in the bag'], ['e', 'Euler’s number, about 2.718']],
  ex: 'A basket of n = 10. One bag of 10 draws missed mangoes 9 and 10 and picked 2 and 8 twice. What do we expect, and what happens at n = 100?',
  steps: ['A mango is missed with probability 0.9¹⁰ = 0.349, so on average 10 × 0.349 = 3.49 mangoes are left out; this bag missed 2.', 'So a bag of 10 holds 6.51 distinct mangoes on average; this one held 8.', 'For n = 100: 0.99¹⁰⁰ = 0.366, so E[U] = 100(1 − 0.366) = 63.40.', 'A simulation of 10 000 bags (seed 3) gives 63.37.'],
  ans: 'About 3.5 of 10 mangoes are out of each bag; a bag of 100 holds about 63.4 distinct mangoes.',
  wrong: '1/e ≈ 37 % is the fraction left out; 63 % is the fraction of distinct mangoes in the bag, which still has n entries. With n = 1000: 368 out, 632 distinct in.',
  sum: ['A bag leaves out (1 − 1/n)ⁿ → 1/e ≈ 37 % of the mangoes.', 'Those untasted mangoes test that tree for free.'],
  sticker: 'The curve (1 − 1/n)ⁿ against n with points at n = 1, 5, 10, 20 (0, 0.33, 0.35, 0.36) rising to a dashed line at 1/e ≈ 0.368.'
},
51504: {
  t: 'Out-of-bag error', src: 'CS 4780 L18 · video T15 part 5',
  for: 'The out-of-bag error estimates the test error of a bagged model from the trees already trained, with no data set aside.',
  idea: [
    'Tabulate which mango sits in which bag. For mango i, **Sᵢ** is the set of bags that miss it; only those trees never saw it, so they are its **fair judges**. The **OOB committee** h̃ᵢ averages them, and the **OOB error** averages its loss over the mangoes. A mango in every bag is skipped (chance 0.672⁴ ≈ 0.20 with 4 bags); with m trees each mango has about m/e OOB trees.',
    'OOB is cross-validation for free: every mango both trains and tests, by different trees. It is slightly **pessimistic**, each committee being about 37 % of the forest. Use it to tune m and k.'
  ],
  box: 'S_i=\\{k:(\\mathbf x_i,y_i)\\notin D_k\\},\\quad \\tilde h_i=\\frac1{|S_i|}\\sum_{k\\in S_i}h_k,\\qquad \\epsilon_{OOB}=\\frac1n\\sum_{i=1}^{n}\\ell\\big(\\tilde h_i(\\mathbf x_i),y_i\\big)',
  syms: [['S_i', 'the bags that do not contain mango i'], ['\\tilde h_i', 'the OOB committee of mango i'], ['h_k', 'the tree trained on bag D_k'], ['\\ell', 'the loss, squared here'], ['n', 'the number of mangoes with a non-empty Sᵢ']],
  ex: 'Bags D₁ = ACCDE, D₂ = ABBDE, D₃ = ACDDE, D₄ = BBCEE; sweetness A 7, B 3, C 8, D 4, E 6. Out-of-bag trees say A: h₄ = 6; B: h₁ = 4, h₃ = 2; C: h₂ = 6; D: h₄ = 5. Find the squared-loss OOB error.',
  steps: ['S_A = {4}, S_B = {1, 3}, S_C = {2}, S_D = {4}, S_E = ∅, so E is skipped.', 'A: (6 − 7)² = 1. B: (4 + 2)/2 = 3, error 0.', 'C: (6 − 8)² = 4. D: (5 − 4)² = 1.', 'ε_OOB = (1 + 0 + 4 + 1)/4 = 1.5.'],
  ans: 'ε_OOB = 1.5 over the four mangoes that have a fair committee.',
  wrong: 'Averaging all trees on a training mango is training error in disguise: trees 1–3 memorised A = 7, so we get 0.0625, not the honest 1.',
  sum: ['Each mango is judged only by trees whose bags missed it.', 'The OOB error is a free, slightly pessimistic test estimate.'],
  sticker: 'A grid of bags D₁–D₄ against mangoes A–E with counts, the zero cells highlighted, and S_A = {4}, S_B = {1, 3}, S_E = ∅ underneath.'
},
51505: {
  t: 'Random forests', src: 'CS 4780 L18 · video T15 part 6',
  for: 'A random forest is bagging of full-depth trees with random features at every split; the decorrelated trees average better.',
  idea: [
    'In bagging, colour is the strongest clue, so every bag’s tree asks about colour first and the trees are near copies: high **ρ**. A **random forest** grows a **full-depth** tree on each bag, but before **every split** it draws k of the d features at random and splits on the best of them; the default is k = √d (d/3 for regression), and k = d is plain bagging.',
    'Colour is offered at a split with probability k/d, so many trees start elsewhere and ρ falls. Each tree gets slightly worse (higher bias and σ²), but the floor ρσ² drops. There are two forgiving knobs, m and k; no feature scaling is needed, and the OOB error comes free.'
  ],
  box: 'P(\\text{feature offered at a split})=\\frac{\\binom{d-1}{k-1}}{\\binom dk}=\\frac kd,\\qquad \\mathrm{Var}=\\rho\\sigma^2+\\frac{1-\\rho}{M}\\,\\sigma^2',
  syms: [['d', 'the number of features'], ['k', 'the features drawn at each split'], ['\\rho', 'the correlation between two trees'], ['\\sigma^2', 'the variance of one tree'], ['M', 'the number of trees']],
  ex: 'Features colour, softness, smell, weight (d = 4), k = 2, M = 100 trees. Illustrative numbers: bagged trees ρ = 0.6, σ² = 1; forest trees ρ = 0.2, σ² = 1.2. Compare.',
  steps: ['Colour is offered with probability C(3, 1)/C(4, 2) = 3/6 = 1/2.', 'Bagging: 0.6 + 0.4/100 = 0.604.', 'Forest: 0.2 · 1.2 + 0.8 · 1.2/100 = 0.24 + 0.0096 ≈ 0.250.', 'With d = 100 and k = 10, colour is missing from 9 splits in 10.'],
  ans: 'The weaker but less alike forest trees reach 0.25, less than half of bagging’s 0.604.',
  wrong: 'Features are redrawn at every split, not once per tree; trees grow to full depth, unpruned; feature sampling lowers correlation and slightly raises bias.',
  sum: ['Random forest = bagging + k random features at every split.', 'Lower ρ lowers the floor ρσ²; m and k are the only knobs.'],
  sticker: 'Top row: three bagged trees all rooted at “colour?”. Bottom row: forest trees rooted at “colour?”, “softness?”, “weight?” (k = 2 of d = 4).'
},

/* ---------- Topic 16 · Boosting (Manim topic_16) ---------- */
51601: {
  t: 'Boosting: weak learners make a strong one', src: 'CS 4780 L19 · video T16 part 1',
  for: 'Boosting attacks bias: it adds crude rules one at a time until their weighted sum is flexible, whereas bagging attacks variance.',
  idea: [
    'Kearns and Valiant (1988) asked whether a **weak learner**, beating a coin flip by a fixed edge γ on **every** weighting of the data, can be turned into a **strong learner** of any accuracy. Schapire (1990) proved it can; Freund and Schapire made it practical as AdaBoost (Gödel Prize 2003).',
    'The team is a **greedy additive model**: each new rule is trained on what the current team still gets wrong, and earlier rules are never revisited. One axis-aligned **stump** cannot follow a slanted border, but the sign of a sum of 7 stumps draws a **staircase** that hugs it. On 200 mangoes one stump has 22 % training error, which is **bias**; 10 stumps give 1.5 % training and 7.3 % test error.'
  ],
  box: 'H_T(\\mathbf x)=\\sum_{t=1}^{T}\\alpha_t\\,h_t(\\mathbf x),\\qquad h_t\\in\\mathbb H\\ \\text{(weak)},\\quad \\alpha_t\\ge0,\\qquad \\hat y=\\operatorname{sign}H_T(\\mathbf x)',
  syms: [['H_T', 'the team after T rounds'], ['h_t', 'the t-th weak rule, output ±1'], ['\\alpha_t', 'its vote'], ['\\mathbb H', 'the weak class, e.g. stumps or shallow trees'], ['T', 'the number of rounds']],
  ex: 'Three rules with votes α = (0.8, 0.7, 0.7) say (+1, −1, −1) about a mango. Classify it, then flip the third rule to +1.',
  steps: ['H = 0.8 − 0.7 − 0.7 = −0.6.', 'sign(H) = −1: the team says sour, although the loudest rule said sweet.', 'With the third rule at +1: H = 0.8 − 0.7 + 0.7 = 0.8, so sweet.', 'Each rule is crude; the weighted sum bends the border, from 22 % training error with one stump to 1.5 % with ten.'],
  ans: 'H = −0.6, sour; with the third rule flipped, H = 0.8, sweet.',
  wrong: 'Boosting targets bias, not variance. Boosting full-depth trees defeats the purpose: they already have 0 % training error, so later rounds memorise noise.',
  sum: ['Boosting adds weak rules one at a time into a weighted vote Σαₜhₜ.', 'Simple high-bias rules such as stumps build a low-bias team.'],
  sticker: 'A yellowness–softness square with a dashed diagonal border, sweet and sour dots, and the staircase drawn by the sign of seven stumps.'
},
51602: {
  t: 'Boosting as gradient descent in function space', src: 'CS 4780 L19 · video T16 part 2',
  for: 'Boosting is gradient descent in which each step adds a whole rule; this one recipe gives GBRT, AdaBoost and other boosters.',
  idea: [
    'The loss looks only at the n numbers H(𝐱ᵢ). Adding αh moves each by αh(𝐱ᵢ), and a first-order Taylor expansion gives ℓ(H + αh) ≈ ℓ(H) + αΣrᵢh(𝐱ᵢ), where **rᵢ** is the derivative of the loss with respect to the **prediction** H(𝐱ᵢ). Each mango’s **wish** is −rᵢ: higher, or lower.',
    'So the weak learner picks the rule with the most negative score Σrᵢh(𝐱ᵢ), the allowed direction closest to −r, and stops when no score is negative. Squared loss gives **GBRT**, exponential loss **AdaBoost**.'
  ],
  box: 'h_{t+1}=\\operatorname*{argmin}_{h\\in\\mathbb H}\\ \\sum_{i=1}^{n}r_i\\,h(\\mathbf x_i),\\qquad r_i=\\frac{\\partial\\ell}{\\partial H(\\mathbf x_i)},\\qquad \\text{stop if }\\min_h\\sum_i r_ih(\\mathbf x_i)\\ge0',
  syms: [['h_{t+1}', 'the next weak rule'], ['\\mathbb H', 'the class of weak rules'], ['r_i', 'the gradient of the loss ℓ at mango i'], ['H(\\mathbf x_i)', 'the team’s current prediction for mango i']],
  ex: '°Brix y = (9, 11, 14, 16, 15), squared loss, team H = 13. Score h_A (+1 if x > 2.5), h_B (+1 if x > 4.5), h_C (always +1); step α = 1.',
  steps: ['r = H − y = (4, 2, −1, −3, −2).', 'h_A = (−1, −1, +1, +1, +1): score −4 − 2 − 1 − 3 − 2 = −12.', 'h_B scores −4 − 2 + 1 + 3 − 2 = −4; h_C scores 0.', 'Add h_A: H = (12, 12, 14, 14, 14); the loss falls from 17 to 7.5.'],
  ans: 'h_A wins with score −12, and one round cuts the loss from 17 to 7.5.',
  wrong: 'The gradient is taken with respect to each prediction, not a parameter vector: r₁ = 13 − 9 = 4.',
  sum: ['Each boosting step adds the rule that agrees best with −r.', 'Change the loss and only the gradient rᵢ changes.'],
  sticker: 'Five dots at °Brix 9, 11, 14, 16, 15 under the flat line H = 13, wish arrows from the line to each dot, and the cut of h_A at 2.5.'
},
51603: {
  t: 'Gradient boosted regression trees', src: 'CS 4780 L19 · video T16 parts 3–4',
  for: 'GBRT is functional gradient descent with squared loss and small regression trees, and the usual winner on tabular data.',
  idea: [
    'With squared loss rᵢ = H(𝐱ᵢ) − yᵢ = −tᵢ, minus the **residual**. Expanding Σ(h(𝐱ᵢ) − tᵢ)² = Σh² − 2Σtᵢh(𝐱ᵢ) + Σtᵢ² with Σh² held fixed shows that a least-squares fit to the residuals is exactly the steepest-descent rule.',
    'GBRT starts from the mean label, and each round fits a shallow **CART** tree (depth 3–6; a stump is depth 1) to the residuals and adds α times it. Small α, **shrinkage**, needs more rounds but generalises better: on 40 noisy mangoes the best test error is 3.31 at T = 17 with α = 1, and 2.84 at T = 137 with α = 0.1. Choose T by **early stopping** on validation data.'
  ],
  box: 'H_0=\\bar y,\\qquad t_i=y_i-H(\\mathbf x_i),\\qquad h_t=\\operatorname*{argmin}_{h}\\sum_{i=1}^{n}\\big(h(\\mathbf x_i)-t_i\\big)^2,\\qquad H\\leftarrow H+\\alpha\\,h_t',
  syms: [['H_0', 'the starting constant, the mean label'], ['t_i', 'the residual of mango i'], ['h_t', 'the regression tree fitted in round t'], ['H', 'the current team'], ['\\alpha', 'the shrinkage step, about 0.1']],
  ex: 'Yellowness x = 1, 2, 3, 4 with °Brix y = 2, 4, 7, 11; regression stumps, α = 0.5. Run two rounds.',
  steps: ['H₀ = 6, residuals t = (−4, −2, 1, 5), SSE 46.', 'Round 1: the cut at 2.5 (leaves −3 | 3) fits with SSE 10; cuts at 1.5 and 3.5 give 24.67 and 12.67. H₁ = (4.5, 4.5, 7.5, 7.5), SSE 19.', 'Round 2: t = (−2.5, −0.5, −0.5, 3.5); the cut at 3.5 wins (−1.17 | 3.5). H₂ = (3.92, 3.92, 6.92, 9.25), SSE 6.75.', 'A new mango at x = 3.2: 6 + 0.5 · 3 + 0.5 · (−1.17) = 6.92.'],
  ans: 'The SSE falls 46 → 19 → 6.75, and H₂(3.2) = 6.92 °Brix.',
  wrong: 'Fit the trees to the residuals, not the labels: fitting round 2 to (2, 4, 7, 11) gives leaves 3 | 9, H = (6, 6, 12, 12) and SSE back at 46.',
  sum: ['GBRT fits small trees to the residuals and adds a fraction α of each.', 'For squared loss the residual is the negative gradient.'],
  sticker: 'Four dots at (1, 2), (2, 4), (3, 7), (4, 11), the line H₀ = 6 with residual bars −4, −2, 1, 5, and the first stump cut at 2.5 (−3 | +3).'
},
51604: {
  t: 'AdaBoost: exponential loss and weighted error', src: 'CS 4780 L19 · video T16 part 5',
  for: 'AdaBoost is boosting with the exponential loss; its functional gradient turns into a re-weighted classification problem.',
  idea: [
    'The **margin** z = yH(𝐱) is positive when the team is right. AdaBoost replaces the 0/1 loss by the **exponential loss** e⁻ᶻ, smooth and above the step; at z = −3 it is 20.1 (logistic 4.4, hinge 4). Its gradient is rᵢ = −yᵢe^(−yᵢH(𝐱ᵢ)); scaling these sizes to sum to 1 gives the **weights** wᵢ.',
    'Since yᵢh(𝐱ᵢ) is +1 when h is right and −1 when it is wrong, Σrᵢh(𝐱ᵢ) = −Z[(1 − ε) − ε] = Z(2ε − 1). So the weak learner just minimises the **weighted error** ε. Descent needs ε < ½; for ε > ½ use −h.'
  ],
  box: 'w_i=\\frac{e^{-y_iH(\\mathbf x_i)}}{Z},\\quad Z=\\sum_{j}e^{-y_jH(\\mathbf x_j)},\\qquad \\sum_i r_ih(\\mathbf x_i)=Z(2\\epsilon-1),\\quad \\epsilon=\\sum_{i:\\,h(\\mathbf x_i)\\ne y_i}w_i',
  syms: [['w_i', 'the weight of mango i, summing to 1'], ['y_i', 'the label, −1 or +1'], ['H(\\mathbf x_i)', 'the team’s score for mango i'], ['Z', 'the total exponential loss, the normaliser'], ['\\epsilon', 'the weighted error of the rule h']],
  ex: 'Weights w = (0.1, 0.1, 0.1, 0.2, 0.5); mango 5 was missed before. Stump A misses only mango 5; stump B misses mangoes 1, 2 and 3. Which does AdaBoost pick?',
  steps: ['Stump A: one mistake, ε = 0.5, a coin flip; its score Z(2ε − 1) = 0.', 'Stump B: three mistakes, ε = 0.1 + 0.1 + 0.1 = 0.3.', 'Score of B: Z(0.6 − 1) = −0.4Z < 0, a descent direction.', 'Weights track handling: yH = +2 gives e⁻² = 0.14, yH = −2 gives e² = 7.39.'],
  ans: 'B is picked: three light mistakes (ε = 0.3) beat one heavy one (ε = 0.5).',
  wrong: 'Label noise: a mislabelled mango the team rightly calls with H = 3 has margin −3 and weight ∝ e³ = 20, 400 times a normal mango’s e⁻³ = 0.05.',
  sum: ['AdaBoost weights mango i by e^(−yᵢH(𝐱ᵢ)), normalised to sum 1.', 'The weak learner minimises the weighted error ε, which must stay below ½.'],
  sticker: 'Loss against the margin z: the 0/1 step, hinge, logistic and the steep exponential, with 20.1, 4.4 and 4 marked at z = −3.'
},
51605: {
  t: 'AdaBoost: step size and re-weighting', src: 'CS 4780 L19 · video T16 parts 6–7',
  for: 'For the exponential loss the line search has a closed form, so AdaBoost has no step size to tune.',
  idea: [
    'Once h is chosen, ℓ(α) = Z[(1 − ε)e^(−α) + εe^α], and setting the derivative to zero gives e^(2α) = (1 − ε)/ε. So **α is half the log-odds** of h being right: 1.10 at ε = 0.1, 0.69 at 0.2, 0 at ½ (the rule is ignored), negative above ½ (the rule is used upside down).',
    'Each weight is multiplied by e^(−αyᵢh(𝐱ᵢ)) and divided by the **normaliser** 2√(ε(1 − ε)). Right mangoes are then multiplied by 1/(2(1 − ε)), wrong ones by 1/(2ε). Afterwards the wrong mangoes hold exactly ½, so the last rule looks like a coin flip and the next rule must differ.'
  ],
  box: '\\alpha=\\frac12\\ln\\frac{1-\\epsilon}{\\epsilon},\\qquad w_i\\leftarrow\\frac{w_i\\,e^{-\\alpha\\,y_ih(\\mathbf x_i)}}{2\\sqrt{\\epsilon(1-\\epsilon)}}',
  syms: [['\\alpha', 'the vote of the new rule'], ['\\epsilon', 'its weighted error'], ['w_i', 'the weight of mango i'], ['y_ih(\\mathbf x_i)', '+1 if h is right on mango i, −1 if wrong']],
  ex: 'Six mangoes at ripeness x = 1…6 with labels (+, +, +, −, −, +), weights 1/6, stumps as weak rules. Run three rounds of AdaBoost.',
  steps: ['Round 1: “+ left of 3.5” misses mango 6: ε₁ = 1/6, α₁ = ½ ln 5 = 0.805. Mango 6 becomes 1/6 · 3 = 1/2, the others 1/6 · 3/5 = 1/10.', 'Round 2: “always +” misses 4 and 5: ε₂ = 1/5, α₂ = ½ ln 4 = 0.693; weights (1/16, 1/16, 1/16, 1/4, 1/4, 5/16).', 'Round 3: “+ right of 5.5” misses 1, 2, 3: ε₃ = 3/16, α₃ = ½ ln(13/3) = 0.733.', 'H₃ = (0.765, 0.765, 0.765, −0.845, −0.845, 0.622): all six signs match.'],
  ans: 'Training error 0 after three rounds, though every stump erred; check: Σe^(−yH) = 6 · 0.745 · 0.800 · 0.781 = 2.793.',
  wrong: 'The normaliser is 2√(ε(1 − ε)), not ε(1 − ε): with ε = 0.2, dividing by 0.16 instead of 0.8 makes the weights sum to 5.',
  sum: ['α = ½ ln((1 − ε)/ε): good rules shout, coin flips whisper.', 'Re-weighting leaves the last rule at weighted error exactly ½.'],
  sticker: 'The curve α = ½ ln((1 − ε)/ε) against ε through (0.1, 1.10), (0.2, 0.69) and (0.5, 0), dipping negative beyond ½.'
},
51606: {
  t: 'AdaBoost drives training error to zero', src: 'CS 4780 L19 · video T16 part 8',
  for: 'This theorem says how fast AdaBoost fits the training set when every weak rule beats a coin flip by a fixed edge.',
  idea: [
    'Unrolling the updates, the weight of mango i after T rounds is e^(−yᵢH_T(𝐱ᵢ)) divided by n∏Zₜ, with Zₜ = 2√(εₜ(1 − εₜ)). Weights sum to 1, so the exponential loss is n∏Zₜ. A mistake has e^(−yH) ≥ 1, so the training error is at most ∏Zₜ.',
    'If every εₜ ≤ ½ − c, then Zₜ = √(1 − (1 − 2εₜ)²) ≤ √(1 − 4c²), and the bound falls **exponentially** in T. The error is a multiple of 1/n, so it is **exactly 0** once the bound drops below 1/n, after T > ln n/(2c²) = **O(log n)** rounds. On clean data test error often keeps improving, as the **margins** keep growing.'
  ],
  box: '\\sum_i e^{-y_iH_T(\\mathbf x_i)}=n\\prod_{t=1}^{T}Z_t,\\qquad \\text{train err}\\le\\prod_{t=1}^{T}2\\sqrt{\\epsilon_t(1-\\epsilon_t)}\\le(1-4c^2)^{T/2}\\le e^{-2c^2T}',
  syms: [['H_T', 'the team after T rounds'], ['n', 'the number of training mangoes'], ['Z_t', 'the normaliser of round t'], ['\\epsilon_t', 'the weighted error in round t'], ['c', 'the guaranteed edge over a coin flip']],
  ex: 'n = 1000 mangoes and every weak rule has εₜ ≤ 0.4. After how many rounds is zero training error guaranteed?',
  steps: ['c = 0.1, so each round multiplies the bound by √(1 − 0.04) = 0.980.', 'We need 1000 · 0.96^(T/2) < 1: T/2 > ln 1000/(−ln 0.96) = 6.908/0.0408 = 169.2.', 'So T ≥ 339; the looser e^(−2c²T) form needs T ≥ 346.', 'Doubling n costs only ln 2/(2c²) ≈ 35 more rounds.'],
  ans: 'Zero training error is guaranteed after T = 339 rounds (346 with the exponential form).',
  wrong: 'Zero training error says nothing about test error: with 10 % flipped labels, test error climbs from 17.7 % to 21.6 %.',
  sum: ['The exponential loss equals n∏Zₜ and bounds the training error.', 'A fixed edge c gives zero training error after O(log n) rounds.'],
  sticker: 'Over rounds T: the falling exponential-loss curve, the dashed training-error staircase hitting 0 at round 31, and the test error levelling near 7 %.'
},

/* ---------- Topic 17 · Neural networks, CNNs and transformers (Manim topic_17) ---------- */
51701: {
  t: 'Multi-layer perceptrons and ReLU', src: 'CS 4780 L20 · video T17 parts 1–2',
  for: 'A neural network learns the feature map φ instead of fixing it, then puts a linear rule on the learned features.',
  idea: [
    'Kernels fix φ in advance; an **MLP** learns it as φ(𝐱) = σ(W₁𝐱 + 𝐛₁), each hidden unit a learned **clue** such as “yellow and soft”, and puts a linear rule on the clues. σ acts **entrywise**; the standard choice is the **ReLU**, max(z, 0). A layer from n_in to n_out units has n_in · n_out weights and n_out biases.',
    'XOR shows why: adding the inequalities for (1, 0) and (0, 1) contradicts the one for (1, 1), so no line works, yet two ReLU units fold the points until one does. One ReLU is a hockey stick, and enough of them approximate any continuous function on a bounded set (**universal approximation**), with no promise about size, training or test error.'
  ],
  box: 'h(\\mathbf x)=W_2\\,\\sigma(W_1\\mathbf x+\\mathbf b_1)+\\mathbf b_2,\\qquad \\sigma(z)=\\max(z,0),\\qquad W_1\\in\\mathbb R^{m\\times d},\\ W_2\\in\\mathbb R^{c\\times m}',
  syms: [['\\mathbf x', 'the input, d measurements'], ['W_1,\\,\\mathbf b_1', 'the hidden layer: m learned clues'], ['\\sigma', 'the ReLU, applied entrywise'], ['W_2,\\,\\mathbf b_2', 'the linear rule on the clues, c outputs'], ['h(\\mathbf x)', 'the network output']],
  ex: 'XOR: label +1 at (1, 0) and (0, 1), −1 at (0, 0) and (1, 1). Hidden units u₁ = max(0, x₁ + x₂), u₂ = max(0, x₁ + x₂ − 1), output h = u₁ − 2u₂, predict +1 if h > ½.',
  steps: ['(0, 0): u = (0, 0), h = 0, so −1.', '(0, 1) and (1, 0): both land on u = (1, 0), h = 1, so +1.', '(1, 1): u = (2, 1), h = 2 − 2 = 0, so −1.', 'In (u₁, u₂) space the line u₁ − 2u₂ = ½ separates the classes.'],
  ans: 'All four corners are right, which no linear rule on (x₁, x₂) can achieve. A 3-4-1 net has 3 · 4 + 4 + 4 + 1 = 21 parameters.',
  wrong: 'Linear layers without σ collapse into one linear map: W₁ = (1 2; 0 1) followed by W₂ = (3 −1) is just the row (3 5).',
  sum: ['An MLP learns its features: matrix, ReLU, matrix.', 'The hidden layer bends the space until a line works.'],
  sticker: 'Left: the XOR corners in (x₁, x₂). Right: the same points in (u₁, u₂) at (0, 0), (1, 0), (2, 1), split by the line u₁ − 2u₂ = ½.'
},
51702: {
  t: 'Backpropagation and SGD', src: 'CS 4780 L20 · video T17 parts 3–5',
  for: 'Backpropagation computes every gradient of a network for about the cost of two forward passes; SGD uses them on mini-batches.',
  idea: [
    'Draw the network as a graph of gates. The **forward pass** computes and stores 𝐚ₗ = Wₗ𝐳ₗ₋₁ and 𝐳ₗ = σ(𝐚ₗ). The **backward pass** sends the **blame** δₗ = ∂ℓ/∂𝐚ₗ down: an add gate copies the slope, a multiply gate swaps its inputs, a ReLU passes it only if it was on. At the top, δ is prediction minus truth.',
    'Each δₗ is computed once and reused, **dynamic programming**, instead of summing over m^(L−1) paths per weight. **SGD** steps along the mean gradient of a random mini-batch: unbiased, with variance ∝ 1/|B|. Sigmoid slopes ≤ ¼ make deep gradients vanish (0.25¹⁰ ≈ 10⁻⁶); ReLU keeps slope 1.'
  ],
  box: '\\boldsymbol\\delta_\\ell=\\sigma\'(\\mathbf a_\\ell)\\circ W_{\\ell+1}^\\top\\boldsymbol\\delta_{\\ell+1},\\qquad \\frac{\\partial\\ell}{\\partial W_\\ell}=\\boldsymbol\\delta_\\ell\\,\\mathbf z_{\\ell-1}^\\top,\\qquad \\boldsymbol\\delta_L=\\hat y-y',
  syms: [['\\boldsymbol\\delta_\\ell', 'the blame ∂ℓ/∂𝐚ₗ of layer ℓ'], ['\\mathbf a_\\ell,\\ \\mathbf z_\\ell', 'the sums before and the outputs after σ'], ['\\sigma\'', 'the slope of σ: 0 or 1 for ReLU'], ['\\circ', 'the entrywise product'], ['W_\\ell', 'the weights of layer ℓ']],
  ex: 'A 2-2-1 ReLU net: 𝐱 = (1, 2), y = 3, W₁ = (1 −1; 0.5 1), 𝐛₁ = (0, −1), 𝐰₂ = (2, 1), b₂ = 0.5, loss ½(ŷ − y)², step 0.1.',
  steps: ['Forward: 𝐚₁ = (−1, 1.5), 𝐳₁ = (0, 1.5), ŷ = 2, loss 0.5.', 'δ₂ = ŷ − y = −1, so ∂ℓ/∂𝐰₂ = δ₂𝐳₁ = (0, −1.5) and ∂ℓ/∂b₂ = −1.', 'δ₁ = ReLU′(𝐚₁) ∘ 𝐰₂δ₂ = (0, −1), so ∂ℓ/∂W₁ = (0 0; −1 −2): unit 1 was off.', 'Update: W₁ row 2 = (0.6, 1.2), 𝐛₁ = (0, −0.9), 𝐰₂ = (2, 1.15), b₂ = 0.6, so ŷ = 1.15 · 2.1 + 0.6 = 3.015.'],
  ans: 'One step cuts the loss from 0.5 to 0.000113; a finite-difference check of ∂ℓ/∂w₂₂ gives −1.5, as backprop does.',
  wrong: 'The loss is non-convex: SGD finds a local minimum that depends on the start (swap two hidden units: another minimum).',
  sum: ['Backprop is the chain rule organised layer by layer, reusing each δ.', 'SGD steps along the mini-batch gradient.'],
  sticker: 'The graph f = (x + y)z with x = −2, y = 5, z = −4: forward values q = 3, f = −12 above the arrows, backward slopes −4, −4, 3, 1 below.'
},
51703: {
  t: 'Convolutional networks: weight sharing', src: 'CS 4780 L21 · video T17 parts 6–7',
  for: 'Convolutions exploit locality and repetition in images, with far fewer weights than fully connected layers.',
  idea: [
    'Mapping a 100 × 100 photo to a 100 × 100 map takes 10⁸ weights fully connected, 86 436 with local 3 × 3 views, and only 9 plus a bias when one **filter** is **shared** by every position. The filter slides over the image and its weighted sums fill a **feature map**; F filters give F maps, each filter spanning all C_in input channels.',
    'Convolution is **translation equivariant**: move a blemish and its response moves with it. The output side is ⌊(n + 2p − k)/s⌋ + 1, and a layer has F(k²C_in + 1) parameters, whatever n and s are. Stacked 3 × 3 layers grow the **receptive field**: L layers see (1 + 2L) × (1 + 2L) pixels.'
  ],
  box: 'z^{(f)}_{ij}=\\sigma\\Big(\\sum_{c,a,b}w^{(f)}_{c,ab}\\,x_{c,\\,i+a,\\,j+b}+b^{(f)}\\Big),\\qquad n_{out}=\\Big\\lfloor\\frac{n+2p-k}{s}\\Big\\rfloor+1',
  syms: [['z^{(f)}_{ij}', 'feature map f at position (i, j)'], ['w^{(f)}_{c,ab}', 'the shared k × k filter weights, channel c'], ['x_{c,\\,i+a,\\,j+b}', 'the input pixel under the filter'], ['n,\\,k', 'the input side and the filter side'], ['p,\\,s', 'the padding and the stride']],
  ex: 'A 32 × 32 × 3 image goes through 64 filters of 3 × 3 with padding 1 and stride 1. Find the output size and the parameters, and compare with a dense layer.',
  steps: ['Output side: ⌊(32 + 2 − 3)/1⌋ + 1 = 32, so the output is 32 × 32 × 64.', 'Each filter has 3 · 3 · 3 = 27 weights and a bias: 64 · 28 = 1 792 parameters.', 'A next layer of 128 filters on 64 channels: 128(3 · 3 · 64 + 1) = 73 856.', 'Dense between the same shapes: 3072 × 65 536 ≈ 2.0 × 10⁸ weights.'],
  ans: 'A 32 × 32 × 64 output from 1 792 parameters, against about 2 × 10⁸ for a dense layer.',
  wrong: 'Convolution is equivariant, not invariant: move the blemish 2 down and 1 right and the 4s in the map move the same way; invariance needs pooling.',
  sum: ['One small filter is shared across the whole image.', 'Output side ⌊(n + 2p − k)/s⌋ + 1; parameters F(k²C_in + 1).'],
  sticker: 'A 6 × 6 image with a 2 × 2 blemish, the 3 × 3 all-ones filter over it, and the 4 × 4 feature map with its block of 4s.'
},
51704: {
  t: 'Pooling, batch normalisation, residual connections', src: 'CS 4780 L21 · video T17 parts 8–9',
  for: 'Three building blocks that make deep networks smaller, steadier and trainable at great depth.',
  idea: [
    '**Max pooling** keeps the largest value of each window: no parameters, a 4 × 4 map becomes 2 × 2, backprop routes the whole slope to the winner, and small shifts inside a window change nothing (**local invariance**).',
    '**Batch normalisation** standardises each unit over the mini-batch, then rescales with learned γ, β that could undo it; every layer sees steady inputs, so training is faster and more stable.',
    'A **residual block** outputs 𝐱 + f(𝐱): doing nothing is easy (f = 0) and the gradient keeps an identity path, ∏(1 + f′). 50 plain layers of slope 0.5 give 0.5⁵⁰ ≈ 9 × 10⁻¹⁶; 50 blocks with f′ = 0.01 give 1.01⁵⁰ = 1.64.'
  ],
  box: '\\hat z_i=\\frac{z_i-\\mu_B}{\\sqrt{\\sigma_B^2+\\varepsilon}},\\qquad y_i=\\gamma\\,\\hat z_i+\\beta,\\qquad \\mathbf x\\leftarrow\\mathbf x+f(\\mathbf x)',
  syms: [['z_i', 'one unit’s value on mango i of the batch'], ['\\mu_B,\\ \\sigma_B^2', 'the batch mean and variance of that unit'], ['\\varepsilon', 'a small constant for stability'], ['\\gamma,\\ \\beta', 'the learned scale and shift'], ['f', 'the layers inside a residual block']],
  ex: 'One unit gives z = (4, 6, 6, 12) on a batch of four mangoes; γ = 2, β = 0.5, ε negligible. Then a lone test mango has z = 10, with running averages μ̄ = 7, σ̄ = 3.',
  steps: ['μ_B = 7 and σ_B² = (9 + 1 + 1 + 25)/4 = 9, so σ_B = 3.', 'ẑ = (−1, −⅓, −⅓, 5/3).', 'y = 2ẑ + 0.5 = (−1.5, −0.17, −0.17, 3.83).', 'Test mango: ẑ = (10 − 7)/3 = 1, so y = 2.5 in any batch.'],
  ans: 'Training outputs (−1.5, −0.17, −0.17, 3.83); the test mango gets 2.5.',
  wrong: 'Batch norm uses batch statistics in training but running averages at test time: a lone mango as its own batch gets ẑ = 0 whatever it is.',
  sum: ['Pool to shrink, normalise to steady, add a skip to go deep.', 'Batch statistics are for training only.'],
  sticker: 'The 4 × 4 map 1 3 2 0 / 4 2 1 5 / 0 1 7 2 / 3 2 1 1 max-pooled to 4 5 / 3 7, beside a block f with a skip arrow into a + sign.'
},
51705: {
  t: 'Tokens and positional embeddings', src: 'CS 4780 L22 · video T17 parts 12–13',
  for: 'This page turns a seller’s note into vectors and gets word order into a model that otherwise sees a set.',
  idea: [
    '“soft yellow and fragrant” is cut into **tokens**: words, sub-words such as un + ripe, or the 196 patches of a 224 × 224 photo. Each token id picks one row of a learned **embedding** table E (E transposed times a one-hot vector); 50 000 words × 512 is 25.6 million weights.',
    'Self-attention treats its input as a **set**, so a **positional embedding** 𝐩ᵢ is added. **Sinusoidal** codes pair sin(ωt) and cos(ωt) for frequencies from fast to slow, all within [−1, 1]. A shift by k is a rotation that does not depend on t, so 𝐩ₜᵀ𝐩ₜ₊ₖ = Σcos(ωᵢk) depends only on the gap k.'
  ],
  box: '\\mathbf z_i=\\mathbf e_i+\\mathbf p_i,\\qquad p_{t,2i}=\\sin(\\omega_it),\\quad p_{t,2i+1}=\\cos(\\omega_it),\\quad \\omega_i=10000^{-2i/d}',
  syms: [['\\mathbf z_i', 'the starting state of token i'], ['\\mathbf e_i', 'its learned embedding: what the token is'], ['\\mathbf p_i', 'its position code: where it is'], ['\\omega_i', 'the frequency of coordinate pair i'], ['d', 'the embedding dimension']],
  ex: '“soft” has embedding (0.9, 0.1); position codes (d = 2) are (0, 1) for place 1 and (0.84, 0.54) for place 2. Then check the d = 4 codes, ω = 1 and 0.01.',
  steps: ['“soft” first: (0.9, 0.1) + (0, 1) = (0.9, 1.1).', '“soft” second: (0.9, 0.1) + (0.84, 0.54) = (1.74, 0.64), a different vector.', 'd = 4: 𝐩₀ = (0, 1, 0, 1), 𝐩₁ = (0.841, 0.540, 0.010, 1.000), 𝐩₂ = (0.909, −0.416, 0.020, 1.000).', '𝐩₀ᵀ𝐩₁ = 0.540 + 1.000 = 1.540, and 𝐩₁ᵀ𝐩₂ = 0.765 − 0.225 + 0.000 + 1.000 = 1.540 = cos 1 + cos 0.01.'],
  ans: 'One word, two places, two vectors; code similarity depends only on the gap.',
  wrong: 'Self-attention is permutation-equivariant: without 𝐩ᵢ, “dog bites man” and “man bites dog” give the same set of output vectors, only reordered.',
  sum: ['Each token becomes a learned embedding plus a position code.', 'Word order enters only through 𝐩ᵢ.'],
  sticker: 'Vector addition: 𝐞 of “soft” = (0.9, 0.1) plus (0, 1) lands at (0.9, 1.1); plus (0.84, 0.54) it lands at (1.74, 0.64).'
},
51706: {
  t: 'Self-attention', src: 'CS 4780 L22 · video T17 parts 14–16',
  for: 'Self-attention lets every token update itself with a content-weighted mix of all the tokens.',
  idea: [
    'Attention is a **soft dictionary lookup**. Learned matrices give each token a **query** 𝐪ᵢ = Q𝐳ᵢ (what I look for), a **key** 𝐤ᵢ = K𝐳ᵢ (my label) and a **value** 𝐯ᵢ = V𝐳ᵢ (what I pass on). Scores 𝐪ᵢᵀ𝐤ⱼ/√d go through a **softmax over j**, so each row of U sums to 1, and token i adds the weighted mix of values to itself, a **skip connection**.',
    'With unit-variance entries 𝐪ᵀ𝐤 has variance d, so dividing by √d keeps the softmax from **saturating**. The layer is **permutation equivariant**, costs O(n²d + nd²) time and n² memory, and **multi-head** attention with its output matrix has 4d² weights.'
  ],
  box: 'u_{ij}=\\frac{e^{\\mathbf q_i^\\top\\mathbf k_j/\\sqrt d}}{\\sum_{j\'}e^{\\mathbf q_i^\\top\\mathbf k_{j\'}/\\sqrt d}},\\qquad \\mathbf z_i\\leftarrow\\sum_j u_{ij}\\,\\mathbf v_j+\\mathbf z_i,\\qquad Z\\leftarrow\\operatorname{softmax}\\Big(\\frac{\\mathbf Q\\mathbf K^\\top}{\\sqrt d}\\Big)\\mathbf V+Z',
  syms: [['u_{ij}', 'the attention of token i on token j'], ['\\mathbf q_i,\\ \\mathbf k_j', 'the query of i and the key of j'], ['\\mathbf v_j', 'the value of token j'], ['d', 'the dimension of queries and keys'], ['Z', 'the n × d matrix of token states']],
  ex: 'Tokens soft, yellow, fragrant with 𝐳 = (1, 0), (0, 1), (1, 1); Q = diag(2, 1), K = diag(1, 2), V = I, d = 2. Compute U and the new states.',
  steps: ['𝐪 = (2, 0), (0, 1), (2, 1); 𝐤 = (1, 0), (0, 2), (1, 2).', 'Scores ÷ √2: rows (√2, 0, √2), (0, √2, √2), (√2, √2, 2√2); e^√2 = 4.113 and e^(2√2) = 16.919.', 'Softmax rows: (0.446, 0.108, 0.446), (0.108, 0.446, 0.446), (0.164, 0.164, 0.673).', 'Mix the values and add the skip: (1.892, 0.554), (0.554, 1.892), (1.836, 1.836).'],
  ans: '“fragrant” keeps two thirds of its attention on itself; “soft” picks up some “fragrant” and becomes (1.892, 0.554).',
  wrong: 'The softmax runs over the keys j for each query i: each row of U sums to 1, not each column; column 3 here sums to about 1.56.',
  sum: ['Each token mixes in the values of the others, weighted by softmax(𝐪ᵢᵀ𝐤ⱼ/√d).', 'Rows of U sum to 1; the skip keeps the token’s own vector.'],
  sticker: 'The 3 × 3 heat map of U for soft, yellow, fragrant with the weights 0.446, 0.108, 0.164, 0.673 written in and each row marked Σ = 1.'
},
51707: {
  t: 'Transformer layers and language models', src: 'CS 4780 L22 · video T17 parts 17–18',
  for: 'Stacked transformer layers trained to predict the next token form a language model; sampling from it generates text.',
  idea: [
    'A pre-norm **transformer layer** does 𝐳 ← 𝐳 + SA(LN(𝐳)), then 𝐳 ← 𝐳 + FFN(LN(𝐳)). Attention mixes **across** tokens; the **feed-forward net**, d → 4d → d, treats each token alone. **Layer norm** standardises one token over its d features, the same in training and test. A layer has about 12d² weights, 3 152 384 for d = 512, whatever the length n.',
    'A **language model** maps the last token’s state through softmax(W𝐳ₙ) and is trained with cross-entropy on raw text; a **causal mask** sets scores above the diagonal to −∞, so tokens see only the past. **Temperature** T samples from p^(1/T); **top-p** samples from the smallest set of words whose probabilities sum to at least p.'
  ],
  box: '\\mathbf z\\leftarrow\\mathbf z+\\mathrm{SA}(\\mathrm{LN}(\\mathbf z)),\\quad \\mathbf z\\leftarrow\\mathbf z+\\mathrm{FFN}(\\mathrm{LN}(\\mathbf z)),\\qquad \\Pr(t_{n+1}\\mid t_{1:n})=\\operatorname{softmax}(W\\mathbf z_n)',
  syms: [['\\mathrm{SA},\\ \\mathrm{FFN}', 'self-attention and the per-token MLP'], ['\\mathrm{LN}', 'layer norm over one token’s d features'], ['t_{1:n}', 'the tokens seen so far'], ['\\mathbf z_n', 'the final state of the last token'], ['W', 'the output matrix, one row per vocabulary word']],
  ex: 'After “this mango tastes” the model gives sweet 0.55, ripe 0.25, sour 0.12, blue 0.08. Find the top-p sets for p = 0.8 and 0.9, and the probabilities at temperature T = 0.5.',
  steps: ['The cumulative sums are 0.55, 0.80, 0.92, 1.00.', 'p = 0.8: {sweet, ripe} reaches 0.80; renormalised 0.6875 and 0.3125.', 'p = 0.9: 0.80 < 0.9, so sour joins: 0.598, 0.272, 0.130.', 'T = 0.5 squares and renormalises: (0.784, 0.162, 0.037, 0.017), sharper.'],
  ans: 'With p = 0.8 the model says sweet 69 % and ripe 31 % of the time, and never “blue”.',
  wrong: 'Top-p is a probability mass, not a fraction of the vocabulary: “the top 80 % of the words” keeps 3 of 4 words; the nucleus for p = 0.8 keeps 2.',
  sum: ['A language model is stacked transformer layers and a next-token softmax.', 'Top-p cuts off the unlikely tail.'],
  sticker: 'Bars sweet 0.55, ripe 0.25, sour 0.12, blue 0.08 with running sums 0.55, 0.80, 0.92, 1.00 and a dashed top-p cut after ripe at p = 0.8.'
}
});
