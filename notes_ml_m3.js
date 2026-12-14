/* ML notebook notes rewritten from the Manim lectures, group 3 (overrides notes_ml_a/b/c by card id).
   Topics 07 (GD, Adagrad, Newton), 08 (OLS and ridge), 09 (SVM). Every worked example uses the lecture's own numbers. */
window.NOTES_ML = Object.assign(window.NOTES_ML || {}, {

/* ---------- Topic 7 · Gradient descent, Adagrad and Newton ---------- */
50701: {
  t: 'Taylor approximation of the loss', src: 'CS 4780 L7 · video T07 part 1, 0:00',
  for: 'The log-loss has no closed-form minimiser, so we must walk to it. Every method in this topic steps on a simple local copy of the loss.',
  idea: [
    'All methods share one **hill-climbing template**: 𝐰ᵗ⁺¹ = 𝐰ᵗ + 𝐬ᵗ, repeated until ‖𝐰ᵗ⁺¹ − 𝐰ᵗ‖ < ε. They differ only in how they pick the step 𝐬: **gradient descent** uses the slope, **Newton** the slope and the bend, **Adagrad** a slope rescaled per feature.',
    'Restrict the loss to the line φ(t) = ℓ(𝐰 + t𝐬). The chain rule gives φ′(0) = gᵀ𝐬 and φ″(0) = 𝐬ᵀH𝐬, and the 1-D Taylor formula at t = 1 gives the box. Two terms make the **first-order** model (a line), three the **second-order** model (a bowl). The **Hessian** H is a symmetric d × d matrix; storing it costs d² numbers and inverting it O(d³). For a quadratic such as the running bowl w₁² + 10w₂² the second-order model is exact.'
  ],
  box: '\\ell(\\mathbf w+\\mathbf s)\\approx\\ell(\\mathbf w)+g(\\mathbf w)^\\top\\mathbf s+\\tfrac12\\,\\mathbf s^\\top H(\\mathbf w)\\,\\mathbf s',
  syms: [['\\ell(\\mathbf w)', 'the loss at the current weights'], ['\\mathbf s', 'the step being considered'], ['g(\\mathbf w)', 'the gradient ∇ℓ(w), a vector of d numbers'], ['H(\\mathbf w)', 'the Hessian ∇²ℓ(w), symmetric d × d']],
  ex: 'One sweet mango with feature x = 1 has loss ℓ(w) = log(1 + e⁻ʷ). At w = 0 compare both models with the truth for the steps s = 1 and s = 4.',
  steps: ['At w = 0: ℓ = ln 2 = 0.693, g = −σ(0) = −½, H = σ(0)(1 − σ(0)) = ¼.', 's = 1: true ℓ(1) = 0.313; first order 0.693 − 0.5 = 0.193; second order 0.193 + 0.125 = 0.318.', 's = 4: true ℓ(4) = 0.018; first order 0.693 − 2 = −1.307; second order −1.307 + 2 = 0.693.'],
  ans: 'Small step: errors 0.12 and 0.005. Large step: the line predicts an impossible negative loss.',
  wrong: 'The models are local promises: a step that leaves the region where they hold can increase the loss (s = 4 was promised −1.31).',
  sum: ['Near 𝐰 the loss looks like a line (gᵀ𝐬) or a bowl (+ ½𝐬ᵀH𝐬).', 'Optimisers step on that copy, so the step must stay small.'],
  sticker: 'Draw the one-mango log-loss with its tangent line and touching parabola at w = 0, both peeling away from the curve further out.'
},
50702: {
  t: 'Gradient descent', src: 'CS 4780 L7 · video T07 part 2, 2:13',
  for: 'Gradient descent is the basic optimiser for every differentiable loss in the course, from logistic regression to neural networks.',
  idea: [
    'Choose 𝐬 = −αg(𝐰) with a small **step size** α > 0. In the first-order model the loss changes by −αgᵀg = −α‖g‖², which is negative unless g = 𝟎. By **Cauchy–Schwarz**, gᵀ𝐮 ≥ −‖g‖ for every unit direction 𝐮, with equality only for 𝐮 = −g/‖g‖, so −g is the **steepest descent** direction.',
    'Stopping when α‖g‖ < ε means stopping when the gradient is tiny. For a **convex** loss the tangent plane lies below the loss, so g = 𝟎 is a **global minimum**. For logistic regression the update is 𝐰 ← 𝐰 + α Σ σ(−yᵢ𝐰ᵀ𝐱ᵢ) yᵢ𝐱ᵢ: a **soft Perceptron** in which every mango pulls, harder the more unsure the model is, at O(nd) per step.'
  ],
  box: '\\mathbf w^{t+1}=\\mathbf w^{t}-\\alpha\\,g(\\mathbf w^{t}),\\qquad \\ell(\\mathbf w-\\alpha g)\\approx\\ell(\\mathbf w)-\\alpha\\,g^\\top g<\\ell(\\mathbf w)',
  syms: [['\\mathbf w^{t}', 'the weights after t steps'], ['\\alpha', 'the step size (learning rate), small and positive'], ['g(\\mathbf w^{t})', 'the gradient of the loss at the current weights'], ['g^\\top g', '‖g‖², positive unless g = 0']],
  ex: 'Running bowl ℓ(𝐰) = w₁² + 10w₂², start (10, 1), α = 0.04. Do three steps.',
  steps: ['g(𝐰) = (2w₁, 20w₂), so at (10, 1): g = (20, 20) and ℓ = 110.', 'Step 1: (10, 1) − 0.04 (20, 20) = (9.2, 0.2), ℓ = 85.0.', 'Step 2: g = (18.4, 4), so 𝐰 = (8.46, 0.04), ℓ = 71.7.', 'Step 3: 𝐰 = (7.79, 0.008), ℓ = 60.6.'],
  ans: 'The steep w₂ is fixed almost at once; then the walk creeps along the flat w₁ valley, losing loss every step.',
  wrong: 'Descent holds only to first order: on the 3-mango basket from w = −1.5 (ℓ = 3.60), α = 4 rises to 4.35.',
  sum: ['Step against the gradient: 𝐰 ← 𝐰 − α g(𝐰).', '−g is always downhill; the step length can still overshoot.'],
  sticker: 'Draw the contour ellipses of w₁² + 10w₂², the −g arrows crossing the rings at right angles, and the GD path from (10, 1) to the centre.'
},
50703: {
  t: 'Choosing the learning rate', src: 'CS 4780 L7 · video T07 part 3, 4:16',
  for: 'The step size decides whether gradient descent crawls, converges or blows up. This page finds exactly where the limits are.',
  idea: [
    'On a 1-D bowl ℓ = ½hw² each step multiplies w by **1 − αh**, so wₜ = (1 − αh)ᵗw₀. It converges iff 0 < α < 2/h: α = 1/h lands in one step, between 1/h and 2/h it zig-zags but converges, α = 2/h bounces forever, beyond that it **diverges**.',
    'In d dimensions each eigen-direction of H gets its own factor 1 − αλᵢ. All must shrink, so the **largest curvature** sets the limit α < 2/λ_max, while the **smallest** sets the speed. The best constant step is α* = 2/(λ_min + λ_max), with rate (κ − 1)/(κ + 1) per step, where κ is the condition number. For any loss with curvature at most L, steps below 2/L are safe (the **descent lemma**). The schedule **αₜ = c/t** eventually drops below 2/L for any c, and Σc/t = ∞ still lets it travel any distance.'
  ],
  box: '0<\\alpha<\\frac{2}{\\lambda_{\\max}},\\qquad \\alpha^*=\\frac{2}{\\lambda_{\\min}+\\lambda_{\\max}},\\qquad \\alpha_t=\\frac{c}{t}',
  syms: [['\\alpha', 'the step size'], ['\\lambda_{\\max},\\ \\lambda_{\\min}', 'the largest and smallest curvature (eigenvalues of H)'], ['\\alpha^*', 'the best constant step size'], ['c', 'a positive constant in the decaying schedule'], ['t', 'the step counter']],
  ex: 'Running bowl w₁² + 10w₂² from (10, 1). Which α converge, which is best, and how many steps until ℓ < 10⁻⁶?',
  steps: ['H = diag(2, 20), so the factors are 1 − 2α and 1 − 20α.', 'Convergence needs |1 − 20α| < 1, so α < 2/20 = 0.1.', 'α* = 2/(2 + 20) = 1/11, rate ρ = 9/11 (κ = 10).', 'Python: α = 0.01 → 456 steps, 0.05 → 88, 0.09 → 47.', 'α = 0.10: w₂ = ±1 forever; α = 0.11: ℓ > 10⁹ by step 51.'],
  ans: 'Converges only for α < 0.1; the fastest tried, α = 0.09, sits just below the cliff.',
  wrong: 'Divergence is usually not a wrong gradient but α > 2/λ_max: at α = 0.11 every gradient is exact and the run still explodes.',
  sum: ['Limit from the steepest curvature, speed from the flattest.', 'αₜ = c/t is always eventually safe, but can be slow.'],
  sticker: 'Draw the parabola w² three times from w = 1: α = 0.1 creeping (factor 0.8), α = 0.45 landing in two hops, α = 1.1 zig-zagging outwards.'
},
50704: {
  t: 'Adagrad', src: 'CS 4780 L7 · video T07 part 4, 6:15',
  for: 'Adagrad gives every feature its own step size, which helps when one feature is common and another rare or on a different scale.',
  idea: [
    'A rare feature makes a **long narrow valley**: on w₁² + 0.01w₂² from (1, 1), GD with α = 0.9 needs 254 zig-zagging steps, Adagrad with α = 0.5 only 13 straight ones. For each feature d, **Adagrad** keeps the running sum z_d of squared gradients and divides that feature’s step by √(z_d + ε).',
    'On a separable bowl g_d = h_d e_d, so the **curvature h_d cancels** between the top and the square root: steep and flat features run the same 1-D race. The first step is exactly α·sign(g_d). The catch: z_d **only grows**, so the step decays like α/√t. **RMSprop** replaces the sum by a decaying average, and **Adam** adds momentum.'
  ],
  box: 'z_d\\leftarrow z_d+g_d^{2},\\qquad w_d\\leftarrow w_d-\\alpha\\,\\frac{g_d}{\\sqrt{z_d+\\epsilon}}',
  syms: [['z_d', 'running sum of squared gradients of feature d'], ['g_d', 'the d-th component of the current gradient'], ['w_d', 'the weight of feature d'], ['\\alpha', 'the global step size'], ['\\epsilon', 'a tiny constant, e.g. 10⁻⁸, against division by zero']],
  ex: 'Running bowl w₁² + 10w₂², α = 1, start (10, 1). Run two Adagrad steps.',
  steps: ['Step 1: g = (20, 20), so z = (400, 400) and √z = (20, 20).', 'Both steps are 20/20 = 1, so 𝐰 = (9, 0): the steep w₂ is done at once.', 'Step 2: g = (18, 0), so z = (400 + 324, 400) = (724, 400).', 'The w₁ step is 18/√724 = 0.669, so 𝐰 = (8.331, 0).', 'GD with α = 1 would instead have jumped to (−10, −19).'],
  ans: 'After two steps 𝐰 = (8.331, 0): every feature moved by α on step 1, whatever its gradient size.',
  wrong: 'z_d never shrinks, so steps keep falling: on this bowl Adagrad needs 276 steps against 47 for tuned GD, and α still needs tuning.',
  sum: ['Divide each feature’s step by the root of its gradient history.', 'Loud features calm down, rare ones get a bigger voice.'],
  sticker: 'Draw the narrow valley w₁² + 0.01w₂² from (1, 1): GD zig-zags across it (254 steps), Adagrad walks straight to the centre (13 steps).'
},
50705: {
  t: 'Newton’s method', src: 'CS 4780 L7 · video T07 part 5, 7:44',
  for: 'Newton’s method uses the bend as well as the slope and converges in a handful of steps once it is near the minimum.',
  idea: [
    'Minimise the second-order model: its gradient g + H𝐬 is zero at the boxed step, and H ≻ 0 makes that a minimum. In 1-D it is w ← w − ℓ′/ℓ″, the school root finder applied to ℓ′ = 0. On a quadratic the model is exact, so **one step** lands on the minimum; for least squares it gives the **normal equations** from any start. Newton is **affine invariant**, so stretched bowls do not make it zig-zag.',
    'Near w* the error obeys eₜ₊₁ ≈ C eₜ²: **quadratic convergence**, the correct digits double each step. Far away it can **diverge**. Fixes: a few GD steps first, damping, Levenberg–Marquardt (H + μI). For logistic regression H = XᵀSX with S = diag(σᵢ(1 − σᵢ)), which is positive semi-definite.'
  ],
  box: '\\mathbf s=-\\big[H(\\mathbf w)\\big]^{-1}g(\\mathbf w)\\qquad\\Big(\\text{1-D: } w\\leftarrow w-\\frac{\\ell\'(w)}{\\ell\'\'(w)}\\Big)',
  syms: [['\\mathbf s', 'the Newton step'], ['H(\\mathbf w)', 'the Hessian at w, a d × d matrix'], ['g(\\mathbf w)', 'the gradient at w'], ['\\ell\',\\ \\ell\'\'', 'slope and bend in one dimension']],
  ex: 'Basket of 2 sweet and 1 sour mango (x = 1): ℓ(w) = 2 log(1 + e⁻ʷ) + log(1 + eʷ), minimum at ln 2 = 0.693147. Run Newton from w₀ = 0.',
  steps: ['At 0: ℓ′ = −2σ(0) + σ(0) = −0.5 and ℓ″ = 3σ(0)σ(0) = 0.75.', 'w₁ = 0 − (−0.5)/0.75 = 0.6667, error 2.6 × 10⁻².', 'w₂ = 0.693033, error 1.1 × 10⁻⁴.', 'w₃ = 0.69314718, error 2.2 × 10⁻⁹.', 'GD with α = 1 has errors 0.19, 0.061, 0.020.'],
  ans: 'Newton’s errors go 10⁻², 10⁻⁴, 10⁻⁹ (C = 1/6); GD only divides the error by about 3 per step.',
  wrong: 'Start at w₀ = 3: ℓ′ = 0.858, ℓ″ = 0.136, so w₁ = −3.33 (loss 3.15 → 6.76), then 15.6, −2 × 10⁶. One step is exact only for a quadratic.',
  sum: ['Jump to the bottom of the local parabola: 𝐬 = −H⁻¹g.', 'Digits double near the optimum; far away it can diverge.'],
  sticker: 'Draw the basket loss, its parabola at w = 0 and the jump to w₁ = 0.667 next to the minimum ln 2; mark the far start w₀ = 3 flying off.'
},

/* ---------- Topic 8 · Linear regression: OLS and ridge ---------- */
50801: {
  t: 'The linear regression model', src: 'CS 4780 L8 · PRML ch. 3 · video T08 part 1, 0:00',
  for: 'This is the probabilistic model behind least squares; the next pages derive OLS (from MLE) and ridge (from MAP) out of it.',
  idea: [
    'Each tasted mango gives yellowness 𝐱ᵢ, seen before buying, and a refractometer reading yᵢ in °Brix, a **real number**, so this is **regression**. Yellower mangoes are sweeter on average, but equally yellow ones still **scatter** around a trend line.',
    'The model says yᵢ = 𝐰ᵀ𝐱ᵢ + εᵢ with εᵢ i.i.d. 𝒩(0, σ²): the reading is a **bell curve centred on the line** with the same width σ for every 𝐱 (homoscedastic). The intercept comes from a **constant feature** 1. “Linear” means **linear in 𝐰**: features (x, x², 1) give a curve in x that is still a line in feature space. Noise lives on y given 𝐱; 𝐱 is measured exactly.'
  ],
  box: 'P(y_i\\mid\\mathbf x_i,\\mathbf w)=\\frac{1}{\\sqrt{2\\pi\\sigma^2}}\\exp\\!\\Big(-\\frac{(\\mathbf x_i^\\top\\mathbf w-y_i)^2}{2\\sigma^2}\\Big)',
  syms: [['y_i', 'the °Brix reading of mango i'], ['\\mathbf x_i', 'its features, with a constant 1 for the intercept'], ['\\mathbf w', 'the weight vector to be estimated'], ['\\sigma^2', 'the noise variance, the same for every mango']],
  ex: 'The trend line has slope 1 and intercept 10, so 𝐱 = (x, 1) and 𝐰 = (1, 10); take σ = 1. A mango with yellowness x = 4 reads 13.2 °Brix.',
  steps: ['The line predicts 𝐰ᵀ𝐱 = 4 + 10 = 14 °Brix.', 'The noise was 13.2 − 14 = −0.8.', 'Density: exp(−0.8²/2)/√(2π) = exp(−0.32)/2.507 ≈ 0.290.', 'At x = 2 and x = 7 the centres are 12 and 17, with the same width σ.'],
  ans: 'Expected 14 °Brix; the reading 13.2 is noise −0.8, with density about 0.29.',
  wrong: 'The yᵢ share a variance, not a mean (CS189 S17); y = 2x + 3x² is still linear regression, y = eʷˣ is not.',
  sum: ['Sweetness = line + Gaussian noise of fixed width σ.', 'Fitting the model means estimating 𝐰.'],
  sticker: 'Draw the tasted mangoes (yellowness against °Brix), the trend line wᵀx and one bell curve standing on the line with width σ.'
},
50802: {
  t: 'MLE gives ordinary least squares', src: 'CS 4780 L8 · video T08 part 2, 1:31',
  for: 'This derivation explains why regression uses the squared loss: it is maximum likelihood under Gaussian noise.',
  idea: [
    'Maximise the probability of the basket. Mangoes are i.i.d., so it is a product; the chain rule splits each factor into P(yᵢ | 𝐱ᵢ, 𝐰)P(𝐱ᵢ), and P(𝐱ᵢ) has no 𝐰, so it drops. Logs turn the product into a sum, and log e⁻ᶻ = −z turns each Gaussian into minus a **squared miss** rᵢ = 𝐱ᵢᵀ𝐰 − yᵢ. Dropping constants and flipping max to min gives **ordinary least squares** (OLS), a convex bowl.',
    'σ does not change 𝐰̂; afterwards its MLE is **σ̂² = RSS/n** (8 mangoes: 2.44/8 = 0.30). The noise shape decides the loss: **Laplace** noise gives the **absolute loss**, and fitting a constant to 10, 11, 12, 13, 24 gives the mean 14 with squares but the median 12 with absolute values.'
  ],
  box: '\\hat{\\mathbf w}_{MLE}=\\operatorname*{argmax}_{\\mathbf w}\\prod_{i=1}^{n}P(y_i\\mid\\mathbf x_i,\\mathbf w)=\\operatorname*{argmin}_{\\mathbf w}\\frac1n\\sum_{i=1}^{n}\\big(\\mathbf x_i^\\top\\mathbf w-y_i\\big)^2',
  syms: [['\\hat{\\mathbf w}_{MLE}', 'the maximum likelihood weights'], ['P(y_i\\mid\\mathbf x_i,\\mathbf w)', 'the Gaussian density of reading i'], ['n', 'the number of tasted mangoes'], ['\\mathbf x_i^\\top\\mathbf w-y_i', 'the miss (residual) of mango i']],
  ex: 'One feature, no bias: x = (1, 2, 3), y = (2, 3, 5). Find the OLS weight, the noise estimate, and compare GD with Newton.',
  steps: ['L(w) = Σ(xᵢw − yᵢ)² = 14w² − 46w + 38.', 'L′(w) = 28w − 46 = 0, so ŵ = 23/14 = 1.643.', 'RSS = 38 − 46²/56 = 0.214, so σ̂² = 0.214/3 = 0.071.', 'GD with step 0.02: w = 0 → 0.92 → 1.32 → 1.50 → …', 'Newton: 0 − (−46)/28 = 1.643 in one jump.'],
  ans: 'ŵ = 23/14 ≈ 1.643, with σ̂ ≈ 0.27; Newton lands there in one step because L is a parabola.',
  wrong: 'Squared loss is the MLE only under Gaussian noise; Laplace noise gives the absolute loss (mean 14 versus median 12).',
  sum: ['Gaussian noise + maximum likelihood = least squares.', 'The most likely line has the smallest sum of squared misses.'],
  sticker: 'Draw the 8 tasted mangoes, the least-squares line and a dashed vertical miss from each dot to the line, labelled Σr² = 2.44.'
},
50803: {
  t: 'The closed form of OLS', src: 'CS 4780 L8 · video T08 part 3, 3:18',
  for: 'The squared loss is a perfect bowl in 𝐰, so its bottom can be written down instead of searched for.',
  idea: [
    'Stack the mangoes as the **columns** of X (d × n) and the readings in the row 𝐲. Then all predictions are Xᵀ𝐰 and the loss is ‖Xᵀ𝐰 − 𝐲ᵀ‖² = 𝐰ᵀXXᵀ𝐰 − 2𝐰ᵀX𝐲ᵀ + 𝐲𝐲ᵀ. Its gradient 2XXᵀ𝐰 − 2X𝐲ᵀ vanishes at the **normal equations** XXᵀ𝐰 = X𝐲ᵀ. The Hessian 2XXᵀ satisfies 𝐯ᵀXXᵀ𝐯 = ‖Xᵀ𝐯‖² ≥ 0, so L is **convex**, strictly when rank X = d.',
    'Geometrically, 𝐲̂ is the **orthogonal projection** of 𝐲 onto the span of the features: the residual is perpendicular to every feature row. The **hat matrix** H = Xᵀ(XXᵀ)⁻¹X has H² = H and tr H = d. Cost: O(nd² + d³), so huge d favours GD. XXᵀ is **singular** for duplicated features or d > n.'
  ],
  box: '\\hat{\\mathbf w}=(XX^\\top)^{-1}X\\mathbf y^\\top,\\qquad X=[\\mathbf x_1,\\ldots,\\mathbf x_n]\\in\\mathbb R^{d\\times n}',
  syms: [['\\hat{\\mathbf w}', 'the OLS weight vector'], ['X', 'the data matrix, one column per mango'], ['\\mathbf y', 'the row vector of °Brix readings'], ['XX^\\top', 'Σ𝐱ᵢ𝐱ᵢᵀ, d × d, must be invertible']],
  ex: 'Four mangoes: x = (0, 1, 2, 3), y = (1, 3, 4, 6), features (x, 1). Solve by hand and check.',
  steps: ['XXᵀ = [[Σx², Σx], [Σx, n]] = [[14, 6], [6, 4]]; X𝐲ᵀ = (Σxy, Σy) = (29, 14).', 'det = 56 − 36 = 20, so (XXᵀ)⁻¹ = (1/20)[[4, −6], [−6, 14]].', '𝐰̂ = (1/20)(116 − 84, −174 + 196) = (1.6, 1.1).', 'Residuals 𝐲 − 𝐲̂ = (−0.1, 0.3, −0.3, 0.1): Σr = 0 and Σxr = 0.', 'RSS = 0.2; diag H = (0.7, 0.3, 0.3, 0.7), trace 2 = d.'],
  ans: 'Slope 1.6 °Brix per unit of yellowness, intercept 1.1; the minimum RSS is 0.2.',
  wrong: 'With rows as points books write (XᵀX)⁻¹Xᵀ𝐲; do not memorise letters, check that the inverted matrix is d × d.',
  sum: ['Solve the normal equations XXᵀ𝐰 = X𝐲ᵀ.', 'The residual is perpendicular to every feature.'],
  sticker: 'Draw 𝐲 as an arrow above the blue plane of all predictions Xᵀ𝐰, with the perpendicular drop to Xᵀ𝐰̂ as the residual.'
},
50804: {
  t: 'MAP gives ridge regression', src: 'CS 4780 L8 · video T08 part 5, 6:14',
  for: 'A Gaussian prior on the weights turns least squares into ridge regression, the standard way to keep a linear fit steady.',
  idea: [
    'Add the **prior** 𝐰 ∼ 𝒩(𝟎, τ²I): before tasting, slopes are believed to be modest. The **MAP** estimate maximises log-likelihood plus log-prior; the prior adds −𝐰ᵀ𝐰/(2τ²), and multiplying by −2σ² gives squared loss plus **λ‖𝐰‖²** with λ = **σ²/τ²**. A tighter prior pulls the peak towards 0: in the lecture’s sweep the MAP slope falls 1.88 → 1.00 → 0.40 as τ shrinks.',
    'The gradient gives (XXᵀ + λI)𝐰 = X𝐲ᵀ. Since 𝐯ᵀ(XXᵀ + λI)𝐯 = ‖Xᵀ𝐯‖² + λ‖𝐯‖² > 0, the matrix is positive definite, so the solution **always exists and is unique**. Each eigen-direction of OLS is multiplied by μⱼ/(μⱼ + λ): well-measured directions are kept, barely measured ones **shrunk**. A little bias buys less variance.'
  ],
  box: '\\hat{\\mathbf w}_{ridge}=\\operatorname*{argmin}_{\\mathbf w}\\sum_{i=1}^{n}\\big(\\mathbf x_i^\\top\\mathbf w-y_i\\big)^2+\\lambda\\|\\mathbf w\\|_2^2=(XX^\\top+\\lambda I)^{-1}X\\mathbf y^\\top',
  syms: [['\\hat{\\mathbf w}_{ridge}', 'the MAP (ridge) weights'], ['\\lambda', 'σ²/τ², noise variance over prior variance'], ['\\|\\mathbf w\\|_2^2', 'the squared length of w'], ['I', 'the d × d identity'], ['X,\\ \\mathbf y', 'the data matrix and the reading row']],
  ex: 'The four mangoes of the OLS page, x = (0, 1, 2, 3), y = (1, 3, 4, 6), now with λ = 1.',
  steps: ['XXᵀ + I = [[15, 6], [6, 5]], determinant 75 − 36 = 39.', '𝐰̂ = (1/39)(5 · 29 − 6 · 14, −6 · 29 + 15 · 14) = (61/39, 36/39) = (1.564, 0.923).', 'OLS objective: RSS 0.200 + ‖𝐰‖² 3.770 = 3.970.', 'Ridge objective: RSS 0.419 + ‖𝐰‖² 3.298 = 3.718, lower.', 'Shrink factors: 16.81/17.81 = 0.944 and 1.19/2.19 = 0.543.'],
  ans: 'Ridge gives (1.564, 0.923): it fits the basket worse but has the lower penalised objective.',
  wrong: 'With the averaged loss (1/n)Σ the same prior gives λ = σ²/(nτ²): σ² = 4, τ² = 1, n = 100 gives 4 for the sum but 0.04 for the average.',
  sum: ['A Gaussian prior on 𝐰 adds the penalty λ‖𝐰‖², λ = σ²/τ².', 'XXᵀ + λI is always invertible: one unique, shrunk answer.'],
  sticker: 'Draw the likelihood bump near w ≈ 2, the dashed prior 𝒩(0, τ²) at 0 and the posterior between them, its peak MAP 1.88 pulled towards 0.'
},
50805: {
  t: 'OLS versus ridge', src: 'CS 4780 L8 · video T08 part 7, 8:57',
  for: 'This puts the two estimators side by side and shows the difference that exams test most: ridge shrinks, lasso deletes.',
  idea: [
    'Both minimise the **squared loss** and both have a closed form. **OLS** is the MLE under Gaussian noise, is unbiased, has the smallest training error, and needs rank X = d. **Ridge** is the MAP with a Gaussian prior; it adds λ to every eigenvalue of XXᵀ (0 → λ, 1.19 → 2.19), so it is **always solvable** and unique, biased towards 0 with lower variance.',
    'In the lecture’s simulation of fifteen 5-mango baskets with true slope 1, OLS slopes average 1.00 with spread 0.63; ridge with λ = 16 averages 0.71 with spread 0.45, and its squared error falls from 0.40 to 0.29. With λ → 0 ridge returns OLS; λ → ∞ sends 𝐰 → 𝟎. On the four mangoes the slope goes 1.6 → 1.564 → 1.073 → 0.248 for λ = 0, 1, 10, 100: **shrunk, never zero**. Exact zeros need the ℓ1 penalty of the **lasso**.'
  ],
  box: '\\mathbf w_{OLS}=(XX^\\top)^{-1}X\\mathbf y^\\top,\\qquad \\mathbf w_{ridge}=(XX^\\top+\\lambda I)^{-1}X\\mathbf y^\\top',
  syms: [['\\mathbf w_{OLS}', 'the least squares (MLE) solution'], ['\\mathbf w_{ridge}', 'the ridge (MAP) solution'], ['\\lambda', 'the penalty strength, λ > 0'], ['I', 'the identity matrix']],
  ex: 'Orthonormal features, so each weight is its own one-number problem around its OLS value c. Penalty λ = 1. Compare ridge and lasso for c = 0.3 and c = 2.',
  steps: ['Ridge: minimise (w − c)² + λw², so w = c/(1 + λ) = c/2.', 'Lasso: minimise (w − c)² + λ|w|, so w = sign(c) max(|c| − λ/2, 0).', 'c = 0.3: ridge 0.15; lasso max(0.3 − 0.5, 0) = 0.', 'c = 2: ridge 1.0; lasso 2 − 0.5 = 1.5.'],
  ans: 'The weak feature (c = 0.3) is halved by ridge but deleted by lasso.',
  wrong: '“Ridge selects features” is false: ridge never sets a weight exactly to zero, it only shrinks.',
  sum: ['Same squared loss; ridge adds λ‖𝐰‖² and is always solvable.', 'OLS is unbiased but jumpy; ridge is slightly biased but steady.'],
  sticker: 'Draw the two shrink rules against c: ridge, the straight line c/(1 + λ), and lasso, flat at zero for |c| < ½ and then parallel to w = c.'
},

/* ---------- Topic 9 · Support vector machines ---------- */
50901: {
  t: 'Distance from a point to a hyperplane', src: 'CS 4780 L9 · video T09 part 1, 0:00',
  for: 'The SVM judges how sure a call is by the distance of a mango to the boundary. This page derives that distance.',
  idea: [
    'The boundary H is all 𝐱 with score 𝐰ᵀ𝐱 + b = 0. For 𝐮, 𝐯 on H, 𝐰ᵀ(𝐮 − 𝐯) = 0, so 𝐰 is the **normal**. Drop a perpendicular from a mango 𝐱 to its **foot** 𝐱ᴾ, the closest point of H. Three facts: 𝐱ᴾ = 𝐱 − 𝐝, 𝐝 = α𝐰, and 𝐰ᵀ𝐱ᴾ + b = 0.',
    'Substituting gives α = (𝐰ᵀ𝐱 + b)/𝐰ᵀ𝐰, and ‖𝐝‖ = |α|‖𝐰‖ gives the box. Dropping the absolute value gives the **signed distance**, positive on the side 𝐰 points to. The origin is |b|/‖𝐰‖ away, and the lines with score ±1 are **2/‖𝐰‖** apart. The distance is **scale invariant**: (β𝐰, βb) names the same line.'
  ],
  box: '\\|\\mathbf d\\|_2=\\frac{|\\mathbf w^\\top\\mathbf x+b|}{\\|\\mathbf w\\|_2}',
  syms: [['\\mathbf d', 'the vector from the foot 𝐱ᴾ to the mango 𝐱'], ['\\mathbf w', 'the normal vector of the hyperplane'], ['b', 'the bias (offset) of the hyperplane'], ['\\mathbf x', 'the mango being measured']],
  ex: 'Line 3x₁ + 4x₂ − 12 = 0, so 𝐰 = (3, 4), b = −12, and the mango 𝐱 = (4, 3). Find its distance and its foot, then rescale.',
  steps: ['Score 𝐰ᵀ𝐱 + b = 12 + 12 − 12 = 12, and ‖𝐰‖ = √(9 + 16) = 5.', 'Distance 12/5 = 2.4.', 'α = 12/25 = 0.48, so 𝐱ᴾ = (4 − 1.44, 3 − 1.92) = (2.56, 1.08).', 'Check: 3(2.56) + 4(1.08) − 12 = 0, so the foot is on the line.', 'β = 3: score 36, ‖β𝐰‖ = 15, distance still 2.4.'],
  ans: 'The mango is 2.4 from the line, with foot (2.56, 1.08).',
  wrong: '|𝐰ᵀ𝐱 + b| alone is not a distance: doubling (𝐰, b) doubles it. Divide by ‖𝐰‖, never by ‖𝐰‖² (that is α).',
  sum: ['Distance to the hyperplane = |score| / ‖𝐰‖.', 'Rescaling (𝐰, b) renames the line but does not move it.'],
  sticker: 'Draw the line 3x₁ + 4x₂ = 12, the mango (4, 3), the perpendicular to its foot (2.56, 1.08) labelled 2.4, and the normal arrow 𝐰.'
},
50902: {
  t: 'The margin and the maximum-margin problem', src: 'CS 4780 L9 · video T09 part 2, 2:04',
  for: 'The Perceptron returns whichever separating line it reaches first. The SVM asks which line we would trust most with the next mango.',
  idea: [
    'The running basket has five sour mangoes (0, 0), (1, 0), (0, 1), (−½, ½), (½, −½) and five sweet ones (2, 2), (3, 1.5), (3, 3), (4, 2), (2.5, 3). The **margin** γ(𝐰, b) is the distance to the **closest** mango of either class. The **maximum-margin** problem takes, among lines that put every mango on its correct side, the one with the largest margin: a max of a min.',
    'The margin is **scale invariant**. At the optimum the line is **centred**: if the closest sweet were further than the closest sour, sliding the line towards the sweet pile would raise the smaller distance. Turning the direction of 𝐰 gives γ = 0.5 at 0°, 0.25 at 90°, and the best, **1.061**, at 45°. A wide margin is **robust**: by Cauchy–Schwarz, a mango moved less than γ cannot change sides.'
  ],
  box: '\\gamma(\\mathbf w,b)=\\min_{\\mathbf x\\in D}\\frac{|\\mathbf w^\\top\\mathbf x+b|}{\\|\\mathbf w\\|_2},\\qquad \\max_{\\mathbf w,b}\\gamma(\\mathbf w,b)\\ \\ \\text{s.t.}\\ \\ y_i(\\mathbf w^\\top\\mathbf x_i+b)\\ge0\\ \\ \\forall i',
  syms: [['\\gamma(\\mathbf w,b)', 'the margin of the line (w, b)'], ['D', 'the training basket'], ['y_i', 'the label of mango i, −1 sour or +1 sweet'], ['\\mathbf x_i', 'the features of mango i']],
  ex: 'For the basket, compare the lines x₁ + x₂ = 2 and x₁ + x₂ = 2.5 (both with 𝐰 = (1, 1)).',
  steps: ['‖𝐰‖ = √2; the closest sour mangoes have x₁ + x₂ = 1, the closest sweet one (2, 2) has 4.', 'Line at 2: d₋ = (2 − 1)/√2 = 0.707, d₊ = (4 − 2)/√2 = 1.414.', 'The margin is the smaller: 0.707.', 'Line at 2.5: d₋ = d₊ = 1.5/√2 = 1.061.'],
  ans: 'Centring the line raises the margin from 0.707 to 1.061, the best possible for this basket.',
  wrong: 'The margin is the minimum over both classes: for x₁ + x₂ = 2 it is 0.707, not 1.414 and not the average.',
  sum: ['Margin = distance to the closest mango of either class.', 'The SVM picks the widest separating path and walks its centre.'],
  sticker: 'Draw the sour and sweet piles, the centred boundary x₁ + x₂ = 2.5 and the two dashed edges through (1, 0), (0, 1) and (2, 2), with γ = 1.061.'
},
50903: {
  t: 'The hard-margin SVM', src: 'CS 4780 L9 · video T09 part 3, 4:04',
  for: 'A scaling trick turns the max-min margin problem into a quadratic program that standard solvers handle.',
  idea: [
    'Because the line is scale invariant, choose the name whose closest mango scores exactly 1; then γ = 1/‖𝐰‖, and maximising γ means **minimising 𝐰ᵀ𝐰**. Requiring every mango to score at least 1 is enough: if no constraint were tight, dividing (𝐰, b) by the smallest score m > 1 would stay feasible and lower 𝐰ᵀ𝐰 by m².',
    'The result is a **quadratic program**: quadratic objective, constraints linear in (𝐰, b). It is **convex**, its 𝐰 is **unique** when the data are separable, and it has **no solution** when they are not. By hand: guess the support vectors, make them tight, check every constraint, then certify optimality.'
  ],
  box: '\\min_{\\mathbf w,b}\\ \\mathbf w^\\top\\mathbf w\\qquad\\text{s.t.}\\qquad y_i\\big(\\mathbf w^\\top\\mathbf x_i+b\\big)\\ge1\\quad\\forall i',
  syms: [['\\mathbf w', 'the weights, normal to the boundary; γ = 1/‖w‖'], ['b', 'the bias'], ['y_i', 'the label of mango i, −1 or +1'], ['\\mathbf x_i', 'the features of mango i']],
  ex: 'Solve the hard-margin SVM for the 10-mango basket by hand.',
  steps: ['Guess the support vectors (1, 0), (0, 1) sour and (2, 2) sweet.', 'Tight: −(w₁ + b) = 1, −(w₂ + b) = 1, 2w₁ + 2w₂ + b = 1.', 'So w₁ = w₂ = a, a + b = −1, 4a + b = 1: a = ⅔, b = −5⁄3.', 'Check: every other mango scores ≥ 1, e.g. (3, 1.5) scores ⅔ · 4.5 − 5⁄3 = 4⁄3.', 'Certify: the constraints force 𝐰ᵀ(1.5, 1.5) ≥ 2, so ‖𝐰‖ ≥ 0.943, and ours has ‖𝐰‖ = 0.943.'],
  ans: '𝐰 = (⅔, ⅔), b = −5⁄3: boundary x₁ + x₂ = 2.5, margin 1.061, strip 2.121.',
  wrong: 'The margin is 1/‖𝐰‖; the strip between the dashed lines is 2/‖𝐰‖ (basket: 1.061 against 2.121). Read which one is asked.',
  sum: ['Fix the scale, then maximising the margin is minimising 𝐰ᵀ𝐰.', 'Every mango must score at least 1 on its own side.'],
  sticker: 'Draw the basket with the lines score +1, 0 and −1, the three circled support vectors and a double arrow across the strip labelled 2/‖𝐰‖ = 2.121.'
},
50904: {
  t: 'Support vectors', src: 'CS 4780 L9 · video T09 part 5, 7:59',
  for: 'Only a few training points decide the SVM boundary. Recognising them explains why the solution is sparse and robust.',
  idea: [
    'At the optimum some mangoes score exactly 1: they lie on the dashed lines and are the **support vectors**, here (1, 0), (0, 1) and (2, 2). There is at least one in **each class**, otherwise shifting and shrinking would give a shorter 𝐰. Moving (3, 3) changes nothing; moving (2, 2) to (1.7, 1.7) drops the margin from 1.061 to 0.849.',
    'In the **dual**, 𝐰 = Σαᵢyᵢ𝐱ᵢ, and **complementary slackness** says αᵢ > 0 only for mangoes on the margin, so support vectors are exactly the **active constraints**. For the basket α = 2⁄9, 2⁄9, 4⁄9 (with the ½𝐰ᵀ𝐰 convention). Retraining on the 3 support vectors gives the same line, the solution is **sparse**, and the leave-one-out error is at most #SV/n = 3/10.'
  ],
  box: '\\mathcal S=\\big\\{\\mathbf x_i:\\ y_i\\big(\\mathbf w^\\top\\mathbf x_i+b\\big)=1\\big\\},\\qquad \\mathbf w=\\sum_{i\\in\\mathcal S}\\alpha_i y_i\\mathbf x_i',
  syms: [['\\mathcal S', 'the set of support vectors'], ['\\mathbf w,\\ b', 'the optimal weights and bias'], ['\\alpha_i', 'the dual multiplier of mango i, zero off the margin'], ['y_i,\\ \\mathbf x_i', 'the label and features of mango i']],
  ex: 'Optimum 𝐰 = (⅔, ⅔), b = −5⁄3. Move the non-support sweet mango (3, 1.5) to (2.5, 1). Does the solution change?',
  steps: ['Before: (3, 1.5) scores 4⁄3 > 1, so it is not a support vector.', 'At (2.5, 1) its old score is ⅔ · 3.5 − 5⁄3 = ⅔ < 1: it is inside the strip.', 'It becomes a support vector; the new ones are (1, 0) and (2.5, 1).', 'Two-SV shortcut: 𝐝 = (1.5, 1), ‖𝐝‖² = 3.25, 𝐰 = 2𝐝/3.25 = (12⁄13, 8⁄13).', 'b = −25⁄13, margin ½‖𝐝‖ = 0.901.'],
  ans: 'Yes: a big enough move turns the line, and the margin drops from 1.061 to 0.901.',
  wrong: '“Non-support vectors do not matter” holds only for small moves; a mango pushed into the strip becomes a support vector.',
  sum: ['Support vectors lie on the dashed lines; they alone fix the boundary.', 'Their αᵢ > 0; every other mango has αᵢ = 0.'],
  sticker: 'Draw the basket, the strip and the three circled support vectors; show (3, 1.5) sliding into the strip at (2.5, 1) and the line turning.'
},
50905: {
  t: 'The soft-margin SVM', src: 'CS 4780 L9 · video T09 part 7, 11:59',
  for: 'Real baskets contain odd mangoes. Slack variables let the SVM tolerate a few violations at a price instead of wrecking the boundary.',
  idea: [
    'An odd **sweet** mango at (1.6, 0.2) sits by the sour pile. The hard margin must get it right: 𝐰 = (3, 1), b = −4, and the margin collapses from 1.061 to 0.316. Had it landed inside the sour pile, the hard problem would have **no solution**.',
    'Give each mango a **slack** ξᵢ ≥ 0 and require only yᵢ(𝐰ᵀ𝐱ᵢ + b) ≥ 1 − ξᵢ, paying **C** per unit. ξ = 0 clears the margin, 0 < ξ ≤ 1 is **inside the strip**, ξ > 1 is **misclassified**, and the mango sits ξ/‖𝐰‖ past its own dashed line. The problem is **always feasible** (𝐰 = 𝟎, ξᵢ = 1). C → ∞ gives the hard margin (here for every C ≥ 10), Σξᵢ bounds the number of training mistakes, and in the dual 0 ≤ αᵢ ≤ C.'
  ],
  box: '\\min_{\\mathbf w,b,\\boldsymbol\\xi}\\ \\mathbf w^\\top\\mathbf w+C\\sum_{i=1}^{n}\\xi_i\\quad\\text{s.t.}\\quad y_i\\big(\\mathbf w^\\top\\mathbf x_i+b\\big)\\ge1-\\xi_i,\\ \\ \\xi_i\\ge0',
  syms: [['\\xi_i', 'the slack of mango i: how far it breaks the rule'], ['C', 'the price of one unit of slack (strictness)'], ['\\mathbf w,\\ b', 'the weights and bias'], ['y_i,\\ \\mathbf x_i', 'the label and features of mango i']],
  ex: 'Keep the old line 𝐰 = (⅔, ⅔), b = −5⁄3 (‖𝐰‖ = 0.943). Find the slack of the sweet mangoes (3, 3), (2, 1) and (1.6, 0.2), and their cost with C = 1.',
  steps: ['ξ = max(0, 1 − yf): the amount missing to reach 1.', '(3, 3): yf = 7⁄3 ≥ 1, so ξ = 0.', '(2, 1): yf = ⅓, so ξ = ⅔, inside the strip but correct.', '(1.6, 0.2): yf = −7⁄15, so ξ = 22⁄15 ≈ 1.47 > 1, misclassified.', 'Objective: 𝐰ᵀ𝐰 + C Σξ = 0.889 + (0.667 + 1.467) = 3.02.'],
  ans: 'Slacks 0, ⅔ and 22⁄15; the odd mango is 1.47/0.943 = 1.556 past its dashed line.',
  wrong: 'C multiplies the slack, not the regulariser: large C is weak regularisation, the opposite of λ (think C ≈ 1/λ).',
  sum: ['Slack lets a mango break the margin at a fine of C per unit.', 'Soft SVM always has a solution; C → ∞ gives the hard SVM.'],
  sticker: 'Draw the strip of the old line with (3, 3) outside it, (2, 1) inside it (ξ = ⅔) and the odd mango (1.6, 0.2) across the boundary (ξ = 22⁄15).'
},
50906: {
  t: 'The SVM as hinge loss plus ℓ2 regularizer', src: 'CS 4780 L9 · video T09 part 8, 13:59',
  for: 'Eliminating the slacks turns the SVM into an unconstrained loss-plus-regularizer problem, the template of the next topic.',
  idea: [
    'With (𝐰, b) fixed, each ξᵢ appears only in its own two constraints and costs C, so the cheapest choice is ξᵢ = max[1 − yᵢ(𝐰ᵀ𝐱ᵢ + b), 0], the **hinge loss** of z = yf. Substituting removes every constraint and gives the box: an **ℓ2 regularizer** plus C times the total hinge.',
    'The hinge is a **convex upper bound** on the 0/1 loss, so Σhinge ≥ number of mistakes. It is exactly zero for z ≥ 1, so confident mangoes push nothing: the solution is **sparse**, unlike the log-loss, where every point pulls. Dividing by Cn gives the **ERM** form (1/n)Σhinge + λ𝐰ᵀ𝐰 with λ = 1/(Cn). The kink at z = 1 calls for **subgradient** descent.'
  ],
  box: '\\min_{\\mathbf w,b}\\ \\mathbf w^\\top\\mathbf w+C\\sum_{i=1}^{n}\\max\\big[1-y_i(\\mathbf w^\\top\\mathbf x_i+b),\\,0\\big]',
  syms: [['\\mathbf w^\\top\\mathbf w', 'the ℓ2 regularizer'], ['C', 'the weight on the total hinge loss'], ['\\max[1-y_i(\\mathbf w^\\top\\mathbf x_i+b),0]', 'the hinge loss of mango i, a function of z = yf'], ['n', 'the number of mangoes']],
  ex: 'One subgradient step on the odd sweet mango’s term 𝐰ᵀ𝐰 + C·hinge, with C = 1, step η = 0.1, start 𝐰 = (0.5, 0.5), b = −1, 𝐱 = (1.6, 0.2), y = +1.',
  steps: ['f = 0.5 · 1.6 + 0.5 · 0.2 − 1 = −0.1, so z = −0.1 < 1 and the hinge (1.1) is active.', 'g_𝐰 = 2𝐰 − Cy𝐱 = (1, 1) − (1.6, 0.2) = (−0.6, 0.8); g_b = −Cy = −1.', '𝐰 ← 𝐰 − 0.1 g_𝐰 = (0.56, 0.42), b ← −1 + 0.1 = −0.9.', 'New f = 0.896 + 0.084 − 0.9 = 0.08.'],
  ans: 'The mango crosses to the sweet side (f = 0.08) and its hinge falls from 1.1 to 0.92.',
  wrong: 'The hinge is zero only for z ≥ 1, not z ≥ 0: a correct mango at z = 0.5 still pays 0.5. The kink at 0 is the Perceptron loss.',
  sum: ['Soft-margin SVM = 𝐰ᵀ𝐰 + C Σ hinge, no constraints.', 'Safe mangoes pay nothing; borderline and wrong ones pay by how far they intrude.'],
  sticker: 'Draw the losses against z = yf: the 0/1 step, the hinge max(1 − z, 0) with its kink at 1, and the smooth log-loss above zero.'
},
50907: {
  t: 'The effect of C', src: 'CS 4780 L9 · video T09 part 9, 15:53',
  for: 'C is the one knob of the soft-margin SVM. This page shows how it trades a wide margin against training violations.',
  idea: [
    'On the basket plus the odd sweet mango, a QP solver gives: C = 0.1, ‖𝐰‖ = 0.490, γ = 2.04, Σξ = 3.19, one training error; C = 1, γ = 1.12, Σξ = 1.44, no error; C ≥ 10, the hard solution 𝐰 = (3, 1), γ = 0.316, Σξ = 0. As C grows, ‖𝐰‖ grows, the margin shrinks and the slack falls to zero.',
    'Small C makes exceptions cheap: a wide, simple strip and **more bias**. Large C makes them expensive: the boundary bends to the outlier, **more variance**. Since 𝐰ᵀ𝐰 + CΣhinge is proportional to λ𝐰ᵀ𝐰 + (1/n)Σhinge with λ = 1/(Cn), **C acts like 1/λ**. Choose C by **validation** on a log grid such as 10⁻³ … 10³; training error alone always prefers large C.'
  ],
  box: '\\min_{\\mathbf w,b}\\ \\mathbf w^\\top\\mathbf w+C\\sum_{i}\\xi_i\\ \\propto\\ \\lambda\\,\\mathbf w^\\top\\mathbf w+\\frac1n\\sum_i\\xi_i,\\qquad \\lambda=\\frac{1}{Cn}',
  syms: [['C', 'the slack price; it behaves like 1/λ'], ['\\mathbf w^\\top\\mathbf w', 'the squared length of w, 1/γ²'], ['\\xi_i', 'the slack (hinge) of mango i'], ['n', 'the number of mangoes']],
  ex: 'Keep only the two mangoes that matter: sour 𝐱₋ = (1, 0) and the odd sweet 𝐱₊ = (1.6, 0.2). Solve min 𝐰ᵀ𝐰 + C(ξ₊ + ξ₋) for every C.',
  steps: ['𝐝 = 𝐱₊ − 𝐱₋ = (0.6, 0.2), ‖𝐝‖² = 0.4; adding the constraints cancels b: ξ₊ + ξ₋ ≥ 2 − s with s = 𝐰ᵀ𝐝.', 'For fixed s the shortest 𝐰 is parallel to 𝐝, so ‖𝐰‖² = s²/0.4 = 2.5s².', 'Minimise 2.5s² + C(2 − s): s = C/5, valid while s ≤ 2, so C ≤ 10.', '𝐰 = s𝐝/0.4 = (0.3C, 0.1C), γ = 1/‖𝐰‖ = 3.162/C.', 'C = 5: 𝐰 = (1.5, 0.5), γ = 0.632; C = 10: (3, 1), γ = 0.316.'],
  ans: '𝐰 = (0.3C, 0.1C) for C ≤ 10; it matches the full 11-mango solver for 3 ≤ C ≤ 10.',
  wrong: 'Larger C is less regularization, not more: C = 10 has zero training errors but a margin of 0.32 set by one odd mango.',
  sum: ['Small C: wide margin, tolerated violations, more bias.', 'Large C: narrow strict margin, more variance; pick C by validation.'],
  sticker: 'Draw the basket and odd mango twice: C = 0.1 with a wide strip (γ = 2.04) the odd mango breaks, C = 10 with a thin tilted strip (γ = 0.316).'
}
});
