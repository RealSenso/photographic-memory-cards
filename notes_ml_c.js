/* ML notebook pages, topics 13-17. One page per old card id (the key), in the order they are written into the A4 grid notebook.
   Fields: t title · src margin pointer · for (what it is for) · idea (prose paragraphs; **bold** = key term) · box (the one boxed formula, LaTeX)
   · syms ([symbol LaTeX, meaning]) · ex (the problem) · steps · ans · wrong (where it goes wrong) · sum (two-line summary) · sticker (what to draw). */
window.NOTES_ML = Object.assign(window.NOTES_ML || {}, {

/* ---------- Topic 13 · Kernels and kernel machines ---------- */
51301: {
  t: 'Feature expansion', src: 'CS 4780 L13',
  for: 'Linear classifiers are fast and convex to train but have high bias on data that are not linearly separable. Feature expansion removes that bias.',
  idea: [
    'We map each input 𝐱 to a longer **feature vector** φ(𝐱) and train an ordinary linear classifier on it. The standard expansion holds the constant 1, every feature, and every product of distinct features. The model is **linear in φ(𝐱)**, so the Perceptron, the SVM and least squares run unchanged, but the boundary in the original space is curved.',
    'The price is size: this φ(𝐱) has 2ᵈ coordinates, one per subset of the d features.'
  ],
  box: '\\phi(\\mathbf x)=(1,\\,x_1,\\ldots,x_d,\\,x_1x_2,\\ldots,x_{d-1}x_d,\\,\\ldots,\\,x_1x_2\\cdots x_d)^\\top\\in\\mathbb R^{2^d},\\qquad h(\\mathbf x)=\\mathbf w^\\top\\phi(\\mathbf x)',
  syms: [['\\mathbf x', 'the original feature vector'], ['x_k', 'the k-th original feature'], ['d', 'the number of original features'], ['\\phi(\\mathbf x)', 'the expanded feature vector'], ['\\mathbf w', 'the weight vector in the expanded space'], ['h(\\mathbf x)', 'the classifier score']],
  ex: 'Mangoes (1, 1) and (−1, −1) are sweet; (1, −1) and (−1, 1) are sour. No line separates them. Expand with d = 2 and find 𝐰.',
  steps: ['With d = 2, φ(𝐱) = (1, x₁, x₂, x₁x₂) has 2² = 4 coordinates.', 'Take 𝐰 = (0, 0, 0, 1), so the score is x₁x₂.', 'The sweet points score +1 and the sour points score −1.'],
  ans: '𝐰 = (0, 0, 0, 1) separates all four. With d = 30 the expansion would have about 10⁹ coordinates.',
  wrong: 'The model is linear in φ(𝐱), not in 𝐱; its boundary in the original space is curved.',
  sum: ['Expanded features let a linear method draw curved boundaries.', 'The expanded space has 2ᵈ dimensions.'],
  sticker: 'Draw the four ±1 points on a square, sweet on one diagonal, with the two quadrants where x₁x₂ > 0 shaded.'
},
51302: {
  t: 'The weight vector is a combination of the inputs', src: 'CS 4780 L13',
  for: 'This lemma lets us store a linear classifier as one coefficient per training point, which opens the way to the kernel trick.',
  idea: [
    'For the squared loss, the gradient is a sum of the inputs 𝐱ᵢ, each multiplied by γᵢ, twice the residual of point i.',
    'Claim: every gradient-descent iterate is a **linear combination of the inputs**. By induction, the start 𝐰₀ = 𝟎 has all coefficients zero, and a step of size s from coefficients αᵢ changes each αᵢ by −sγᵢ. The same holds for the Perceptron, logistic regression and the SVM.'
  ],
  box: '\\mathbf w_{t+1}=\\sum_{i=1}^{n}\\big(\\alpha_i^{(t)}-s\\,\\gamma_i^{(t)}\\big)\\mathbf x_i,\\qquad \\gamma_i^{(t)}=2\\big(\\mathbf w_t^\\top\\mathbf x_i-y_i\\big)',
  syms: [['\\mathbf w_t', 'the weight vector after t steps'], ['\\alpha_i^{(t)}', 'the coefficient of input i after t steps'], ['s', 'the step size'], ['\\gamma_i^{(t)}', 'twice the residual of point i at step t'], ['\\mathbf x_i', 'the i-th training input'], ['y_i', 'the i-th label'], ['n', 'the number of training points']],
  ex: '𝐱₁ = (1, 0) with y₁ = 1, 𝐱₂ = (1, 1) with y₂ = 3, s = 0.1, 𝐰₀ = 𝟎. Run two steps on the coefficients.',
  steps: ['Step 1: both predictions are 0, so γ = (−2, −6) and α = (0.2, 0.6).', 'Then 𝐰₁ = 0.2𝐱₁ + 0.6𝐱₂ = (0.8, 0.6).', 'Step 2: the predictions are 0.8 and 1.4, so γ = (−0.4, −3.2).', 'Then α = (0.24, 0.92) and 𝐰₂ = (1.16, 0.92).'],
  ans: 'α = (0.24, 0.92); a direct gradient step on 𝐰 gives the same (1.16, 0.92).',
  wrong: 'A random start 𝐰₀ adds a component outside the span of the inputs that never changes.',
  sum: ['Gradient descent from zero keeps 𝐰 in the span of the inputs.', 'So we store one αᵢ per point.'],
  sticker: 'Draw the arrows 𝐱₁ and 𝐱₂ from the origin and 𝐰₂ as their dashed combination 0.24𝐱₁ + 0.92𝐱₂.'
},
51303: {
  t: 'The kernel trick', src: 'CS 4780 L13',
  for: 'The kernel trick computes inner products in the expanded space without forming φ(𝐱), so any inner-product algorithm becomes non-linear cheaply.',
  idea: [
    'For the full product expansion, φ(𝐱)ᵀφ(𝐳) factorises into one term per feature, which costs O(d) instead of O(2ᵈ). A **kernel function** k is any function equal to such an inner product, and the **kernel matrix** K, with entries k(𝐱ᵢ, 𝐱ⱼ), is computed once.',
    'Since 𝐰 is a combination of the φ(𝐱ᵢ), training updates only α. For squared loss each αᵢ decreases by 2s times its residual, where the prediction is the i-th entry of Kα. A test point 𝐳 is scored by summing αⱼk(𝐱ⱼ, 𝐳).'
  ],
  box: 'k(\\mathbf x,\\mathbf z)=\\phi(\\mathbf x)^\\top\\phi(\\mathbf z)=\\prod_{k=1}^{d}\\big(1+x_kz_k\\big)',
  syms: [['k(\\mathbf x,\\mathbf z)', 'the kernel function'], ['\\phi(\\mathbf x)', 'the full product expansion of x'], ['x_k,\\,z_k', 'the k-th features of x and z'], ['d', 'the number of original features']],
  ex: 'Take 𝐱 = (1, 2) and 𝐳 = (3, −1). Compute φ(𝐱)ᵀφ(𝐳) both ways.',
  steps: ['φ(𝐱) = (1, x₁, x₂, x₁x₂) = (1, 1, 2, 2) and φ(𝐳) = (1, 3, −1, −3).', 'Explicitly: 1 + 3 − 2 − 6 = −4.', 'With the kernel: (1 + 3)(1 − 2) = −4.'],
  ans: 'Both give −4; the kernel never built the four coordinates.',
  wrong: 'K is n × n, so memory and time grow with n² on large data sets.',
  sum: ['A kernel replaces φ(𝐱)ᵀφ(𝐳) by a cheap formula.', 'Training and testing need only K and α.'],
  sticker: 'Draw a 3 × 3 grid labelled K with the diagonal shaded and a mirror line along it.'
},
51304: {
  t: 'Common kernels', src: 'CS 4780 L13',
  for: 'Choosing a kernel is choosing a notion of similarity between inputs.',
  idea: [
    'The **linear kernel** gives back the linear classifier. The **polynomial kernel** of degree p contains all feature interactions up to degree p. The **RBF** (Gaussian) kernel depends only on the distance between the points: it is 1 for identical points and decays smoothly. Its feature space is infinite-dimensional, it is a **universal approximator**, and it is the usual default.',
    'The **bandwidth** σ is chosen by cross-validation. A small σ makes only near-identical points similar. Other kernels are the exponential, Laplacian and sigmoid kernels.'
  ],
  box: 'k_{\\text{lin}}(\\mathbf x,\\mathbf z)=\\mathbf x^\\top\\mathbf z,\\qquad k_{\\text{poly}}(\\mathbf x,\\mathbf z)=(1+\\mathbf x^\\top\\mathbf z)^p,\\qquad k_{\\text{RBF}}(\\mathbf x,\\mathbf z)=e^{-\\|\\mathbf x-\\mathbf z\\|^2/\\sigma^2}',
  syms: [['\\mathbf x,\\mathbf z', 'two input vectors'], ['p', 'the degree of the polynomial kernel'], ['\\|\\mathbf x-\\mathbf z\\|', 'the Euclidean distance between x and z'], ['\\sigma', 'the RBF bandwidth']],
  ex: 'For 𝐱 = (1, 0) and 𝐳 = (0, 1), compute the linear kernel, the polynomial kernel with p = 2, and the RBF kernel with σ = 1 and σ = 2.',
  steps: ['𝐱ᵀ𝐳 = 0, so the linear kernel is 0.', 'The polynomial kernel is (1 + 0)² = 1.', 'The squared distance is 2.', 'With σ = 1 the RBF value is exp(−2) ≈ 0.135; with σ = 2 it is exp(−0.5) ≈ 0.607.'],
  ans: 'Linear 0, polynomial 1, RBF 0.135 or 0.607: doubling σ makes the points much more alike.',
  wrong: 'The sigmoid kernel is not PSD for all a and c, so it is not always a valid kernel.',
  sum: ['Linear, polynomial and RBF are the standard kernels.', 'σ sets how far similarity reaches.'],
  sticker: 'Draw two RBF bell curves against distance, a narrow one labelled σ = 1 and a wide one labelled σ = 2.'
},
51305: {
  t: 'Well-defined kernels', src: 'CS 4780 L13',
  for: 'Not every similarity score is a kernel. This page gives the test and the rules that build valid kernels.',
  idea: [
    'A function k is a **well-defined kernel** if and only if it equals φ(𝐱)ᵀφ(𝐳) for some φ. By **Mercer\'s condition** this holds if and only if every kernel matrix K, on every finite set of points, is symmetric and **positive semi-definite** (PSD). PSD keeps training convex.',
    'If k₁ and k₂ are kernels, so are c·k₁ with c ≥ 0, k₁ + k₂, k₁k₂, g(𝐱)k₁(𝐱, 𝐳)g(𝐳), a polynomial in k₁ with non-negative coefficients, the exponential of k₁, and 𝐱ᵀA𝐳 with A PSD.'
  ],
  box: 'k\\ \\text{valid}\\iff \\forall\\,\\mathbf x_1,\\ldots,\\mathbf x_m,\\ \\forall\\,\\mathbf c\\in\\mathbb R^m:\\quad \\mathbf c^\\top K\\mathbf c=\\sum_{i,j}c_ic_j\\,k(\\mathbf x_i,\\mathbf x_j)\\ge 0,\\quad K=K^\\top',
  syms: [['k', 'the candidate kernel function'], ['\\mathbf x_1,\\ldots,\\mathbf x_m', 'any finite set of points'], ['\\mathbf c', 'any real coefficient vector'], ['K', 'the kernel matrix with entries k(x_i, x_j)']],
  ex: 'Points x₁ = 0 and x₂ = 1. Test the score (x − z)² and the RBF kernel with σ = 1.',
  steps: ['For (x − z)², K has rows (0, 1) and (1, 0).', 'With 𝐜 = (1, −1) the quadratic form is 0 − 2 + 0 = −2 < 0.', 'For the RBF kernel, K has 1 on the diagonal and exp(−1) ≈ 0.368 off it.', 'Its determinant is 1 − 0.135 ≈ 0.865 ≥ 0 and its diagonal is positive, so it is PSD.'],
  ans: '(x − z)² is not a kernel; the RBF matrix is PSD here, as on every finite set.',
  wrong: 'PSD must hold for every finite set of points, not only the training set.',
  sum: ['A kernel is valid exactly when all its kernel matrices are PSD.', 'Sums, products and exponentials of kernels stay valid.'],
  sticker: 'Draw the matrix with rows (0, 1) and (1, 0) and, beside it, a parabola dipping below zero along the direction (1, −1).'
},
51306: {
  t: 'Kernel ridge regression', src: 'CS 4780 L14',
  for: 'Kernel ridge regression fits a non-linear regression function with one n × n linear solve.',
  idea: [
    'Writing 𝐰 as the sum of αᵢφ(𝐱ᵢ), the training predictions are Kα. Ordinary least squares sets α to K⁻¹𝐲, but K may be singular.',
    '**Ridge regression**, an ℓ₂ penalty with strength τ², adds τ² to the diagonal of K, which makes it invertible; it is the Gaussian prior of ridge regression. A new point 𝐳 is predicted by summing αᵢk(𝐱ᵢ, 𝐳). The primal solve is d × d, so the dual wins when the feature space is larger than n.'
  ],
  box: '\\boldsymbol\\alpha=(K+\\tau^2 I)^{-1}\\mathbf y,\\qquad h(\\mathbf z)=\\sum_{i=1}^{n}\\alpha_i\\,k(\\mathbf x_i,\\mathbf z)',
  syms: [['\\boldsymbol\\alpha', 'the vector of dual coefficients'], ['K', 'the n × n kernel matrix'], ['\\tau^2', 'the ridge regularisation strength'], ['I', 'the n × n identity matrix'], ['\\mathbf y', 'the vector of training labels'], ['h(\\mathbf z)', 'the prediction at a new point z']],
  ex: 'x₁ = 0, x₂ = 1 with labels 1 and 2, kernel k(x, z) = 1 + xz, τ² = 1. Predict at z = 2.',
  steps: ['K has rows (1, 1) and (1, 2), so K + I has rows (2, 1) and (1, 3), determinant 5.', 'Its inverse is one fifth of the matrix with rows (3, −1) and (−1, 2).', 'So α = (1/5)(3 − 2, −1 + 4) = (0.2, 0.6).', 'At z = 2 the kernel values are 1 and 3, so h(2) = 0.2 + 1.8 = 2.0.'],
  ans: 'h(2) = 2.0. Without the ridge term α = (0, 1) and h(2) = 3, the exact line; the penalty shrinks the fit.',
  wrong: 'Without τ², K can be singular and the solve fails or explodes.',
  sum: ['Kernel ridge regression is one n × n solve.', 'τ² makes it invertible and controls the fit.'],
  sticker: 'Draw the points (0, 1) and (1, 2), the exact line through them to (2, 3), and a flatter dashed line ending at (2, 2).'
},
51307: {
  t: 'The kernel SVM and its dual', src: 'CS 4780 L14',
  for: 'The kernel SVM combines the maximum-margin classifier with a kernel; the dual is how it is solved and evaluated.',
  idea: [
    'The **dual problem** is a quadratic program in the n variables αᵢ, with **box constraints** 0 ≤ αᵢ ≤ C and the constraint that the αᵢyᵢ sum to zero. A point is classified by the sign of the sum of αᵢyᵢk(𝐱ᵢ, 𝐱) plus b.',
    'Only **support vectors** have αᵢ > 0, so prediction cost scales with their number. The offset b is read off a support vector with 0 < αᵢ < C, which lies on the margin.'
  ],
  box: '\\min_{\\alpha_1,\\ldots,\\alpha_n}\\ \\frac12\\sum_{i,j}\\alpha_i\\alpha_jy_iy_jK_{ij}-\\sum_i\\alpha_i\\quad\\text{s.t. }0\\le\\alpha_i\\le C,\\ \\ \\sum_i\\alpha_iy_i=0',
  syms: [['\\alpha_i', 'the dual variable of training point i'], ['y_i', 'the label of point i, in {−1, +1}'], ['K_{ij}', 'the kernel value k(x_i, x_j)'], ['C', 'the slack penalty of the soft-margin SVM'], ['n', 'the number of training points']],
  ex: 'x₁ = 1 with y₁ = +1 and x₂ = −1 with y₂ = −1, linear kernel, C large. Solve the dual, find b, classify z = 0.3.',
  steps: ['The equality constraint forces α₁ = α₂ = a.', 'Every yᵢyⱼKᵢⱼ is 1, so we minimise 2a² − 2a: a = 0.5.', 'b = 1 − (0.5 · 1 + 0.5 · 1) = 0.', 'At z = 0.3 the score is 0.5 · 0.3 + 0.5 · 0.3 = 0.3 > 0.'],
  ans: 'α = (0.5, 0.5), b = 0, the classifier is sign(x), and z = 0.3 gets +1.',
  wrong: 'b must come from a support vector with 0 < αᵢ < C; those with αᵢ = C may lie inside the margin.',
  sum: ['The kernel SVM is a QP in α with box constraints.', 'Only support vectors vote, weighted by αᵢyᵢ.'],
  sticker: 'Draw a number line with + at 1 and − at −1, both circled, the boundary at 0 and dashed margin lines at ±1.'
},

/* ---------- Topic 14 · Decision trees: ID3 and CART ---------- */
51401: {
  t: 'Decision trees', src: 'CS 4780 L17',
  for: 'A decision tree classifies by a short sequence of threshold questions; it is interpretable and fast at test time.',
  idea: [
    'Each internal node asks “is feature f at most t?”, and each **leaf** predicts a label or a value. A prediction costs as many comparisons as the depth.',
    'If no two training points share 𝐱 with different labels, a **consistent** tree with zero training error exists: split until every leaf is pure. Such trees are not unique, and small ones tend to generalise best. Finding the smallest is NP-hard, so trees are grown **greedily**, top down, using an impurity function.'
  ],
  box: 'h(\\mathbf x)=\\sum_{\\ell=1}^{L} c_\\ell\\,\\mathbf 1\\big[\\mathbf x\\in R_\\ell\\big]',
  syms: [['h(\\mathbf x)', 'the prediction of the tree'], ['L', 'the number of leaves'], ['R_\\ell', 'the region of input space that reaches leaf ℓ'], ['c_\\ell', 'the label or value stored in leaf ℓ'], ['\\mathbf 1[\\cdot]', 'the indicator, 1 if the condition holds and 0 otherwise']],
  ex: 'Mangoes with (yellow, soft): A (1, 1) sweet, B (1, 0) sour, C (0, 1) sour, D (0, 0) sour. Find two different consistent trees.',
  steps: ['No two mangoes share features, so a consistent tree exists.', 'Tree 1: “yellow?” If no, sour (C, D). If yes, “soft?” gives sweet A and sour B.', 'Tree 2: “soft?” If no, sour (B, D). If yes, “yellow?” gives sweet A and sour C.'],
  ans: 'Both trees have three leaves and zero training error, so the consistent tree is not unique.',
  wrong: 'Zero training error is easy for a tree and says nothing about test error.',
  sum: ['Data without label conflicts always have a consistent tree.', 'The smallest is NP-hard to find, so trees grow greedily.'],
  sticker: 'Draw the two small trees side by side, rooted at “yellow?” and “soft?”, leaves marked sweet or sour.'
},
51402: {
  t: 'Gini impurity', src: 'CS 4780 L17',
  for: 'Gini impurity measures how mixed the labels in a node are, and scores candidate splits.',
  idea: [
    'Let pₖ be the fraction of points in the set S with label k. The **Gini impurity** of S is the sum of pₖ(1 − pₖ) over the c classes. It is zero exactly when S is **pure**, and for two classes it peaks at ½ when both are equally frequent.',
    'A split sends S into S_L and S_R. Its impurity is the **weighted average** of the two Gini values, each weighted by its share of the points. We pick the lowest; it needs only class counts.'
  ],
  box: 'G(S)=\\sum_{k=1}^{c}p_k(1-p_k),\\qquad G^T(S)=\\frac{|S_L|}{|S|}G(S_L)+\\frac{|S_R|}{|S|}G(S_R)',
  syms: [['G(S)', 'the Gini impurity of the set S'], ['c', 'the number of classes'], ['p_k', 'the fraction of points in S with label k'], ['S_L,\\,S_R', 'the left and right parts of the split'], ['|S|', 'the number of points in S'], ['G^T(S)', 'the weighted impurity of the split']],
  ex: 'A node holds 4 sweet and 2 sour mangoes. Split A gives {3 sweet} and {1 sweet, 2 sour}; split B gives {2 sweet, 1 sour} twice. Compare.',
  steps: ['At the node, G = 2 · (2/3)(1/3) = 4/9 ≈ 0.444.', 'Split A: the left side is pure (0), the right side has Gini 4/9.', 'Weighted: (3/6) · 0 + (3/6) · (4/9) = 2/9 ≈ 0.222.', 'Split B: both sides have Gini 4/9, so the weighted value stays 4/9.'],
  ans: 'Split A lowers the impurity from 0.444 to 0.222; split B does not lower it. Choose A.',
  wrong: 'The split impurity is weighted by size, not a plain average of the two sides.',
  sum: ['Gini is 0 for a pure node and ½ for an even two-class mix.', 'The best split minimises the size-weighted Gini.'],
  sticker: 'Draw the curve 2p(1 − p) on [0, 1], peaking at ½ at p = ½, with dots at p = 2/3 and p = 1.'
},
51403: {
  t: 'Entropy and information gain', src: 'CS 4780 L17',
  for: 'Entropy is the other standard impurity; its drop after a split is the ID3 splitting criterion.',
  idea: [
    '**Entropy** is the negative sum of pₖ log pₖ. It is zero for a pure node and maximal for the **uniform distribution**. The KL divergence from uniform equals log c minus the entropy, so moving away from uniform means **minimising entropy**.',
    'The split entropy is the size-weighted average over the children, and the **information gain** is the parent entropy minus it. ID3 picks the largest gain. Entropy and Gini have similar curves and rarely give different trees.'
  ],
  box: 'H(S)=-\\sum_{k=1}^{c}p_k\\log_2 p_k,\\qquad \\text{Gain}=H(S)-\\Big(\\frac{|S_L|}{|S|}H(S_L)+\\frac{|S_R|}{|S|}H(S_R)\\Big)',
  syms: [['H(S)', 'the entropy of the set S, in bits'], ['p_k', 'the fraction of points in S with label k'], ['c', 'the number of classes'], ['S_L,\\,S_R', 'the two parts of the split'], ['\\text{Gain}', 'the information gain of the split']],
  ex: 'A node with 4 sweet and 2 sour mangoes is split into {3 sweet} and {1 sweet, 2 sour}. Compute the information gain in bits.',
  steps: ['H(S) = −(2/3) log₂(2/3) − (1/3) log₂(1/3) ≈ 0.390 + 0.528 = 0.918.', 'The left child is pure, so its entropy is 0.', 'The right child has proportions (1/3, 2/3), so its entropy is 0.918.', 'The split entropy is (3/6) · 0 + (3/6) · 0.918 = 0.459.'],
  ans: 'The information gain is 0.918 − 0.459 ≈ 0.459 bits.',
  wrong: 'Splits maximise the KL divergence from uniform; minimising it would pick the worst split.',
  sum: ['Entropy measures how unpredictable a node\'s labels are.', 'ID3 chooses the split with the largest gain.'],
  sticker: 'Draw the binary entropy curve peaking at 1 bit at p = ½, with the lower Gini curve in a second colour.'
},
51404: {
  t: 'ID3: growing the tree', src: 'CS 4780 L17',
  for: 'ID3 is the recursive algorithm that grows a decision tree greedily, one best split at a time.',
  idea: [
    'Called on a set S, **ID3** returns a leaf if all labels are equal. If all inputs are equal, so no split is possible, it returns a leaf with the most common label, or the mean for regression.',
    'Otherwise it tries every feature f and every **threshold** t between consecutive sorted values, picks the pair with the lowest split impurity, and recurses on both sides. Each split is **never revisited**. With sorting, a node costs O(dn log n).'
  ],
  box: '(f^*,t^*)=\\operatorname*{argmin}_{f,\\,t}\\ \\frac{|S_L|}{|S|}G(S_L)+\\frac{|S_R|}{|S|}G(S_R),\\qquad S_L=\\{x_f\\le t\\},\\ S_R=\\{x_f>t\\}',
  syms: [['f^*,\\,t^*', 'the chosen feature and threshold'], ['S', 'the points at the current node'], ['S_L,\\,S_R', 'the points sent left and right'], ['G', 'the impurity function, here Gini'], ['x_f', 'the value of feature f']],
  ex: 'Colour scores 0.1, 0.3, 0.5, 0.7, 0.9 with labels sour, sour, sweet, sweet, sour. Grow the tree with Gini.',
  steps: ['The thresholds 0.2, 0.4, 0.6, 0.8 give weighted Gini 0.400, 0.267, 0.467, 0.400.', 'The root splits at 0.4; the left child {sour, sour} is a pure leaf.', 'The right child (sweet, sweet, sour) has thresholds 0.6 and 0.8, with Gini 0.333 and 0.', 'It splits at 0.8 into a sweet leaf and a sour leaf.'],
  ans: 'Up to 0.4 sour, from 0.4 to 0.8 sweet, above 0.8 sour.',
  wrong: 'Growing to pure leaves can give one leaf per point; limit the depth or leaf size.',
  sum: ['ID3 picks the best feature and threshold, then recurses.', 'It stops at pure or indistinguishable nodes.'],
  sticker: 'Draw the five points on a colour line with cuts at 0.4 and 0.8 and the regions labelled sour, sweet, sour.'
},
51405: {
  t: 'Greedy trees are myopic: XOR', src: 'CS 4780 L17',
  for: 'This page shows where greedy splitting fails, and why that failure is not a limit of trees.',
  idea: [
    'On **XOR**-like data every single split leaves both children with the parent\'s label proportions. No split reduces impurity, so the greedy criterion sees no reason to split.',
    'Yet two splits in sequence classify perfectly. The criterion is **local**: ID3 scores each split by its immediate gain and does not look ahead. In practice we keep splitting without gain, to a fixed depth or at random, or use **ensembles** of deep trees.'
  ],
  box: '\\Delta G=G(S)-\\Big(\\frac{|S_L|}{|S|}G(S_L)+\\frac{|S_R|}{|S|}G(S_R)\\Big)',
  syms: [['\\Delta G', 'the impurity reduction of a split'], ['G(S)', 'the Gini impurity of the parent'], ['S_L,\\,S_R', 'the two children'], ['|S|', 'the number of points in the parent']],
  ex: 'Mangoes (yellow, soft): (1, 0) and (0, 1) are sweet, (1, 1) and (0, 0) are sour. Score every first split.',
  steps: ['The parent has 2 sweet and 2 sour, so its Gini is ½.', 'Splitting on yellow leaves one sweet and one sour on each side, each with Gini ½.', 'So ΔG = ½ − ½ = 0, and soft gives 0 by symmetry.', 'A depth-2 tree asking yellow, then soft, makes all four leaves pure.'],
  ans: 'Every first split has zero gain, yet a depth-2 tree is perfect.',
  wrong: '“No split helps” does not mean a tree cannot separate the data; greedy search simply cannot see it.',
  sum: ['Greedy splitting cannot see that two splits together help.', 'Fixed-depth growth or ensembles get around it.'],
  sticker: 'Draw a 2 × 2 grid with sweet in the off-diagonal cells, one vertical and one horizontal cut, each half labelled 50/50.'
},
51406: {
  t: 'CART: regression trees', src: 'CS 4780 L18',
  for: 'CART handles real-valued labels by using squared loss as the impurity. Its high variance motivates bagging and boosting.',
  idea: [
    'The impurity of a set S is the **within-node variance** of its labels. Each leaf predicts the **mean label** of its points, and splits minimise the size-weighted variance of the children.',
    'Trees have **low bias and high variance**. A fully grown tree puts one point per leaf and interpolates the training labels, so a new sample would give a very different tree. Hence we limit the depth or average many trees.'
  ],
  box: 'L(S)=\\frac{1}{|S|}\\sum_{(\\mathbf x,y)\\in S}\\big(y-\\bar y_S\\big)^2,\\qquad \\bar y_S=\\frac{1}{|S|}\\sum_{(\\mathbf x,y)\\in S}y',
  syms: [['L(S)', 'the squared-loss impurity of S'], ['S', 'the training pairs in a node'], ['|S|', 'the number of pairs in S'], ['y', 'a label'], ['\\bar y_S', 'the mean label in S, the leaf prediction']],
  ex: 'Colour scores 1, 2, 3, 4 with sweetness 10, 12, 20, 22 °Brix. Find the best depth-1 split.',
  steps: ['At the root the mean is 16 and L = (36 + 16 + 16 + 36)/4 = 26.', 'Split at 1.5: the right side has mean 18 and L = 56/3, so the weighted value is 14.', 'Split at 3.5: by symmetry, also 14.', 'Split at 2.5: the means are 11 and 21, each side has L = 1, so the weighted value is 1.'],
  ans: 'Split at 2.5; the leaves predict 11 and 21 °Brix, and the impurity falls from 26 to 1.',
  wrong: 'A fully grown regression tree has zero training error and memorises noise.',
  sum: ['Regression trees use variance as impurity and predict leaf means.', 'Their high variance is what ensembles fix.'],
  sticker: 'Draw the four points on a colour–°Brix plot with a step function at 11, jumping to 21 at 2.5.'
},

/* ---------- Topic 15 · Bagging and random forests ---------- */
51501: {
  t: 'Averaging classifiers reduces variance', src: 'CS 4780 L18',
  for: 'Averaging attacks the variance term of the bias–variance decomposition; it is the idea behind bagging.',
  idea: [
    'The **variance** term measures how far h_D, trained on data set D, fluctuates around the **expected classifier** h̄. By the **weak law of large numbers**, the mean of m i.i.d. variables converges to their expectation.',
    'So with m independent data sets, the average of the m trained classifiers converges to h̄, and its variance is the single-model variance divided by m. The bias is unchanged. The catch is that we have only one data set.'
  ],
  box: '\\mathbb E\\Big[\\big(\\hat h(\\mathbf x)-\\bar h(\\mathbf x)\\big)^2\\Big]=\\frac1m\\,\\mathbb E\\Big[\\big(h_D(\\mathbf x)-\\bar h(\\mathbf x)\\big)^2\\Big],\\qquad \\hat h=\\frac1m\\sum_{i=1}^{m}h_{D_i}',
  syms: [['\\hat h', 'the average of the m trained models'], ['h_{D_i}', 'the model trained on data set D_i'], ['\\bar h', 'the expected model over data sets from P'], ['m', 'the number of independent data sets'], ['\\mathbb E', 'the expectation over the draws of the data sets']],
  ex: 'A deep regression tree predicts a fixed mango\'s sweetness with variance 4 °Brix² across data sets. Average 25 trees from independent data sets.',
  steps: ['One tree has standard deviation √4 = 2 °Brix.', 'The average has variance 4/25 = 0.16 °Brix².', 'Its standard deviation is √0.16 = 0.4 °Brix.', 'Each tree has expectation h̄, so the bias is unchanged.'],
  ans: 'The spread shrinks from 2 to 0.4 °Brix; the bias stays.',
  wrong: 'Averaging removes variance, not bias: many biased linear rules average to a biased rule.',
  sum: ['Averaging m independent models divides the variance by m.', 'It helps most for high-variance learners like deep trees.'],
  sticker: 'Draw a wide bell curve for one tree and a narrow bell curve with the same centre for the average.'
},
51502: {
  t: 'Bagging: bootstrap aggregating', src: 'CS 4780 L18',
  for: 'Bagging imitates many data sets by resampling the one we have, then averages the models.',
  idea: [
    'We cannot draw from P, so we draw from the **empirical distribution** Q, which puts mass 1/n on each training point. A **bootstrap** sample Dᵢ is n draws from D **with replacement**. We make m samples, train hᵢ on each with algorithm 𝒜, and average, or vote for classification.',
    'The samples are not independent, so the weak law does not strictly apply and the variance never reaches zero. In practice bagging still cuts variance a lot, and the models train in parallel.'
  ],
  box: 'h(\\mathbf x)=\\frac1m\\sum_{i=1}^{m}h_i(\\mathbf x),\\qquad h_i=\\mathcal A(D_i),\\quad D_i\\sim Q^n',
  syms: [['h(\\mathbf x)', 'the bagged prediction'], ['m', 'the number of bootstrap samples'], ['h_i', 'the model trained on sample i'], ['\\mathcal A', 'the learning algorithm'], ['D_i', 'the i-th bootstrap sample'], ['Q^n', 'n draws with replacement from the training set']],
  ex: 'D = {A, B, C, D, E}. Show one bootstrap sample, then bag three trees that predict 14, 16, 15 °Brix and vote sweet, sour, sweet.',
  steps: ['Draw five times with replacement, for example B, D, B, A, E.', 'The sample has five entries but four distinct mangoes; C is left out.', 'For regression the bagged prediction is (14 + 16 + 15)/3 = 15.', 'For classification two of three votes say sweet.'],
  ans: 'The bagged regressor predicts 15 °Brix; the bagged classifier says sweet.',
  wrong: 'Bootstrap samples come from D, not P; they are correlated, so variance does not reach zero.',
  sum: ['Bagging resamples D with replacement and averages.', 'It reduces variance and trains in parallel.'],
  sticker: 'Draw one basket of five lettered mangoes with arrows to three resampled baskets, one containing B twice.'
},
51503: {
  t: 'Each bag leaves out about 1/e of the data', src: 'CS 4780 L18',
  for: 'This computes how much of the training set a bootstrap sample misses; those points test the model for free.',
  idea: [
    'In one draw a given point is missed with probability 1 − 1/n. A bootstrap sample makes n independent draws, so the point is left out with the n-th power of that probability.',
    'As n grows this converges to **1/e**, about 0.37. Each bag misses about 37 % of the points and holds about 63 % of the **distinct** points; the rest of its entries are repeats. The missed points are **out of bag** for that model.'
  ],
  box: 'P\\big[(\\mathbf x_i,y_i)\\notin D_k\\big]=\\Big(1-\\frac1n\\Big)^{n}\\ \\xrightarrow{\\ n\\to\\infty\\ }\\ \\frac1e\\approx0.368',
  syms: [['(\\mathbf x_i,y_i)', 'a fixed training pair'], ['D_k', 'one bootstrap sample'], ['n', 'the size of the training set and of each sample'], ['e', 'Euler\'s number, about 2.718']],
  ex: 'Compute the left-out probability for n = 5, 10 and 100, and the expected number of distinct points in a bag of five.',
  steps: ['For n = 5: 0.8⁵ = 0.328.', 'For n = 10: 0.9¹⁰ ≈ 0.349.', 'For n = 100: 0.99¹⁰⁰ ≈ 0.366, close to 1/e ≈ 0.368.', 'For n = 5, each point is in the bag with probability 0.672, so 5 × 0.672 ≈ 3.36 distinct points.'],
  ans: 'About 33 %, 35 % and 37 % are left out; a bag of five holds about 3.4 distinct points.',
  wrong: '37 % is the fraction left out and 63 % the fraction of distinct points in the bag; do not swap them.',
  sum: ['A bootstrap sample misses about 1/e ≈ 37 % of the points.', 'Those points are unseen by that model.'],
  sticker: 'Draw the curve (1 − 1/n)ⁿ against n rising towards a dashed horizontal line at 0.368.'
},
51504: {
  t: 'Out-of-bag error', src: 'CS 4780 L18',
  for: 'The out-of-bag error estimates the test error of a bagged model without setting any data aside.',
  idea: [
    'For training point i, let Sᵢ be the set of bags that do not contain it. The **out-of-bag prediction** for point i averages only the models trained on those bags, so no voter has seen the point.',
    'The **out-of-bag error** averages the loss of these predictions over all n points. It uses every point, needs no validation set, and is used to tune the number of trees and of features per split in random forests.'
  ],
  box: '\\epsilon_{OOB}=\\frac1n\\sum_{i=1}^{n}\\ell\\big(\\tilde h_i(\\mathbf x_i),y_i\\big),\\qquad \\tilde h_i(\\mathbf x)=\\frac{1}{|S_i|}\\sum_{k\\in S_i}h_k(\\mathbf x)',
  syms: [['\\epsilon_{OOB}', 'the out-of-bag error'], ['n', 'the number of training points'], ['\\ell', 'the loss function'], ['\\tilde h_i', 'the out-of-bag predictor for point i'], ['S_i', 'the bags that do not contain point i'], ['h_k', 'the model trained on bag k']],
  ex: 'Mangoes 1, 2, 3 have labels +1, +1, −1. Bags: {1, 1, 2}, {2, 3, 3}, {1, 3, 3}, {1, 2, 2}. h₂ says +1 on mango 1, h₃ says −1 on mango 2, h₁ and h₄ say −1 on mango 3. Compute the 0/1 OOB error.',
  steps: ['Mango 1 is missing only from bag 2, so it gets +1: correct.', 'Mango 2 is missing only from bag 3, so it gets −1: wrong.', 'Mango 3 is missing from bags 1 and 4, which both say −1: correct.'],
  ans: 'ε_OOB = 1/3.',
  wrong: 'Averaging all models on a training point is not OOB; models that saw it make the estimate optimistic.',
  sum: ['Each point is judged only by models that never saw it.', 'The OOB error is a free estimate of test error.'],
  sticker: 'Draw a 3 × 4 grid of mangoes against bags, ticks where a mango is in a bag, empty cells circled.'
},
51505: {
  t: 'Random forests', src: 'CS 4780 L18',
  for: 'A random forest is bagging of deep trees with extra randomness, and one of the strongest off-the-shelf learners.',
  idea: [
    'Draw m bootstrap samples. On each, grow a **full-depth** tree, but at every split consider only k randomly chosen features out of d; a good default is k = √d. Average the m trees.',
    'Plain bagging gives **correlated** trees, because one strong feature tends to sit at every root, and averaging correlated models removes less variance. Random feature subsets **decorrelate** the trees. There are only two hyperparameters, m and k, and the method is insensitive to both. It needs no feature scaling.'
  ],
  box: 'h(\\mathbf x)=\\frac1m\\sum_{j=1}^{m}h_j(\\mathbf x),\\qquad h_j=\\text{full-depth tree on }D_j,\\ \\ k=\\sqrt d\\ \\text{features per split}',
  syms: [['h(\\mathbf x)', 'the forest prediction'], ['m', 'the number of trees'], ['h_j', 'the j-th tree'], ['D_j', 'the j-th bootstrap sample'], ['k', 'the number of features considered at each split'], ['d', 'the total number of features']],
  ex: 'Mangoes have d = 16 features, and colour is by far the most informative. With k = √d, how often can a root split use colour?',
  steps: ['k = √16 = 4 features are sampled per split.', 'Colour is among them with probability 4/16 = 0.25.', 'So about 75 % of the trees cannot start with colour.', 'Those trees begin with other features and make different errors.'],
  ans: 'Only a quarter of the trees start with colour, so they are far less correlated than in plain bagging.',
  wrong: 'Features are resampled at every split, not once per tree, and the trees are not pruned.',
  sum: ['A random forest is bagging plus random features per split.', 'Decorrelated trees make averaging more effective.'],
  sticker: 'Draw three small trees with different root features, colour circled in only one.'
},

/* ---------- Topic 16 · Boosting: AdaBoost and gradient boosting ---------- */
51601: {
  t: 'Boosting: weak learners make a strong one', src: 'CS 4780 L19',
  for: 'Boosting reduces bias by adding simple models one at a time, whereas bagging reduces variance.',
  idea: [
    'Kearns and Valiant asked whether **weak learners**, slightly better than chance, can be combined into a **strong learner**. Schapire showed they can. The ensemble is an **additive model**, a weighted sum of T weak learners built **sequentially**, each trained to fix what the current ensemble still gets wrong.',
    'Typical weak learners are **stumps** or other shallow trees: crude and high-bias, yet their sum can trace a complex boundary.'
  ],
  box: 'H_T(\\mathbf x)=\\sum_{t=1}^{T}\\alpha_t\\,h_t(\\mathbf x)',
  syms: [['H_T', 'the ensemble after T rounds'], ['T', 'the number of rounds'], ['\\alpha_t', 'the weight of the t-th weak learner'], ['h_t', 'the t-th weak learner, with output ±1']],
  ex: 'Mangoes at colour 1 to 5 are sweet, sweet, sour, sour, sweet. Stump h₁ says sweet below 2.5, h₂ says sweet above 4.5, and h₃ always says sweet. Combine them with weights 1, 1, 0.5.',
  steps: ['Alone, h₁ makes 1 error and h₂ and h₃ make 2 each.', 'At colour 1 and 2: 1 − 1 + 0.5 = 0.5, so sweet.', 'At colour 3 and 4: −1 − 1 + 0.5 = −1.5, so sour.', 'At colour 5: −1 + 1 + 0.5 = 0.5, so sweet.'],
  ans: 'The ensemble makes no errors, and its two sweet intervals are beyond any single stump.',
  wrong: 'Boosting targets bias, bagging targets variance; boosting deep trees can overfit.',
  sum: ['Boosting adds weak learners sequentially into a weighted sum.', 'High-bias pieces give a low-bias ensemble.'],
  sticker: 'Draw the colour line 1 to 5 with three stump cuts above it and the sweet–sour–sweet bands below.'
},
51602: {
  t: 'Boosting as gradient descent in function space', src: 'CS 4780 L19',
  for: 'This view derives every boosting algorithm from one recipe: any differentiable loss, any weak learner.',
  idea: [
    'We minimise the loss over functions H by adding one weak learner per step. A first-order Taylor expansion shows that adding αh changes the loss by about α times the sum of rᵢh(𝐱ᵢ), where rᵢ is the derivative of the loss with respect to the **prediction** H(𝐱ᵢ).',
    'So the next weak learner minimises that sum over the class ℍ. If the minimum is not negative, nothing decreases the loss and we stop. Squared loss gives **GBRT**; the exponential loss gives **AdaBoost**.'
  ],
  box: 'h_{t+1}=\\operatorname*{argmin}_{h\\in\\mathbb H}\\ \\sum_{i=1}^{n}r_i\\,h(\\mathbf x_i),\\qquad r_i=\\frac{\\partial\\ell}{\\partial H(\\mathbf x_i)}',
  syms: [['h_{t+1}', 'the next weak learner'], ['\\mathbb H', 'the class of weak learners'], ['r_i', 'the gradient of the loss at point i'], ['\\ell', 'the training loss'], ['H(\\mathbf x_i)', 'the current ensemble prediction at point i']],
  ex: 'Squared loss ½(H − y)², labels y = (2, −1, 3), current H = 0. Choose between h_a = (1, −1, 1) and h_b = (1, 1, 1), then step with α = 0.5.',
  steps: ['The gradients are rᵢ = H − yᵢ = (−2, 1, −3).', 'For h_a the sum is −2 − 1 − 3 = −6; for h_b it is −2 + 1 − 3 = −4.', 'The smaller value wins, so we add h_a.', 'H becomes (0.5, −0.5, 0.5), and the loss falls from 7 to ½(2.25 + 0.25 + 6.25) = 4.375.'],
  ans: 'h_a is chosen and the loss drops from 7 to 4.375.',
  wrong: 'The gradient is with respect to the predictions H(𝐱ᵢ), not any parameter vector.',
  sum: ['Boosting is gradient descent whose steps are weak learners.', 'The chosen learner is the one most aligned with −r.'],
  sticker: 'Draw the three arrows of −r = (2, −1, 3) beside the three arrows of h_a = (1, −1, 1), pointing the same ways.'
},
51603: {
  t: 'Gradient boosted regression trees', src: 'CS 4780 L19',
  for: 'GBRT is functional gradient descent with squared loss and small regression trees, and is very strong on tabular data.',
  idea: [
    'With squared loss the gradient at point i is rᵢ = H(𝐱ᵢ) − yᵢ. If the sum of h(𝐱ᵢ)² is held fixed, minimising the sum of rᵢh(𝐱ᵢ) is the same as fitting h by least squares to the **residuals** tᵢ, the negative gradients.',
    'Each round fits a **CART** tree of depth 3 to 6 to the residuals and adds a small multiple α, such as 0.1, of it to the ensemble.'
  ],
  box: 'h=\\operatorname*{argmin}_{h\\in\\mathbb H}\\sum_{i=1}^{n}\\big(h(\\mathbf x_i)-t_i\\big)^2,\\quad t_i=y_i-H(\\mathbf x_i),\\qquad H\\leftarrow H+\\alpha h',
  syms: [['h', 'the new regression tree'], ['\\mathbb H', 'trees of limited depth'], ['t_i', 'the residual of point i'], ['y_i', 'the label of point i'], ['H', 'the current ensemble'], ['\\alpha', 'the step size']],
  ex: 'Colour 1, 2, 3, 4 with sweetness 3, 5, 9, 11 °Brix. Start from the constant 7, fit one stump to the residuals, and step with α = 0.1.',
  steps: ['The residuals are (−4, −2, 2, 4) and the loss is ½(16 + 4 + 4 + 16) = 20.', 'The best stump splits at 2.5 and predicts −3 and +3.', 'H becomes (6.7, 6.7, 7.3, 7.3).', 'The new residuals are (−3.7, −1.7, 1.7, 3.7), so the loss is 16.58.'],
  ans: 'One round lowers the loss from 20 to 16.58.',
  wrong: 'Trees are fitted to the residuals, not to the original labels.',
  sum: ['GBRT fits small trees to residuals and adds a little of each.', 'For squared loss the negative gradient is the residual.'],
  sticker: 'Draw the four points, the flat line at 7, and vertical residual bars from each point to the line.'
},
51604: {
  t: 'AdaBoost: exponential loss and weighted error', src: 'CS 4780 L19',
  for: 'AdaBoost is boosting for ±1 labels with the exponential loss; its functional gradient becomes a re-weighted data set.',
  idea: [
    'The **exponential loss** sums exp(−yᵢH(𝐱ᵢ)) over the points, and its gradient is rᵢ = −yᵢ times that term. The **weights** wᵢ are these terms divided by their sum Z, so they sum to 1.',
    'Since yᵢh(𝐱ᵢ) is +1 when h is right and −1 when it is wrong, minimising the sum of rᵢh(𝐱ᵢ) means minimising the **weighted error** ε, the total weight of the misclassified points. AdaBoost needs ε < ½, otherwise it stops.'
  ],
  box: 'w_i=\\frac{e^{-y_iH(\\mathbf x_i)}}{Z},\\quad Z=\\sum_{j=1}^{n}e^{-y_jH(\\mathbf x_j)},\\qquad \\epsilon=\\sum_{i:\\,h(\\mathbf x_i)\\ne y_i}w_i',
  syms: [['w_i', 'the weight of point i'], ['y_i', 'the label of point i, in {−1, +1}'], ['H(\\mathbf x_i)', 'the current ensemble score at point i'], ['Z', 'the normaliser that makes the weights sum to 1'], ['\\epsilon', 'the weighted error of the weak learner h']],
  ex: 'Five points have margins yᵢH(𝐱ᵢ) = (1, 1, 0, −1, 0). Learner A is wrong on points 3 and 4; learner B is wrong on points 1, 2 and 5. Which is chosen?',
  steps: ['The terms are (0.368, 0.368, 1, 2.718, 1), so Z ≈ 5.454.', 'The weights are about (0.067, 0.067, 0.183, 0.498, 0.183).', 'Learner A has ε = 0.183 + 0.498 ≈ 0.682.', 'Learner B has ε = 0.067 + 0.067 + 0.183 ≈ 0.318.'],
  ans: 'B is chosen. A makes fewer mistakes but misses the heavy point 4, so it is worse than chance.',
  wrong: 'Confident mistakes get exponentially large weights, so AdaBoost is very sensitive to label noise.',
  sum: ['AdaBoost re-weights points by exp(−yᵢH(𝐱ᵢ)).', 'The weak learner minimises weighted error, which must stay below ½.'],
  sticker: 'Draw five dots sized by their weights, the dot of point 4 by far the largest.'
},
51605: {
  t: 'AdaBoost: step size and re-weighting', src: 'CS 4780 L19',
  for: 'For the exponential loss the line search has a closed form, so AdaBoost has no step-size hyperparameter.',
  idea: [
    'Given h with weighted error ε, the best step α is half the log-odds of h being right. A learner at ε = ½ gets no vote.',
    'Each weight is multiplied by exp(−α) if h is right and exp(α) if wrong, then divided by the **normaliser** 2√(ε(1 − ε)). Afterwards the correct points share weight ½ and the wrong points share ½. So h has weighted error exactly ½, and the next learner must differ from it.'
  ],
  box: '\\alpha=\\frac12\\ln\\frac{1-\\epsilon}{\\epsilon},\\qquad w_i\\leftarrow w_i\\,\\frac{e^{-\\alpha\\,y_ih(\\mathbf x_i)}}{2\\sqrt{\\epsilon(1-\\epsilon)}}',
  syms: [['\\alpha', 'the vote of the new weak learner'], ['\\epsilon', 'its weighted error'], ['w_i', 'the weight of point i'], ['y_ih(\\mathbf x_i)', '+1 if h is right on point i, −1 if wrong']],
  ex: 'One round on 5 points with weights 0.2. The stump is wrong on one point. Compute α and the new weights.',
  steps: ['ε = 0.2, so α = ½ ln(0.8/0.2) = ln 2 ≈ 0.693.', 'The normaliser is 2√(0.2 · 0.8) = 0.8.', 'Each correct point becomes 0.2 · ½ / 0.8 = 0.125.', 'The wrong point becomes 0.2 · 2 / 0.8 = 0.5.', 'Check: 4 · 0.125 + 0.5 = 1.'],
  ans: 'α = ln 2; the correct points weigh 0.125 each and the wrong one 0.5.',
  wrong: 'The normaliser is 2√(ε(1 − ε)), not ε(1 − ε); otherwise the weights do not sum to 1.',
  sum: ['α is half the log-odds of the learner being right.', 'Re-weighting leaves the last learner at error ½.'],
  sticker: 'Draw a level balance with four 0.125 weights on one pan and one 0.5 weight on the other.'
},
51606: {
  t: 'AdaBoost drives training error to zero', src: 'CS 4780 L19',
  for: 'This theorem says how fast AdaBoost fits the training set when every weak learner beats chance by a fixed edge.',
  idea: [
    'Each round multiplies the exponential loss by 2√(εₜ(1 − εₜ)). If every εₜ is at most ½ − c with c > 0, each factor is at most √(1 − 4c²), so the loss falls **exponentially** in T.',
    'The number of training mistakes is at most the exponential loss, because each mistake contributes at least 1. It is a whole number, so once the bound drops below 1 the training error is **zero**, after O(log n) rounds. Test error often keeps improving afterwards.'
  ],
  box: '\\ell(H_T)=n\\prod_{t=1}^{T}2\\sqrt{\\epsilon_t(1-\\epsilon_t)}\\ \\le\\ n\\,(1-4c^2)^{T/2}',
  syms: [['\\ell(H_T)', 'the exponential loss after T rounds'], ['n', 'the number of training points'], ['\\epsilon_t', 'the weighted error in round t'], ['c', 'the guaranteed edge over chance'], ['T', 'the number of rounds']],
  ex: 'n = 100 and every weak learner has εₜ = 0.4. After how many rounds is the training error guaranteed to be zero?',
  steps: ['c = 0.1, so 1 − 4c² = 0.96 and each factor is √0.96 ≈ 0.980.', 'We need 100 · 0.96^(T/2) < 1.', 'Taking logs, T/2 > ln 100 / (−ln 0.96) ≈ 4.605 / 0.0408 ≈ 112.8.', 'So T/2 must be at least 113.'],
  ans: 'After T = 226 rounds no training point is misclassified.',
  wrong: 'Zero training error is about the training set only; AdaBoost can still overfit noisy labels.',
  sum: ['A fixed edge over chance shrinks the loss geometrically.', 'Training error reaches zero after O(log n) rounds.'],
  sticker: 'Draw the decaying curve 100 · 0.96^(T/2) on a log axis crossing a dashed line at 1 near T = 226.'
},

/* ---------- Topic 17 · Neural networks, CNNs and transformers ---------- */
51701: {
  t: 'Multi-layer perceptrons and ReLU', src: 'CS 4780 L20',
  for: 'A neural network learns the feature map φ instead of fixing it, fitting features and classifier together.',
  idea: [
    'A **multi-layer perceptron** (MLP) applies the weight matrix W₁ and bias 𝐛₁ to the input, passes the result elementwise through a **transition function** σ, and applies a second linear layer. Deep networks repeat this L times.',
    'The standard σ is the **ReLU**, the maximum of z and 0, which makes the network piecewise linear. Without σ the layers collapse into one linear map. By **universal approximation**, one wide enough hidden layer approximates any continuous function on a compact set. Training is non-convex but works with SGD.'
  ],
  box: 'h(\\mathbf x)=W_2\\,\\sigma(W_1\\mathbf x+\\mathbf b_1)+\\mathbf b_2,\\qquad \\sigma(z)=\\max(z,0)',
  syms: [['h(\\mathbf x)', 'the network output'], ['\\mathbf x', 'the input vector'], ['W_1,\\,\\mathbf b_1', 'the weights and bias of the hidden layer'], ['W_2,\\,\\mathbf b_2', 'the weights and bias of the output layer'], ['\\sigma', 'the ReLU transition function']],
  ex: 'x₁ = 1 if a sentence contains “not”, x₂ = 1 if it contains “good”. “good” and “not bad” are positive, “bad” and “not good” negative: XOR. Hidden units ReLU(x₁ + x₂) and ReLU(x₁ + x₂ − 1), output weights 1 and −2, positive if h > 0.5.',
  steps: ['“bad” (0, 0): hidden 0 and 0, h = 0, negative.', '“good” (0, 1): hidden 1 and 0, h = 1, positive.', '“not bad” (1, 0): likewise h = 1, positive.', '“not good” (1, 1): hidden 2 and 1, h = 2 − 2 = 0, negative.'],
  ans: 'All four are correct, which no linear classifier on (x₁, x₂) achieves.',
  wrong: 'Linear layers without a non-linearity collapse into one linear map.',
  sum: ['An MLP learns its features in a non-linear hidden layer.', 'ReLU makes it piecewise linear.'],
  sticker: 'Draw a 2-2-1 network with inputs “not” and “good”, two ReLU units, and output edges labelled 1 and −2.'
},
51702: {
  t: 'Backpropagation and SGD', src: 'CS 4780 L20',
  for: 'Backpropagation computes all gradients of a network in about twice the cost of a forward pass; SGD uses them on mini-batches.',
  idea: [
    'The **forward pass** computes pre-activations 𝐚ₗ by applying Wₗ to the previous output 𝐳ₗ₋₁, and outputs 𝐳ₗ by applying σ, starting from 𝐳₀ = 𝐱. The **backward pass** starts from the derivative of the loss with respect to the last pre-activation and pushes it back by the **chain rule**.',
    'The gradient for Wₗ is the outer product of δₗ and 𝐳ₗ₋₁. **SGD** then steps along the average gradient of a random mini-batch.'
  ],
  box: '\\boldsymbol\\delta_\\ell=\\sigma\'(\\mathbf a_\\ell)\\circ W_{\\ell+1}^\\top\\boldsymbol\\delta_{\\ell+1},\\qquad \\frac{\\partial\\ell}{\\partial W_\\ell}=\\boldsymbol\\delta_\\ell\\,\\mathbf z_{\\ell-1}^\\top',
  syms: [['\\boldsymbol\\delta_\\ell', 'the gradient of the loss with respect to a_ℓ'], ['\\sigma\'(\\mathbf a_\\ell)', 'the derivative of the transition function at layer ℓ'], ['\\circ', 'the elementwise product'], ['W_\\ell', 'the weight matrix of layer ℓ'], ['\\mathbf z_{\\ell-1}', 'the output of the previous layer'], ['\\ell', 'the loss']],
  ex: 'The sentence “great” is encoded as x = 1 with target y = 1. A scalar network has a₁ = w₁x, z₁ = ReLU(a₁), a₂ = w₂z₁, loss ½(a₂ − y)², w₁ = 0.5, w₂ = 1. Do one step with s = 0.1.',
  steps: ['Forward: a₁ = z₁ = a₂ = 0.5, loss 0.125.', 'δ₂ = a₂ − y = −0.5, so the w₂ gradient is δ₂z₁ = −0.25.', 'The ReLU slope is 1, so δ₁ = w₂δ₂ = −0.5, which is also the w₁ gradient.', 'Then w₂ = 1.025, w₁ = 0.55, and the new output is about 0.564.'],
  ans: 'w₁ = 0.55, w₂ = 1.025; the loss falls from 0.125 to 0.095.',
  wrong: 'SGD finds a local minimum of a non-convex loss; different initialisations give different networks.',
  sum: ['Backprop is the chain rule organised layer by layer.', 'SGD updates weights on random mini-batches.'],
  sticker: 'Draw the chain x → a₁ → z₁ → a₂ → loss with forward arrows above and backward δ arrows below.'
},
51703: {
  t: 'Convolutional networks: weight sharing', src: 'CS 4780 L21',
  for: 'Convolutions exploit locality and repetition in images and sequences with far fewer weights than dense layers.',
  idea: [
    'A **convolutional layer** slides a small **filter**, for example 3 × 3 on an image, over every position and applies the same weighted sum and σ at each. This **weight sharing** detects a pattern wherever it appears. On a sentence the filter slides along one row of tokens.',
    'Many filters give many **feature maps**, and deeper layers combine them into larger patterns. Convolution is **translation equivariant**: shifting the input shifts the output.'
  ],
  box: 'z_{ij}=\\sigma\\Big(\\sum_{a,b}w_{ab}\\,x_{i+a,\\,j+b}+b\\Big)',
  syms: [['z_{ij}', 'the output of the feature map at position (i, j)'], ['\\sigma', 'the transition function'], ['w_{ab}', 'the filter weight at offset (a, b)'], ['x_{i+a,j+b}', 'the input at the shifted position'], ['b', 'the shared bias']],
  ex: 'The tokens of “the food was great today” have polarity scores (0, 0, 0, 3, 0). Apply the filter (−1, 2, −1) with bias 0 and ReLU, then move “great” to position 2.',
  steps: ['The filter fits centred on tokens 2, 3 and 4.', 'On token 2: 0. On token 3: −3, so ReLU gives 0.', 'On token 4: 0 + 6 − 0 = 6.', 'For (0, 3, 0, 0, 0) the outputs are (6, 0, 0).'],
  ans: 'The map (0, 0, 6) becomes (6, 0, 0): the peak moves with the word. The filter has 3 weights; a dense 5-to-3 layer needs 15.',
  wrong: 'Convolution is equivariant, not invariant; invariance comes from pooling.',
  sum: ['One small filter is shared across all positions.', 'Its output shifts when the input shifts.'],
  sticker: 'Draw five token boxes with a three-box window sliding along them, highlighted above “great”.'
},
51704: {
  t: 'Pooling, batch normalisation, residual connections', src: 'CS 4780 L21',
  for: 'These three building blocks make deep networks smaller, more stable and trainable at great depth.',
  idea: [
    '**Max pooling** replaces each small window by its maximum, shrinking the map and adding local translation invariance.',
    '**Batch normalisation** normalises each unit to zero mean and unit variance over the mini-batch, then rescales with learned γ and β.',
    'A **residual connection** adds a layer\'s output f(𝐱) to its input 𝐱. The layer learns only a correction, and gradients flow through the identity path, so very deep networks train.'
  ],
  box: '\\hat x=\\frac{x-\\mu_B}{\\sqrt{\\sigma_B^2+\\varepsilon}},\\qquad y=\\gamma\\,\\hat x+\\beta',
  syms: [['x', 'one unit\'s activation on one example'], ['\\mu_B', 'the mean of that unit over the mini-batch'], ['\\sigma_B^2', 'the variance of that unit over the mini-batch'], ['\\varepsilon', 'a small constant for numerical stability'], ['\\gamma,\\,\\beta', 'the learned scale and shift'], ['y', 'the normalised output']],
  ex: 'One hidden unit gives 2, 4, 6, 8 on a mini-batch of four sentences. With γ = 2, β = 1 and ε negligible, compute the outputs.',
  steps: ['The batch mean is 5.', 'The variance is (9 + 1 + 1 + 9)/4 = 5, so the standard deviation is about 2.236.', 'The normalised values are about (−1.342, −0.447, 0.447, 1.342).', 'Scaling by 2 and adding 1 gives (−1.683, 0.106, 1.894, 3.683).'],
  ans: 'The outputs are about −1.68, 0.11, 1.89 and 3.68, with mean β = 1.',
  wrong: 'Batch norm uses mini-batch statistics in training but running averages at test time.',
  sum: ['Pooling shrinks maps, batch norm stabilises them, residuals add depth.', 'Batch statistics are for training only.'],
  sticker: 'Draw a block f with an arrow skipping around it and a plus sign where the two paths join.'
},
51705: {
  t: 'Tokens and positional embeddings', src: 'CS 4780 L22',
  for: 'This page describes how a transformer turns its input into vectors, and how word order gets in.',
  idea: [
    'The input, text or image patches, is split into **tokens**. Each token is mapped by a lookup table to a learned **embedding** 𝐞ᵢ in ℝᵈ, and a **positional embedding** 𝐩ᵢ for its position is added.',
    'The rest of the transformer treats its input as a set: self-attention is **permutation equivariant**, so reordering the tokens only reorders the outputs. Word order therefore enters only through the positional embeddings.'
  ],
  box: '\\mathbf z_i=\\mathbf e_i+\\mathbf p_i,\\qquad \\mathbf e_i,\\ \\mathbf p_i\\in\\mathbb R^d',
  syms: [['\\mathbf z_i', 'the input vector of token i'], ['\\mathbf e_i', 'the learned embedding of the token at position i'], ['\\mathbf p_i', 'the positional embedding of position i'], ['d', 'the embedding dimension']],
  ex: 'With d = 2, “dogs” is (1, 0), “chase” (0, 1), “cats” (1, 1), and 𝐩₁ = (0, 0), 𝐩₂ = (0.5, 0), 𝐩₃ = (0, 0.5). Compare “dogs chase cats” with “cats chase dogs”.',
  steps: ['Without positions both sentences give the set {(1, 0), (0, 1), (1, 1)}.', 'With positions, “dogs chase cats” gives (1, 0), (0.5, 1), (1, 1.5).', '“cats chase dogs” gives (1, 1), (0.5, 1), (1, 0.5).', 'The first and third vectors now differ.'],
  ans: 'Without 𝐩ᵢ the two sentences look identical to the transformer; with it they do not.',
  wrong: 'Without positional embeddings a transformer sees only a bag of words.',
  sum: ['Each token becomes a learned vector plus a position vector.', 'Order enters only through 𝐩ᵢ.'],
  sticker: 'Draw the three token boxes “dogs”, “chase”, “cats”, each with an embedding arrow and a short position arrow added head to tail.'
},
51706: {
  t: 'Self-attention', src: 'CS 4780 L22',
  for: 'Self-attention lets every token update itself with information from every other token, weighted by content.',
  idea: [
    'Learned matrices Q, K and V map each token vector 𝐳ᵢ to a **query** 𝐪ᵢ, a **key** 𝐤ᵢ and a **value** 𝐯ᵢ. The score of token j for token i is 𝐪ᵢᵀ𝐤ⱼ divided by √d, and a **softmax over j** turns the scores into weights uᵢⱼ summing to 1.',
    'Token i becomes the weighted sum of the values plus its own vector, a **skip connection**. All pairs are compared, so the cost is O(n²) in the sequence length. **Multi-head attention** runs several such maps in parallel.'
  ],
  box: 'u_{ij}=\\frac{e^{\\mathbf q_i^\\top\\mathbf k_j/\\sqrt d}}{\\sum_{j\'}e^{\\mathbf q_i^\\top\\mathbf k_{j\'}/\\sqrt d}},\\qquad \\mathbf z_i\\leftarrow\\sum_j u_{ij}\\,\\mathbf v_j+\\mathbf z_i',
  syms: [['u_{ij}', 'the attention weight of token i on token j'], ['\\mathbf q_i', 'the query of token i'], ['\\mathbf k_j', 'the key of token j'], ['\\mathbf v_j', 'the value of token j'], ['d', 'the dimension of queries and keys'], ['\\mathbf z_i', 'the vector of token i']],
  ex: '“cats chase mice” has vectors (1, 0), (0, 1), (1, 1), with d = 2 and Q, K, V equal to the identity. Update “mice”.',
  steps: ['The query of “mice” is (1, 1); its inner products with the keys are 1, 1, 2.', 'Dividing by √2 gives 0.707, 0.707, 1.414.', 'The exponentials are 2.028, 2.028, 4.113, with sum 8.169.', 'So the weights are about 0.248, 0.248, 0.503.', 'The weighted values sum to about (0.752, 0.752); adding the skip gives (1.752, 1.752).'],
  ans: '“mice” attends half to itself and a quarter to each other word, and becomes (1.752, 1.752).',
  wrong: 'The softmax runs over the keys j for each query i, so each row of u sums to 1, not each column.',
  sum: ['Each token mixes in the others, weighted by query–key similarity.', 'The skip connection keeps its own vector.'],
  sticker: 'Draw three token boxes with arrows from “cats” and “chase” into “mice” and the thickest arrow a self-loop on “mice”.'
},
51707: {
  t: 'Transformer layers and language models', src: 'CS 4780 L22',
  for: 'Stacked transformer layers trained to predict the next token form a language model; sampling from it generates text.',
  idea: [
    'A **transformer layer** adds self-attention of the layer-normalised tokens, then adds a small per-token MLP, the **feed-forward network**, of the layer-normalised result. L such layers are stacked.',
    'A **language model** maps the last token\'s final vector through a linear layer and a softmax to next-token probabilities. It is trained with cross-entropy on raw text under a **causal mask**, so tokens see only earlier tokens. **Top-p sampling** draws from the smallest set of tokens whose probabilities sum to at least p.'
  ],
  box: '\\Pr(t_{n+1}\\mid t_1,\\ldots,t_n)=\\operatorname{softmax}\\big(W\\mathbf z_n\\big)',
  syms: [['t_1,\\ldots,t_n', 'the tokens seen so far'], ['t_{n+1}', 'the next token'], ['\\mathbf z_n', 'the final vector of the last token'], ['W', 'the output matrix, one row per vocabulary token']],
  ex: 'After “the cat sat on the”, the logits for mat, sofa, floor, moon are 2.0, 1.2, 0.5, 0.1. Compute the probabilities and the top-p set for p = 0.75.',
  steps: ['The exponentials are 7.389, 3.320, 1.649, 1.105, with sum 13.463.', 'The probabilities are about 0.549, 0.247, 0.122, 0.082.', 'The running sums are 0.549, 0.795, …; the first to reach 0.75 is 0.795.', 'So the set is {mat, sofa}, renormalised to 0.690 and 0.310.'],
  ans: 'Top-p samples “mat” with probability 0.69 and “sofa” with 0.31, and never “moon”.',
  wrong: 'Top-p keeps the smallest set with total probability at least p, not the top p fraction of the vocabulary.',
  sum: ['A language model is stacked transformer layers and a next-token softmax.', 'Top-p sampling cuts off the unlikely tail.'],
  sticker: 'Draw four probability bars for mat, sofa, floor, moon with a dashed cut after sofa.'
}
});
