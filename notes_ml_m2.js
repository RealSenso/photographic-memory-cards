/* ML notebook notes rewritten from the Manim lectures, group 2 (overrides notes_ml_a/b/c by card id) */
window.NOTES_ML = Object.assign(window.NOTES_ML || {}, {
50401: {
  t: "Generative and discriminative learning",
  src: "CS 4780 L4 · video T04 part 1, 0:00",
  for: "The Bayes optimal classifier needs P(y | 𝐱), which we never know; this topic estimates probabilities from D and plugs them in, in one of two ways.",
  idea: [
    "**Generative learning** models the joint P(X, Y) = P(X | Y) P(Y): how each kind of mango looks (softness of sweet ones, of sour ones) and how common each kind is. It can even sample new mangoes, and it reaches the verdict through **Bayes’ rule**. **Discriminative learning** models only the verdict P(Y | X) and assumes nothing about 𝐱. Naive Bayes is generative, logistic regression discriminative.",
    "Two softness bells with the same σ² give P(sweet | x) = σ(wx + b): the x² terms cancel, so this generative model secretly is logistic regression. Both pictures put the boundary at the same place. Generative needs less data if its assumptions hold; discriminative usually ends with lower error (Ng and Jordan 2002).",
    "Worked case from the lecture: a generative model gives P(𝐱 | sweet) = 0.02, P(𝐱 | sour) = 0.01 with base rates 0.3 and 0.7. The numerators are 0.006 and 0.007, so P(sweet | 𝐱) = 0.006/0.013 ≈ 0.46 and the mango is called sour, although its looks are twice as typical of sweet: the base rate decides."
  ],
  box: "\\begin{aligned}&\\text{generative: } P(X,Y)=P(X\\mid Y)\\,P(Y),\\qquad \\text{discriminative: } P(Y\\mid X)\\\\&P(y\\mid\\mathbf x)=\\frac{P(\\mathbf x\\mid y)P(y)}{\\sum_{y'}P(\\mathbf x\\mid y')P(y')},\\qquad h(\\mathbf x)=\\arg\\max_y P(y\\mid\\mathbf x)\\\\&P(y{=}1\\mid x)=\\frac{1}{1+e^{-(wx+b)}},\\quad w=\\frac{\\mu_1-\\mu_0}{\\sigma^2},\\quad b=\\frac{\\mu_0^2-\\mu_1^2}{2\\sigma^2}+\\log\\frac{\\pi}{1-\\pi}\\end{aligned}",
  syms: [
    ["P(X\\mid Y)","the looks of each class"],
    ["P(Y)","the base rate of each class"],
    ["P(y\\mid\\mathbf x)","the verdict: chance of label y given x"],
    ["\\mu_1,\\ \\mu_0,\\ \\sigma^2","sweet and sour means, shared variance"],
    ["\\pi","P(y = 1), the share of sweet mangoes"],
    ["w,\\ b","slope and offset of the implied logistic model"]
  ],
  wrong: "“Generative” means the model can generate inputs 𝐱, not better predictions; and its boundary is where P(𝐱 | 1)π₁ = P(𝐱 | 0)π₀, not where the likelihoods alone tie.",
  sum: [
    "Generative: P(𝐱 | y)P(y), then Bayes’ rule. Discriminative: P(y | 𝐱) directly.",
    "Equal-variance Gaussians give a logistic posterior: same model, seen twice."
  ],
  sticker: "Left: sour and sweet softness bells with sampled dots; right: the S-curve P(sweet | x); one dashed boundary through both."
},

50402: {
  t: "Maximum likelihood: the share of sweet mangoes",
  src: "CS 4780 L4 · video T04 part 2, 1:32",
  for: "MLE turns a sample into a parameter estimate: choose the parameter under which the data you saw are most probable.",
  idea: [
    "You bite into n = 10 mangoes from a crate: 4 sweet, 6 sour. Model: each mango is sweet independently with unknown share θ. The **likelihood** P(D; θ) is a curve over θ; its peak is the **maximum likelihood estimate** θ̂_MLE = argmax P(D; θ). The semicolon says θ is a fixed constant, not random.",
    "**The recipe** for every MLE question: write the likelihood (i.i.d. ⇒ a product), take logs (product becomes a sum and stops underflowing), set the derivative to zero (Lagrange if there is a constraint), check it is a maximum and allowed. For a Gaussian, μ̂ = x̄ and σ̂² = (1/n)Σ(xᵢ − x̄)², which is biased by (n − 1)/n.",
    "For the crate: 4 log θ + 6 log(1 − θ) has slope 4/θ − 6/(1 − θ) = 0 at θ = 0.4, and the second derivative −4/θ² − 6/(1 − θ)² is negative, so it is a maximum. P(D; 0.4) = 210 · 0.4⁴ · 0.6⁶ = 0.251, against 0.205 at θ = 0.5 and 0.200 at θ = 0.3. MLE is **invariant**: the MLE of σ is √σ̂². It can be biased yet consistent, since (n − 1)/n → 1."
  ],
  box: "\\begin{aligned}&\\hat\\theta_{\\mathrm{MLE}}=\\arg\\max_\\theta P(D;\\theta),\\qquad P(D;\\theta)=\\tbinom{n}{n_H}\\theta^{n_H}(1-\\theta)^{n_T}\\\\&\\frac{n_H}{\\theta}-\\frac{n_T}{1-\\theta}=0\\ \\Rightarrow\\ \\hat\\theta_{\\mathrm{MLE}}=\\frac{n_H}{n_H+n_T}\\\\&\\hat\\mu=\\frac1n\\sum_i x_i,\\qquad \\hat\\sigma^2=\\frac1n\\sum_i(x_i-\\hat\\mu)^2,\\qquad \\mathbb E[\\hat\\sigma^2]=\\frac{n-1}{n}\\sigma^2\\end{aligned}",
  syms: [
    ["\\theta","the share of sweet mangoes in the crate"],
    ["n_H,\\ n_T","sweet and sour counts, n = n_H + n_T"],
    ["P(D;\\theta)","the likelihood; θ fixed, not random"],
    ["\\hat\\mu,\\ \\hat\\sigma^2","Gaussian MLEs: sample mean and variance"],
    ["x_i","the i-th observation (sweetness in °Brix)"]
  ],
  wrong: "MLE trusts the tasting completely: 0 sweet of 3 gives θ̂ = 0, “sweet mangoes are impossible”.",
  sum: [
    "MLE = argmax of the likelihood; for a coin it is the observed share.",
    "Recipe: product, log, derivative = 0, check the maximum."
  ],
  sticker: "The likelihood curve for 4 sweet of 10 over θ ∈ [0, 1], peak marked at θ = 0.4 with height 0.251."
},

50403: {
  t: "When MLE overfits: hallucinated counts",
  src: "CS 4780 L4 · video T04 part 3, 3:23",
  for: "With little data MLE swears by a lucky sample; imagined counts inject a prior belief and fade as real data grows.",
  idea: [
    "The first five mangoes from a new crate are all sweet. MLE says θ̂ = 5/5 = 1: “this crate has no sour mango”. The fix is to pretend you also tasted m sweet and m sour mangoes that exist only in your head. With **Laplace smoothing**, m = 1, the estimate is 6/7 ≈ 0.857: optimistic, but no longer certain.",
    "The smoothed estimate is a **weighted average** of the tasted share and the belief ½, with weight n/(n + 2m) on the data. As n grows the imagined mangoes stop mattering. For K outcomes add m to every count: θ̂ₖ = (nₖ + m)/(n + Km), never exactly 0, which naive Bayes needs. The next two cards derive this from a prior.",
    "Lecture numbers: five sweet of five gives MLE 5/5 = 1, while m = 1 gives (5 + 1)/(5 + 2) = 6/7 ≈ 0.857. For a crate that is truly 40% sweet every smoothed curve starts at ½ and drifts down to 0.4; bigger m is slower to move. The trap: a crate truly 10% sweet, 1 sweet of 3 tasted, m = 20 gives 21/43 ≈ 0.49, farther from 0.1 than the MLE 1/3."
  ],
  box: "\\begin{aligned}&\\hat\\theta=\\frac{n_H+m}{n_H+n_T+2m}\\ \\xrightarrow{\\,n\\to\\infty\\,}\\ \\frac{n_H}{n_H+n_T}\\\\&\\hat\\theta=\\frac{n}{n+2m}\\cdot\\frac{n_H}{n}+\\frac{2m}{n+2m}\\cdot\\frac12\\\\&K\\text{ outcomes: }\\ \\hat\\theta_k=\\frac{n_k+m}{n+Km}\\end{aligned}",
  syms: [
    ["m","imagined mangoes of each kind (m = 1: Laplace)"],
    ["n=n_H+n_T","real mangoes tasted"],
    ["\\tfrac{n_H}{n}","the MLE, the tasted share"],
    ["n_k,\\ K","count of outcome k, number of outcomes"]
  ],
  wrong: "Imagined counts help only if the belief is reasonable: with small n a confident wrong belief misleads as badly as MLE.",
  sum: [
    "Add m imagined counts per outcome: θ̂ = (n_H + m)/(n + 2m).",
    "It is a data-versus-belief average; the data win as n grows."
  ],
  sticker: "Estimate against real tastings n for m = 0, 1, 5, 20: every smoothed curve starts at ½ and drifts down to the true 0.4."
},

50404: {
  t: "The Bayesian view: prior, likelihood, posterior",
  src: "CS 4780 L4 · video T04 part 4, 4:37",
  for: "Treating θ as a random variable lets a belief before tasting (the prior) combine with the data into a belief after tasting (the posterior).",
  idea: [
    "Frequentists keep θ fixed and write P(D; θ). The Bayesian writes P(θ) for the **prior** and P(θ | D) for the **posterior**, linked by Bayes’ rule. The evidence P(D) has no θ, so posterior ∝ likelihood × prior.",
    "For a share θ ∈ [0, 1] the **Beta prior** θ^(α−1)(1 − θ)^(β−1)/B(α, β) is flexible: α = β = 1 is flat; its mean is α/(α + β) and its mode (α − 1)/(α + β − 2). It is **conjugate** to the binomial: the posterior is again a Beta, so add the sweet count to α and the sour count to β. The posterior lies between prior and data and is narrower than both; for K outcomes the Dirichlet plays the same role.",
    "The crate: prior Beta(3, 3) from last season, tasting 4 sweet and 6 sour. Multiply θ⁴(1 − θ)⁶ · θ²(1 − θ)² = θ⁶(1 − θ)⁸, which is Beta(7, 9): peak 6/14 ≈ 0.43, between the prior peak 0.5 and the data 0.4. Its variance αβ/((α + β)²(α + β + 1)) shrinks like 1/n, and updating one mango at a time gives the same posterior as all at once."
  ],
  box: "\\begin{aligned}&P(\\theta\\mid D)=\\frac{P(D\\mid\\theta)P(\\theta)}{P(D)}\\propto P(D\\mid\\theta)P(\\theta),\\qquad P(D)=\\int_0^1P(D\\mid\\theta)P(\\theta)\\,d\\theta\\\\&P(\\theta)=\\frac{\\theta^{\\alpha-1}(1-\\theta)^{\\beta-1}}{B(\\alpha,\\beta)},\\quad B(\\alpha,\\beta)=\\frac{\\Gamma(\\alpha)\\Gamma(\\beta)}{\\Gamma(\\alpha+\\beta)},\\quad \\text{mean }\\tfrac{\\alpha}{\\alpha+\\beta},\\ \\text{mode }\\tfrac{\\alpha-1}{\\alpha+\\beta-2}\\\\&P(\\theta\\mid D)\\propto\\theta^{n_H+\\alpha-1}(1-\\theta)^{n_T+\\beta-1}\\ \\Rightarrow\\ \\mathrm{Beta}(n_H+\\alpha,\\ n_T+\\beta)\\end{aligned}",
  syms: [
    ["P(\\theta)","the prior, Beta(α, β): belief before tasting"],
    ["P(\\theta\\mid D)","the posterior: belief after tasting"],
    ["P(D\\mid\\theta)","the likelihood"],
    ["P(D)","the evidence, a normaliser without θ"],
    ["\\alpha,\\ \\beta","the two knobs of the Beta"],
    ["B,\\ \\Gamma","the Beta and Gamma functions"]
  ],
  wrong: "The posterior is Beta(n_H + α, n_T + β), not Beta(n_H + α − 1, …): add 1 to each exponent of the kernel.",
  sum: [
    "Posterior ∝ likelihood × prior; a Beta prior gives a Beta posterior.",
    "Update rule: sweet count to α, sour count to β."
  ],
  sticker: "Prior Beta(3, 3) (peak 0.5), likelihood θ⁴(1 − θ)⁶ (peak 0.4) and the narrower posterior Beta(7, 9) (peak 0.43) on one θ-axis."
},

50405: {
  t: "Maximum a posteriori (MAP): the posterior’s peak",
  src: "CS 4780 L4 · video T04 part 5, 6:21",
  for: "When you must report one number, MAP reports the top of the posterior curve: the MLE objective plus a log-prior term.",
  idea: [
    "**MAP** maximises P(θ | D) ∝ P(D | θ)P(θ); P(D) drops and logs keep the argmax, so it maximises log-likelihood + log-prior. With a Beta prior the prior looks exactly like extra counts: **α − 1 imagined sweet and β − 1 imagined sour mangoes**.",
    "Reading the formula: α = β = 1 (flat) gives MAP = MLE; α = β = 2 gives (n_H + 1)/(n + 2), **Laplace smoothing**. MAP is a weighted average of the MLE and the prior mode, with weights n and α + β − 2, and the data win as n grows. The log-prior ignores the data and penalises strange θ: the seed of a **regularizer**.",
    "Crate with prior Beta(3, 3): (4 + 3 − 1)/(10 + 3 + 3 − 2) = 6/14 = 0.4286, or (10/14)(0.4) + (4/14)(0.5), against MLE 0.4. With n = 100 and 1000 it is 42/104 = 0.404 and 402/1004 = 0.4004: the data take over. Risk: a crate truly 10% sweet, prior Beta(21, 21), 1 sweet of 3 gives 21/43 = 0.488 against MLE 0.333. MAP is a mode: with a flat prior on the log-odds it becomes (n_H + 1)/(n + 2)."
  ],
  box: "\\begin{aligned}&\\hat\\theta_{\\mathrm{MAP}}=\\arg\\max_\\theta P(\\theta\\mid D)=\\arg\\max_\\theta\\ \\log P(D\\mid\\theta)+\\log P(\\theta)\\\\&\\hat\\theta_{\\mathrm{MAP}}=\\frac{n_H+\\alpha-1}{n_H+n_T+\\alpha+\\beta-2}\\\\&\\hat\\theta_{\\mathrm{MAP}}=\\frac{n}{n+s}\\,\\hat\\theta_{\\mathrm{MLE}}+\\frac{s}{n+s}\\,\\theta_{\\text{prior mode}},\\qquad s=\\alpha+\\beta-2\\end{aligned}",
  syms: [
    ["P(D\\mid\\theta)","the likelihood (θ random: a bar, not a semicolon)"],
    ["P(\\theta)","the Beta(α, β) prior"],
    ["\\alpha-1,\\ \\beta-1","imagined sweet and sour mangoes"],
    ["s","total imagined mangoes"],
    ["\\theta_{\\text{prior mode}}","peak of the prior"]
  ],
  wrong: "Laplace’s (n_H + 1)/(n + 2) is MAP with α = β = 2, not α = β = 1; and MAP is not the posterior mean.",
  sum: [
    "MAP = posterior peak = MLE with α − 1 and β − 1 extra counts.",
    "The hunch nudges, the data decide."
  ],
  sticker: "Prior (dashed) and posterior (solid) over θ, MAP 0.429 at the posterior peak just right of the thin MLE line at 0.4."
},

50406: {
  t: "The posterior predictive: every θ votes",
  src: "CS 4780 L4 · video T04 part 6, 8:17",
  for: "The question you care about is whether the next mango is sweet; the fully Bayesian answer averages over every plausible θ instead of picking one.",
  idea: [
    "MLE and MAP pick one share, then predict with it. The **posterior predictive** lets every θ vote: each voter says sweet with chance θ, weighted by the posterior. By the sum rule, P(y | D) = ∫ P(y | θ)P(θ | D) dθ (given θ the next mango ignores D). For a Beta(a, b) posterior the integral is B(a + 1, b)/B(a, b) = a/(a + b), the **posterior mean**: counts plus knobs, no minus ones.",
    "Laplace’s **rule of succession**: with a flat prior the mean is (n_H + 1)/(n + 2). Averaging is not plugging in: two future sweet mangoes have probability E[θ² | D], larger than (E[θ | D])² by the posterior variance. Usually the integral has no closed form (sampling, MCMC), which is why MLE and MAP are the everyday tools.",
    "Crate posterior Beta(7, 9): P(next sweet) = 7/16 = 0.4375 (MAP 0.4286, MLE 0.4). Both of the next two sweet: E[θ²] = 7·8/(16·17) = 0.2059, against the plug-in (7/16)² = 0.1914; the gap 0.0145 is Var[θ | D]. Five sweet in a row with Beta(2, 2): MLE 1, MAP 6/7, predictive 7/9."
  ],
  box: "\\begin{aligned}&P(y\\mid D)=\\int P(y\\mid\\theta)\\,P(\\theta\\mid D)\\,d\\theta,\\qquad P(y\\mid\\mathbf x,D)=\\int P(y\\mid\\mathbf x,\\theta)P(\\theta\\mid D)\\,d\\theta\\\\&P(\\text{sweet}\\mid D)=\\frac{B(a+1,b)}{B(a,b)}=\\frac{a}{a+b}=\\frac{n_H+\\alpha}{n_H+n_T+\\alpha+\\beta}\\\\&\\mathbb E[\\theta^2\\mid D]=\\frac{a(a+1)}{(a+b)(a+b+1)},\\qquad P(y\\mid\\mathbf x,D)\\approx\\frac1S\\sum_{s=1}^S P(y\\mid\\mathbf x,\\theta_s)\\end{aligned}",
  syms: [
    ["P(\\theta\\mid D)","the posterior Beta(a, b)"],
    ["a,\\ b","n_H + α and n_T + β"],
    ["\\theta","one voter: its chance of saying sweet"],
    ["\\theta_s","samples drawn from the posterior"],
    ["S","number of Monte Carlo samples"]
  ],
  wrong: "Mean (n_H + α)/(n + α + β) and MAP (n_H + α − 1)/(n + α + β − 2) differ; and E[θ² | D] ≠ E[θ | D]².",
  sum: [
    "Predictive = average prediction over the posterior.",
    "For a Beta posterior it is the posterior mean."
  ],
  sticker: "Posterior Beta(7, 9) as voter bars over θ, with MLE 0.4, MAP 0.429 and the posterior mean 0.4375 marked on the axis."
},

50407: {
  t: "MLE, MAP and Bayes in machine learning",
  src: "CS 4780 L4 · video T04 part 7, 10:08",
  for: "The three estimators reappear in every model: a loss is a negative log-likelihood, a regularizer is a negative log-prior.",
  idea: [
    "Three sellers. One trusts only today’s tasting (**MLE**). One also remembers last season and refuses outlandish guesses (**MAP**). One never settles on a guess and lets every plausible θ vote (**Bayes**). As n grows all three agree.",
    "In regression, yᵢ = 𝐰ᵀ𝐱ᵢ + εᵢ with Gaussian noise makes −log-likelihood a sum of squared errors, so MLE is **least squares**. A Gaussian prior 𝐰 ∼ N(𝟎, τ²I) adds ‖𝐰‖²/(2τ²): MAP is **ridge** with λ = σ²/τ². A Laplace prior gives the ℓ₁ penalty, the **lasso**. Naive Bayes (counts plus smoothing) and logistic regression (log-loss plus λ‖𝐰‖²) follow the same pattern. A narrow prior means a big λ and strong shrinkage; with fixed λ the data term grows with n and dominates.",
    "Lecture sweep: x = (1, 2, 3), y = (1.5, 2.5, 4.2), y ≈ wx. Σxᵢyᵢ = 19.1 and Σxᵢ² = 14, so the least-squares weight is 19.1/14 = 1.364 and the ridge weight 19.1/(14 + λ); at λ = 14 it halves to 0.682, and a very strong prior squeezes it to 0."
  ],
  box: "\\begin{aligned}&\\hat{\\mathbf w}_{\\mathrm{MLE}}=\\arg\\min_{\\mathbf w}\\sum_i(y_i-\\mathbf w^\\top\\mathbf x_i)^2=(X^\\top X)^{-1}X^\\top\\mathbf y\\\\&\\hat{\\mathbf w}_{\\mathrm{MAP}}=\\arg\\min_{\\mathbf w}\\sum_i(y_i-\\mathbf w^\\top\\mathbf x_i)^2+\\lambda\\|\\mathbf w\\|_2^2=(X^\\top X+\\lambda I)^{-1}X^\\top\\mathbf y,\\quad \\lambda=\\frac{\\sigma^2}{\\tau^2}\\\\&\\text{Laplace prior}\\Rightarrow+\\lambda\\|\\mathbf w\\|_1;\\qquad \\text{Bayes: }P(y\\mid\\mathbf x,D)=\\int P(y\\mid\\mathbf x,\\mathbf w)P(\\mathbf w\\mid D)\\,d\\mathbf w\\end{aligned}",
  syms: [
    ["y_i=\\mathbf w^\\top\\mathbf x_i+\\varepsilon_i","label = line + noise ε ∼ N(0, σ²)"],
    ["\\mathbf w\\sim\\mathcal N(\\mathbf 0,\\tau^2I)","Gaussian prior on the weights"],
    ["\\lambda","penalty strength"],
    ["X,\\ \\mathbf y","data matrix and label vector"],
    ["\\|\\mathbf w\\|_1","sum of absolute weights (lasso)"]
  ],
  wrong: "A Gaussian prior gives ℓ₂ (ridge) and a Laplace prior gives ℓ₁ (lasso), not the other way round; P(D; θ) versus P(D | θ) signals whether θ is random.",
  sum: [
    "Least squares = Gaussian MLE; ridge = MAP with a Gaussian prior.",
    "Loss = −log-likelihood, regularizer = −log-prior."
  ],
  sticker: "Ridge sweep for y ≈ wx: data fit, penalty λw² and their total against w; the minimum slides from 1.364 to 0.682 at λ = 14."
},

50501: {
  t: "The Bayes classifier by counting, and why it fails",
  src: "CS 4780 L5 · video T05 part 1, 0:00",
  for: "Estimating P(y | 𝐱) by counting exact look-alikes is the MLE, and it collapses as soon as there are more than a few features.",
  idea: [
    "Plug an estimate into h*(𝐱) = argmax P(y | 𝐱): let **B** be the tasted mangoes with exactly the look 𝐱 and **C** those of them that were sweet; estimate P(sweet | 𝐱) = |C|/|B|. This is the **MLE** of a giant die with one face per (𝐱, y): Lagrange gives θ̂ₖ = nₖ/n, and the 1/n cancels in the ratio.",
    "The failure is the **curse of dimensionality**. With K levels per feature there are Kᵈ cells, so E|B| = n/Kᵈ and P(|B| = 0) ≈ e^(−n/Kᵈ). The fix flips the question with Bayes’ rule and adds one assumption that splits P(𝐱 | y) into d one-dimensional pieces: naive Bayes.",
    "Lecture numbers, n = 1000 and K = 10: d = 2 gives E|B| = 10 and P(empty) ≈ 4.5 × 10⁻⁵; d = 4 gives E|B| = 0.1 and an empty cell 90% of the time; d = 7 gives 10⁻⁴, no twin ever. The parameter count agrees: d = 30 binary words need 2³¹ − 1 ≈ 2.1 × 10⁹ numbers."
  ],
  box: "\\begin{aligned}&\\hat P(y\\mid\\mathbf x)=\\frac{\\sum_i I(\\mathbf x_i=\\mathbf x\\wedge y_i=y)}{\\sum_i I(\\mathbf x_i=\\mathbf x)}=\\frac{|C|}{|B|}\\\\&\\max_\\theta\\sum_k n_k\\log\\theta_k\\ \\text{ s.t. }\\sum_k\\theta_k=1\\ \\Rightarrow\\ \\hat\\theta_k=\\frac{n_k}{n}\\\\&\\mathbb E|B|=\\frac{n}{K^d},\\qquad P(|B|=0)\\approx e^{-n/K^d}\\end{aligned}",
  syms: [
    ["B","training points with exactly the look x"],
    ["C","the points of B with label y"],
    ["\\theta_k,\\ n_k","chance and count of die face k = (x, y)"],
    ["K^d","number of cells: K levels, d features"],
    ["n","training set size"]
  ],
  wrong: "The counting estimate is not biased; it is undefined (0/0) or wildly noisy because exact matches vanish exponentially in d.",
  sum: [
    "Counting look-alikes is the MLE of P(y | 𝐱).",
    "With many features no twin exists: E|B| = n/Kᵈ."
  ],
  sticker: "A 10 × 10 colour–softness grid with sweet and sour dots; the query cell highlighted, many cells empty."
},

50502: {
  t: "The naive Bayes assumption and classifier",
  src: "CS 4780 L5 · video T05 part 2, 1:38",
  for: "Assuming the features independent given the label turns one impossible d-dimensional estimate into d easy one-dimensional ones.",
  idea: [
    "Bayes’ rule gives P(y | 𝐱) ∝ P(𝐱 | y)P(y). The **naive Bayes assumption** says P(𝐱 | y) = ∏ P(x_α | y): once the taste is known, colour says nothing more about smell. In the graphical model arrows run from y to each clue and none between clues. The classifier drops P(𝐱), uses the product and takes logs, because 1000 words at 10⁻³ each give 10⁻³⁰⁰⁰, which **underflows** to 0.",
    "It cuts 2 147 483 646 parameters (d = 30 binary features) to 60. NB is a **generative model**: it can sample fake mangoes. **Conditionally independent ≠ independent**: clues driven by the hidden taste are correlated overall. NB works even when the assumption is false because only the argmax must be right; its probabilities are overconfident.",
    "The lecture’s example: P(sweet) = 0.5, P(yellow | sweet) = 0.9, P(yellow | sour) = 0.2, P(fragrant | sweet) = 0.8, P(fragrant | sour) = 0.1. Then P(Y) = 0.55, P(F) = 0.45 and P(Y, F) = 0.37, far from P(Y)P(F) = 0.2475, although the NB model holds exactly. Proof pattern (CMU 10-601 S09 Q1C): chain rule, substitute, cancel the nonzero factor."
  ],
  box: "\\begin{aligned}&P(\\mathbf x\\mid y)=\\prod_{\\alpha=1}^d P(x_\\alpha\\mid y),\\qquad \\hat\\pi_c=\\frac1n\\sum_i I(y_i=c)\\\\&h(\\mathbf x)=\\arg\\max_y\\frac{P(\\mathbf x\\mid y)P(y)}{P(\\mathbf x)}=\\arg\\max_y\\prod_{\\alpha}P(x_\\alpha\\mid y)\\,P(y)\\\\&\\phantom{h(\\mathbf x)}=\\arg\\max_y\\ \\sum_{\\alpha=1}^d\\log P(x_\\alpha\\mid y)+\\log P(y)\\end{aligned}",
  syms: [
    ["P(x_\\alpha\\mid y)","the one-feature class-conditional"],
    ["\\hat\\pi_c","class prior: share of class c"],
    ["P(\\mathbf x)","evidence, the same for every y"],
    ["d","number of features"]
  ],
  wrong: "NB assumes independence given the label, not independence of the features themselves.",
  sum: [
    "P(𝐱 | y) = ∏ P(x_α | y): one small estimate per feature and class.",
    "Classify by the largest log-prior plus summed log-likelihoods."
  ],
  sticker: "Graphical model: taste node y with arrows to colour, softness and smell; no arrows between the clues."
},

50503: {
  t: "Categorical naive Bayes and Laplace smoothing",
  src: "CS 4780 L5 · video T05 part 3, 3:51",
  for: "Features with a few values get one die per feature and class; smoothing stops one unseen value from zeroing the whole product.",
  idea: [
    "Feature α takes one of K_α values (colour: green, mixed, yellow). For each feature and class there is a **die** [θ_jc]_α, estimated by counting: sweet mangoes with this colour over all sweet mangoes. **Laplace smoothing** adds l imagined mangoes per face, so the denominator gains lK_α. l = 0 is MLE, l > 0 MAP, l = 1 add-one.",
    "Why “+l” is MAP: a **Dirichlet** prior with every exponent l multiplies the likelihood ∏θⱼ^(nⱼ), giving ∏θⱼ^(nⱼ+l); Lagrange gives (nⱼ + l)/(n_c + lK). As l → ∞ every face tends to 1/K and the prior drowns the data, so l is a hyperparameter chosen on validation data.",
    "Lecture basket: sweet (6) has green 0, mixed 2, yellow 4; soft 5; fragrant 5. Sour (4) has green 3, mixed 1, yellow 0; soft 1; fragrant 0. For a green, soft, fragrant mango, l = 0 gives 0 for both classes (0/0). With l = 1: sweet 0.6 · (1/9)(6/8)(6/8) = 0.0375, sour 0.4 · (4/7)(2/6)(1/6) = 0.0127, so P(sweet) = 0.747."
  ],
  box: "\\begin{aligned}&P(x_\\alpha=j\\mid y=c)=[\\theta_{jc}]_\\alpha,\\qquad \\textstyle\\sum_{j=1}^{K_\\alpha}[\\theta_{jc}]_\\alpha=1\\\\&[\\hat\\theta_{jc}]_\\alpha=\\frac{\\sum_i I(y_i=c)\\,I(x_{i\\alpha}=j)+l}{\\sum_i I(y_i=c)+l\\,K_\\alpha}\\\\&h(\\mathbf x)=\\arg\\max_c\\ \\hat\\pi_c\\prod_{\\alpha=1}^d[\\hat\\theta_{x_\\alpha c}]_\\alpha\\end{aligned}",
  syms: [
    ["[\\theta_{jc}]_\\alpha","P(feature α = value j | class c)"],
    ["l","imagined mangoes per face (l = 1: Laplace)"],
    ["K_\\alpha","number of values feature α can take"],
    ["\\hat\\pi_c","class prior"]
  ],
  wrong: "The denominator adds l·K_α (values of that feature), not l and not l·d; without it one unseen value zeroes P(𝐱 | c).",
  sum: [
    "One die per feature and class, estimated by smoothed counts.",
    "+l is MAP under a Dirichlet prior; l = 1 is Laplace."
  ],
  sticker: "The sweet colour die as three bars (green, mixed, yellow): 0, 2/6, 4/6 at l = 0, and 1/9, 3/9, 5/9 at l = 1."
},

50504: {
  t: "Multinomial naive Bayes for counts",
  src: "CS 4780 L5 · video T05 part 4, 6:00",
  for: "Word-count features use one d-sided word die per class: each note is m independent rolls of its class’s die.",
  idea: [
    "Features are **counts**: x_α is how often word α appears, d is the vocabulary size, m = Σx_α the note length. **Generative story**: pick the class, then fill m slots by rolling that class’s word die; order is forgotten (bag of words). The multinomial coefficient counts orderings, is the same for every class and cancels.",
    "Lagrange gives θ̂_αc = (times word α appears in class-c notes)/(all words in class-c notes); smoothing adds l per face and l·d below. Each repeat of a word adds the same log-evidence again, and absent words add nothing. **Bernoulli NB** instead uses d coins per class (word present?), counts documents, and a missing word also counts as evidence.",
    "Crate notes, d = 4 (fragrant, sticky, fibrous, bruised), l = 1, equal priors: sweet totals (6, 3, 1, 0) give θ̂ = (7, 4, 2, 1)/14, sour totals (1, 1, 4, 4) give (2, 2, 5, 5)/14. “Fragrant, fragrant, fibrous” has log-odds 2 log(7/2) + log(2/5) = 1.589, so P(sweet) = 0.831; a third “fragrant” gives 2.842 and 0.945."
  ],
  box: "\\begin{aligned}&P(\\mathbf x\\mid m,y=c)=\\frac{m!}{x_1!\\cdots x_d!}\\prod_{\\alpha=1}^d\\theta_{\\alpha c}^{\\,x_\\alpha},\\qquad \\textstyle\\sum_\\alpha\\theta_{\\alpha c}=1\\\\&\\hat\\theta_{\\alpha c}=\\frac{\\sum_i I(y_i=c)\\,x_{i\\alpha}+l}{\\sum_i I(y_i=c)\\,m_i+l\\,d}\\\\&\\text{Bernoulli NB: }P(\\mathbf x\\mid c)=\\prod_\\alpha\\theta_{\\alpha c}^{x_\\alpha}(1-\\theta_{\\alpha c})^{1-x_\\alpha},\\quad \\hat\\theta_{\\alpha c}=\\frac{\\#\\text{docs}+l}{n_c+2l}\\end{aligned}",
  syms: [
    ["x_{\\alpha}","count of word α in the note"],
    ["m,\\ m_i","note length, length of note i"],
    ["d","vocabulary size (faces of the die)"],
    ["\\theta_{\\alpha c}","chance a slot in a class-c note is word α"],
    ["n_c","number of class-c documents"]
  ],
  wrong: "Categorical NB has one die per feature (denominator n_c + lK_α, counts documents); multinomial NB has one die per class (denominator Σm_i + l·d, counts words).",
  sum: [
    "One word die per class; θ̂ = word count over all words in that class.",
    "Every repeat of a word adds the same evidence again."
  ],
  sticker: "Sweet and sour word dice as bar charts over fragrant, sticky, fibrous, bruised: (7, 4, 2, 1)/14 and (2, 2, 5, 5)/14."
},

50505: {
  t: "Gaussian naive Bayes",
  src: "CS 4780 L5 · video T05 part 5, 7:40",
  for: "Real-valued features cannot be counted, so each feature and class gets its own bell curve.",
  idea: [
    "For each feature α and class c, P(x_α | c) = N(μ_αc, σ²_αc). The product over features is one Gaussian with a **diagonal covariance**: no correlation terms, the naive Bayes assumption for real numbers. MLE fits each bell from that class only: μ̂ is the class average and σ̂² the average squared distance from it, dividing by n_c.",
    "With equal widths and priors the decision flips at the midpoint of the centres: softness bells at 7 (sweet) and 4 (sour), both σ² = 0.5, switch at 5.5. Correlated features (weight and size) form a tilted cloud that NB draws axis-aligned, so one piece of evidence is counted twice. A constant feature gives σ̂² = 0, so libraries add a tiny variance.",
    "Lecture example, equal priors: softness sweet μ = 7, sour μ = 4, both σ² = 0.5; weight sweet μ = 3.0, σ² = 0.08, sour μ = 2.3, σ² = 0.05. For 𝐱 = (5, 2.7) the softness vote is 1 − 4 = −3, the weight vote 1.6 − 0.5625 − 0.235 = 0.8025, total −2.1975, so P(sweet) = 0.100: sour."
  ],
  box: "\\begin{aligned}&P(x_\\alpha\\mid y=c)=\\frac{1}{\\sqrt{2\\pi}\\,\\sigma_{\\alpha c}}\\exp\\Big(-\\frac{(x_\\alpha-\\mu_{\\alpha c})^2}{2\\sigma^2_{\\alpha c}}\\Big),\\quad P(\\mathbf x\\mid c)=\\mathcal N(\\boldsymbol\\mu_c,\\Sigma_c),\\ \\Sigma_c=\\mathrm{diag}(\\sigma^2_{\\alpha c})\\\\&\\hat\\mu_{\\alpha c}=\\frac{1}{n_c}\\sum_{i:\\,y_i=c}x_{i\\alpha},\\qquad \\hat\\sigma^2_{\\alpha c}=\\frac{1}{n_c}\\sum_{i:\\,y_i=c}(x_{i\\alpha}-\\hat\\mu_{\\alpha c})^2\\\\&\\log\\frac{P(+\\mid\\mathbf x)}{P(-\\mid\\mathbf x)}=\\log\\frac{\\pi_+}{\\pi_-}+\\sum_\\alpha\\Big[\\frac{(x_\\alpha-\\mu_{\\alpha-})^2}{2\\sigma^2_{\\alpha-}}-\\frac{(x_\\alpha-\\mu_{\\alpha+})^2}{2\\sigma^2_{\\alpha+}}-\\log\\frac{\\sigma_{\\alpha+}}{\\sigma_{\\alpha-}}\\Big]\\end{aligned}",
  syms: [
    ["\\mu_{\\alpha c},\\ \\sigma^2_{\\alpha c}","centre and spread of feature α in class c"],
    ["\\Sigma_c","diagonal covariance of class c"],
    ["n_c","training points in class c"],
    ["\\pi_\\pm","class priors"]
  ],
  wrong: "Gaussian NB is not a full Gaussian classifier: its covariance is diagonal, so correlated features are double-counted.",
  sum: [
    "One bell per feature and class; fit by class mean and variance (÷ n_c).",
    "Diagonal covariance: no tilt, no correlation."
  ],
  sticker: "Sour and sweet softness bells centred at 4 and 7 (σ² = 0.5), the decision switch marked at 5.5."
},

50506: {
  t: "Naive Bayes is a linear classifier",
  src: "CS 4780 L5–6 · video T05 part 6, 9:48",
  for: "Under common choices the naive Bayes posterior is a sigmoid of a linear score, the same form logistic regression learns directly.",
  idea: [
    "**Theorem.** For multinomial NB with y ∈ {−1, +1}, set [𝐰±]_α = log θ_α±, b± = log P(y = ±1), 𝐰 = 𝐰₊ − 𝐰₋, b = b₊ − b₋. Then P(y | 𝐱) = 1/(1 + e^(−y(𝐰ᵀ𝐱 + b))), and the border is the hyperplane 𝐰ᵀ𝐱 + b = 0. Proof: log P(𝐱 | y) = K(𝐱) + 𝐱ᵀ𝐰_y; the class-free e^K(𝐱) cancels in Bayes’ rule; divide by the numerator. Card 04’s weights reproduce its log-odds 1.589.",
    "Bernoulli NB and **Gaussian NB with σ_α+ = σ_α−** are linear too: the x² terms cancel. With different spreads they survive and the border is **quadratic**. NB fixes 𝐰 from counts or means; logistic regression learns it.",
    "Lecture 2-D case: sweet centre (4, 3.5), sour (2, 2), σ₁² = 0.8, σ₂² = 0.5, equal priors: 𝐰 = (2.5, 3), b = −7.5 − 8.25 = −15.75, a straight border through the midpoint (3, 2.75). In 1-D (μ₊ = 7, μ₋ = 4, σ² = 0.5) w = 6, b = −33, so sweet iff x ≥ 5.5. If the sweet spread is s = 2 instead, the border is at 0.78 and 5.22."
  ],
  box: "\\begin{aligned}&[\\mathbf w_\\pm]_\\alpha=\\log\\theta_{\\alpha\\pm},\\quad b_\\pm=\\log P(y=\\pm1),\\quad \\mathbf w=\\mathbf w_+-\\mathbf w_-,\\quad b=b_+-b_-\\\\&P(y\\mid\\mathbf x)=\\frac{1}{1+e^{-y(\\mathbf w^\\top\\mathbf x+b)}},\\qquad P(+1\\mid\\mathbf x)\\ge\\tfrac12\\iff\\mathbf w^\\top\\mathbf x+b\\ge0\\\\&\\text{Gaussian, shared }\\sigma_\\alpha:\\ w_\\alpha=\\frac{\\mu_{\\alpha+}-\\mu_{\\alpha-}}{\\sigma_\\alpha^2},\\quad b=\\sum_\\alpha\\frac{\\mu_{\\alpha-}^2-\\mu_{\\alpha+}^2}{2\\sigma_\\alpha^2}+\\log\\frac{\\pi_+}{\\pi_-}\\end{aligned}",
  syms: [
    ["\\theta_{\\alpha\\pm}","word chances of each class"],
    ["\\mathbf w,\\ b","log-evidence per clue, and bias"],
    ["\\mu_{\\alpha\\pm},\\ \\sigma^2_\\alpha","class means, shared variance"],
    ["y","the label, −1 or +1"]
  ],
  wrong: "If the Gaussian variances differ between classes, the x² terms survive and the boundary is quadratic, not linear.",
  sum: [
    "NB posterior = σ(y(𝐰ᵀ𝐱 + b)): evidence adds up linearly.",
    "Linear needs shared spreads between the classes."
  ],
  sticker: "Two Gaussian class clouds in (softness, x₂) with centres (2, 2) and (4, 3.5) and the straight border 2.5x₁ + 3x₂ = 15.75."
},

50601: {
  t: "Logistic regression: the chance a mango is sweet",
  src: "CS 4780 L6 · video T06 part 1, 0:00",
  for: "Logistic regression keeps naive Bayes’ sigmoid formula but drops the story about P(𝐱 | y) and chooses 𝐰 directly.",
  idea: [
    "Each mango gets the Perceptron’s linear score z = 𝐰ᵀ𝐱, and the **sigmoid** σ(z) = 1/(1 + e⁻ᶻ) squashes it into a chance: σ(0) = ½, σ(±ln 19) = 0.95 and 0.05. With labels ±1 and the bias absorbed, **logistic regression** sets P(y | 𝐱) = σ(y𝐰ᵀ𝐱); y sits in the exponent because P(−1 | 𝐱) = 1 − σ(z) = σ(−z). It models only the label given 𝐱, and 𝐰 comes from MLE or MAP.",
    "Four facts: σ(−z) = 1 − σ(z); σ′ = σ(1 − σ), at most ¼; z = log(p/(1 − p)), so the **log-odds is linear**; d/dz ln(1 + e⁻ᶻ) = −σ(−z). The boundary 𝐰ᵀ𝐱 = 0 is a hyperplane ⊥ 𝐰; the direction of 𝐰 places the line, its length sets how fast confidence grows.",
    "Numbers: σ(±ln 19) = σ(±2.94) = 0.95 and 0.05, σ(0) = ½. With 𝐰 = (1, −0.5, 0.2), bias last, 𝐱 = (2, 1, 1) has score 1.7 and P(sweet) = 1/1.183 ≈ 0.845. In 2-D, 𝐰ᵀ𝐱 = ‖𝐰‖ · d(𝐱) with d the signed distance to the line, so P(+1 | 𝐱) = σ(‖𝐰‖d)."
  ],
  box: "\\begin{aligned}&\\sigma(z)=\\frac{1}{1+e^{-z}},\\qquad P(y\\mid\\mathbf x)=\\sigma(y\\,\\mathbf w^\\top\\mathbf x),\\ y\\in\\{-1,+1\\}\\\\&\\sigma(-z)=1-\\sigma(z),\\qquad \\sigma'(z)=\\sigma(z)\\big(1-\\sigma(z)\\big),\\qquad z=\\ln\\frac{p}{1-p}\\\\&\\frac{d}{dz}\\ln(1+e^{-z})=-\\sigma(-z),\\qquad y\\in\\{0,1\\}:\\ P(y\\mid\\mathbf x)=\\sigma(\\mathbf w^\\top\\mathbf x)^{y}\\big(1-\\sigma(\\mathbf w^\\top\\mathbf x)\\big)^{1-y}\\end{aligned}",
  syms: [
    ["\\mathbf w^\\top\\mathbf x","the sweetness score (bias absorbed)"],
    ["\\sigma","the sigmoid, squashing to (0, 1)"],
    ["y","the label"],
    ["p","P(+1 | x); z is its log-odds"]
  ],
  wrong: "Despite its name it is a classifier; with y ∈ {0, 1} write σ(𝐰ᵀ𝐱)ʸ(1 − σ(𝐰ᵀ𝐱))¹⁻ʸ, not σ(y𝐰ᵀ𝐱), which would give P(y = 0) = ½ always.",
  sum: [
    "A linear score squashed by the sigmoid: P(y | 𝐱) = σ(y𝐰ᵀ𝐱).",
    "The log-odds is linear in 𝐱; ‖𝐰‖ sets the confidence."
  ],
  sticker: "Sigmoid over the score z with sour dots at height 0 and sweet at 1; σ(0) = ½ and ±2.94 (95%/5%) marked."
},

50602: {
  t: "MLE for logistic regression: the log-loss",
  src: "CS 4780 L6 · video T06 part 2, 2:21",
  for: "Maximising the conditional likelihood of the labels is the same as minimising the log-loss: one bill per mango.",
  idea: [
    "Each mango costs −ln(chance the model gave its true taste) = ln(1 + e⁻ᶻ) with **margin** z = yᵢ𝐰ᵀ𝐱ᵢ: **paying for surprises**. Called 5% sweet and sweet (z = −2.94) costs 3.0; a coin flip costs ln 2; 90% and right (z = 2.2) costs 0.105. MLE takes the product of P(yᵢ | 𝐱ᵢ; 𝐰), logs, and flips the sign: the **log-loss** ℓ(𝐰). With labels {0, 1} it is the cross-entropy, the same function.",
    "Setting ∇ℓ = 𝟎 has **no closed form**, but ℓ is convex, so gradient descent reaches the global minimum. On **separable data** ℓ(c𝐰) → 0 as c → ∞: the MLE does not exist, predictions are pushed to 0 or 1. Fix: a prior (MAP) or early stopping.",
    "Lecture basket: x̃ = (x, 1), mangoes x = 2, 1, −1, 0.5 with labels +1, −1, −1, +1. At 𝐰 = 0 each costs ln 2, total 2.773. At 𝐰 = (1, 0) the costs are 0.127, 1.313, 0.313, 0.474, total 2.228; the sour mango at x = 1 is on the wrong side and costs most."
  ],
  box: "\\begin{aligned}&\\hat{\\mathbf w}_{\\mathrm{MLE}}=\\arg\\max_{\\mathbf w}\\prod_{i=1}^nP(y_i\\mid\\mathbf x_i;\\mathbf w)=\\arg\\min_{\\mathbf w}\\ \\ell(\\mathbf w)\\\\&\\ell(\\mathbf w)=\\sum_{i=1}^n\\ln\\big(1+e^{-y_i\\mathbf w^\\top\\mathbf x_i}\\big)\\\\&y_i\\in\\{0,1\\}:\\ \\ell(\\mathbf w)=-\\sum_{i=1}^n\\big[y_i\\ln p_i+(1-y_i)\\ln(1-p_i)\\big],\\quad p_i=\\sigma(\\mathbf w^\\top\\mathbf x_i)\\end{aligned}",
  syms: [
    ["\\ell(\\mathbf w)","the log-loss, the negative log-likelihood"],
    ["y_i\\mathbf w^\\top\\mathbf x_i","the margin, > 0 on the correct side"],
    ["p_i","predicted chance of y = 1"],
    ["n","number of training mangoes"]
  ],
  wrong: "On linearly separable data the MLE does not exist: scaling 𝐰 up always lowers the loss.",
  sum: [
    "MLE minimises the log-loss Σ ln(1 + e^(−yᵢ𝐰ᵀ𝐱ᵢ)).",
    "No closed form, but convex: iterate to the global minimum."
  ],
  sticker: "The log-loss ln(1 + e⁻ᶻ) against the margin z: costs 3.0 at −2.94, ln 2 at 0, 0.105 at 2.2; dashed asymptote −z."
},

50603: {
  t: "MAP for logistic regression: adding λ𝐰ᵀ𝐰",
  src: "CS 4780 L6 · video T06 part 3, 4:32",
  for: "A Gaussian prior on 𝐰 adds a squared-norm penalty, which always gives a unique, finite solution, even on separable data.",
  idea: [
    "Prior 𝐰 ∼ N(𝟎, σ²I): small weights are expected. **MAP** maximises P(𝐲 | X, 𝐰)P(𝐰); after logs and a sign flip it minimises the log-loss plus λ𝐰ᵀ𝐰 with **λ = 1/(2σ²)**. The penalty is strictly convex and grows without bound, so the minimiser exists and is unique.",
    "λ → 0 gives back the MLE; λ → ∞ forces 𝐰 → 𝟎 and P = ½ for every mango; the bias is usually not penalised. Stationarity gives 𝐰̂ = (1/2λ) Σ σ(−yᵢ𝐰̂ᵀ𝐱ᵢ) yᵢ𝐱ᵢ: not a closed form, but 𝐰̂ lies in the span of the data. The same pattern is ridge regression and the soft-margin SVM: a loss plus λ‖𝐰‖².",
    "Lecture basket, separable: x = −2, −1.2, −0.5 sour and 0.4, 1.1, 2.3 sweet, model σ(wx). The MLE runs to ∞; MAP gives ŵ = 4.89, 2.22, 0.82 for λ = 0.01, 0.1, 1, and P(sweet | x = 1) = 0.993, 0.902, 0.694. At λ = 1 the stationarity sum is 1.64 = 2λŵ."
  ],
  box: "\\begin{aligned}&\\hat{\\mathbf w}_{\\mathrm{MAP}}=\\arg\\max_{\\mathbf w}P(\\mathbf y\\mid X,\\mathbf w)P(\\mathbf w),\\qquad P(\\mathbf w)\\propto e^{-\\mathbf w^\\top\\mathbf w/(2\\sigma^2)}\\\\&\\hat{\\mathbf w}_{\\mathrm{MAP}}=\\arg\\min_{\\mathbf w}\\sum_{i=1}^n\\ln\\big(1+e^{-y_i\\mathbf w^\\top\\mathbf x_i}\\big)+\\lambda\\,\\mathbf w^\\top\\mathbf w,\\qquad \\lambda=\\frac{1}{2\\sigma^2}\\\\&\\nabla=-\\sum_i\\sigma(-y_i\\mathbf w^\\top\\mathbf x_i)\\,y_i\\mathbf x_i+2\\lambda\\mathbf w=\\mathbf 0\\ \\Rightarrow\\ \\hat{\\mathbf w}=\\frac{1}{2\\lambda}\\sum_i\\sigma(-y_i\\hat{\\mathbf w}^\\top\\mathbf x_i)\\,y_i\\mathbf x_i\\end{aligned}",
  syms: [
    ["\\sigma^2","prior variance of each weight"],
    ["\\lambda","penalty strength"],
    ["\\mathbf w^\\top\\mathbf w","squared length of the weights"],
    ["\\sigma(\\cdot)","the sigmoid (not the prior σ)"]
  ],
  wrong: "A larger prior variance σ² means a smaller λ = 1/(2σ²), i.e. weaker regularization; do not invert the relation.",
  sum: [
    "MAP = log-loss + λ𝐰ᵀ𝐰 with λ = 1/(2σ²).",
    "Always a unique, finite solution; softer probabilities."
  ],
  sticker: "The separable basket with fitted sigmoids for λ = 0.01, 0.1, 1 (ŵ = 4.89, 2.22, 0.82), flatter as λ grows."
},

50604: {
  t: "The gradient of the log-loss",
  src: "CS 4780 L6–7 · video T06 part 4, 6:07",
  for: "The gradient shows logistic regression as a soft Perceptron: every mango pulls 𝐰 towards yᵢ𝐱ᵢ, weighted by how unsure the model is.",
  idea: [
    "With f(z) = ln(1 + e⁻ᶻ) and zᵢ = yᵢ𝐰ᵀ𝐱ᵢ, the chain rule gives f′(z) = −σ(−z) and ∇zᵢ = yᵢ𝐱ᵢ. The **pull weight** σ(−yᵢ𝐰ᵀ𝐱ᵢ) is the chance given to the wrong label: near 1 for a mistake, ½ on the border, small but never 0 when confidently right. The Perceptron uses a hard step instead.",
    "A descent step **adds** α Σ σ(·) yᵢ𝐱ᵢ; with the prior, 𝐰 first shrinks by (1 − 2αλ): **weight decay**. With labels {0, 1}, ∇ℓ = Xᵀ(𝐩 − 𝐲): prediction minus truth, times input. The **Hessian** Σ σ(zᵢ)σ(−zᵢ)𝐱ᵢ𝐱ᵢᵀ is PSD, so ℓ is convex; the prior makes it strictly convex. Newton’s method is IRLS.",
    "Lecture picture: 𝐰 = (1, 0.5), sweet A = (2, 1), sweet B = (0.5, −0.6), sour C = (1, 1). Margins 2.5, 0.2, −1.5 give pull weights 0.076, 0.450, 0.818; the pulls sum to (−0.441, −1.012) = −∇ℓ, and C, on the wrong side, pulls hardest."
  ],
  box: "\\begin{aligned}&\\nabla\\ell(\\mathbf w)=-\\sum_{i=1}^n\\sigma(-y_i\\mathbf w^\\top\\mathbf x_i)\\,y_i\\mathbf x_i,\\qquad \\mathbf w\\leftarrow(1-2\\alpha\\lambda)\\mathbf w+\\alpha\\sum_i\\sigma(-y_i\\mathbf w^\\top\\mathbf x_i)\\,y_i\\mathbf x_i\\\\&y_i\\in\\{0,1\\}:\\ \\nabla\\ell(\\mathbf w)=\\sum_i(\\sigma(\\mathbf w^\\top\\mathbf x_i)-y_i)\\,\\mathbf x_i=X^\\top(\\mathbf p-\\mathbf y)\\\\&\\nabla^2\\ell(\\mathbf w)=\\sum_i\\sigma(z_i)\\sigma(-z_i)\\,\\mathbf x_i\\mathbf x_i^\\top\\succeq0,\\qquad \\mathbf w\\leftarrow\\mathbf w-(X^\\top SX)^{-1}X^\\top(\\mathbf p-\\mathbf y)\\end{aligned}",
  syms: [
    ["\\sigma(-y_i\\mathbf w^\\top\\mathbf x_i)","pull weight: chance given to the wrong label"],
    ["y_i\\mathbf x_i","the Perceptron direction"],
    ["\\alpha,\\ \\lambda","step size, prior strength"],
    ["\\mathbf p,\\ S","predicted probabilities, diag(pᵢ(1 − pᵢ))"],
    ["z_i","margin yᵢ𝐰ᵀ𝐱ᵢ"]
  ],
  wrong: "The loss gradient has a minus, so a descent step adds α σ(·) yᵢ𝐱ᵢ; the log-likelihood gradient has the opposite sign.",
  sum: [
    "Every mango pulls 𝐰 towards yᵢ𝐱ᵢ with weight σ(−zᵢ).",
    "Soft Perceptron; convex, so descent finds the minimum."
  ],
  sticker: "Pull weight σ(−z) against the margin z beside the Perceptron step; A, B, C marked at 0.076, 0.450, 0.818."
},

50605: {
  t: "Naive Bayes versus logistic regression",
  src: "CS 4780 L6 · video T06 part 5, 7:57",
  for: "The two methods share the formula σ(y(𝐰ᵀ𝐱 + b)) but choose 𝐰 differently, which decides who wins at which data size.",
  idea: [
    "**Naive Bayes** is generative: it models P(𝐱 | y) and P(y), assumes features independent given y, and fits 𝐰 in one pass from counts or means. **Logistic regression** is discriminative: it only assumes the log-odds is linear and fits 𝐰 by convex optimisation. Gaussian NB with shared variances gives exactly the logistic form, w_α = (μ_α+ − μ_α−)/σ_α².",
    "NB’s assumptions act as extra information: with few examples it is usually better, needing about O(log d) examples against O(d) (Ng and Jordan 2002). With many examples LR wins, its error floor is lower, because it never relied on independence. A **duplicated clue** shows why: NB counts the same evidence twice and becomes overconfident; LR’s weights share it.",
    "Lecture example: μ₊ = 2, μ₋ = 0, σ² = 1, equal priors give w = 2, b = −2, so P(+1 | x) = σ(2x − 2): 0.5 at x = 1 and 0.881 at x = 2. Record the reading twice, 𝐱 = (x, x): NB adds it twice, log-odds 4x − 4, σ(4) = 0.982, overconfident; LR fits any w₁ + w₂ = 2 and keeps 0.881."
  ],
  box: "\\begin{aligned}&\\text{NB and LR: }P(y\\mid\\mathbf x)=\\sigma\\big(y(\\mathbf w^\\top\\mathbf x+b)\\big)\\\\&\\ln\\frac{P(+1\\mid\\mathbf x)}{P(-1\\mid\\mathbf x)}=\\ln\\frac{\\pi_+}{\\pi_-}+\\sum_{\\alpha=1}^d\\ln\\frac{\\mathcal N(x_\\alpha;\\mu_{\\alpha+},\\sigma_\\alpha^2)}{\\mathcal N(x_\\alpha;\\mu_{\\alpha-},\\sigma_\\alpha^2)}\\\\&w_\\alpha=\\frac{\\mu_{\\alpha+}-\\mu_{\\alpha-}}{\\sigma_\\alpha^2},\\qquad b=\\ln\\frac{\\pi_+}{\\pi_-}+\\sum_\\alpha\\frac{\\mu_{\\alpha-}^2-\\mu_{\\alpha+}^2}{2\\sigma_\\alpha^2}\\end{aligned}",
  syms: [
    ["\\mu_{\\alpha\\pm}","class means of feature α"],
    ["\\sigma_\\alpha^2","variance shared by both classes"],
    ["\\pi_\\pm","class priors"],
    ["\\mathbf w,\\ b","NB: fixed by these formulas; LR: learned"]
  ],
  wrong: "“Logistic regression is always better” is false: with small data, or when the NB assumptions hold, naive Bayes often has lower test error.",
  sum: [
    "Same formula; NB fixes 𝐰 by assumptions, LR learns it.",
    "NB learns faster; LR ends lower."
  ],
  sticker: "Test error against n: naive Bayes (solid) drops fast to a higher floor, logistic regression (dashed) ends lower; crossing near n ≈ 290."
}

});
