/* ML notebook notes rewritten from the Manim lectures, group 5 (overrides notes_ml_a/b/c by card id) */
window.NOTES_ML = Object.assign(window.NOTES_ML || {}, {

/* ---------- Topic 13 · Kernels and kernel machines (Manim topic_13, scripts only) ---------- */
51301: {
  t: 'Feature expansion: linear in φ, curved in 𝐱', src: 'CS 4780 L13 · video T13 part 1',
  for: 'A linear classifier is fast and convex to train, but it has **high bias** when the classes are not linearly separable. Feature expansion removes that bias without changing the algorithm.',
  idea: [
    'On one colour axis the sweet mangoes sit in the middle, with sour and fermented ones on both sides. A threshold cuts the line into two rays, so the best one still gets 3 of 12 wrong. Lifting each mango to φ(x) = (x, x²) puts the sweet ones low on a parabola, and the straight cut x² = 1.8 separates them.',
    'The **all-subsets expansion** has one coordinate per subset S of the d features: the product of the features in S. The model is **linear in φ(𝐱)**, so the Perceptron, the SVM and least squares run unchanged, but the boundary in 𝐱-space is curved: an interval, a circle or a cross. The price is 2ᵈ coordinates.'
  ],
  box: '\\phi(\\mathbf x)=(1,\\,x_1,\\ldots,x_d,\\,x_1x_2,\\ldots,x_{d-1}x_d,\\,\\ldots,\\,x_1x_2\\cdots x_d)^\\top\\in\\mathbb R^{2^d},\\qquad h(\\mathbf x)=\\mathbf w^\\top\\phi(\\mathbf x)',
  syms: [['\\mathbf x', 'the original feature vector'], ['x_k', 'the k-th original feature'], ['d', 'the number of original features'], ['\\phi(\\mathbf x)', 'the expanded feature vector'], ['\\mathbf w', 'the weight vector in the expanded space'], ['h(\\mathbf x)', 'the classifier score']],
  ex: 'Sweet mangoes have colour between −1 and 1, sour ones lie beyond ±1.6. Use φ(x) = (x, x²) with 𝐰 = (0, −1) and b = 1.8, and classify x = 0.7 and x = 2.15.',
  steps: ['The score is 𝐰ᵀφ(x) + b = 1.8 − x².', 'x = 0.7: 1.8 − 0.49 = 1.31 > 0, sweet.', 'x = 2.15: 1.8 − 4.62 = −2.82 < 0, sour.', 'The cut 1.8 − x² = 0 is x = ±√1.8 = ±1.34 on the colour line.'],
  ans: 'A straight line in the (x, x²) plane is the interval −1.34 < x < 1.34 on the colour line. With d = 30 the full expansion has 2³⁰ ≈ 1.07 × 10⁹ coordinates, 8.6 GB per mango.',
  wrong: 'The model is linear in φ(𝐱), not in 𝐱; its boundary in the original space is curved. Ask “linear in what?”.',
  sum: ['New features from old let a linear method draw curved boundaries.', 'The all-subsets space has 2ᵈ dimensions, too many to store.'],
  sticker: 'Draw the colour line with the sweet mangoes in the middle, the arrow φ, and the same mangoes lifted onto the parabola x² with a straight cut below the sour ones.'
},
51302: {
  t: '𝐰 is a linear combination of the inputs', src: 'CS 4780 L13 · video T13 part 3',
  for: 'This lemma lets us store a linear model as one number per tasted mango instead of one weight per feature, which opens the way to the kernel trick.',
  idea: [
    'For the squared loss the gradient is Σ γᵢ𝐱ᵢ, where γᵢ = 2(𝐰ᵀ𝐱ᵢ − yᵢ) is a number. **Induction**: 𝐰₀ = 𝟎 is the combination with every αᵢ = 0, and a step of size s changes each αᵢ by −sγᵢ, so every iterate stays in the **span of the inputs**. Perceptron, logistic, hinge and ridge updates also add multiples of the 𝐱ᵢ, so predictions need only the inner products 𝐱ᵢᵀ𝐳.',
    'In the lecture, descent from 𝟎 on three collinear mangoes slides along their line to (0.634, 0.317); a start at (−0.6, 1) keeps a sideways offset of 1.16 and scores the new mango (0, 1) as 1.357, not 0.317.'
  ],
  box: '\\mathbf w_{t+1}=\\sum_{i=1}^{n}\\big(\\alpha_i^{(t)}-s\\,\\gamma_i^{(t)}\\big)\\mathbf x_i,\\qquad \\gamma_i^{(t)}=2\\big(\\mathbf w_t^\\top\\mathbf x_i-y_i\\big)',
  syms: [['\\mathbf w_t', 'the weight vector after t steps'], ['\\alpha_i^{(t)}', 'the coefficient of input i after t steps'], ['s', 'the step size'], ['\\gamma_i^{(t)}', 'twice the error on mango i at step t'], ['\\mathbf x_i,\\ y_i', 'the i-th input and its label']],
  ex: '𝐱₁ = (1, 0) with y₁ = 1 and 𝐱₂ = (1, 1) with y₂ = 3, step s = 0.1, 𝐰₀ = 𝟎. Track α = (α₁, α₂) for two steps, then score 𝐳 = (2, 1).',
  steps: ['Step 1: 𝐰₀ predicts 0 for both, so γ = (−2, −6), α = (0.2, 0.6) and 𝐰₁ = (0.8, 0.6).', 'Step 2: the predictions are 0.8 and 1.4, so γ = (−0.4, −3.2), α = (0.24, 0.92) and 𝐰₂ = (1.16, 0.92).', 'Score: 0.24 · 𝐱₁ᵀ𝐳 + 0.92 · 𝐱₂ᵀ𝐳 = 0.24 · 2 + 0.92 · 3 = 3.24.'],
  ans: 'α = (0.24, 0.92) gives the same 𝐰₂ as a direct step, and 3.24 both ways.',
  wrong: 'The induction needs 𝐰₀ in the span: a random start keeps an orthogonal piece for ever, 1.16² = 1.35 more ‖𝐰‖² for no better fit.',
  sum: ['Gradient descent from 𝟎 keeps 𝐰 = Σ αᵢ𝐱ᵢ.', 'Store n numbers αᵢ, not d (or 2ᵈ) weights.'],
  sticker: 'Draw the span line of three collinear mangoes with gradient steps from 𝟎 sliding along it, and a parallel dashed path from a random start, offset by 1.16.'
},
51303: {
  t: 'The kernel trick: inner products without φ', src: 'CS 4780 L13 · video T13 part 4',
  for: 'Training and prediction touch the data only through inner products φ(𝐱ᵢ)ᵀφ(𝐱ⱼ). If those are cheap, we never form φ(𝐱) or 𝐰.',
  idea: [
    'Multiplying out ∏ₖ(1 + xₖzₖ), each term picks 1 or xₖzₖ from every bracket; the brackets that gave xₖzₖ form a subset S, and the term equals φ_S(𝐱)φ_S(𝐳). So d brackets give the whole 2ᵈ-term inner product: at d = 30, 89 operations instead of about 4.3 × 10⁹.',
    'The **kernel function** is k(𝐱, 𝐳) = φ(𝐱)ᵀφ(𝐳); the **kernel matrix** Kᵢⱼ = k(𝐱ᵢ, 𝐱ⱼ) is computed once. With 𝐰 = Σ αᵢφ(𝐱ᵢ) the training predictions are Kα, squared-loss descent becomes α ← α − 2s(Kα − 𝐲), and a new mango is scored by comparing it with each tasted one.'
  ],
  box: 'k(\\mathbf x,\\mathbf z)=\\phi(\\mathbf x)^\\top\\phi(\\mathbf z)=\\prod_{k=1}^{d}(1+x_kz_k),\\qquad h(\\mathbf z)=\\sum_{j=1}^{n}\\alpha_j\\,k(\\mathbf x_j,\\mathbf z)',
  syms: [['k(\\mathbf x,\\mathbf z)', 'the kernel function, the similarity of two mangoes'], ['\\phi(\\mathbf x)', 'the all-subsets expansion of x'], ['x_k,\\,z_k', 'the k-th features of x and z'], ['d', 'the number of original features'], ['\\alpha_j', 'the learned coefficient of tasted mango j'], ['n', 'the number of tasted mangoes']],
  ex: 'Two mangoes with d = 3: 𝐱 = (1, 2, −1) and 𝐳 = (2, 0.5, 3). Compute φ(𝐱)ᵀφ(𝐳) the long way and with the kernel.',
  steps: ['The 8 subsets ∅, {1}, {2}, {3}, {1,2}, {1,3}, {2,3}, {1,2,3} give the products 1, 2, 1, −3, 2, −6, −3, −6.', 'Adding them, with 8 products and 7 additions, gives −12.', 'Kernel: (1 + 1 · 2)(1 + 2 · 0.5)(1 − 1 · 3) = 3 · 2 · (−2) = −12.'],
  ans: 'Both routes give −12; the kernel used three small brackets and never built the 8 coordinates.',
  wrong: 'K is n × n, so memory and time grow like n²: 10⁶ mangoes need 10¹² entries, 8 TB.',
  sum: ['∏ₖ(1 + xₖzₖ) is all 2ᵈ products at once.', 'Train with K and α; predict with k(𝐱ⱼ, 𝐳).'],
  sticker: 'Draw the eight-term long sum and the three brackets 3 · 2 · (−2), both giving −12, beside the kernel matrix K with rows (4, 0, 3), (0, 4, −1), (3, −1, 5).'
},
51304: {
  t: 'Common kernels', src: 'CS 4780 L13 · video T13 part 6',
  for: 'A kernel is a choice of what “alike” means. Linear and polynomial kernels measure **alignment**; the RBF kernel measures **closeness**.',
  idea: [
    'The **linear** kernel 𝐱ᵀ𝐳 has φ(𝐱) = 𝐱. The **polynomial** kernel (1 + 𝐱ᵀ𝐳)ᵖ hides every monomial of degree up to p, with positive weights, for the cost of one dot product.',
    'The **RBF** kernel is 1 for identical mangoes and fades with distance. Its width σ sets how far “alike” reaches: small σ counts only near-twins and overfits, large σ lets the whole basket vote and underfits, so σ is chosen by cross-validation. Its feature space is infinite, so only the kernel can use it. The Laplacian e^(−r/σ) decays more slowly: at r = 2 it gives 0.14, the RBF 0.018.'
  ],
  box: 'k_{\\text{lin}}(\\mathbf x,\\mathbf z)=\\mathbf x^\\top\\mathbf z,\\qquad k_{\\text{poly}}(\\mathbf x,\\mathbf z)=(1+\\mathbf x^\\top\\mathbf z)^p,\\qquad k_{\\text{RBF}}(\\mathbf x,\\mathbf z)=e^{-\\|\\mathbf x-\\mathbf z\\|^2/\\sigma^2}',
  syms: [['\\mathbf x,\\ \\mathbf z', 'two mangoes'], ['p', 'the degree of the polynomial kernel'], ['\\sigma', 'the width of the RBF kernel'], ['\\|\\mathbf x-\\mathbf z\\|', 'the distance r between the two mangoes']],
  ex: 'For 𝐱 = (1, 2) and 𝐳 = (3, −1), find the features hidden in (1 + 𝐱ᵀ𝐳)² and check the kernel value both ways.',
  steps: ['Squaring 1 + x₁z₁ + x₂z₂ gives six terms, so φ(𝐱) = (1, √2x₁, √2x₂, x₁², x₂², √2x₁x₂).', 'Shortcut: 𝐱ᵀ𝐳 = 3 − 2 = 1, so k = (1 + 1)² = 4.', 'Long way: φ(𝐱) = (1, 1.41, 2.83, 1, 4, 2.83) and φ(𝐳) = (1, 4.24, −1.41, 9, 1, −4.24).', 'Entry by entry: 1 + 6 − 4 + 9 + 4 − 12 = 4.'],
  ans: 'Both give 4. The coordinate √2x₁x₂ is why the kernel Perceptron solves XOR with this kernel.',
  wrong: 'The sigmoid kernel tanh(a𝐱ᵀ𝐳 + c) is not always valid: a = 1, c = −1 gives k(𝟎, 𝟎) = −0.76, a negative squared length.',
  sum: ['Linear and polynomial kernels measure alignment; RBF measures closeness.', 'σ is the dial between memorising and blurring.'],
  sticker: 'Draw the RBF similarity (solid) and the slower Laplacian and exponential curves (dashed) against distance, noting that linear and polynomial kernels grow with alignment.'
},
51305: {
  t: 'Well-defined kernels', src: 'CS 4780 L13 · video T13 part 8',
  for: 'Not every similarity score is an inner product. A **well-defined kernel** must pass the PSD test; only then are the SVM and ridge problems convex.',
  idea: [
    'If k(𝐱, 𝐳) = φ(𝐱)ᵀφ(𝐳), then for any weights 𝐚 the quadratic form 𝐚ᵀK𝐚 = ‖Σ aᵢφ(𝐱ᵢ)‖² is a squared length, so it is ≥ 0. **Mercer**: k is a kernel exactly when the kernel matrix of every finite set of points is symmetric **positive semi-definite**.',
    '**Closure rules** build kernels from valid ones: ck₁ with c ≥ 0, k₁ + k₂, k₁k₂, g(𝐱)k₁g(𝐳), polynomials with non-negative coefficients, e^(k₁), and 𝐱ᵀA𝐳 with A ⪰ 0. Each proof names the new feature map. The RBF is the linear kernel scaled, exponentiated and sandwiched. Differences are not a rule.'
  ],
  box: 'k\\ \\text{valid}\\iff K=K^\\top\\ \\text{and}\\ \\mathbf a^\\top K\\mathbf a=\\Big\\|\\sum_{i}a_i\\phi(\\mathbf x_i)\\Big\\|^2\\ge0\\quad\\forall\\,\\mathbf a,\\ \\forall\\,\\mathbf x_1,\\ldots,\\mathbf x_n',
  syms: [['K', 'the kernel matrix, K_ij = k(x_i, x_j)'], ['\\mathbf a', 'any weight vector, one entry per point'], ['\\phi(\\mathbf x_i)', 'the feature vector of point i'], ['n', 'the number of points in the set']],
  ex: 'Mangoes at x = 0, 1, 2. Test the RBF kernel with σ = 1, then the score |x − z| on the two mangoes x = 0, 1.',
  steps: ['RBF: K has rows (1, 0.368, 0.018), (0.368, 1, 0.368), (0.018, 0.368, 1).', 'Its eigenvalues 0.489, 0.982, 1.530 are all positive; with 𝐚 = (1, −2, 1), 𝐚ᵀK𝐚 = 3.09.', '|x − z|: K has rows (0, 1) and (1, 0).', 'With 𝐚 = (1, −1), 𝐚ᵀK𝐚 = −2 < 0.'],
  ans: 'The RBF passes; |x − z| fails, so no feature map produces it. One bad set and one bad 𝐚 disprove a kernel.',
  wrong: 'PSD must hold for every finite set, not just your training set: tanh(xz) is fine on {1}, but on {1, 2} det K = −0.168.',
  sum: ['A kernel matrix must be symmetric with eigenvalues ≥ 0.', 'Sums, products and exponentials of valid kernels stay valid.'],
  sticker: 'Draw a 3 × 3 kernel matrix with its diagonal shaded beside the closure rules: ck₁, k₁ + k₂, k₁k₂, g k₁ g, exp(k₁), 𝐱ᵀA𝐳.'
},
51306: {
  t: 'Kernel ridge regression', src: 'CS 4780 L14 · video T13 part 10',
  for: 'Kernel ridge regression is ridge regression with 𝐰 = Σ αᵢφ(𝐱ᵢ): one n × n solve replaces a D × D one, and the prediction is a sum of bumps.',
  idea: [
    'With 𝐰 = Φᵀα the fitted values are Kα and ‖𝐰‖² = αᵀKα, so the ridge loss ‖Kα − 𝐲‖² + λαᵀKα has gradient 2K[(K + λI)α − 𝐲], zero at α = (K + λI)⁻¹𝐲. The card writes λ as τ².',
    'With an RBF kernel each tasted mango puts down a **bump** of height αᵢ, and a new mango reads off the total height. Small λ chases every reading; large λ sinks the curve towards 0.'
  ],
  box: '\\boldsymbol\\alpha=(K+\\tau^2I)^{-1}\\mathbf y,\\qquad h(\\mathbf z)=\\sum_{i=1}^{n}\\alpha_i\\,k(\\mathbf x_i,\\mathbf z)',
  syms: [['\\boldsymbol\\alpha', 'one bump height per tasted mango'], ['K', 'the n × n kernel matrix'], ['\\tau^2', 'the ridge strength λ'], ['\\mathbf y', 'the measured sweetness values'], ['h(\\mathbf z)', 'the predicted sweetness of a new mango z']],
  ex: 'Three mangoes at ripeness x = 0, 1, 2 with sweetness 1, 3, 2. RBF kernel with σ = 1 and τ² = 0.5. Find α and predict at z = 1.5.',
  steps: ['K + 0.5I has rows (1.5, 0.368, 0.018), (0.368, 1.5, 0.368), (0.018, 0.368, 1.5).', 'Solving gives α = (0.234, 1.720, 0.909): the sweetest middle mango gets the tallest bump.', 'The fitted values Kα = (0.883, 2.140, 1.546) are pulled towards 0 by the ridge.', 'h(1.5) = 0.234e^(−2.25) + 1.720e^(−0.25) + 0.909e^(−0.25).'],
  ans: 'h(1.5) = 0.025 + 1.340 + 0.708 = 2.07. With the linear kernel the formula reproduces primal ridge (w = 0.733 both ways).',
  wrong: 'Without the ridge K may be singular: the same mango tasted twice gives K with rows (1, 1), (1, 1). K + τ²I has eigenvalues ≥ τ² > 0.',
  sum: ['α = (K + τ²I)⁻¹𝐲 is ridge regression in the dual.', 'The prediction is one bump per tasted mango, summed.'],
  sticker: 'Draw one dotted RBF bump per tasted mango and their sum as a solid curve through the points.'
},
51307: {
  t: 'Kernel SVM: the dual', src: 'CS 4780 L14 · video T13 part 11',
  for: 'The kernel SVM is the soft-margin SVM run on φ(𝐱). Its dual needs only the kernel matrix and gives a curved boundary.',
  idea: [
    'The Lagrangian gives 𝐰 = Σ αᵢyᵢφ(𝐱ᵢ), Σ αᵢyᵢ = 0 and C − αᵢ − μᵢ = 0, so 0 ≤ αᵢ ≤ C. Substituting back leaves a quadratic in α that uses only K; a mango is classified by sign(Σ αᵢyᵢk(𝐱ᵢ, 𝐱) + b).',
    '**Complementary slackness** sorts the mangoes: αᵢ = 0 lie outside the margin and drop out, 0 < αᵢ < C lie exactly on it, αᵢ = C are inside it or misclassified. Only the **support vectors** vote: a jury of hard cases. In the lecture’s RBF fit (σ = 1, C = 10) 10 of 16 mangoes are support vectors.'
  ],
  box: '\\min_{\\boldsymbol\\alpha}\\ \\frac12\\sum_{i,j}\\alpha_i\\alpha_jy_iy_jK_{ij}-\\sum_i\\alpha_i\\quad\\text{s.t. }0\\le\\alpha_i\\le C,\\ \\ \\sum_i\\alpha_iy_i=0',
  syms: [['\\alpha_i', 'the dual price of mango i'], ['y_i', 'the label of mango i, in {−1, +1}'], ['K_{ij}', 'the kernel value k(x_i, x_j)'], ['C', 'the slack penalty of the soft margin'], ['b', 'the offset, read off a support vector with 0 < α_i < C']],
  ex: 'XOR: (1, 1), (−1, −1) sweet and (1, −1), (−1, 1) sour, kernel (1 + 𝐱ᵀ𝐳)², hard margin. Find α, b, h and the margin.',
  steps: ['K has 9 on the diagonal and 1 elsewhere; by symmetry every αᵢ = α and b = 0.', 'Then h(𝐱) = α Σ yᵢ(1 + 𝐱ᵢᵀ𝐱)² = 8αx₁x₂.', 'All four lie on the margin: y₁h(𝐱₁) = 8α = 1, so α = 1/8 and h(𝐱) = x₁x₂.', 'Check Σ αᵢyᵢ = 0, and ‖𝐰‖² = Σ αᵢαⱼyᵢyⱼKᵢⱼ = 32/64 = ½.'],
  ans: 'α = (⅛, ⅛, ⅛, ⅛), b = 0, h(𝐱) = x₁x₂, and the margin is 1/‖𝐰‖ = √2 in feature space.',
  wrong: 'b must come from a support vector with 0 < αᵢ < C. At σ = 2 the free ones give b = −2.285; the mango with αᵢ = C = 10 would give −3.488.',
  sum: ['The dual is a QP in α with 0 ≤ αᵢ ≤ C that needs only K.', 'Only support vectors vote, weighted by αᵢyᵢ.'],
  sticker: 'Draw the RBF SVM on the 16-mango basket: an oval boundary around the sweet cluster, dashed margin curves, and the 10 support vectors circled.'
},

/* ---------- Topic 14 · Decision trees: ID3 and CART (Manim topic_14, scripts only) ---------- */
51401: {
  t: 'Decision trees: consistent but not unique', src: 'CS 4780 L17 · video T14 part 1',
  for: 'A decision tree classifies with a short checklist of yes/no questions on single features. It is interpretable, fast at test time and needs no feature scaling.',
  idea: [
    'Each internal node asks x_f ≤ t, one feature and one threshold; each **leaf** stores a label. The m leaves are m disjoint axis-aligned boxes, so the boundary is a union of boxes. A balanced tree with 1000 leaves answers in 10 comparisons.',
    'If no two mangoes share 𝐱 with different labels, a **consistent** tree exists: an impure node holds a sweet and a sour mango that differ in some feature, and the midpoint threshold sends them to smaller piles, so splitting ends at pure leaves. Such trees are **not unique**; the smallest is NP-hard to find, so trees grow **greedily**, top down.'
  ],
  box: 'h(\\mathbf x)=\\sum_{j=1}^{m}c_j\\,\\mathbb 1\\big[\\mathbf x\\in R_j\\big]',
  syms: [['h(\\mathbf x)', 'the prediction of the tree'], ['m', 'the number of leaves'], ['R_j', 'the box of input space that reaches leaf j'], ['c_j', 'the label or value stored in leaf j'], ['\\mathbb 1[\\cdot]', 'the indicator, 1 if the condition holds and 0 otherwise']],
  ex: 'The tree asks “colour > 0.6?”: no → sour; yes → “soft > 0.4?”: no → sour, yes → sweet. Classify 𝐱 = (0.8, 0.7), then add one odd sweet mango inside a sour region.',
  steps: ['0.8 > 0.6: go to the softness question.', '0.7 > 0.4: the sweet leaf, after two comparisons.', 'The odd sweet mango makes its sour box impure.', 'To stay consistent the tree must fence it in with a tiny box: four more cuts.'],
  ans: '𝐱 is sweet. Both trees have zero training error, but the second spends 4 extra questions on one mango, a sliver box that is almost surely noise.',
  wrong: 'Zero training error is easy for a tree and says nothing about test error; deep trees have high variance.',
  sum: ['A consistent tree exists whenever no identical 𝐱 disagree.', 'The smallest is NP-hard to find, so trees grow greedily.'],
  sticker: 'Draw the tree “colour > 0.6?” then “soft > 0.4?”, with leaves sweet, sour and sour.'
},
51402: {
  t: 'Gini impurity', src: 'CS 4780 L17 · video T14 part 2',
  for: 'A greedy tree needs a score for how mixed a pile is. The Gini impurity is the chance that a random guess, made with the pile’s own proportions, is wrong.',
  idea: [
    'Draw a mango, then guess sweet with probability p. You are wrong with chance p(1 − p) + (1 − p)p = 2p(1 − p): 0.5 for a half-sweet pile, 0.18 for a 90 % sweet pile. With c classes G = Σ pₖ(1 − pₖ) = 1 − Σ pₖ². It is 0 for a pure pile, symmetric and **concave**, and at most 1 − 1/c by Cauchy–Schwarz.',
    'A question is scored by the **size-weighted** average Gᵀ of its two piles, and the tree takes the smallest over all features and thresholds. Gini needs only counts, so it is the default in CART and scikit-learn.'
  ],
  box: 'G(S)=\\sum_{k=1}^{c}p_k(1-p_k)=1-\\sum_{k=1}^{c}p_k^2,\\qquad G^T(S)=\\frac{|S_L|}{|S|}G(S_L)+\\frac{|S_R|}{|S|}G(S_R)',
  syms: [['S', 'the pile of mangoes at a node'], ['p_k', 'the share of class k in S'], ['c', 'the number of classes'], ['S_L,\\ S_R', 'the two piles after the split'], ['G^T(S)', 'the split score, smaller is better']],
  ex: 'A basket of 10 mangoes, 6 sweet and 4 sour. “Soft?” splits it into (4 sweet, 0 sour) | (2, 4); “bruised?” into (0, 2) | (6, 2). Which question wins?',
  steps: ['Soft: the pure pile costs 0; the pile (2, 4) has G = 2 · ⅓ · ⅔ = 4/9.', 'Gᵀ(soft) = 0.4 · 0 + 0.6 · 4/9 = 0.267.', 'Bruised: (6, 2) has G = 2 · 0.75 · 0.25 = 0.375.', 'Gᵀ(bruised) = 0.2 · 0 + 0.8 · 0.375 = 0.300.'],
  ans: '“Soft?” wins, 0.267 against 0.300.',
  wrong: 'Always weight by pile size: a plain average gives soft 0.222 and bruised 0.1875 and wrongly prefers “bruised?”, because its pure pile of 2 counts as much as the pile of 8.',
  sum: ['G = 1 − Σ pₖ²: 0.5 for a 50/50 pile, 0.18 for 90/10.', 'Score a split by the size-weighted Gini of its piles.'],
  sticker: 'Draw two baskets as bars, a 50/50 one with G = 0.5 and a 90/10 one with G = 0.18.'
},
51403: {
  t: 'Entropy and information gain', src: 'CS 4780 L17 · video T14 part 3',
  for: 'Entropy scores a pile by its average surprise. ID3 asks the question with the largest drop in entropy, the **information gain**.',
  idea: [
    'A taste with chance p surprises you by −log₂p bits. **Entropy** is the average surprise: 0 for a pure pile, 1 bit for 50/50, 0.469 for 90/10. Like Gini, H is strictly **concave**, so by Jensen the gain is ≥ 0, and 0 only when both sides keep the parent’s proportions.',
    'H is log c minus the KL divergence from the uniform pile, so lowering H means moving **far** from “no idea”. The plain error rate is a tent of straight lines and can miss a useful split.'
  ],
  box: 'H(S)=-\\sum_{k=1}^{c}p_k\\log_2 p_k,\\qquad \\text{gain}=H(S)-\\Big(\\frac{|S_L|}{|S|}H(S_L)+\\frac{|S_R|}{|S|}H(S_R)\\Big)',
  syms: [['H(S)', 'the entropy of pile S, in bits'], ['p_k', 'the share of class k in S'], ['c', 'the number of classes'], ['S_L,\\ S_R', 'the two piles after the split']],
  ex: 'The 10-mango basket, 6 sweet and 4 sour. “Soft?” gives (4, 0) | (2, 4) and “yellow?” gives (4, 1) | (2, 3). Compute both gains.',
  steps: ['H(S) = −0.6 log₂0.6 − 0.4 log₂0.4 = 0.971 bits.', 'Soft: H(4, 0) = 0 and H(2, 4) = 0.918, so Hᵀ = 0.6 · 0.918 = 0.551 and the gain is 0.420.', 'Yellow: H(4, 1) = 0.722 and H(2, 3) = 0.971, so Hᵀ = 0.846 and the gain is 0.125.', '“Bruised?”, (0, 2) | (6, 2), gains 0.322.'],
  ans: '“Soft?” has the largest gain, 0.420 bits, the same winner as Gini. The error rate ties soft and bruised at 0.20.',
  wrong: 'Splits minimise H, which means maximising KL(p ‖ uniform), not minimising it: a 50/50 pile has KL = 0, the worst case.',
  sum: ['H = −Σ pₖ log₂ pₖ is the average surprise.', 'Information gain = parent entropy − weighted child entropy.'],
  sticker: 'Draw entropy H(p) (solid), twice the Gini (dashed) and the error-rate tent against p, with the chord between the children of “soft?” and the gain 0.420 as the gap above it.'
},
51404: {
  t: 'ID3: growing the tree', src: 'CS 4780 L17 · video T14 part 5',
  for: 'ID3 grows the tree greedily and recursively: take the best single question, split the basket, and repeat on each half.',
  idea: [
    'ID3(S) has two **stopping rules**: if all labels agree, return a leaf; if all 𝐱 are equal, return a leaf with the majority label (the mean, for regression). Otherwise score every feature f and threshold t, keep the split with the least weighted impurity (or the largest gain), and recurse on S_L and S_R.',
    'Only the n − 1 midpoints between sorted values matter. Sorting once and sweeping left to right updates the class counts in O(1) per step, so a node costs O(dn log n). Each split is chosen once and never revisited.'
  ],
  box: '(f^*,t^*)=\\operatorname*{argmin}_{f,\\,t}\\ \\frac{|S_L|}{|S|}G(S_L)+\\frac{|S_R|}{|S|}G(S_R),\\qquad S_L=\\{x_f\\le t\\},\\ S_R=\\{x_f>t\\}',
  syms: [['f,\\ t', 'a candidate feature and threshold'], ['f^*,\\ t^*', 'the chosen question'], ['S_L,\\ S_R', 'the mangoes with x_f ≤ t and x_f > t'], ['G', 'the impurity (Gini, or entropy for ID3)']],
  ex: 'Run ID3 with information gain on the 10-mango table: 1–4 soft and sweet; 5, 6, 7 yellow, firm and unbruised, with 7 sour; 8, 9, 10 green, firm and sour.',
  steps: ['Root gains: yellow 0.125, soft 0.420, bruised 0.322. Ask “soft?”; the soft pile {1, 2, 3, 4} is pure: a sweet leaf.', 'The firm pile (2 sweet, 4 sour) has H = 0.918. On it “yellow?” gains 0.459 and “bruised?” 0.252: ask “yellow?”.', 'Green and firm, {8, 9, 10}: a pure sour leaf.', 'Yellow and firm, {5, 6, 7}: identical 𝐱, but 7 is sour. Stop rule 2: a majority leaf, sweet.'],
  ans: 'Two questions, three leaves, training error 1/10; “bruised?” is never used.',
  wrong: 'ID3 stops only at pure leaves, so on noisy data it memorises: 200 noisy mangoes gave 45 leaves, train error 0 and test error 0.222, against 0.181 at depth 4.',
  sum: ['Best split, then recurse; stop at pure or identical piles.', 'Try only the n − 1 midpoints per feature.'],
  sticker: 'Draw the ID3 tree for the 10 mangoes: “soft?” gives sweet {1–4}; otherwise “yellow?” gives sweet {5, 6, 7} or sour {8, 9, 10}.'
},
51405: {
  t: 'Greedy trees are myopic: XOR', src: 'CS 4780 L17 · video T14 part 6',
  for: 'ID3 judges each question alone, one step ahead. A pattern that needs two questions together can be invisible to it.',
  idea: [
    'Sweet mangoes are yellow-and-firm or green-and-soft; sour ones fill the other two corners. Every strip of the plane holds as many sweet as sour mangoes, so both sides of any single cut keep the parent’s 50/50 mix, and by concavity the gain is exactly 0: Gᵀ = G and Hᵀ = H for every single split.',
    'Yet the cuts x₁ < 3 and x₂ < 3 together give four pure boxes. This is the XOR that no single line separates, but a depth-2 tree does. Fixes: keep splitting at zero gain, look two levels ahead, or grow deep and prune.'
  ],
  box: '\\Delta G=G(S)-\\Big(\\frac{|S_L|}{|S|}G(S_L)+\\frac{|S_R|}{|S|}G(S_R)\\Big)',
  syms: [['\\Delta G', 'the impurity drop of one split'], ['G(S)', 'the Gini impurity of the parent pile'], ['S_L,\\ S_R', 'the two piles after the split']],
  ex: 'Eight mangoes: sweet at (4, 1), (5, 2), (1, 4), (2, 5); sour at (1, 1), (2, 2), (4, 4), (5, 5). Score the cut x₁ < 1.5, then the pair x₁ < 3, x₂ < 3.',
  steps: ['The basket is 4 sweet, 4 sour: G = 0.5.', 'x₁ < 1.5: the left strip holds (1, 4) sweet and (1, 1) sour, the right side 3 and 3. Both 50/50, so ΔG = 0.', 'All 6 single cuts give 0, so ID3 stops at the root: one leaf, 4 of 8 wrong.', 'x₁ < 3, then x₂ < 3: four boxes, each pure.'],
  ans: 'Every single cut has gain 0, yet the depth-2 tree makes 0 errors out of 8.',
  wrong: '“No split improves impurity” does not mean a tree cannot separate the data; a min-gain stopping rule stops at the root on XOR.',
  sum: ['On XOR no single split lowers the impurity.', 'Greedy is myopic; grow deep and prune instead.'],
  sticker: 'Draw the eight XOR mangoes with the two dashed cuts at 3; each single cut leaves half sweet on each side.'
},
51406: {
  t: 'CART: regression trees', src: 'CS 4780 L18 · video T14 part 7',
  for: 'When the label is a number such as °Brix, a tree predicts a **staircase**: each leaf predicts the average of its mangoes.',
  idea: [
    'CART scores a pile by its squared loss around the leaf mean, and a split by the size-weighted loss of its sides, which is (SSE_L + SSE_R)/|S|. Setting the derivative of Σ(yᵢ − c)² to 0 gives c = ȳ: the mean is the best constant under squared loss (the median under absolute loss).',
    'Deeper trees follow the data more closely: depth 1 is a two-level step, depth 3 has eight bands, and the full tree has one mango per band. Trees have **low bias and high variance**, which motivates bagging and boosting.'
  ],
  box: 'L(S)=\\frac{1}{|S|}\\sum_{(\\mathbf x,y)\\in S}\\big(y-\\bar y_S\\big)^2,\\qquad \\bar y_S=\\frac{1}{|S|}\\sum_{(\\mathbf x,y)\\in S}y',
  syms: [['L(S)', 'the squared-loss impurity of pile S'], ['\\bar y_S', 'the mean label of S, the leaf prediction'], ['(\\mathbf x,y)', 'a mango and its °Brix'], ['|S|', 'the number of mangoes in S']],
  ex: 'Six mangoes with yellowness 0.10, 0.25, 0.40, 0.55, 0.70, 0.85 and °Brix 9, 10, 11, 15, 16, 18. Find the best single cut.',
  steps: ['Before any cut: mean 13.17, total SSE 66.83, variance 11.14.', 'The five midpoint cuts give SSE_L + SSE_R = 46.00, 26.50, 6.67, 22.75, 38.80.', 'Best cut t* = 0.475: left (9, 10, 11) has mean 10 and SSE 2; right (15, 16, 18) has mean 16.33 and SSE 1.78 + 0.11 + 2.78 = 4.67.', 'The score is 6.67/6 = 1.11.'],
  ans: 'Cut at 0.475: predict 10 °Brix below it and 16.33 above. The variance drops from 11.14 to 1.11.',
  wrong: 'A fully grown regression tree interpolates: 30 mangoes gave 30 leaves and train MSE 0. That is high variance, not a good fit.',
  sum: ['Each leaf predicts its mean; split to minimise SSE_L + SSE_R.', 'A regression tree is a staircase with low bias and high variance.'],
  sticker: 'Draw the six mangoes on a yellowness–°Brix plot with the cut at 0.475 and the two leaf means 10 and 16.33 as flat steps.'
}
});
