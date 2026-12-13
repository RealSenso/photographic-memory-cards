/* ML notebook pages, topics 7-12. One page per old card id (the key), in the order they are written into the A4 grid notebook.
   Fields: t title · src margin pointer · for (what it is for) · idea (prose paragraphs; **bold** = key term) · box (the one boxed formula, LaTeX)
   · syms ([symbol LaTeX, meaning]) · ex (the problem) · steps · ans · wrong (where it goes wrong) · sum (two-line summary) · sticker (what to draw). */
window.NOTES_ML = Object.assign(window.NOTES_ML || {}, {

/* ---------- Topic 7 · Gradient descent, Adagrad and Newton ---------- */
50701: {
  t: 'Taylor approximation of the loss', src: 'CS 4780 L7',
  for: 'Every optimiser in this topic replaces the true loss by a simple local model and steps on that model. This page is the model.',
  idea: [
    'We want to minimise a convex, continuous, differentiable loss ℓ(𝐰). The template is **hill climbing**: repeatedly add a small step 𝐬 to 𝐰 until 𝐰 changes by less than a tolerance ε.',
    'Near the current weights, the loss is well described by its **Taylor expansion**. The **first-order** approximation keeps the value and the slope term g(𝐰)ᵀ𝐬, where g is the **gradient**. The **second-order** approximation also keeps the curvature term built from the **Hessian** H, the d × d matrix of second derivatives. Gradient descent uses the first-order model, and Newton’s method the second-order one.'
  ],
  box: '\\ell(\\mathbf w+\\mathbf s)\\approx\\ell(\\mathbf w)+g(\\mathbf w)^\\top\\mathbf s+\\tfrac12\\,\\mathbf s^\\top H(\\mathbf w)\\,\\mathbf s',
  syms: [['\\ell(\\mathbf w)', 'the loss at the current weights'], ['\\mathbf s', 'the step we are considering'], ['g(\\mathbf w)', 'the gradient of the loss at w'], ['H(\\mathbf w)', 'the Hessian, the matrix of second derivatives at w']],
  ex: 'Take the one-dimensional loss ℓ(w) = w⁴ at w = 1 and the step s = 0.1. Compare both approximations with the true value.',
  steps: ['The true value is ℓ(1.1) = 1.1⁴ = 1.4641.', 'The gradient is g = 4w³ = 4 and the Hessian is H = 12w² = 12.', 'First order: 1 + 4 × 0.1 = 1.4.', 'Second order: 1.4 + ½ × 12 × 0.01 = 1.46.'],
  ans: 'First order gives 1.4, second order gives 1.46, and the truth is 1.4641.',
  wrong: 'Both models are local. A large step leaves the region where they hold, and the true loss can then go up.',
  sum: ['Near 𝐰 the loss looks like a plane or a parabola.', 'Optimisers step on that simple model instead of the real loss.'],
  sticker: 'Draw a convex loss curve, its tangent line and its touching parabola at one point w.'
},
50702: {
  t: 'Gradient descent', src: 'CS 4780 L7',
  for: 'Gradient descent is the basic optimiser for every differentiable loss in the course, from logistic regression to neural networks.',
  idea: [
    'Take the step to be minus α times the gradient g, where α is a small positive **step size** or **learning rate**. Substituting this step into the first-order Taylor model gives the box.',
    'The term α gᵀg equals α‖g‖², which is strictly positive whenever the gradient is not zero. So, to first order, every step **decreases the loss**. For a **convex** loss the stationary point reached is a **global minimum**. The guarantee holds only for sufficiently small α, because it rests on the first-order model.'
  ],
  box: '\\ell\\big(\\mathbf w-\\alpha\\,g(\\mathbf w)\\big)\\approx\\ell(\\mathbf w)-\\alpha\\,g(\\mathbf w)^\\top g(\\mathbf w)<\\ell(\\mathbf w)',
  syms: [['\\mathbf w', 'the current weight vector'], ['\\alpha', 'the step size, a small positive number'], ['g(\\mathbf w)', 'the gradient of the loss at w'], ['\\ell', 'the loss being minimised']],
  ex: 'Minimise ℓ(w) = (w − 3)² from w = 0 with α = 0.25. Do two steps.',
  steps: ['The gradient is g(w) = 2(w − 3), so g(0) = −6.', 'Step 1: w = 0 − 0.25 × (−6) = 1.5, and ℓ falls from 9 to 2.25.', 'Now g(1.5) = −3.', 'Step 2: w = 1.5 − 0.25 × (−3) = 2.25, and ℓ = 0.5625.', 'The first-order model predicted a drop of 0.25 × 36 = 9 in step 1; the actual drop was 6.75.'],
  ans: 'w goes 0 → 1.5 → 2.25 and the loss goes 9 → 2.25 → 0.5625.',
  wrong: 'A large α can overshoot the minimum and increase the loss; the decrease is only guaranteed to first order.',
  sum: ['Step against the gradient: 𝐰 ← 𝐰 − α g(𝐰).', 'For small α each step lowers the loss.'],
  sticker: 'Draw a bowl-shaped loss and a chain of dots stepping down one side towards the bottom.'
},
50703: {
  t: 'Choosing the learning rate', src: 'CS 4780 L7',
  for: 'The step size decides whether gradient descent crawls, converges or blows up. This page shows all three on one loss.',
  idea: [
    'Gradient descent converges only if the step size α is **sufficiently small**. If α is too small, every step goes downhill but convergence is slow. If α is too large, each step jumps across the valley and lands higher on the other side, so the iterates **oscillate or diverge**.',
    'A safe schedule is the **decaying step size** c/t, for a positive constant c and the iteration count t. Early steps are large, and later steps become small enough to converge from any starting point.'
  ],
  box: '\\mathbf w^{t+1}=\\mathbf w^{t}-\\alpha_t\\,g(\\mathbf w^{t}),\\qquad \\alpha_t=\\frac{c}{t}',
  syms: [['\\mathbf w^{t}', 'the weights after t steps'], ['\\alpha_t', 'the step size at step t'], ['c', 'a positive constant'], ['g(\\mathbf w^{t})', 'the gradient at the current weights']],
  ex: 'For ℓ(w) = w², the update is w ← (1 − 2α)w. Start at w = 1 and run three steps with α = 0.1, 0.5 and 1.5.',
  steps: ['The gradient is 2w, so w − α · 2w = (1 − 2α)w.', 'α = 0.1: the factor is 0.8, giving 0.8, 0.64, 0.512.', 'α = 0.5: the factor is 0, so w = 0 after one step.', 'α = 1.5: the factor is −2, giving −2, 4, −8.', 'Convergence needs |1 − 2α| < 1, that is 0 < α < 1.'],
  ans: 'α = 0.1 is slow, α = 0.5 is exact, α = 1.5 diverges.',
  wrong: 'Divergence is usually not a wrong gradient but a step size that is too large for the curvature.',
  sum: ['Too small is slow; too large oscillates or diverges.', 'A decaying α_t = c/t is safe but can be slow.'],
  sticker: 'Draw one parabola three times: tiny steps creeping, one jump to the bottom, and zig-zags climbing outwards.'
},
50704: {
  t: 'Adagrad', src: 'CS 4780 L7',
  for: 'Adagrad gives every feature its own step size, which helps when features differ in scale or in how often they are active.',
  idea: [
    'For each feature d, **Adagrad** keeps a running sum z_d of the squared gradient components seen so far. Each weight w_d is then updated with the global rate α divided by the square root of z_d + ε, where ε is a tiny constant that prevents division by zero.',
    'A feature whose gradient has been large accumulates a large z_d and so receives **small steps**. A rare or quiet feature keeps a small z_d and receives **large steps**.'
  ],
  box: 'z_d\\leftarrow z_d+g_d^{2},\\qquad w_d\\leftarrow w_d-\\alpha\\,\\frac{g_d}{\\sqrt{z_d+\\epsilon}}',
  syms: [['z_d', 'the running sum of squared gradients for feature d'], ['g_d', 'the d-th component of the current gradient'], ['w_d', 'the weight of feature d'], ['\\alpha', 'the global learning rate'], ['\\epsilon', 'a tiny constant against division by zero']],
  ex: 'Two features start at 𝐰 = (0, 0) with α = 1 and ε ≈ 0. The gradients are (10, 0.1) and then (8, 0.1). Run two Adagrad steps.',
  steps: ['Step 1: z = (100, 0.01), so √z = (10, 0.1).', 'The steps are 10/10 = 1 and 0.1/0.1 = 1, so 𝐰 = (−1, −1).', 'Step 2: z = (164, 0.02), so √z ≈ (12.81, 0.141).', 'The steps are 8/12.81 ≈ 0.625 and 0.1/0.141 ≈ 0.707.', 'So 𝐰 ≈ (−1.625, −1.707).'],
  ans: 'Both features move by similar amounts, although their gradients differ by a factor of 100.',
  wrong: 'z_d never decreases, so on long runs the steps shrink towards zero and learning stalls.',
  sum: ['Adagrad divides each step by the root of that feature’s gradient history.', 'Loud features slow down, quiet features speed up.'],
  sticker: 'Draw elongated elliptical contours, a zig-zag path for plain descent and a straight path for Adagrad.'
},
50705: {
  t: 'Newton’s method', src: 'CS 4780 L7',
  for: 'Newton’s method uses curvature as well as slope, and converges in very few iterations once it is close to the minimum.',
  idea: [
    'For a twice-differentiable convex loss the **Hessian** H(𝐰) is symmetric positive semi-definite. **Newton’s method** minimises the second-order Taylor model exactly: setting the gradient of that model to zero gives the boxed step.',
    'There is no step size: the curvature decides how far to go. For a quadratic loss one Newton step lands exactly on the minimum. Near the optimum convergence is **quadratic**, so the error roughly squares at every step. Where the loss is nearly flat, H⁻¹ is huge and the step can leave the region where the model holds.'
  ],
  box: '\\mathbf s=-\\big[H(\\mathbf w)\\big]^{-1}g(\\mathbf w)',
  syms: [['\\mathbf s', 'the Newton step'], ['H(\\mathbf w)', 'the Hessian at w, a d × d matrix'], ['g(\\mathbf w)', 'the gradient at w']],
  ex: 'Minimise ℓ(w) = w − ln w, whose minimum is at w = 1, starting from w = 0.5.',
  steps: ['The gradient is g = 1 − 1/w and the Hessian is H = 1/w².', 'So s = −g/H = −(1 − 1/w)w² = w − w², and the update is w ← 2w − w².', 'From 0.5: 2(0.5) − 0.25 = 0.75; the error is 0.25.', 'Next: 1.5 − 0.5625 = 0.9375; the error is 0.0625.', 'Next: 0.99609; the error is 0.0039.'],
  ans: 'The errors 0.5, 0.25, 0.0625, 0.0039 roughly square at each step.',
  wrong: 'Newton has no step size to keep steps small: from w = 3 the first step above lands at −3, outside the domain.',
  sum: ['Newton jumps to the bottom of the local parabola.', 'It is very fast near the optimum and unsafe far from it.'],
  sticker: 'Draw a loss curve, the parabola touching it at w, and an arrow from w to the parabola’s lowest point.'
},

/* ---------- Topic 8 · Linear regression: OLS and ridge ---------- */
50801: {
  t: 'The linear regression model', src: 'CS 4780 L8 · PRML ch. 3',
  for: 'This is the probabilistic model behind least squares; the next pages derive OLS and ridge from it.',
  idea: [
    'In **linear regression** the labels are real numbers. The model assumes that each label is 𝐰ᵀ𝐱ᵢ plus **Gaussian noise** εᵢ, where the noise terms are i.i.d. with mean 0 and variance σ².',
    'Equivalently, given 𝐱ᵢ the label yᵢ is normally distributed with mean 𝐰ᵀ𝐱ᵢ and variance σ², which is the density in the box. A bias is included through a constant feature, as for the Perceptron. “Linear” means linear in the **weights**, so features such as x² are allowed. The task is to estimate 𝐰 from the data.'
  ],
  box: 'P(y_i\\mid\\mathbf x_i,\\mathbf w)=\\frac{1}{\\sqrt{2\\pi\\sigma^2}}\\exp\\!\\Big(-\\frac{(\\mathbf x_i^\\top\\mathbf w-y_i)^2}{2\\sigma^2}\\Big)',
  syms: [['y_i', 'the real-valued label of example i'], ['\\mathbf x_i', 'the feature vector of example i'], ['\\mathbf w', 'the weight vector to be estimated'], ['\\sigma^2', 'the variance of the noise']],
  ex: 'Sweetness in °Brix is modelled from yellowness x with a constant feature: 𝐱 = (x, 1), 𝐰 = (2, 5), σ = 1. For a mango with x = 3, find the expected sweetness and the density of the reading y = 12.',
  steps: ['The mean is 𝐰ᵀ𝐱 = 2 × 3 + 5 × 1 = 11.', 'The reading misses the mean by 12 − 11 = 1, so the exponent is −1/2.', 'The density is exp(−0.5)/√(2π) ≈ 0.607 / 2.507 ≈ 0.242.'],
  ans: 'Expected sweetness 11 °Brix; the reading 12 has density about 0.242.',
  wrong: 'The noise model is on y given 𝐱, not on 𝐱; and “linear” refers to 𝐰, not to the raw inputs.',
  sum: ['Labels scatter in a bell curve around the line 𝐰ᵀ𝐱.', 'Fitting the model means estimating 𝐰.'],
  sticker: 'Draw a fitted line through scattered dots, with a small bell curve standing on the line at one x.'
},
50802: {
  t: 'MLE gives ordinary least squares', src: 'CS 4780 L8',
  for: 'This derivation explains why the squared loss is the natural loss for regression: it is the maximum likelihood under Gaussian noise.',
  idea: [
    'Maximise the probability of the data over 𝐰. By independence it is a product over examples, and each factor splits into P(yᵢ | 𝐱ᵢ, 𝐰) times P(𝐱ᵢ). The second factor does not depend on 𝐰, so it drops out.',
    'Taking the logarithm turns the product into a sum, and the log of each Gaussian density is a constant minus the squared error divided by 2σ². Dropping constants and the positive factor 1/(2σ²) turns the maximisation into minimising the average **squared loss**. This estimator is **ordinary least squares** (OLS), a convex quadratic in 𝐰.'
  ],
  box: '\\hat{\\mathbf w}_{MLE}=\\operatorname*{argmax}_{\\mathbf w}\\prod_{i=1}^{n}P(y_i\\mid\\mathbf x_i,\\mathbf w)=\\operatorname*{argmin}_{\\mathbf w}\\frac1n\\sum_{i=1}^{n}\\big(\\mathbf x_i^\\top\\mathbf w-y_i\\big)^2',
  syms: [['\\hat{\\mathbf w}_{MLE}', 'the maximum likelihood estimate of the weights'], ['P(y_i\\mid\\mathbf x_i,\\mathbf w)', 'the Gaussian density of label i'], ['n', 'the number of training points'], ['\\mathbf x_i^\\top\\mathbf w-y_i', 'the residual of example i']],
  ex: 'Data (x, y): (1, 1), (2, 3), (3, 2), no bias, σ = 1. Which of w = 1 and w = 1.5 is more likely, and by how much in log-likelihood?',
  steps: ['Residuals for w = 1: 0, −1, 1, so the sum of squares is 2.', 'Residuals for w = 1.5: 0.5, 0, 2.5, so the sum of squares is 6.5.', 'The log-likelihood is a constant minus half the sum of squares.', 'The difference is (6.5 − 2)/2 = 2.25 in favour of w = 1.'],
  ans: 'w = 1 is more likely, by 2.25 in log-likelihood.',
  wrong: 'Squared loss is the MLE only under Gaussian noise; Laplace noise leads to the absolute loss instead.',
  sum: ['Gaussian noise plus maximum likelihood equals least squares.', 'The most likely line has the smallest sum of squared residuals.'],
  sticker: 'Draw three dots, a line, and a dashed vertical stick from each dot to the line.'
},
50803: {
  t: 'The closed form of OLS', src: 'CS 4780 L8',
  for: 'Because the OLS loss is a quadratic bowl, its minimum can be written down directly instead of searched for.',
  idea: [
    'Collect the inputs as the columns of the **data matrix** X, of size d × n, and the labels in the row vector 𝐲. The sum of squared residuals is then the squared length of Xᵀ𝐰 − 𝐲ᵀ, and its gradient is twice XXᵀ𝐰 − X𝐲ᵀ.',
    'Setting the gradient to zero gives the **normal equations**. If the d × d matrix XXᵀ is **invertible**, the solution is unique and given by the box. One Newton step from any start lands exactly here. Inverting costs about d³ operations, so for very large d gradient descent is cheaper. If d exceeds n, XXᵀ is singular.'
  ],
  box: '\\hat{\\mathbf w}=(XX^\\top)^{-1}X\\mathbf y^\\top,\\qquad X=[\\mathbf x_1,\\ldots,\\mathbf x_n]\\in\\mathbb R^{d\\times n}',
  syms: [['\\hat{\\mathbf w}', 'the OLS weight vector'], ['X', 'the data matrix, one column per training point'], ['\\mathbf y', 'the row vector of labels'], ['XX^\\top', 'the d × d matrix of feature products']],
  ex: 'Fit y = a x + b to (1, 1), (2, 3), (3, 2) using the closed form, with each column (x, 1).',
  steps: ['X has rows (1, 2, 3) and (1, 1, 1).', 'XXᵀ = [[14, 6], [6, 3]], whose determinant is 42 − 36 = 6.', 'X𝐲ᵀ = (1 + 6 + 6, 1 + 3 + 2) = (13, 6).', '(XXᵀ)⁻¹ = (1/6)[[3, −6], [−6, 14]].', 'So 𝐰 = (1/6)(39 − 36, −78 + 84) = (0.5, 1).'],
  ans: 'The least squares line is y = 0.5x + 1.',
  wrong: 'With rows as points, books write (XᵀX)⁻¹Xᵀ𝐲; mixing the two conventions gives wrong shapes.',
  sum: ['Solve the normal equations XXᵀ𝐰 = X𝐲ᵀ.', 'This needs XXᵀ invertible and costs about d³.'],
  sticker: 'Draw a wide d × n matrix X times its tall transpose, giving a small square d × d matrix.'
},
50804: {
  t: 'MAP gives ridge regression', src: 'CS 4780 L8',
  for: 'Adding a Gaussian prior on the weights turns least squares into ridge regression, the standard way to keep a linear fit stable.',
  idea: [
    'Keep the Gaussian noise model and add a **prior**: the weights are Gaussian with mean 0 and variance τ² in every coordinate. The **MAP estimate** maximises the log-likelihood plus the log-prior.',
    'The log-prior contributes minus 𝐰ᵀ𝐰/(2τ²). Multiplying everything by −2σ² turns the problem into minimising the sum of squared residuals plus λ‖𝐰‖², where λ is the ratio **σ²/τ²** of noise variance to prior variance. This is **ridge regression**. The penalty pulls every weight towards zero, which lowers variance at the cost of some bias. Because XXᵀ + λI is positive definite for λ > 0, the solution always exists and is unique.'
  ],
  box: '\\hat{\\mathbf w}_{ridge}=\\operatorname*{argmin}_{\\mathbf w}\\sum_{i=1}^{n}\\big(\\mathbf x_i^\\top\\mathbf w-y_i\\big)^2+\\lambda\\|\\mathbf w\\|_2^2=(XX^\\top+\\lambda I)^{-1}X\\mathbf y^\\top',
  syms: [['\\hat{\\mathbf w}_{ridge}', 'the MAP (ridge) weight vector'], ['\\lambda', 'the regularization strength, σ²/τ²'], ['\\|\\mathbf w\\|_2^2', 'the squared length of w'], ['I', 'the d × d identity matrix'], ['X,\\ \\mathbf y', 'the data matrix and the label row vector']],
  ex: 'Data (1, 1), (2, 3), (3, 2), one weight and no bias. The noise variance is σ² = 1 and the prior variance is τ² = 0.25. Compare OLS and ridge.',
  steps: ['XXᵀ = 1 + 4 + 9 = 14 and X𝐲ᵀ = 1 + 6 + 6 = 13.', 'OLS: w = 13/14 ≈ 0.929.', 'λ = σ²/τ² = 1/0.25 = 4.', 'Ridge: w = 13/(14 + 4) = 13/18 ≈ 0.722.'],
  ans: 'The prior shrinks the slope from 0.929 to 0.722.',
  wrong: 'If the loss is averaged with 1/n, the same prior gives λ = σ²/(nτ²); check which normalisation is used.',
  sum: ['A Gaussian prior on 𝐰 adds the penalty λ‖𝐰‖².', 'λ = σ²/τ²: noisy data or a tight prior means strong shrinkage.'],
  sticker: 'Draw a prior bump at 0 and a likelihood bump at the OLS value, with the MAP point marked between them.'
},
50805: {
  t: 'OLS versus ridge', src: 'CS 4780 L8',
  for: 'This puts the two estimators side by side and shows the one case where the difference is decisive: a singular XXᵀ.',
  idea: [
    'Both methods minimise the **squared loss** and both have a closed form. **OLS** uses no regularizer; it is the MLE under Gaussian noise and needs XXᵀ to be invertible. **Ridge** adds λ‖𝐰‖²; it is the MAP estimate under a Gaussian prior.',
    'Adding λI raises every eigenvalue of XXᵀ by λ, so the ridge matrix is **always invertible** and the ridge objective is strictly convex with a unique solution. OLS fails when there are more features than points or when two features are duplicates. Ridge **shrinks** weights but never sets them exactly to zero; sparsity needs the ℓ1 penalty of the lasso.'
  ],
  box: '\\mathbf w_{OLS}=(XX^\\top)^{-1}X\\mathbf y^\\top,\\qquad \\mathbf w_{ridge}=(XX^\\top+\\lambda I)^{-1}X\\mathbf y^\\top',
  syms: [['\\mathbf w_{OLS}', 'the least squares solution'], ['\\mathbf w_{ridge}', 'the ridge solution'], ['\\lambda', 'the regularization strength, λ > 0'], ['I', 'the identity matrix'], ['X,\\ \\mathbf y', 'the data matrix and the label row vector']],
  ex: 'Two identical features: 𝐱₁ = (1, 1), 𝐱₂ = (2, 2), labels 2 and 4. Try OLS, then ridge with λ = 1.',
  steps: ['XXᵀ = [[5, 5], [5, 5]], whose determinant is 0, so OLS has no unique solution.', 'X𝐲ᵀ = (2 + 8, 2 + 8) = (10, 10).', 'Ridge: XXᵀ + I = [[6, 5], [5, 6]].', 'By symmetry w₁ = w₂ = a, and 6a + 5a = 10.', 'So a = 10/11 ≈ 0.909.'],
  ans: 'OLS is undefined; ridge gives 𝐰 ≈ (0.909, 0.909), splitting the weight evenly.',
  wrong: 'Ridge does not produce zero weights; it only shrinks them.',
  sum: ['Same squared loss; ridge adds λ‖𝐰‖².', 'The λI makes ridge always solvable and unique.'],
  sticker: 'Draw two lines through the same dots, a steeper OLS line and a slightly flatter ridge line.'
},

/* ---------- Topic 9 · Support vector machines ---------- */
50901: {
  t: 'Distance from a point to a hyperplane', src: 'CS 4780 L9',
  for: 'The SVM measures how safely a point is classified by its distance to the boundary. This page derives that distance.',
  idea: [
    'Let H be the hyperplane of all 𝐱 with 𝐰ᵀ𝐱 + b = 0. For a point 𝐱, let 𝐱ᴾ be its **projection** onto H and let 𝐝 be the vector from 𝐱ᴾ to 𝐱. The shortest path to a hyperplane runs along its **normal vector**, so 𝐝 is a multiple α𝐰.',
    'Since 𝐱ᴾ lies on H, substituting it into the hyperplane equation determines α, and the length of 𝐝, which is |α| times ‖𝐰‖, gives the box. The distance is **scale invariant**: multiplying 𝐰 and b by the same nonzero β leaves it unchanged.'
  ],
  box: '\\|\\mathbf d\\|_2=\\frac{|\\mathbf w^\\top\\mathbf x+b|}{\\|\\mathbf w\\|_2}',
  syms: [['\\mathbf d', 'the vector from the projection to the point'], ['\\mathbf w', 'the normal vector of the hyperplane'], ['b', 'the bias of the hyperplane'], ['\\mathbf x', 'the point being measured']],
  ex: 'Find the distance from 𝐱 = (3, 2) to the line 3x₁ + 4x₂ − 5 = 0, find its projection, and check scale invariance.',
  steps: ['The score is 𝐰ᵀ𝐱 + b = 9 + 8 − 5 = 12, and ‖𝐰‖ = 5.', 'The distance is 12/5 = 2.4.', 'α = 12/25 = 0.48, so 𝐱ᴾ = (3 − 1.44, 2 − 1.92) = (1.56, 0.08), which lies on the line.', 'With (6, 8, −10) the score is 24 and the norm is 10, so the distance is again 2.4.'],
  ans: 'The distance is 2.4, with foot 𝐱ᴾ = (1.56, 0.08).',
  wrong: '|𝐰ᵀ𝐱 + b| alone is not a distance: doubling 𝐰 and b doubles it. Always divide by ‖𝐰‖.',
  sum: ['Distance to the hyperplane is the score divided by ‖𝐰‖.', 'It does not change when (𝐰, b) is rescaled.'],
  sticker: 'Draw a line, a point off it, the perpendicular drop to the foot 𝐱ᴾ, and the normal arrow 𝐰.'
},
50902: {
  t: 'The margin and the maximum-margin problem', src: 'CS 4780 L9',
  for: 'The Perceptron returns any separating hyperplane. The SVM asks for the one that keeps every point as far away as possible.',
  idea: [
    'The **margin** γ(𝐰, b) of a hyperplane with respect to the data D is the distance from the hyperplane to the **closest** training point of either class. Like the distance, it is scale invariant.',
    'When the data are separable there are usually infinitely many separating hyperplanes. The **maximum-margin classifier** chooses the one with the largest margin among those that classify every point correctly. At the optimum the hyperplane lies **in the middle**, equally far from the closest point of each class. A large margin means a test point can move a little without crossing the boundary.'
  ],
  box: '\\gamma(\\mathbf w,b)=\\min_{\\mathbf x\\in D}\\frac{|\\mathbf w^\\top\\mathbf x+b|}{\\|\\mathbf w\\|_2},\\qquad \\max_{\\mathbf w,b}\\gamma(\\mathbf w,b)\\ \\ \\text{s.t.}\\ \\ y_i(\\mathbf w^\\top\\mathbf x_i+b)\\ge0\\ \\ \\forall i',
  syms: [['\\gamma(\\mathbf w,b)', 'the margin of the hyperplane (w, b)'], ['D', 'the training set'], ['y_i', 'the label of point i, −1 or +1'], ['\\mathbf x_i', 'the feature vector of point i']],
  ex: 'Positives (3, 2), (4, 4); negatives (1, 1), (0, 2). Compare the margins of x₁ + x₂ − 3 = 0 and x₁ + x₂ − 3.5 = 0.',
  steps: ['Both lines have ‖𝐰‖ = √2 ≈ 1.414.', 'b = −3: the scores are 2, 5, −1, −1, so the margin is 1/1.414 ≈ 0.707.', 'b = −3.5: the scores are 1.5, 4.5, −1.5, −1.5.', 'All signs are still correct, and the margin is 1.5/1.414 ≈ 1.061.'],
  ans: 'Moving the line to the middle raises the margin from 0.707 to 1.061.',
  wrong: 'The margin is the minimum over both classes, not over one; a line close to one class has a small margin.',
  sum: ['The margin is the distance to the closest training point.', 'The SVM picks the separating hyperplane with the largest margin.'],
  sticker: 'Draw two point clouds, the middle boundary, and the two parallel dashed lines touching the closest point of each class.'
},
50903: {
  t: 'The hard-margin SVM', src: 'CS 4780 L9',
  for: 'A scaling trick turns the max-min margin problem into a quadratic program that standard solvers handle.',
  idea: [
    'Because the hyperplane is scale invariant, we may rescale 𝐰 and b so that the closest point scores exactly ±1. Then the margin equals 1/‖𝐰‖, and maximising the margin means **minimising 𝐰ᵀ𝐰**.',
    'Since some constraint is tight at the optimum, we may simply require every point to score at least 1 on its own side. The result is the **hard-margin SVM**, a **quadratic program** with a quadratic objective and linear constraints. If the data are separable its solution is unique; otherwise it has no feasible point.'
  ],
  box: '\\min_{\\mathbf w,b}\\ \\mathbf w^\\top\\mathbf w\\qquad\\text{s.t.}\\qquad y_i\\big(\\mathbf w^\\top\\mathbf x_i+b\\big)\\ge1\\quad\\forall i',
  syms: [['\\mathbf w', 'the weight vector, normal to the boundary'], ['b', 'the bias'], ['y_i', 'the label of point i, −1 or +1'], ['\\mathbf x_i', 'the feature vector of point i']],
  ex: 'One feature: negatives at 0 and 1, positives at 3 and 4. Solve the hard-margin SVM.',
  steps: ['The constraints are b ≤ −1, w + b ≤ −1, 3w + b ≥ 1 and 4w + b ≥ 1.', 'Subtracting the second from the third gives 2w ≥ 2, so w ≥ 1.', 'The objective w² is smallest at w = 1, which forces b = −2.', 'Check: the scores are −2, −1, 1, 2, so every constraint holds.', 'The boundary is x = 2 and the margin is 1/|w| = 1.'],
  ans: 'w = 1 and b = −2: the boundary is x = 2 and the margin is 1.',
  wrong: 'The margin is 1/‖𝐰‖, not 2/‖𝐰‖; the latter is the full width between the dashed lines.',
  sum: ['Fix the scale, then maximising the margin is minimising 𝐰ᵀ𝐰.', 'Every point must score at least 1 on its own side.'],
  sticker: 'Draw the solid boundary, the dashed lines at +1 and −1, and a double arrow across the strip labelled 2/‖𝐰‖.'
},
50904: {
  t: 'Support vectors', src: 'CS 4780 L9',
  for: 'Only a few training points decide the SVM boundary. Recognising them explains why the solution is sparse and robust.',
  idea: [
    'At the optimal (𝐰, b) of the hard-margin SVM, at least one constraint is **tight**: that point scores exactly 1 on its own side. Otherwise we could scale 𝐰 and b down slightly, stay feasible and lower 𝐰ᵀ𝐰.',
    'The points with tight constraints lie on the dashed margin lines and are the **support vectors**. They alone determine the hyperplane: removing or slightly moving any other point leaves the solution unchanged, while moving a support vector changes it.'
  ],
  box: '\\mathcal S=\\big\\{\\mathbf x_i:\\ y_i\\big(\\mathbf w^\\top\\mathbf x_i+b\\big)=1\\big\\}',
  syms: [['\\mathcal S', 'the set of support vectors'], ['\\mathbf w,\\ b', 'the optimal weights and bias'], ['y_i', 'the label of point i'], ['\\mathbf x_i', 'a training point']],
  ex: 'Negatives at 0 and 1, positives at 3 and 4, with the solution w = 1, b = −2. Find the support vectors, then move the positive at 3 to 2.6.',
  steps: ['The scores yᵢ(wxᵢ + b) are 2, 1, 1, 2.', 'The tight ones are x = 1 and x = 3, so these are the support vectors.', 'Moving x = 4 to 5 changes nothing.', 'With x = 3 moved to 2.6, the tight constraints become w + b = −1 and 2.6w + b = 1.', 'So 1.6w = 2, w = 1.25, b = −2.25, and the boundary moves to x = 1.8.'],
  ans: 'The support vectors are 1 and 3; moving 3 shifts the boundary from 2 to 1.8.',
  wrong: '“Other points do not matter” holds only for small moves; a point pushed past the margin becomes a support vector.',
  sum: ['Support vectors are the points on the margin lines.', 'They alone fix the boundary.'],
  sticker: 'Draw the two classes, the dashed margin lines, and circle the support vectors.'
},
50905: {
  t: 'The soft-margin SVM', src: 'CS 4780 L9',
  for: 'Real data are rarely separable. Slack variables let the SVM tolerate a few violations at a price.',
  idea: [
    'Give each point a **slack variable** ξᵢ, at least 0, and lower its required score from 1 to 1 − ξᵢ. Zero slack means the point clears the margin. Slack between 0 and 1 puts it **inside the margin** on the correct side, and slack above 1 means it is **misclassified**.',
    'Each unit of slack costs C, and large enough slacks satisfy every constraint, so the problem is always feasible. A **large C** makes violations expensive and approaches the hard margin. A **small C** accepts violations in exchange for a smaller ‖𝐰‖ and a wider margin. C is chosen by validation.'
  ],
  box: '\\min_{\\mathbf w,b,\\boldsymbol\\xi}\\ \\mathbf w^\\top\\mathbf w+C\\sum_{i=1}^{n}\\xi_i\\quad\\text{s.t.}\\quad y_i\\big(\\mathbf w^\\top\\mathbf x_i+b\\big)\\ge1-\\xi_i,\\ \\ \\xi_i\\ge0',
  syms: [['\\xi_i', 'the slack of point i'], ['C', 'the cost per unit of slack'], ['\\mathbf w,\\ b', 'the weights and bias'], ['y_i,\\ \\mathbf x_i', 'the label and features of point i'], ['n', 'the number of training points']],
  ex: 'Fix w = 1, b = −2 in one dimension. Add a positive at 2.4 and a negative at 2.5. Find their slacks and the objective with C = 1.',
  steps: ['Positive at 2.4: its score is 0.4, so ξ = 1 − 0.4 = 0.6.', 'Negative at 2.5: its score is −(2.5 − 2) = −0.5, so ξ = 1.5.', 'The objective is w² + C(0.6 + 1.5) = 1 + 2.1 = 3.1.'],
  ans: 'ξ = 0.6 (inside the margin) and ξ = 1.5 (misclassified); the objective is 3.1.',
  wrong: 'C multiplies the slack, not the regularizer, so a large C means weak regularization, the opposite of λ.',
  sum: ['Slack lets points violate the margin at cost C per unit.', 'Large C is strict; small C gives a wider, simpler margin.'],
  sticker: 'Draw the margin strip with one point inside it and one on the wrong side, each with a short arrow labelled ξ.'
},
50906: {
  t: 'The SVM as hinge loss plus ℓ2 regularizer', src: 'CS 4780 L9',
  for: 'Eliminating the slacks turns the SVM into an unconstrained loss-plus-regularizer problem, the template of the next topic.',
  idea: [
    'At the optimum each slack is as small as its constraint allows. If a point clears the margin its slack is 0; otherwise the slack is the amount by which its score falls short of 1. Both cases together are the **hinge loss**.',
    'Substituting the hinge loss for ξᵢ removes all constraints and gives the boxed problem: an **ℓ2 regularizer** 𝐰ᵀ𝐰 plus C times the total hinge loss. It has the same shape as regularised logistic regression, with the log-loss replaced by the hinge. The hinge is exactly zero for confidently correct points. It is not differentiable at 1, so it is minimised with **subgradient** descent.'
  ],
  box: '\\min_{\\mathbf w,b}\\ \\mathbf w^\\top\\mathbf w+C\\sum_{i=1}^{n}\\max\\big[1-y_i(\\mathbf w^\\top\\mathbf x_i+b),\\,0\\big]',
  syms: [['\\mathbf w^\\top\\mathbf w', 'the ℓ2 regularizer'], ['C', 'the weight on the total hinge loss'], ['\\max[1-y_i(\\mathbf w^\\top\\mathbf x_i+b),0]', 'the hinge loss of point i'], ['n', 'the number of training points']],
  ex: 'Take 𝐰 = (1, 1), b = −1 and C = 2. Points: (1, 1) with +1, (0.5, 0) with +1, (0, 0) with −1, (0.5, 0.75) with −1. Evaluate the objective.',
  steps: ['Scores 𝐰ᵀ𝐱 + b: 1, −0.5, −1, 0.25.', 'Margins yᵢ(𝐰ᵀ𝐱ᵢ + b): 1, −0.5, 1, −0.25.', 'Hinge losses: 0, 1.5, 0, 1.25, so the total is 2.75.', 'The regularizer is 𝐰ᵀ𝐰 = 2.', 'Objective: 2 + 2 × 2.75 = 7.5.'],
  ans: 'The objective is 7.5; only the two violating points contribute loss.',
  wrong: 'The hinge is zero only when the margin is at least 1, not 0: correct points inside the margin still cost.',
  sum: ['The soft-margin SVM is hinge loss plus 𝐰ᵀ𝐰.', 'Confidently correct points cost nothing.'],
  sticker: 'Draw the hinge loss against the margin: flat at zero right of 1, a straight line rising to the left.'
},
50907: {
  t: 'The effect of C', src: 'CS 4780 L9',
  for: 'C is the one knob of the soft-margin SVM. This page shows how it trades a wide margin against training violations.',
  idea: [
    'Dividing the soft-margin objective by C does not change its minimiser. In that form the regularizer is weighted by 1/C, so **C behaves like 1/λ**. A small C gives a wide margin, a small ‖𝐰‖ and several points inside the margin or misclassified. A large C gives a narrow margin with few violations, and the boundary bends towards outliers.',
    'Small C therefore means more **bias**, and large C means more **variance**. C is chosen on a validation set or by cross-validation.'
  ],
  box: '\\min_{\\mathbf w,b,\\boldsymbol\\xi}\\ \\frac1C\\,\\mathbf w^\\top\\mathbf w+\\sum_{i=1}^{n}\\xi_i',
  syms: [['C', 'the slack cost; 1/C acts like λ'], ['\\mathbf w^\\top\\mathbf w', 'the squared length of w'], ['\\xi_i', 'the slack of point i'], ['n', 'the number of training points']],
  ex: 'Negatives at 0, 1 and an outlier at 2.8; positives at 3 and 4. Compare the strict line (w = 10, b = −29) with the wide line (w = 1, b = −2) for C = 1 and C = 100.',
  steps: ['Strict: every point clears the margin, so the slack total is 0 and 𝐰ᵀ𝐰 = 100.', 'Wide: the outlier scores −(2.8 − 2) = −0.8, so its slack is 1.8 and 𝐰ᵀ𝐰 = 1.', 'C = 1: strict costs 100, wide costs 1 + 1.8 = 2.8.', 'C = 100: strict costs 1, wide costs 0.01 + 1.8 = 1.81.', 'They tie when 99/C = 1.8, at C = 55.'],
  ans: 'Below C = 55 the wide line wins; above it the strict line wins.',
  wrong: 'A larger C is less regularization, not more.',
  sum: ['Small C: wide margin, tolerated violations.', 'Large C: narrow margin, strict fit; choose C by validation.'],
  sticker: 'Draw the same points twice: a wide dashed strip with one point inside, and a thin strip squeezed beside the outlier.'
},

/* ---------- Topic 10 · ERM: losses and regularizers ---------- */
51001: {
  t: 'Empirical risk minimization', src: 'CS 4780 L10',
  for: 'ERM is the single template behind OLS, ridge, the lasso, logistic regression and the SVM. Each is one choice of loss and regularizer.',
  idea: [
    '**Empirical risk minimization** learns the weights by minimising the sum of two terms. The first is the **empirical risk**, the average of a continuous **loss** ℓ over the training set, which penalises training error. The second is a continuous **regularizer** r, which penalises classifier complexity, weighted by λ ≥ 0.',
    'In the MAP view, the loss is a negative log-likelihood and the regularizer a negative log-prior. With λ = 0 the method can overfit; λ trades fit against simplicity and is tuned on validation data.'
  ],
  box: '\\min_{\\mathbf w}\\ \\frac1n\\sum_{i=1}^{n}\\ell\\big(h_{\\mathbf w}(\\mathbf x_i),y_i\\big)+\\lambda\\,r(\\mathbf w)',
  syms: [['\\ell', 'the loss of one prediction'], ['h_{\\mathbf w}(\\mathbf x_i)', 'the prediction of the model with weights w'], ['y_i', 'the label of example i'], ['\\lambda', 'the regularization strength'], ['r(\\mathbf w)', 'the regularizer'], ['n', 'the number of training points']],
  ex: 'One weight, data (1, 1), (2, 3), (3, 2), squared loss, r(w) = w², λ = 0.5. Compare w = 1 and w = 0.8, then find the minimiser.',
  steps: ['w = 1: residuals 0, −1, 1, risk 2/3 ≈ 0.667, penalty 0.5, total ≈ 1.167.', 'w = 0.8: residuals −0.2, −1.4, 0.4, risk 2.16/3 = 0.72, penalty 0.32, total 1.04.', 'The derivative of the objective is (2/3)(14w − 13) + w.', 'Setting it to zero gives (31/3)w = 26/3, so w = 26/31.'],
  ans: 'w = 0.8 beats w = 1; the minimiser is w = 26/31 ≈ 0.839, with objective ≈ 1.032.',
  wrong: 'The empirical risk alone does not measure generalization; without the regularizer ERM can memorise the data.',
  sum: ['ERM is average loss plus λ times a regularizer.', 'Choosing ℓ and r recovers almost every linear method.'],
  sticker: 'Draw a balance with “average loss” on one pan and “λ · r(𝐰)” on the other.'
},
51002: {
  t: 'Classification losses', src: 'CS 4780 L10',
  for: 'Each classifier in the course is defined by how it charges a prediction. This page compares those charges on one axis.',
  idea: [
    'With labels in {−1, +1}, let z be y times the score h_𝐰(𝐱), the **signed confidence**. The **zero-one loss** is 1 when the sign is wrong and 0 otherwise; it is not continuous, so it is not optimised directly.',
    'Three convex **surrogates** replace it. The **hinge loss** of the SVM is zero once z reaches 1 and rises linearly below. The **log-loss** of logistic regression is positive everywhere and gives well-calibrated probabilities. The **exponential loss** of AdaBoost grows very fast for confident mistakes, so it is sensitive to label noise. Hinge and exponential upper-bound the 0/1 loss.'
  ],
  box: '\\ell_{hinge}=\\max[1-z,0],\\qquad \\ell_{log}=\\log\\big(1+e^{-z}\\big),\\qquad \\ell_{exp}=e^{-z},\\qquad z=y\\,h_{\\mathbf w}(\\mathbf x)',
  syms: [['z', 'the signed confidence of the prediction'], ['y', 'the true label, −1 or +1'], ['h_{\\mathbf w}(\\mathbf x)', 'the real-valued score of the classifier'], ['\\ell_{hinge},\\ell_{log},\\ell_{exp}', 'the hinge, log and exponential losses']],
  ex: 'Evaluate the four losses at z = −1, 0, 0.5 and 2, using the natural logarithm.',
  steps: ['z = −1: hinge 2, log ln(1 + e) ≈ 1.313, exponential e ≈ 2.718, 0/1 loss 1.', 'z = 0: hinge 1, log ln 2 ≈ 0.693, exponential 1, 0/1 loss 1.', 'z = 0.5: hinge 0.5, log ≈ 0.474, exponential ≈ 0.607, 0/1 loss 0.', 'z = 2: hinge 0, log ≈ 0.127, exponential ≈ 0.135, 0/1 loss 0.'],
  ans: 'Only the hinge reaches exactly zero; the exponential is largest on the mistake.',
  wrong: 'In natural log the log-loss is 0.693 < 1 at z = 0, so it does not upper-bound the 0/1 loss; in base 2 it does.',
  sum: ['Hinge, log and exponential are convex stand-ins for 0/1 loss.', 'They differ in how hard they punish confident mistakes.'],
  sticker: 'Draw the 0/1 step, the hinge, the log curve and the exponential curve against z on one set of axes.'
},
51003: {
  t: 'Regression losses', src: 'CS 4780 L10',
  for: 'The choice of regression loss decides how strongly an outlier pulls the fit, and which summary of the labels is estimated.',
  idea: [
    'Write z = h(𝐱) − y for the residual. The **squared loss** z² is differentiable and estimates the **mean** label, but a large residual dominates the sum, so it is sensitive to outliers. The **absolute loss** |z| estimates the **median**, is robust to outliers, and is not differentiable at 0.',
    'The **Huber loss** combines them: it is quadratic for residuals smaller than a threshold δ and linear beyond it, and it is once differentiable. The **log-cosh loss** behaves similarly and is twice differentiable, at a higher computational cost.'
  ],
  box: '\\ell_{Huber}(z)=\\begin{cases}\\tfrac12z^2 & |z|<\\delta\\\\[2pt] \\delta\\big(|z|-\\tfrac{\\delta}{2}\\big) & \\text{otherwise}\\end{cases}',
  syms: [['z', 'the residual h(x) − y'], ['\\delta', 'the threshold between the quadratic and the linear part'], ['\\ell_{Huber}(z)', 'the Huber loss of the residual']],
  ex: 'With δ = 1, compare the squared, absolute, Huber and log-cosh losses for an ordinary residual z = 0.5 and an outlier z = 3.',
  steps: ['z = 0.5: squared 0.25, absolute 0.5, Huber ½ × 0.25 = 0.125, log-cosh ≈ 0.120.', 'z = 3: squared 9, absolute 3.', 'Huber at 3: 1 × (3 − 0.5) = 2.5.', 'Log-cosh at 3: ln cosh 3 ≈ 2.309.', 'The outlier costs 36 times the ordinary point under squared loss but only 20 times under Huber.'],
  ans: 'Huber is quadratic for the small residual and grows only linearly for the outlier.',
  wrong: 'Squared loss gives the mean and absolute loss gives the median, not the other way round.',
  sum: ['Squared loss chases outliers; absolute loss ignores their size.', 'Huber and log-cosh are smooth, robust compromises.'],
  sticker: 'Draw the parabola, the V of the absolute loss, and the Huber curve that follows the parabola near 0 and the V far out.'
},
51004: {
  t: 'Regularizers', src: 'CS 4780 L10',
  for: 'The regularizer encodes what kind of weight vector we expect: small everywhere, or mostly zero.',
  idea: [
    'The **ℓ2 regularizer** 𝐰ᵀ𝐰 is strictly convex and differentiable, and it gives **dense** solutions in which every feature keeps some weight. The **ℓ1 regularizer** ‖𝐰‖₁, the sum of absolute values, is convex but not strictly, not differentiable at 0, and gives **sparse** solutions in which many weights are exactly zero. ℓ2 corresponds to a Gaussian prior and ℓ1 to a Laplace prior.',
    'The **elastic net** mixes the two with α in [0, 1); it is strictly convex and still sparse. The ℓp penalties with 0 < p < 1 are non-convex and even sparser, but the result depends on the initialisation.'
  ],
  box: 'r(\\mathbf w)=\\alpha\\,\\|\\mathbf w\\|_1+(1-\\alpha)\\,\\|\\mathbf w\\|_2^2,\\qquad \\|\\mathbf w\\|_1=\\sum_j|w_j|,\\ \\ \\|\\mathbf w\\|_2^2=\\sum_j w_j^2',
  syms: [['r(\\mathbf w)', 'the elastic net regularizer'], ['\\alpha', 'the mixing weight, in [0, 1)'], ['\\|\\mathbf w\\|_1', 'the ℓ1 norm of w'], ['\\|\\mathbf w\\|_2^2', 'the squared ℓ2 norm of w'], ['w_j', 'the j-th weight']],
  ex: 'For 𝐰 = (3, 0.5), compute both penalties, then how much each falls when the small weight is set to zero.',
  steps: ['ℓ2: 9 + 0.25 = 9.25. ℓ1: 3 + 0.5 = 3.5.', 'Setting w₂ = 0 lowers ℓ2 by only 0.25 but ℓ1 by the full 0.5.', 'Near zero the ℓ2 slope 2w₂ vanishes, while the ℓ1 slope stays 1.', 'Elastic net with α = 0.5: 0.5 × 3.5 + 0.5 × 9.25 = 6.375.'],
  ans: 'ℓ1 keeps pushing small weights to exactly zero; ℓ2 barely cares about them.',
  wrong: 'The lasso is not strictly convex, so it may have several solutions, and it needs subgradients at 0.',
  sum: ['ℓ2 shrinks all weights; ℓ1 zeroes some of them.', 'The elastic net is sparse and strictly convex.'],
  sticker: 'Draw the ℓ2 circle and the ℓ1 diamond, and elliptical loss contours touching the diamond at a corner on an axis.'
},
51005: {
  t: 'Penalized and constrained forms', src: 'CS 4780 L10',
  for: 'This equivalence gives the geometric picture of regularization: a loss minimised inside a ball.',
  idea: [
    'The **penalized** problem minimises the loss ℓ(𝐰) plus λ r(𝐰). The **constrained** problem minimises ℓ(𝐰) alone subject to r(𝐰) ≤ B. By **Lagrangian duality**, for every λ ≥ 0 there is a budget B ≥ 0 that gives the same solution, and vice versa. A larger penalty λ corresponds to a smaller budget B.',
    'In the constrained form, the solution is where the loss contours first touch the ball of radius B. The shape of the ball explains the regularizer: a round ℓ2 ball is touched anywhere, giving dense weights, while the ℓ1 diamond is usually touched at a corner, giving sparse weights.'
  ],
  box: '\\min_{\\mathbf w}\\ \\ell(\\mathbf w)+\\lambda\\,r(\\mathbf w)\\quad\\Longleftrightarrow\\quad\\min_{\\mathbf w}\\ \\ell(\\mathbf w)\\ \\ \\text{s.t.}\\ \\ r(\\mathbf w)\\le B',
  syms: [['\\ell(\\mathbf w)', 'the training loss'], ['r(\\mathbf w)', 'the regularizer'], ['\\lambda', 'the penalty weight'], ['B', 'the complexity budget']],
  ex: 'Take ℓ(w) = (w − 3)² and r(w) = w². Solve the penalized form for λ = 0.5 and find the budget B that gives the same answer.',
  steps: ['Penalized: the derivative 2(w − 3) + 2λw vanishes at w = 3/(1 + λ).', 'For λ = 0.5: w = 3/1.5 = 2.', 'Constrained: the free minimum 3 lies outside the budget, so the solution sits on its edge at w = √B.', 'w = 2 requires B = 4.'],
  ans: 'λ = 0.5 and B = 4 give the same solution w = 2.',
  wrong: 'There is no fixed formula converting λ to B; the correspondence depends on the loss and so on the data.',
  sum: ['A penalty λ and a budget B give the same solutions.', 'The constrained form shows the ball the solution must lie in.'],
  sticker: 'Draw a shaded ball r(𝐰) ≤ B, loss ellipses centred outside it, and mark the point where they first touch.'
},
51006: {
  t: 'Special cases of ERM', src: 'CS 4780 L10',
  for: 'This page lists the methods of the course as loss-plus-regularizer pairs, which also tells you how each one is solved.',
  idea: [
    'With the **squared loss**: OLS has no regularizer, **ridge** adds ℓ2, the **lasso** adds ℓ1, and the **elastic net** adds a mix. OLS and ridge have closed forms. The lasso is sparse but not strictly convex, and because ℓ1 is not differentiable at 0 it has no closed form, so it is solved by (sub)gradient methods.',
    'With classification losses: **logistic regression** uses the log-loss, often with ℓ2, and the **SVM** uses the hinge loss with ℓ2.'
  ],
  box: '\\text{OLS}=\\text{sq}+0,\\quad \\text{ridge}=\\text{sq}+\\ell_2,\\quad \\text{lasso}=\\text{sq}+\\ell_1,\\quad \\text{LR}=\\log+\\ell_2,\\quad \\text{SVM}=\\text{hinge}+\\ell_2',
  syms: [['\\text{sq}', 'the squared loss'], ['\\log', 'the log-loss'], ['\\text{hinge}', 'the hinge loss'], ['\\ell_1,\\ \\ell_2', 'the ℓ1 and ℓ2 regularizers']],
  ex: 'Data (1, 1), (2, 3), (3, 2), one weight, summed squared loss. Fit OLS, ridge with λ = 4, and the lasso with λ = 4 and with λ = 30.',
  steps: ['The sums are Σx² = 14 and Σxy = 13.', 'OLS: w = 13/14 ≈ 0.929.', 'Ridge: w = 13/(14 + 4) ≈ 0.722.', 'Lasso for w > 0: the derivative 2(14w − 13) + λ vanishes at w = (26 − λ)/28, so λ = 4 gives 22/28 ≈ 0.786.', 'For λ ≥ 26 that formula is not positive, so the lasso returns exactly w = 0; λ = 30 gives 0.'],
  ans: 'OLS 0.929, ridge 0.722, lasso 0.786 at λ = 4 and exactly 0 at λ = 30.',
  wrong: 'Ridge never reaches zero for any finite λ; only the ℓ1 penalty produces exact zeros.',
  sum: ['Most linear methods are one loss plus one regularizer.', 'The pieces decide how the problem is solved.'],
  sticker: 'Draw a two-column grid of arrows from losses (squared, log, hinge) to regularizers (none, ℓ1, ℓ2), each arrow named by its method.'
},

/* ---------- Topic 11 · Bias–variance tradeoff ---------- */
51101: {
  t: 'Expected label and expected classifier', src: 'CS 4780 L11',
  for: 'These are the two averages needed to split the test error into bias, variance and noise on the next page.',
  idea: [
    'Three things are random: the training set D, drawn as n i.i.d. pairs from P; the test input 𝐱; and its label y. The **expected label** ȳ(𝐱) is the mean of y given 𝐱, the best possible prediction under squared loss.',
    'An algorithm maps each training set D to a classifier h_D, so h_D is itself random. The **expected classifier** h̄ is the average of h_D over all training sets. The quality of the **algorithm**, not of one classifier, is the expected squared test error averaged over D, 𝐱 and y.'
  ],
  box: '\\bar y(\\mathbf x)=\\mathbb E_{y\\mid\\mathbf x}[y],\\qquad \\bar h=\\mathbb E_{D\\sim P^n}[h_D],\\qquad \\mathbb E_{\\mathbf x,y,D}\\big[(h_D(\\mathbf x)-y)^2\\big]',
  syms: [['\\bar y(\\mathbf x)', 'the expected label at x'], ['h_D', 'the classifier trained on D'], ['\\bar h', 'the expected classifier'], ['P^n', 'the distribution of n i.i.d. training pairs'], ['\\mathbb E_{\\mathbf x,y,D}', 'the average over test pair and training set']],
  ex: 'At a fixed 𝐱, the label is 1 or 3 with equal probability. Three equally likely training sets give h_D(𝐱) = 1, 2 and 4. Find ȳ, h̄ and the expected squared error at 𝐱.',
  steps: ['ȳ = (1 + 3)/2 = 2.', 'h̄ = (1 + 2 + 4)/3 = 7/3 ≈ 2.33.', 'Squared errors against y = 1 and y = 3: 0 and 4 for h = 1, 1 and 1 for h = 2, 9 and 1 for h = 4.', 'The average of all six is 16/6 = 8/3 ≈ 2.67.'],
  ans: 'ȳ = 2, h̄ = 7/3, and the expected squared error is 8/3.',
  wrong: 'ȳ and h̄ are different averages: one over label noise, the other over training sets.',
  sum: ['ȳ is the average label; h̄ is the average trained classifier.', 'An algorithm is judged by its error averaged over training sets.'],
  sticker: 'Draw the true curve ȳ(x), three thin fitted curves from different training sets, and their dashed average h̄.'
},
51102: {
  t: 'The bias–variance decomposition', src: 'CS 4780 L11 · ESL §7.3',
  for: 'This identity names the three sources of test error, and so tells us which remedies can help.',
  idea: [
    '**Theorem.** For squared loss, the expected test error of an algorithm equals the sum of three non-negative terms. The **variance** measures how far the classifier from one training set lies from the expected classifier; it captures sensitivity to the training set, that is, overfitting.',
    'The **squared bias** measures how far the expected classifier lies from the expected label; it is the error that remains even with infinite data, caused by the model’s built-in assumptions. The **noise** measures how far labels scatter around their mean; it belongs to the data and features, and no classifier can remove it. The split holds for squared loss; the 0/1 loss has no such clean form.'
  ],
  box: '\\mathbb E_{\\mathbf x,y,D}\\big[(h_D-y)^2\\big]=\\underbrace{\\mathbb E_{\\mathbf x,D}\\big[(h_D-\\bar h)^2\\big]}_{\\text{variance}}+\\underbrace{\\mathbb E_{\\mathbf x}\\big[(\\bar h-\\bar y)^2\\big]}_{\\text{bias}^2}+\\underbrace{\\mathbb E_{\\mathbf x,y}\\big[(\\bar y-y)^2\\big]}_{\\text{noise}}',
  syms: [['h_D', 'the classifier trained on D, evaluated at x'], ['\\bar h', 'the expected classifier'], ['\\bar y', 'the expected label at x'], ['y', 'the test label']],
  ex: 'At 𝐱, y is 1 or 3 with equal probability, and three equally likely training sets give h_D = 1, 2, 4. Decompose the expected error 8/3.',
  steps: ['ȳ = 2 and h̄ = 7/3.', 'Variance: ((4/3)² + (1/3)² + (5/3)²)/3 = (16 + 1 + 25)/27 = 14/9.', 'Bias²: (7/3 − 2)² = 1/9.', 'Noise: ((1 − 2)² + (3 − 2)²)/2 = 1.', 'Sum: 14/9 + 1/9 + 9/9 = 24/9 = 8/3.'],
  ans: 'Variance 14/9 + bias² 1/9 + noise 1 = 8/3, matching the direct computation.',
  wrong: 'The middle term is the squared bias, not the bias; and the decomposition is for squared loss only.',
  sum: ['Test error = variance + bias² + noise.', 'Only variance and bias are under our control.'],
  sticker: 'Draw a target with shots: a tight cluster off-centre for bias, a wide scatter around the centre for variance.'
},
51103: {
  t: 'Proof of the decomposition', src: 'CS 4780 L11',
  for: 'The proof is two add-and-subtract steps. Knowing why each cross term vanishes shows exactly which assumptions it needs.',
  idea: [
    'First add and subtract h̄(𝐱) inside the square and expand. This gives the variance term, a remainder and the cross term shown in the box. Because D is **independent of the test pair**, we may average over D first; the average of h_D − h̄ over D is zero by the definition of h̄, so the cross term vanishes.',
    'Then add and subtract ȳ(𝐱) inside the remainder. This gives bias² and noise, plus a second cross term. Fixing 𝐱 and averaging over y first, the average of ȳ − y is zero by the definition of ȳ, so this cross term vanishes too.'
  ],
  box: '(h_D-y)^2=(h_D-\\bar h)^2+(\\bar h-y)^2+2\\,(h_D-\\bar h)(\\bar h-y)',
  syms: [['h_D', 'the prediction of the classifier trained on D'], ['\\bar h', 'the expected prediction over training sets'], ['y', 'the test label']],
  ex: 'Check both cross terms on the toy case: y is 1 or 3 equally, and h_D is 1, 2 or 4 equally, independently of y.',
  steps: ['h̄ = 7/3 and ȳ = 2.', 'Average of h_D − h̄: (1 + 2 + 4)/3 − 7/3 = 0.', 'By independence, the first cross term averages to 0 × (h̄ − ȳ) = 0.', 'Average of ȳ − y: 2 − (1 + 3)/2 = 0.', 'So the second cross term averages to (1/3) × 0 = 0.'],
  ans: 'Both cross terms are zero, so only the three squares remain.',
  wrong: 'On a training point the label is part of D, so independence fails and the first cross term does not vanish.',
  sum: ['Add and subtract h̄, then ȳ.', 'Each cross term dies because a deviation from a mean averages to zero.'],
  sticker: 'Draw the expansion with the two cross terms struck through, and write “mean zero” under each.'
},
51104: {
  t: 'The tradeoff with model complexity', src: 'CS 4780 L11–12',
  for: 'This explains why test error is U-shaped in model complexity, and why the best model is neither the simplest nor the richest.',
  idea: [
    'As **model complexity** grows, the class of functions becomes richer, so the expected classifier can follow the true function more closely and the **bias decreases**. At the same time the classifier follows the particular training set more closely, so the **variance increases**.',
    'A model that is too simple **underfits**: training and test error are both high. A model that is too complex **overfits**: training error is low but test error is high. The test error is smallest at an intermediate complexity. Complexity is set by knobs such as λ, C, k in k-NN or tree depth.'
  ],
  box: '\\text{complexity}\\uparrow\\ \\Longrightarrow\\ \\text{bias}^2\\downarrow,\\ \\ \\text{variance}\\uparrow',
  syms: [['\\text{bias}^2', 'the squared bias of the method'], ['\\text{variance}', 'the variance across training sets']],
  ex: 'One-weight ridge with Σx² = 14, true weight 1 and noise variance 1. The estimate has bias λ/(14 + λ) and variance 14/(14 + λ)². Compare λ = 0, 1 and 4.',
  steps: ['λ = 0: bias² 0, variance 1/14 ≈ 0.0714, sum 0.0714.', 'λ = 1: bias 1/15, so bias² ≈ 0.0044; variance 14/225 ≈ 0.0622; sum ≈ 0.0667.', 'λ = 4: bias 4/18, so bias² ≈ 0.0494; variance 14/324 ≈ 0.0432; sum ≈ 0.0926.', 'As λ grows, bias² rises and variance falls.'],
  ans: 'The middle value λ = 1 gives the smallest error, 0.0667.',
  wrong: 'Regularization strength runs against complexity: increasing λ adds bias and removes variance.',
  sum: ['Richer models lower bias and raise variance.', 'The best complexity sits in between, at the bottom of the U.'],
  sticker: 'Draw a falling bias² curve, a rising variance curve, and their U-shaped sum with the minimum marked.'
},
51105: {
  t: 'Diagnosing high variance and high bias', src: 'CS 4780 L11',
  for: 'Before fixing a poor classifier, decide whether it suffers from variance or bias; the remedies are different.',
  idea: [
    'Fix a target error ε. A model has **high variance** when its training error is far below its test error, typically with training error below ε and test error above ε. Remedies are **more training data**, a **less complex** model, or **bagging**.',
    'A model has **high bias** when even its training error is above ε, with the test error close to it. Remedies are a **more complex** model, such as kernels or non-linear models, **more features**, or **boosting**. Plotting both errors against the training set size shows which case holds.'
  ],
  box: '\\text{high variance: }\\ \\epsilon_{TR}\\ll\\epsilon_{TE},\\qquad \\text{high bias: }\\ \\epsilon_{TR}>\\epsilon',
  syms: [['\\epsilon_{TR}', 'the training error'], ['\\epsilon_{TE}', 'the test error'], ['\\epsilon', 'the target error we want to reach']],
  ex: 'The target is ε = 0.05. Model A has training error 0.01 and test error 0.12. Model B has training error 0.15 and test error 0.16. Diagnose each.',
  steps: ['A: the training error 0.01 is below ε.', 'A: the gap to the test error, 0.11, is large, so A has high variance.', 'B: the training error 0.15 already exceeds ε.', 'B: the gap is only 0.01, so B has high bias.'],
  ans: 'A needs more data, a simpler model or bagging. B needs a richer model, more features or boosting.',
  wrong: 'More data does not cure high bias: both curves level off above ε.',
  sum: ['A big train–test gap means variance; a high training error means bias.', 'Pick the remedy that matches the diagnosis.'],
  sticker: 'Draw two panels of error against training set size: a wide gap between the curves, and two close curves above a dotted line ε.'
},

/* ---------- Topic 12 · Model selection and cross-validation ---------- */
51201: {
  t: 'Hyperparameters and the validation curve', src: 'CS 4780 L12',
  for: 'λ, C, k and tree depth are not learned by the optimiser. This page is how to choose them.',
  idea: [
    'In ERM the weights 𝐰 are **parameters**, learned by minimising the objective, while λ is a **hyperparameter**, set from outside. Training error cannot choose λ: it increases with λ, so it always prefers λ = 0, the most complex model.',
    '**Occam’s razor** says the simplest explanation of the data is preferred, but not one simpler than the data allow. In practice we train one model for each λ on the training split, measure its error on a separate **validation split**, and keep the λ with the smallest validation error. Small λ overfits and large λ underfits, so the validation curve is U-shaped.'
  ],
  box: '\\lambda^*=\\operatorname*{argmin}_{\\lambda}\\ \\epsilon_{VA}(\\mathbf w_\\lambda),\\qquad \\mathbf w_\\lambda=\\operatorname*{argmin}_{\\mathbf w}\\ \\epsilon_{TR}(\\mathbf w)+\\lambda\\,r(\\mathbf w)',
  syms: [['\\lambda^*', 'the chosen hyperparameter'], ['\\epsilon_{VA}', 'the validation error'], ['\\mathbf w_\\lambda', 'the weights trained with hyperparameter λ'], ['\\epsilon_{TR}', 'the training loss'], ['r(\\mathbf w)', 'the regularizer']],
  ex: 'Ridge with one weight on training data (1, 1), (2, 3), (3, 2), so w_λ = 13/(14 + λ). One validation point is (4, 3). Compare λ = 0, 4 and 20.',
  steps: ['Weights: 0.929, 0.722 and 0.382.', 'Training sums of squares: 1.93, 2.52 and 6.11, rising with λ.', 'Validation predictions at x = 4: 3.71, 2.89 and 1.53.', 'Validation squared errors: 0.510, 0.012 and 2.163.'],
  ans: 'Training error picks λ = 0; validation error picks λ = 4.',
  wrong: 'Choosing λ by training error always returns λ = 0.',
  sum: ['Hyperparameters are chosen on held-out data, never on training error.', 'The validation curve is U-shaped; take its minimum.'],
  sticker: 'Draw a rising training-error curve and a U-shaped validation curve against log λ, with the minimum marked λ*.'
},
51202: {
  t: 'K-fold cross-validation', src: 'CS 4780 L12 · ESL §7.10',
  for: 'Cross-validation lets every training point serve for both fitting and checking, which matters most when data are scarce.',
  idea: [
    'Split the training data into K disjoint **folds**. For each candidate λ and each fold k, train on all the other folds and record the error on fold k. The **cross-validation error** of λ is the average of these K held-out errors; their spread gives a standard deviation too.',
    'Choose the λ with the smallest cross-validation error, then **retrain on all the data**. Each candidate costs K trainings. With K = n, every fold is a single point; this is **leave-one-out cross-validation** (LOOCV), useful for very small data sets. The test set stays outside the whole procedure.'
  ],
  box: '\\epsilon_\\lambda=\\frac1K\\sum_{k=1}^{K}\\epsilon_{k,\\lambda},\\qquad \\lambda^*=\\operatorname*{argmin}_{\\lambda}\\ \\epsilon_\\lambda',
  syms: [['K', 'the number of folds'], ['\\epsilon_{k,\\lambda}', 'the error on fold k of the model trained without fold k'], ['\\epsilon_\\lambda', 'the cross-validation error of λ'], ['\\lambda^*', 'the chosen hyperparameter']],
  ex: 'Data (1, 1), (2, 3), (3, 2), (4, 5); one-weight ridge, w = Σxy/(Σx² + λ). Use folds {x = 1, 3} and {x = 2, 4} to compare λ = 0 and λ = 10.',
  steps: ['λ = 0, train on 2, 4: w = 26/20 = 1.3; mean error on 1, 3 is (0.09 + 3.61)/2 = 1.85.', 'λ = 0, train on 1, 3: w = 7/10 = 0.7; mean error on 2, 4 is (2.56 + 4.84)/2 = 3.70.', 'So ε₀ = (1.85 + 3.70)/2 ≈ 2.78.', 'λ = 10: w = 26/30 ≈ 0.867 gives 0.189, and w = 7/20 = 0.35 gives 9.125.', 'So ε₁₀ = (0.189 + 9.125)/2 ≈ 4.66.'],
  ans: 'λ* = 0; then retrain on all four points.',
  wrong: 'The cross-validation error of the chosen λ is optimistic; report a separate test error.',
  sum: ['Each fold is held out once; average the held-out errors.', 'K = n is leave-one-out.'],
  sticker: 'Draw five stacked bars, each split into five blocks, with a different block shaded grey in each row.'
},
51203: {
  t: 'Telescopic search', src: 'CS 4780 L12',
  for: 'The right λ may lie anywhere from 10⁻⁵ to 10². Telescopic search finds it with few trainings.',
  idea: [
    '**Telescopic search** tunes one hyperparameter in two stages. The **coarse** stage tries one value per order of magnitude, for example 10⁻⁵, 10⁻⁴, up to 10². The **fine** stage tries a linear grid around the best coarse value λ°, for example 0.2λ°, 0.4λ°, up to 1.8λ°.',
    'Each candidate is scored on the validation set or by cross-validation. The method uses far fewer trainings than a fine grid over every scale. It assumes the validation error is reasonably smooth in λ; a narrow optimum between two coarse values can be missed.'
  ],
  box: '\\lambda\\in\\{10^{-5},\\ldots,10^{2}\\}\\ \\longrightarrow\\ \\lambda^{\\circ}\\ \\longrightarrow\\ \\lambda\\in\\lambda^{\\circ}\\cdot\\{0.2,0.4,\\ldots,1.8\\}',
  syms: [['\\lambda', 'the hyperparameter being tuned'], ['\\lambda^{\\circ}', 'the best value of the coarse stage']],
  ex: 'Suppose the validation error is 0.1 + 0.01 (ln(λ/12))². Run both stages.',
  steps: ['Coarse: λ = 0.1 gives 0.329, λ = 1 gives 0.162, λ = 10 gives 0.1003, λ = 100 gives 0.145.', 'The best coarse value is λ° = 10.', 'Fine grid: 2, 4, …, 18; for example 8 gives 0.1016, 12 gives 0.1000 and 14 gives 0.1002.', 'The best fine value is 12.', 'Total trainings: 8 coarse plus 9 fine, which is 17.'],
  ans: 'λ* = 12 after only 17 trainings.',
  wrong: 'Zoom in only once the coarse curve has a clear minimum; with too few coarse values a narrow optimum can fall between them.',
  sum: ['First search over powers of ten, then linearly around the best.', 'It covers many scales with few trainings.'],
  sticker: 'Draw a log axis with eight coarse ticks, circle the tick at 10, and below it an enlarged linear axis from 2 to 18.'
},
51204: {
  t: 'Grid search and random search', src: 'CS 4780 L12',
  for: 'With several hyperparameters, how the candidates are placed matters as much as how many there are.',
  idea: [
    '**Grid search** fixes a set of values for each hyperparameter and tries every combination. It is systematic, but its cost is the product of the numbers of values, so it grows **exponentially** with the number of hyperparameters.',
    '**Random search** samples each hyperparameter at random within a range. With the same budget of N runs it tests N distinct values of every hyperparameter instead of only a few. This pays off when the model is insensitive to some hyperparameters: a grid keeps repeating the same values of the important one. Both are scored by validation or cross-validation.'
  ],
  box: '\\text{grid: }\\prod_{j=1}^{p}m_j\\ \\text{runs},\\qquad \\text{random: }N\\ \\text{runs with }N\\text{ distinct values of each hyperparameter}',
  syms: [['p', 'the number of hyperparameters'], ['m_j', 'the number of grid values for hyperparameter j'], ['N', 'the budget of random runs']],
  ex: 'Two hyperparameters, a budget of 9 runs, and only the first one matters. Its good values fill 10 % of its range. Compare a 3 × 3 grid with 9 random settings.',
  steps: ['The grid tests only 3 distinct values of the important hyperparameter.', 'If the good region falls anywhere, the grid hits it with probability about 3 × 0.1 = 0.3.', 'Random search tests 9 distinct values.', 'It misses with probability 0.9⁹ ≈ 0.387, so it hits with probability ≈ 0.613.'],
  ans: 'Random search finds the good region with probability ≈ 0.61, the grid ≈ 0.30.',
  wrong: 'Random search is not worse for being random; on the same budget it explores each single hyperparameter more densely.',
  sum: ['Grid search is systematic but exponential in the number of hyperparameters.', 'Random search covers each hyperparameter more densely.'],
  sticker: 'Draw a 3 × 3 grid of dots and nine scattered dots side by side, and project each set onto the horizontal axis.'
},
51205: {
  t: 'Early stopping', src: 'CS 4780 L12',
  for: 'Early stopping regularizes iterative training without adding any term to the objective; it is standard for neural networks and boosting.',
  idea: [
    '**Early stopping** halts gradient descent after M steps, even before convergence. The number of steps M is a **hyperparameter**: we monitor the validation error during training and keep the weights from the step where it is lowest.',
    'Training error keeps falling with more steps, but after a while the validation error starts rising, because the weights now fit quirks of the training set. Starting from 𝐰 = 0, fewer steps keep 𝐰 small, so stopping early acts as an implicit **regularizer** that limits the effective complexity of the model.'
  ],
  box: 'M^*=\\operatorname*{argmin}_{M\\ge0}\\ \\epsilon_{VA}\\big(\\mathbf w^{(M)}\\big)',
  syms: [['M', 'the number of gradient steps taken'], ['\\mathbf w^{(M)}', 'the weights after M steps'], ['\\epsilon_{VA}', 'the validation error'], ['M^*', 'the chosen stopping point']],
  ex: 'Gradient descent on the training loss (w − 3)² from w = 0 with α = 0.25. The validation loss is (w − 2.5)². When should we stop?',
  steps: ['Each step halves the distance to 3, so w = 1.5, 2.25, 2.625, 2.8125.', 'Training loss: 2.25, 0.5625, 0.1406, 0.0352, always falling.', 'Validation loss: 1, 0.0625, 0.0156, 0.0977.', 'The validation loss is smallest at M = 3.'],
  ans: 'Stop at M* = 3 with w = 2.625; continuing fits the training set’s quirk.',
  wrong: 'M* is chosen on validation data, so the validation error at M* is optimistic; report the test error separately.',
  sum: ['Stop training where the validation error is lowest.', 'Fewer steps keep 𝐰 small, which regularizes.'],
  sticker: 'Draw a falling training curve and a U-shaped validation curve against steps, with a vertical line at the minimum.'
}

});
