/* ML notebook notes rewritten from the Manim lectures, group 1: topics 01-03 (overrides notes_ml_a/b/c by card id).
   Every page follows that card's part of the lecture video: its mango story, its key formulas (all boxed) and its exam trap.
   No worked example (user update): the space goes to the lecture's own content. */
window.NOTES_ML = Object.assign(window.NOTES_ML || {}, {

/* ---------- Topic 1 · Setup, loss and generalization (video T01) ---------- */
50101: {
  t: 'Supervised learning', src: 'CS 4780 L1 · video T01 part 1, 0:00',
  for: 'This fixes the vocabulary of the course: where the data come from, what is learned, and what counts as success.',
  idea: [
    'Think of every mango the stall sells this season as one cloud of points: the joint distribution **P(X, Y)**. Nobody knows its shape, not even the seller. We taste only a **basket** D of n mangoes, each drawn from the cloud **independently and identically distributed** (i.i.d.). In each pair, the **feature vector** 𝐱ᵢ in ℝᵈ is what we see and feel before buying, and the **label** yᵢ in C is what we learn only after the first bite.',
    'A **learning algorithm** 𝒜 searches a **hypothesis class** ℋ and turns the basket into one rule h from ℝᵈ to C. Nobody writes “yellow and slightly soft means sweet” by hand: hand-written rules are easy to fool (spammers reverse-engineer them), so we taste, remember and let the labelled pairs shape the rule. The basket teaches the rule.',
    'The **target** is to predict well on **new draws from the same P**, not on D. Being right on the basket is easy; the next untasted mango is the point. So the goal is that h(𝐱) = y with high probability for a fresh pair (𝐱, y) from P, and every later topic is a different way of choosing h from the basket.'
  ],
  box: '\\begin{gathered}D=\\{(\\mathbf x_i,y_i)\\}_{i=1}^{n}\\subseteq\\mathbb R^d\\times\\mathcal C,\\qquad (\\mathbf x_i,y_i)\\overset{\\text{i.i.d.}}{\\sim}P(X,Y)\\\\ \\text{learn } h:\\mathbb R^d\\to\\mathcal C\\ \\text{ with }\\ h(\\mathbf x)=y\\ \\text{ w.h.p. for a new }(\\mathbf x,y)\\sim P\\end{gathered}',
  syms: [['D', 'the basket of tasted mangoes'], ['n', 'the number of pairs'], ['\\mathbf x_i\\in\\mathbb R^d', 'what you see and feel before buying, d features'], ['y_i\\in\\mathcal C', 'the taste, learned after the first bite'], ['P(X,Y)', 'the stall’s whole season, unknown'], ['h', 'the rule the algorithm learns'], ['\\text{w.h.p.}', 'with high probability']],
  wrong: 'P(X, Y) is never known: you only see D. And i.i.d. is an assumption: mangoes from another farm next month (distribution shift) and the guarantee is gone.',
  sum: ['Learn h from i.i.d. labelled pairs drawn from an unknown P.', 'Judge h on new draws from the same P, never on the basket.'],
  sticker: 'The season cloud P(X, Y), a basket D of tasted mangoes, the algorithm 𝒜 searching ℋ, the rule h, and a new mango with “is h(x) = y ?”.'
},
50102: {
  t: 'Label spaces and feature vectors', src: 'CS 4780 L1 · video T01 part 2, 1:02',
  for: 'The question we ask fixes the label space, the label space fixes the loss and the algorithm, and the features fix what is cheap.',
  idea: [
    'Same mango, same features, three different questions. “Will it be sweet?” is **binary classification**, C = {−1, +1} (or {0, 1}). “Which variety?” is **multi-class classification**, C = {1, …, K}. “How sweet, in °Brix?” is **regression**, C = ℝ, where being close matters and not only right or wrong.',
    'A **feature vector** has one coordinate per measurement. It is **dense** when most entries are nonzero and d is modest, such as (colour 0.82, softness 0.40, smell 0.67, 312 grams) or patient records. It is **sparse** for **bag-of-words** text: d from 10⁵ to 10⁷ possible words, each document using only a few, so almost every count is zero (TF-IDF weighting and feature hashing help). An **image** stores R, G, B per pixel, so a 1000 × 1000 photo has d = 3 × 10⁶.',
    'Binary labels are coded **±1** so that one number checks every prediction: label times score is positive exactly when the sign of the score is the label. Its **sign** says right or wrong, its **size** says how confidently, and it returns in the Perceptron, the SVM and the logistic loss.'
  ],
  box: '\\begin{gathered}\\mathcal C=\\{-1,+1\\}\\ \\text{(binary)},\\quad \\mathcal C=\\{1,\\dots,K\\}\\ \\text{(multi-class)},\\quad \\mathcal C=\\mathbb R\\ \\text{(regression)}\\\\ \\mathbf x_i=(x_{i1},\\dots,x_{id})\\in\\mathbb R^d,\\qquad y_i\\,\\mathbf w^\\top\\mathbf x_i>0\\iff \\operatorname{sign}(\\mathbf w^\\top\\mathbf x_i)=y_i\\end{gathered}',
  syms: [['\\mathcal C', 'the label space, fixed by the question'], ['K', 'the number of classes (varieties)'], ['\\mathbf x_i', 'the feature vector of mango i'], ['x_{ij}', 'the value of feature j for mango i'], ['d', 'the number of features'], ['\\mathbf w', 'the weights of a linear rule'], ['y_i\\,\\mathbf w^\\top\\mathbf x_i', 'label times score']],
  wrong: 'With {0, 1} labels a sour mango has y = 0, so y·𝐰ᵀ𝐱 = 0 for every 𝐰 and the product never certifies a correct negative. The Perceptron and the SVM need ±1; logistic regression is often written with {0, 1}: check the convention.',
  sum: ['The question fixes C: binary, multi-class or regression.', 'Label times score: its sign says right or wrong, its size how sure.'],
  sticker: 'One mango with three questions (sweet? which variety? how many °Brix?) and their label spaces; dense, sparse and image vectors.'
},
50103: {
  t: 'Loss functions: 0/1, squared, absolute', src: 'CS 4780 L1 · video T01 part 3, 1:58',
  for: 'A loss turns “how good is this rule on the data” into one number, so learning becomes minimising that number.',
  idea: [
    'Fix a **hypothesis class** ℋ (lines, trees, networks); choosing it already encodes assumptions. A **loss** scores h on D, higher is worse and 0 is perfect, divided by n so it is an average per example. **Learning** picks the h in ℋ with the smallest loss. The **0/1 loss** only asks right or wrong, so a small and a large miss cost the same. The **squared loss** grows fast: double the mistake and you pay four times as much (4 °Brix off costs 16, 0.1 off costs 0.01). The **absolute loss** charges every unit of error the same.',
    'If you may guess one number c for everybody: the squared loss has slope (2/n)Σ(c − yᵢ), zero at the **mean**; the absolute loss has slope (#left − #right)/n, zero at the **median**; the 0/1 loss is smallest at the **mode**. On 12, 13, 13.5, 14, 14.5, 15, 15.5 °Brix the mean is 13.93 and the median 14; one mis-recorded mango at 29 drags the mean to 15.81 but the median only to 14.25. Squared loss chases outliers, absolute loss is **robust**.',
    'Over the whole season the same reasoning gives the best prediction at each 𝐱: E[y | 𝐱] under squared loss, the median of P(y | 𝐱) under absolute loss, and the most probable label under 0/1 loss, which is the **Bayes classifier**.'
  ],
  box: '\\begin{aligned} L_{0/1}(h)&=\\tfrac1n\\textstyle\\sum_i\\delta_{h(\\mathbf x_i)\\ne y_i} && \\Rightarrow\\ h^*(\\mathbf x)=\\operatorname*{argmax}_c P(y=c\\mid\\mathbf x)\\ \\ (\\text{mode})\\\\ L_{sq}(h)&=\\tfrac1n\\textstyle\\sum_i\\big(h(\\mathbf x_i)-y_i\\big)^2 && \\Rightarrow\\ h^*(\\mathbf x)=\\mathbb E[y\\mid\\mathbf x]\\ \\ (\\text{mean})\\\\ L_{abs}(h)&=\\tfrac1n\\textstyle\\sum_i\\big|h(\\mathbf x_i)-y_i\\big| && \\Rightarrow\\ h^*(\\mathbf x)=\\operatorname{median}(y\\mid\\mathbf x)\\\\ h&=\\operatorname*{argmin}_{h\\in\\mathcal H}L(h)\\end{aligned}',
  syms: [['L_{0/1},L_{sq},L_{abs}', 'the 0/1, squared and absolute losses'], ['\\delta_{h(\\mathbf x_i)\\ne y_i}', '1 if the prediction is wrong, else 0'], ['h(\\mathbf x_i)', 'the prediction for mango i'], ['y_i', 'its true label (°Brix)'], ['n', 'the number of mangoes'], ['h^*', 'the optimal prediction at x'], ['\\mathcal H', 'the hypothesis class']],
  wrong: 'The 0/1 loss is piecewise constant: zero gradient almost everywhere, so we train on a smooth surrogate and report 0/1 error. Never swap the pairs: squared ↔ mean, absolute ↔ median, 0/1 ↔ mode.',
  sum: ['Learning is argmin over ℋ of an average loss.', 'Squared → mean, absolute → median, 0/1 → mode.'],
  sticker: 'The three loss curves against the error e, and the °Brix number line with mean and median before and after the outlier 29.'
},
50104: {
  t: 'Train, validation and test splits', src: 'CS 4780 L1 · video T01 part 4, 4:19',
  for: 'A rule is judged on data it has not seen. This is the protocol that keeps that judgement honest.',
  idea: [
    'From a crate of 100 mangoes, **learn** h on 80 (the training set D_TR), **compare** rule variants on 10 (the validation set D_VA) and keep 10 untouched until the very end (the test set D_TE): that last 10 is the honest grade, computed **once**.',
    'Why not just minimise training error? The **memoriser** returns yᵢ when 𝐱 equals a stored 𝐱ᵢ and 0 otherwise. Its training error is 0, but with continuous features a new 𝐱 never equals an old one, so it says 0 to every new mango. Low training error with high error on new data is **overfitting**, and the training error is an optimistic estimate. The workflow is a loop: fit on D_TR, score on D_VA, revise the model, λ or the features, repeat; only at the end touch D_TE. A bigger D_TR gives a better h, a bigger D_VA a less noisy score, and every look at D_VA uses it up a little.',
    'How to split: **by time** for temporal data (train on the past, test on the future, exactly how the rule will be used); **uniformly at random** for i.i.d. data; never alphabetically or sorted by a feature. Split by the unit that arrives in future: 10 000 hospital visits from 2 000 patients split by visit put one patient in train and test, inflating accuracy to 97 %; the fix is a **group split** by patient ID.'
  ],
  box: '\\begin{aligned} h^*&=\\operatorname*{argmin}_{h\\in\\mathcal H}\\ \\frac1{|D_{TR}|}\\sum_{(\\mathbf x,y)\\in D_{TR}}\\ell(\\mathbf x,y\\mid h)\\\\ \\epsilon_{TE}&=\\frac1{|D_{TE}|}\\sum_{(\\mathbf x,y)\\in D_{TE}}\\ell(\\mathbf x,y\\mid h^*)\\quad\\text{(computed once)}\\end{aligned}',
  syms: [['D_{TR},D_{VA},D_{TE}', 'training 80 %, validation 10 %, test 10 %'], ['h^*', 'the rule fitted on D_TR and chosen on D_VA'], ['\\ell(\\mathbf x,y\\mid h)', 'the loss of h on one pair'], ['\\epsilon_{TE}', 'the test error'], ['|D_{TE}|', 'the number of test mangoes']],
  wrong: 'Tuning on the test set makes ε_TE optimistic: it has become a validation set. A random split of time-ordered data leaks the future into training.',
  sum: ['Train to fit, validate to choose, test once to report.', 'Split by time, or by the unit that arrives in future.'],
  sticker: 'A crate split 80 / 10 / 10: learn h, tune, grade once; the tuning loop; the memoriser; “split by patient”.'
},
50105: {
  t: 'Generalization error and the test error', src: 'CS 4780 L1 · video T01 part 5, 6:01',
  for: 'We care about the error over the whole season, which we cannot compute. This says why the test error is an honest stand-in.',
  idea: [
    'The **generalization error** ε is the expected loss of h* on a fresh pair from P: the number you care about and can never compute. The **test error** ε_TE averages the loss over m held-out mangoes and is computable. **Claim 1, unbiased:** E[ε_TE] = (1/m)Σ E[ℓⱼ] by linearity, and each term equals ε because every test pair is drawn from P **independently of h***, so h* is a fixed function inside the expectation. **Claim 2:** with 0/1 loss each ℓⱼ is a Bernoulli(ε) coin flip, and by the **weak law of large numbers** the running average wobbles, then settles on ε.',
    '**Claim 3:** training error and a re-used validation error are **biased low**. Keeping the hypothesis with the smallest noisy estimate preferentially keeps one whose noise was negative; selection turns noise into bias, and E[min ε̂] ≤ min ε.',
    'How big must the test set be for |ε_TE − ε| ≤ t = 0.05 with probability 0.95? Var(ε_TE) ≤ 1/(4m), so **Chebyshev** gives m ≥ 1/(4δt²) = 2000 and **Hoeffding** gives m ≥ ln(2/δ)/(2t²) ≈ 738. Halving the error bar costs four times the data, and peeking to choose among K models costs ln(2K/δ)/(2t²).'
  ],
  box: '\\begin{aligned} \\epsilon&=\\mathbb E_{(\\mathbf x,y)\\sim P}\\big[\\ell(\\mathbf x,y\\mid h^*)\\big], \\qquad \\epsilon_{TE}=\\frac1m\\sum_{j=1}^{m}\\ell(\\mathbf x_j,y_j\\mid h^*)\\\\ \\mathbb E[\\epsilon_{TE}]&=\\epsilon,\\qquad \\operatorname{Var}(\\epsilon_{TE})=\\frac{\\epsilon(1-\\epsilon)}{m}\\le\\frac1{4m}\\\\ P(|\\epsilon_{TE}-\\epsilon|\\ge t)&\\le 2e^{-2mt^2}\\ \\Rightarrow\\ m\\ge\\frac{\\ln(2/\\delta)}{2t^2}\\end{aligned}',
  syms: [['\\epsilon', 'the generalization error, over the whole season'], ['\\epsilon_{TE}', 'the test error'], ['m', 'the number of test mangoes'], ['\\ell(\\mathbf x,y\\mid h^*)', 'the loss of h* on one pair'], ['t', 'the allowed error bar'], ['\\delta', 'the allowed failure probability']],
  wrong: 'Unbiasedness needs the test set to be independent of h*. Training error and a validation error used for tuning are not unbiased estimates of ε.',
  sum: ['An untouched test set estimates the generalization error without bias.', 'Its error bar shrinks like 1/√m.'],
  sticker: 'The running test error wobbling against m and settling on the true ε, with the Chebyshev 2000 and Hoeffding 738 answers.'
},
50106: {
  t: 'No free lunch', src: 'CS 4780 L1 · video T01 part 6, 7:42 · Wolpert (1996)',
  for: 'This explains why every learning method carries an assumption, and why choosing a method is choosing an assumption.',
  idea: [
    'Five tasted mangoes lie on a line: (1, 1), (2, 2), …, (5, 5). What is y at x = 2.5? The **smooth story** y = x says 2.5. The **wiggly story** y = x + a·(x − 1)(x − 2)(x − 3)(x − 4)(x − 5) also passes through all five points, for every a, yet gives y(2.5) = 2.5 − 1.406a. Infinitely many functions fit the data perfectly and disagree between the points: **the data alone cannot decide, only an assumption can**.',
    '**Theorem (no free lunch, informal).** Averaged over all possible target functions or distributions P, every learning algorithm has the same expected error on unseen inputs. So no ℋ or algorithm is best for every problem: an algorithm wins only because **its assumptions match the data**.',
    'Each method in the course is a bet. k-NN, kernels and most of ML bet on **local smoothness** (similar 𝐱, similar y); the Perceptron, linear and logistic regression and the linear SVM on a **linear** boundary; the lasso on **sparsity** (few features matter); Naive Bayes on **conditional independence** of features. Only your belief that similar-looking mangoes taste similar lets you pick the smooth story.'
  ],
  box: '\\begin{gathered}\\text{smooth: } y=x,\\qquad \\text{wiggly: } y=x+a\\prod_{k=1}^{5}(x-k)\\ \\Rightarrow\\ y(2.5)=2.5-1.406\\,a\\\\ \\forall\\,\\mathcal A_1,\\mathcal A_2:\\quad \\textstyle\\sum_P \\epsilon_{\\text{off-train}}(\\mathcal A_1,P)=\\sum_P \\epsilon_{\\text{off-train}}(\\mathcal A_2,P)\\end{gathered}',
  syms: [['x,\\,y', 'a mango’s one feature and its label'], ['a', 'any real number; every a fits the five points'], ['\\textstyle\\prod_{k=1}^{5}(x-k)', 'zero at each tasted point x = 1, …, 5'], ['\\mathcal A_1,\\mathcal A_2', 'any two learning algorithms'], ['\\epsilon_{\\text{off-train}}', 'the error on inputs outside the training set'], ['P', 'a distribution; the sum runs over all of them']],
  wrong: 'No free lunch does not say learning is impossible. It says a method that works does so because its assumptions match the problem; “A beats B on every dataset” is false as a universal claim.',
  sum: ['Without assumptions no learner beats any other off the training set.', 'Each algorithm is a bet on one assumption, encoded in ℋ.'],
  sticker: 'Five points on the line y = x and a wiggly curve through all five, the two disagreeing at x = 2.5.'
},

/* ---------- Topic 2 · k-NN and the curse of dimensionality (video T02) ---------- */
50201: {
  t: 'The k-nearest-neighbour classifier', src: 'CS 4780 L2 · video T02 part 1, 0:00 · ESL §13.3',
  for: 'k-NN uses the smoothness assumption directly: similar mangoes taste alike. It is the baseline for the rest of this topic.',
  idea: [
    'Each tasted mango is a point in the colour–softness plane. For a new mango 𝐱, **k-NN** grows a circle until it holds k remembered mangoes, the set S_𝐱, so that every mango outside is at least as far as the farthest inside, and lets them vote: the prediction is the **mode** of their labels. At 𝐱 = (0.55, 0.50) the lecture’s basket gives sour for k = 1, sweet for k = 3 (2 : 1) and sweet for k = 5 (3 : 2): **k is a hyperparameter**. For regression take the mean of the neighbours’ labels. A tied vote is broken by shrinking k; k = 1 never ties.',
    'It is a **lazy learner**: training only stores D (memory O(nd)); each query computes n distances, O(nd), and picks the k smallest, O(n log k). Speed-ups are k-d trees (low d), ball trees and approximate search.',
    'Choosing k: with k = 1 every mislabelled mango grows its own island and the training error is a fake 0; with k → n every point gets the majority label (**underfit**). Small k means low bias and high variance, large k the reverse. Pick k on a validation set or by cross-validation, starting near √n. Features must be **rescaled**, with statistics from the training set only: in grams the mango (0.20, 302) looks nearer to (0.90, 300) than (0.85, 330) does; after dividing grams by 200 the right one wins.'
  ],
  box: '\\begin{gathered}S_{\\mathbf x}\\subseteq D,\\ |S_{\\mathbf x}|=k,\\quad \\forall(\\mathbf x\',y\')\\in D\\setminus S_{\\mathbf x}:\\ \\operatorname{dist}(\\mathbf x,\\mathbf x\')\\ge\\max_{(\\mathbf x\'\',y\'\')\\in S_{\\mathbf x}}\\operatorname{dist}(\\mathbf x,\\mathbf x\'\')\\\\ h(\\mathbf x)=\\operatorname{mode}\\big(\\{y\'\':(\\mathbf x\'\',y\'\')\\in S_{\\mathbf x}\\}\\big),\\qquad h_{reg}(\\mathbf x)=\\frac1k\\sum_{(\\mathbf x\'\',y\'\')\\in S_{\\mathbf x}}y\'\'\\end{gathered}',
  syms: [['S_{\\mathbf x}', 'the k remembered mangoes closest to x'], ['k', 'the number of neighbours'], ['\\operatorname{dist}', 'what “similar” means'], ['\\operatorname{mode}', 'the majority vote'], ['h_{reg}', 'the regression version: the mean label'], ['D', 'the stored basket']],
  wrong: 'Even k with two classes can tie: break ties with a smaller k or use odd k. Features on different scales (grams against a 0–1 colour score) make the distance meaningless unless you rescale.',
  sum: ['k-NN predicts the majority label of the k closest mangoes.', 'The basket is the rule; k and the distance are the choices.'],
  sticker: 'The colour–softness scatter of sweet and sour mangoes, the new mango x, and dashed circles holding its 1, 3 and 5 nearest neighbours.'
},
50202: {
  t: 'Minkowski distance', src: 'CS 4780 L2 · video T02 part 3, 3:12',
  for: 'k-NN is only as good as its notion of “near”. This is the family of distances it usually uses.',
  idea: [
    'The **Minkowski distance** combines the feature differences |x_r − z_r| (colour, softness, smell, weight) by a p-th power sum and a p-th root. Its **unit ball**, all points at distance 1, shows how it thinks: p = 1, **Manhattan**, adds the differences like walking city blocks and has a diamond; p = 2, **Euclidean**, is the ruler distance and has a circle; p → ∞, the **maximum**, keeps only the worst feature and swells into a square. They are nested: diamond inside circle inside square. Small p treats all differences more equally; large p listens to the biggest one.',
    'Why p → ∞ gives the maximum, a **sandwich**: with m the largest difference, the sum contains mᵖ and has d terms each at most mᵖ, so m ≤ dist ≤ d^(1/p)·m, and d^(1/p) → 1. For 𝐯 = (3, 1, 2) the norms for p = 1, 2, 4, 10 are 6, 3.74, 3.15, 3.005, falling to 3. Who is nearest can change with p: from 𝐱 = (0, 0), 𝐚 = (3, 0) wins for p = 1 (3 against 4) but 𝐛 = (2, 2) wins for p = 2 (2.83) and p = ∞ (2).',
    'A **metric** needs dist ≥ 0 with equality only at 𝐱 = 𝐳, symmetry, and the **triangle inequality**, which holds exactly when the unit ball is **convex**. For p < 1 the ball caves in like a star: with p = ½, dist((0,0),(1,1)) = 4 but the detour via (1, 0) costs 2. In practice the best distance is often **learned**, as in ‖L(𝐱 − 𝐳)‖₂.'
  ],
  box: '\\begin{aligned}\\operatorname{dist}(\\mathbf x,\\mathbf z)&=\\Big(\\sum_{r=1}^{d}|x_r-z_r|^{p}\\Big)^{1/p},\\quad p\\ge1\\\\ p=1:&\\ \\textstyle\\sum_r|x_r-z_r|\\qquad p=2:\\ \\sqrt{\\textstyle\\sum_r(x_r-z_r)^2}\\qquad p\\to\\infty:\\ \\max_r|x_r-z_r|\\\\ m&\\le\\Big(\\textstyle\\sum_r a_r^{p}\\Big)^{1/p}\\le d^{1/p}\\,m,\\qquad m=\\max_r a_r\\end{aligned}',
  syms: [['\\mathbf x,\\mathbf z', 'the two mangoes compared'], ['x_r,\\,z_r', 'their values in feature r'], ['a_r=|x_r-z_r|', 'the difference in one feature'], ['d', 'the number of features'], ['p', 'how the differences are combined'], ['m', 'the largest single difference']],
  wrong: 'p < 1 is not a metric (the triangle inequality fails), and p → ∞ gives the maximum, not the sum. Changing p or the feature scaling can change who the nearest neighbour is.',
  sum: ['Add up, straight line, worst feature: p = 1, 2, ∞.', 'p ≥ 1 gives a convex ball and the triangle inequality.'],
  sticker: 'Nested unit balls: diamond p = 1, circle p = 2, square p = ∞, the dented star for p = ½, and the a-versus-b table.'
},
50203: {
  t: 'The Bayes optimal classifier', src: 'CS 4780 L2 · video T02 part 4, 5:35',
  for: 'This is the best any rule can do with the given features: the yardstick, not something we can usually compute.',
  idea: [
    'Suppose an oracle tells you the true share of sweet mangoes among all that look exactly like this one: P(sweet | 𝐱) = 0.8. Saying sweet is wrong 20 % of the time, saying sour 80 %, a coin flip 50 %. The **Bayes optimal classifier** always bets on the likelier label y*, and even then it errs 1 − P(y* | 𝐱) of the time: no rule can do better with these features.',
    '**Proof.** Any rule h at 𝐱 is wrong exactly when the truth is not what h said, with probability 1 − P(h(𝐱) | 𝐱). Since P(h(𝐱) | 𝐱) ≤ max P(y | 𝐱), this is at least the Bayes error at 𝐱; averaging over 𝐱 gives the **Bayes error** as the floor for every rule. With one feature, sour ~ ½N(−1, 1) and sweet ~ ½N(+1, 1), the boundary sits where the weighted curves cross, P(sweet | x) = σ(2x), and the shaded overlap gives Bayes error 0.1587.',
    'The Bayes error is **zero** only when y is a deterministic function of 𝐱, so the classes do not overlap. **More features** can lower it (smell might separate the overlap); better algorithms cannot. P(y | 𝐱) is unknown, so it is a **benchmark** (Cover–Hart compares 1-NN with it), and generative methods such as Naive Bayes estimate P(y | 𝐱) and plug it into this argmax.'
  ],
  box: '\\begin{aligned} y^*=h_{opt}(\\mathbf x)&=\\operatorname*{argmax}_y P(y\\mid\\mathbf x),\\qquad \\epsilon_{BayesOpt}(\\mathbf x)=1-P(y^*\\mid\\mathbf x)\\\\ P\\big(y\\ne h(\\mathbf x)\\mid\\mathbf x\\big)&=1-P\\big(h(\\mathbf x)\\mid\\mathbf x\\big)\\ \\ge\\ 1-\\max_y P(y\\mid\\mathbf x)=\\epsilon_{BayesOpt}(\\mathbf x)\\\\ \\epsilon_{BayesOpt}&=\\mathbb E_{\\mathbf x}\\big[1-\\max_y P(y\\mid\\mathbf x)\\big]\\ \\le\\ \\text{error of any }h\\end{aligned}',
  syms: [['P(y\\mid\\mathbf x)', 'the truth about mangoes that look like x'], ['y^*', 'the likelier label'], ['h_{opt}', 'the Bayes optimal classifier'], ['\\epsilon_{BayesOpt}', 'the unavoidable (Bayes) error'], ['h', 'any other rule'], ['\\mathbb E_{\\mathbf x}', 'the average over all mangoes']],
  wrong: '“Optimal” does not mean “never wrong”: the Bayes classifier still makes mistakes, and its error is zero only if the label is a deterministic function of the features.',
  sum: ['Predict the most probable label; no rule does better.', 'Its error is the floor for these features; better features lower it.'],
  sticker: 'Two overlapping class curves along a ripeness score, the cut where they cross, and the overlap shaded as the Bayes error 0.1587.'
},
50204: {
  t: 'The best constant predictor', src: 'CS 4780 L2 · video T02 part 5, 7:32',
  for: 'This is the lowest bar, the lazy seller: any learned rule must beat it clearly, or it has learned nothing.',
  idea: [
    'The laziest rule never looks at the mango: always say the most common answer. With 7 sweet and 3 sour in the basket, always saying sweet errs only on the 3 sour ones, 0.30, so 70 % accuracy for zero effort. A constant c is wrong on every mango with another label, so under 0/1 loss the **best constant** is the **most common label**. With k = n every point’s neighbours are the whole basket, so k-NN is exactly this rule.',
    'For numbers the best constant depends on the loss. On 11, 13, 14, 14, 15, 16, 22 °Brix the **mean** 15 minimises the squared loss (average 10.29) and the **median** 14 the absolute loss (average 2.14); the one big value 22 pulls the mean up. The loss the best constant reaches is the **baseline** a model must beat. **R²** is literally “how much better than the best constant”: R² = 0 means no better than ȳ, R² < 0 means worse than the lazy rule, a bug or an overfit model.',
    'Classic trap: 1000 test mangoes, 950 sweet. A model with 95 % accuracy equals the constant “sweet” and has learned nothing; a friend’s 96 % means 40 errors instead of 50, a real but modest 20 % fewer mistakes. Always report the baseline, and for a rare class look at **recall** on it: the constant catches zero sour mangoes.'
  ],
  box: '\\begin{aligned} \\text{0/1:}&\\quad \\tfrac1n\\textstyle\\sum_i\\delta_{c\\ne y_i}=1-\\frac{\\#\\{i:y_i=c\\}}{n}\\ \\Rightarrow\\ c^*=\\text{most common label}\\\\ \\text{squared:}&\\quad c^*=\\bar y,\\qquad \\text{absolute:}\\quad c^*=\\operatorname{median}(y_1,\\dots,y_n)\\\\ R^2&=1-\\frac{\\text{MSE of your model}}{\\text{MSE of the best constant }\\bar y}=1-\\frac{\\text{MSE}}{\\operatorname{Var}(y)}\\end{aligned}',
  syms: [['c^*', 'the best constant prediction'], ['\\delta_{c\\ne y_i}', '1 if the constant is wrong on mango i'], ['\\#\\{i:y_i=c\\}', 'the number of mangoes with label c'], ['\\bar y', 'the mean label'], ['n', 'the number of mangoes'], ['R^2', 'the improvement over the best constant']],
  wrong: 'With unbalanced classes (95 % sweet) a 95 % accuracy may be no better than the constant. Compare with the baseline, not with 50 %.',
  sum: ['The best constant is the mode, the mean or the median.', 'Report it next to every score; beat it clearly.'],
  sticker: 'A bar of 7 sweet and 3 sour mangoes with “always say sweet: 0.30”, and a °Brix line with mean 15 and median 14.'
},
50205: {
  t: 'Cover and Hart: 1-NN is at most twice the Bayes error', src: 'CS 4780 L2 · video T02 part 6, 9:03 · Cover & Hart (1967)',
  for: 'This is the guarantee behind k-NN: with enough data, copying your nearest neighbour is never far from optimal.',
  idea: [
    'Draw more and more tasted mangoes and watch the distance from the test mango 𝐱_t to its nearest one 𝐱_NN: it shrinks to 0 as n → ∞. The nearest mango becomes a perfect look-alike, a **twin** with the same P(y | ·). 1-NN copies the twin’s label and is wrong only when the two labels differ, which happens in two ways: the test mango has the likely label and the twin not, or the other way round. Each probability in front is at most 1, so dropping them can only grow the sum, and as the twin looks the same, both brackets equal the **Bayes error**: twice the Bayes error.',
    '**Sharper, for two classes.** With η = P(+1 | 𝐱) and r = min(η, 1 − η) the Bayes error at 𝐱, the 1-NN error there is exactly 2η(1 − η) = 2r(1 − r). Since r(1 − r) bends down, **Jensen** gives 2ε*(1 − ε*), and 2r(1 − r) ≥ r gives the lower bound ε*. If the perfect seller errs 20 %, 1-NN errs at most 32 %, not the full 40 %.',
    'Good news: the simplest learner is asymptotically within a factor 2 of the best. Catch 1: the proof needs dist(𝐱_NN, 𝐱_t) → 0, and in high d the neighbours never get close. Catch 2: nothing is said about finite n. With k → ∞ and k/n → 0, k-NN is **consistent** and reaches the Bayes error.'
  ],
  box: '\\begin{aligned} \\epsilon_{NN}&=P(y^*|\\mathbf x_t)\\big(1-P(y^*|\\mathbf x_{NN})\\big)+P(y^*|\\mathbf x_{NN})\\big(1-P(y^*|\\mathbf x_t)\\big)\\\\ &\\le\\big(1-P(y^*|\\mathbf x_{NN})\\big)+\\big(1-P(y^*|\\mathbf x_t)\\big)\\ \\xrightarrow{\\ \\mathbf x_{NN}\\to\\mathbf x_t\\ }\\ 2\\,\\epsilon_{BayesOpt}\\\\ \\epsilon^*&\\le\\epsilon_{NN}=\\mathbb E_{\\mathbf x}[2r(1-r)]\\le2\\epsilon^*(1-\\epsilon^*)\\le2\\epsilon^*\\end{aligned}',
  syms: [['\\epsilon_{NN}', 'the asymptotic 1-NN error'], ['\\mathbf x_t', 'the test mango'], ['\\mathbf x_{NN}', 'its nearest tasted twin'], ['y^*', 'the Bayes label at x_t'], ['\\epsilon_{BayesOpt}=\\epsilon^*', 'the Bayes error'], ['r=\\min(\\eta,1-\\eta)', 'the Bayes error at one x, with η = P(+1 | x)']],
  wrong: 'An asymptotic statement (n → ∞) that needs dist(𝐱_NN, 𝐱_t) → 0, which fails badly when d is large. It does not say 1-NN is good on your finite dataset.',
  sum: ['With infinite data, 1-NN is within a factor two of optimal.', 'It needs neighbours that are really near.'],
  sticker: 'The band ε* ≤ ε_NN ≤ 2ε*(1 − ε*) against ε*, the loose line 2ε*, and the point ε* = 0.2 → 0.32 marked.'
},
50206: {
  t: 'The curse of dimensionality', src: 'CS 4780 L2 · video T02 part 7, 11:02',
  for: 'This shows exactly where k-NN breaks: with many features the “nearest” mangoes are not near.',
  idea: [
    'Spread n points uniformly in the unit cube [0, 1]ᵈ and take the smallest cube, of edge ℓ, around a test point that holds its k nearest neighbours. It holds a share k/n of the points, so its volume ℓᵈ is about k/n. With k = 10 and n = 1000, ℓ = 0.01^(1/d): 0.1 for d = 2 (really local), 0.63 for d = 10, 0.955 for d = 100 and 0.9954 for d = 1000. The neighbourhood swallows the whole space. Keeping ℓ = 0.1 needs n = k·10ᵈ points: 10¹¹ for d = 10, 10¹⁰¹ for d = 100. More data cannot save you.',
    'Second view, **distance concentration**: for one coordinate the squared gap of two uniform numbers has mean 1/6 and a fixed spread. A squared distance adds d independent pieces, so its mean grows like d and its spread like √d, and sd/mean ≈ 1.18/√d → 0: every distance is about the same. In a simulation the farthest point is 40 times farther than the nearest in d = 2 but only 11 % farther in d = 1000. The nearest neighbours are then barely nearer than random points, their vote carries little, and Cover–Hart’s dist(𝐱_NN, 𝐱_t) → 0 fails.',
    'Third view: a share 1 − 0.9ᵈ of the cube lies within 0.05 of its surface (0.19, 0.65, 0.995 for d = 2, 10, 50), so a new point usually sits at the edge of the data and prediction becomes **extrapolation**.'
  ],
  box: '\\begin{gathered}\\ell^d\\approx\\frac kn\\ \\Rightarrow\\ \\ell\\approx\\Big(\\frac kn\\Big)^{1/d},\\qquad \\ell=0.1\\ \\Rightarrow\\ n=k\\cdot10^d\\\\ \\|\\mathbf x-\\mathbf z\\|^2:\\ \\text{mean }\\frac d6,\\ \\text{sd }\\sqrt{\\frac{7d}{180}}\\ \\Rightarrow\\ \\frac{\\text{sd}}{\\text{mean}}\\approx\\frac{1.18}{\\sqrt d}\\to0,\\qquad 1-0.9^d\\ \\text{near the surface}\\end{gathered}',
  syms: [['\\ell', 'the edge of the cube holding the k neighbours'], ['k', 'the number of neighbours'], ['n', 'the number of points'], ['d', 'the number of features'], ['\\mathbf x,\\mathbf z', 'two uniform points in [0,1]ᵈ'], ['1-0.9^d', 'the share of volume within 0.05 of the boundary']],
  wrong: 'The curse is about uniform data filling the whole space. Real data such as faces and digits lie near a low-dimensional manifold, where k-NN can still work.',
  sum: ['In high d, neighbourhoods must span the space to hold anything.', 'Near and far become the same, so the vote carries little.'],
  sticker: 'A unit square with a small neighbour square of edge 0.1, and bars of ℓ for d = 2, 10, 100, 1000 filling 0.1, 0.63, 0.955, 0.9954.'
},
50207: {
  t: 'Distances to hyperplanes in high dimensions', src: 'CS 4780 L2 · video T02 part 8, 12:50',
  for: 'Points drift apart in high dimensions but stay close to hyperplanes. That is why linear classifiers survive the curse.',
  idea: [
    'Two kinds of distance: between two mangoes, and from a mango to the sweet/sour boundary. Every extra feature adds one more nonnegative square Δz² under the root, so **pairwise distances can only grow**. The distance to the boundary 𝐰ᵀ𝐱 + b = 0 looks only along the arrow 𝐰: the other d − 1 directions are parallel to the plane and change nothing. In a simulation of uniform points in [0, 1]ᵈ the mean distance between two points grows from 0.52 (d = 2) through 1.26 and 4.07 to 12.9 (d = 1000), while the mean distance to the plane x₁ = 0.5 stays about 0.25.',
    'So **in high d points are far from each other but close to hyperplanes**. Good news: linear classifiers such as the Perceptron and the SVM only need the distance to the boundary, which the curse does not touch. Bad news: every point sits next to the boundary, so a tiny nudge can flip the verdict. Change every pixel by ε in the direction of sign(w_r) and the score moves by ε‖𝐰‖₁: with |w_r| = 1, d = 10⁶ and ε = 10⁻³ that is 1000, invisible per pixel and huge in total. These are **adversarial examples**, and the notes blame geometry, not network complexity.',
    'The escape is **low-dimensional structure**: points in ℝ² lying on a spiral are described by one number, so their **intrinsic dimension** is 1. Faces in millions of pixels vary along fewer than 50 attributes, so the volume argument uses the intrinsic dimension and k-NN works again.'
  ],
  box: '\\begin{gathered}\\sqrt{\\Delta x^2+\\Delta y^2}\\ \\le\\ \\sqrt{\\Delta x^2+\\Delta y^2+\\Delta z^2},\\qquad \\operatorname{dist}(\\mathbf x,\\text{plane})=\\frac{|\\mathbf w^\\top\\mathbf x+b|}{\\|\\mathbf w\\|}\\\\ \\Delta(\\mathbf w^\\top\\mathbf x)=\\epsilon\\sum_r|w_r|=\\epsilon\\,\\|\\mathbf w\\|_1\\end{gathered}',
  syms: [['\\Delta x,\\Delta y,\\Delta z', 'the differences between two mangoes along each axis'], ['\\mathbf w,\\,b', 'the normal and offset of the boundary'], ['\\epsilon', 'the change made to every pixel'], ['w_r', 'the weight on pixel r'], ['\\|\\mathbf w\\|_1', 'the sum of |w_r| over all d weights']],
  wrong: 'Adversarial examples are often blamed on network complexity; the geometry already puts every point near the decision hyperplane. And “high d” means high intrinsic d.',
  sum: ['More features push mangoes apart from each other.', 'Distance to a hyperplane looks along one direction only.'],
  sticker: 'A boundary line with two mangoes far apart (dashed between them), short drops from each to the line, and the simulation table.'
},

/* ---------- Topic 3 · The Perceptron (video T03) ---------- */
50301: {
  t: 'The linear classifier', src: 'CS 4780 L3 · video T03 part 1, 0:00',
  for: 'Every method from the Perceptron to the SVM uses this model, and the bias trick here is used everywhere after.',
  idea: [
    'Turn yellowness x₁ and softness x₂ into one **sweetness score** s(𝐱) = 3x₁ + 2x₂ − 4 = 𝐰ᵀ𝐱 + b, and buy if it is positive. The **boundary** s(𝐱) = 0 is a **hyperplane** that cuts the plane into a sweet half and a sour half. Changing b **slides** it parallel to itself, at distance |b|/‖𝐰‖ from the origin; turning 𝐰 **rotates** it, and the arrow 𝐰 always stands perpendicular to the line and points into the + side.',
    'Three facts of the geometry. (1) Two points on the plane give the same score 0, so 𝐰ᵀ(𝐱_a − 𝐱_b) = 0: 𝐰 is the **normal**. (2) Split 𝐱 into its foot 𝐱_⊥ on the plane plus a step r along 𝐰/‖𝐰‖: the score divided by ‖𝐰‖ is exactly that step, the **signed distance**. (3) Scaling (𝐰, b) by c > 0 doubles every score but never changes a sign, so the length of 𝐰 carries no information and a scale must be fixed before talking about margins.',
    'The **bias trick**: append a constant 1 to every input and put b inside 𝐰 as an extra weight, so h(𝐱) = sign(𝐰ᵀ𝐱) from now on. Without it, sour at x = 1 and sweet at x = 3 cannot be split through the origin; lifted to (x, 1), 𝐰̃ = (1, −2) gives −1 and +1, and the cut sits at x = 2 = −b/w. Labels are ±1, and for now we assume a separating line exists.'
  ],
  box: '\\begin{aligned} h(\\mathbf x)&=\\operatorname{sign}(\\mathbf w^\\top\\mathbf x+b),\\qquad r=\\frac{\\mathbf w^\\top\\mathbf x+b}{\\|\\mathbf w\\|}\\ \\ (\\text{signed distance})\\\\ \\operatorname{sign}\\big((c\\mathbf w)^\\top\\mathbf x+cb\\big)&=\\operatorname{sign}(\\mathbf w^\\top\\mathbf x+b)\\quad\\forall c>0\\\\ \\mathbf w^\\top\\mathbf x+b&=\\begin{bmatrix}\\mathbf w\\\\ b\\end{bmatrix}^{\\!\\top}\\begin{bmatrix}\\mathbf x\\\\ 1\\end{bmatrix}=\\tilde{\\mathbf w}^\\top\\tilde{\\mathbf x}\\end{aligned}',
  syms: [['\\mathbf w', 'how much each feature counts; normal to the boundary'], ['b', 'the threshold; |b|/‖w‖ is the distance to the origin'], ['\\mathbf x', 'the mango’s features'], ['r', 'the signed distance to the boundary'], ['c', 'any positive rescaling'], ['\\tilde{\\mathbf w},\\tilde{\\mathbf x}', 'weights and features with the bias absorbed']],
  wrong: 'Without the bias or a constant feature, a 1-d data set such as sour at 1, sweet at 3 cannot be separated by a hyperplane through the origin. And (𝐰, b) ↦ (c𝐰, cb), c > 0, changes nothing.',
  sum: ['A linear classifier takes the sign of 𝐰ᵀ𝐱 + b; 𝐰 is normal to the boundary.', 'Appending a constant 1 absorbs b into 𝐰.'],
  sticker: 'Sweet and sour mangoes in the yellowness–softness plane, the line 3x₁ + 2x₂ − 4 = 0 with 𝐰 = (3, 2) perpendicular, and the 1-d bias trick.'
},
50302: {
  t: 'The correct-side test', src: 'CS 4780 L3 · video T03 part 2, 1:40',
  for: 'This one inequality is how the Perceptron, logistic regression and the SVM all check a prediction.',
  idea: [
    'With the score s(𝐱) = 3x₁ + 2x₂ − 4, a sweet mango at (0.8, 0.7) scores −0.6 and sits on the sour side, and a sour one at (0.15, 2) scores +0.45 and sits on the sweet side. One test flags both kinds of mistake: multiply the true label by the score. **Case y = +1:** multiplying changes nothing, so we need a positive score. **Case y = −1:** the sign flips, so a positive product means a negative score, which says sour: correct. A score of exactly 0, on the boundary, counts as a **mistake**: y𝐰ᵀ𝐱 ≤ 0 is the Perceptron’s update test.',
    'The size means something too. y(𝐰ᵀ𝐱 + b) is the **functional margin**; divided by ‖𝐰‖ it is the **geometric margin**, the signed distance. The sweet mango (2, 1.5) scores 5.0 and sits 5.0/√13 = 1.39 units inside the sweet side. Doubling 𝐰 doubles the functional margin but not the geometric one, so only the geometric one is a real distance.',
    'Every classification loss of the course is a function of z = y𝐰ᵀ𝐱: the **0/1 loss** δ(z ≤ 0); the **Perceptron loss** max(0, −z), zero when correct, whose slope gives the Perceptron update; the **hinge** max(0, 1 − z) of the SVM, which also wants a safety gap z ≥ 1; and the **logistic loss** log₂(1 + e^(−z)), a smooth version.'
  ],
  box: '\\begin{aligned} y_i\\,(\\mathbf w^\\top\\mathbf x_i)>0&\\iff h(\\mathbf x_i)=\\operatorname{sign}(\\mathbf w^\\top\\mathbf x_i)=y_i\\\\ \\text{functional: } y_i(\\mathbf w^\\top\\mathbf x_i+b),&\\qquad \\text{geometric: } \\frac{y_i(\\mathbf w^\\top\\mathbf x_i+b)}{\\|\\mathbf w\\|}\\\\ z=y\\,\\mathbf w^\\top\\mathbf x:\\quad \\delta_{z\\le0},&\\quad \\max(0,-z),\\quad \\max(0,1-z),\\quad \\log_2(1+e^{-z})\\end{aligned}',
  syms: [['y_i', 'the taste, −1 or +1'], ['\\mathbf w^\\top\\mathbf x_i', 'the mango’s score (bias absorbed)'], ['z=y\\,\\mathbf w^\\top\\mathbf x', 'label times score'], ['\\delta_{z\\le0}', 'the 0/1 loss'], ['\\max(0,-z)', 'the Perceptron loss'], ['\\max(0,1-z)', 'the hinge loss (SVM)'], ['\\log_2(1+e^{-z})', 'the logistic loss']],
  wrong: 'With labels in {0, 1} the product is 0 for every negative example, so the test says nothing: convert with ỹ = 2y − 1 first. And a score of exactly 0 is a mistake (≤ 0), not a correct answer.',
  sum: ['Correct means yᵢ𝐰ᵀ𝐱ᵢ > 0; zero or less is a mistake.', 'Every classification loss is a function of z = y𝐰ᵀ𝐱.'],
  sticker: 'The score line with four mangoes, two circled on the wrong side, and label × score written beside each.'
},
50303: {
  t: 'The Perceptron algorithm', src: 'CS 4780 L3 · video T03 part 3, 3:21 · Rosenblatt (1958)',
  for: 'The first learning algorithm of the course: it finds a separating hyperplane by learning from each disappointment.',
  idea: [
    'Initialise 𝐰 = 𝟎 and walk through the basket again and again, counting mistakes m in each pass. When y𝐰ᵀ𝐱 ≤ 0, **update** 𝐰 ← 𝐰 + y𝐱: a missed sweet mango is added to the weights, a sour one wrongly bought is subtracted. The algorithm is **mistake-driven**: a correctly classified mango never changes 𝐰. It stops only after a **clean pass**, m = 0. Every 𝐱 ends with a constant 1 (bias absorbed). Geometrically, with 𝐰 = (1, −1) the sweet mango 𝐱 = (1, 2) scores −1; adding it gives (2, 1), the arrow tips toward the mango, the boundary turns, and the new score is 4.',
    'What one update does to that mango: its y𝐰ᵀ𝐱 grows by exactly ‖𝐱‖², since y² = 1, so it moves towards the correct side. But a push of 2 cannot fix a score of −5: **one update does not guarantee the point is now correct**, and it may break points that were correct. Why it still finishes is the convergence theorem.',
    '**Dual view:** starting from 𝟎 we only ever add ±𝐱ᵢ, so 𝐰 = Σαᵢyᵢ𝐱ᵢ with αᵢ the number of mistakes on 𝐱ᵢ; predictions need only inner products, the seed of kernels. **SGD view:** the Perceptron is stochastic gradient descent with step size 1 on the Perceptron loss. On **non-separable** data some mango is always wrong and the loop never ends; in practice cap the passes and keep the best (pocket) or the average 𝐰. Order matters, and any separating 𝐰 is accepted, not the best one (that is the SVM).'
  ],
  box: '\\begin{aligned} \\text{if } y(\\mathbf w^\\top\\mathbf x)\\le0:&\\quad \\mathbf w\\leftarrow\\mathbf w+y\\,\\mathbf x\\qquad(\\mathbf w_0=\\mathbf 0,\\ \\text{until a pass with } m=0)\\\\ y(\\mathbf w+y\\mathbf x)^\\top\\mathbf x&=y\\,\\mathbf w^\\top\\mathbf x+\\|\\mathbf x\\|^2\\\\ \\mathbf w=\\sum_{i=1}^{n}\\alpha_i y_i\\mathbf x_i,&\\qquad \\ell(\\mathbf w)=\\max(0,-y\\mathbf w^\\top\\mathbf x),\\ \\ \\mathbf w-\\nabla\\ell=\\mathbf w+y\\mathbf x\\end{aligned}',
  syms: [['\\mathbf w', 'the weights, starting at 0'], ['\\mathbf x', 'the mango checked (ending with a 1)'], ['y', 'its taste, −1 or +1'], ['m', 'the mistakes in the current pass'], ['\\|\\mathbf x\\|^2', 'the push one update gives'], ['\\alpha_i', 'the number of mistakes made on x_i'], ['\\ell(\\mathbf w)', 'the Perceptron loss']],
  wrong: 'One update does not guarantee that point is now correct; it only raises y𝐰ᵀ𝐱 by ‖𝐱‖². On non-separable data the loop never ends.',
  sum: ['On every mistake, add y𝐱 to 𝐰; stop after a clean pass.', 'The result is Σαᵢyᵢ𝐱ᵢ, and it is SGD on the Perceptron loss.'],
  sticker: 'The old boundary and arrow 𝐰 = (1, −1), the missed sweet mango (1, 2), and the new arrow (2, 1) with its turned boundary.'
},
50304: {
  t: 'The margin of a separating hyperplane', src: 'CS 4780 L3 · video T03 part 4, 5:20',
  for: 'The margin measures how clear-cut the basket is; the convergence theorem on the next page is stated in it.',
  idea: [
    'Assume some perfect separating direction 𝐰* exists, so yᵢ𝐱ᵢᵀ𝐰* > 0 for every mango. We do not know it; it only appears in the proof. Fix the scale: 𝐰* has length 1 and every mango lies in the **unit ball**, ‖𝐱ᵢ‖ ≤ 1. The **margin** γ is the smallest |𝐱ᵢᵀ𝐰*|, the gap between the boundary and the closest mango, and because 𝐰* separates, every label-times-score is at least γ.',
    'Why the rescaling is allowed: dividing 𝐰* by its length keeps every sign, and dividing every 𝐱ᵢ by R = max ‖𝐱ᵢ‖ keeps every sign too, so separability does not change. Only the numbers change: the margin is divided by R, which is why textbooks also write the bound as R²/γ².',
    'Every separating 𝐰* has its own margin. For the lecture’s four mangoes, sweet (0.6, 0.6) and (0.2, 0.8), sour (−0.6, −0.2) and (−0.1, −0.7), turning the boundary changes the margin, and it turns negative when the line stops separating. The best is at 45°, 𝐰* = (1, 1)/√2: yᵢ𝐱ᵢᵀ𝐰* = 0.849, 0.707, 0.566, 0.566, so γ = 0.566 and the Perceptron will make at most 1/γ² = 3.1 mistakes. Picking the 𝐰* with the **largest** margin is exactly the **SVM**.'
  ],
  box: '\\begin{aligned} \\exists\\,\\mathbf w^*:&\\ y_i(\\mathbf x_i^\\top\\mathbf w^*)>0\\ \\forall i,\\qquad \\|\\mathbf w^*\\|=1,\\ \\ \\|\\mathbf x_i\\|\\le1\\\\ \\gamma&=\\min_i\\big|\\mathbf x_i^\\top\\mathbf w^*\\big|\\ \\Rightarrow\\ y_i(\\mathbf x_i^\\top\\mathbf w^*)=|\\mathbf x_i^\\top\\mathbf w^*|\\ge\\gamma\\ \\ \\forall i\\\\ \\mathbf x_i\\to\\mathbf x_i/R,\\ R&=\\max_i\\|\\mathbf x_i\\|:\\quad \\gamma_{\\text{rescaled}}=\\gamma_{\\text{raw}}/R\\end{aligned}',
  syms: [['\\mathbf w^*', 'a fixed, unknown unit separating direction'], ['\\mathbf x_i', 'a mango, inside the unit ball'], ['y_i', 'its taste, ±1'], ['\\gamma', 'the margin: distance to the closest mango'], ['R', 'the largest mango length before rescaling']],
  wrong: 'The margin is defined for the fixed, unknown 𝐰*, not for the Perceptron’s current 𝐰, and it only makes sense after the normalisation ‖𝐰*‖ = 1, ‖𝐱ᵢ‖ ≤ 1.',
  sum: ['The margin is the distance from 𝐰*’s boundary to the nearest mango.', 'Every mango clears it: yᵢ𝐱ᵢᵀ𝐰* ≥ γ.'],
  sticker: 'The unit circle with four mangoes, the 45° boundary and 𝐰*, and dashed lines at distance γ = 0.566 through the closest mangoes.'
},
50305: {
  t: 'Perceptron convergence', src: 'CS 4780 L3 · video T03 part 5, 6:42 · Novikoff (1962)',
  for: 'This turns “it stops on separable data” into a number: at most 1/γ² mistakes, whatever n and d.',
  idea: [
    '**Theorem (Novikoff).** Under the margin setup (‖𝐰*‖ = 1, ‖𝐱ᵢ‖ ≤ 1, yᵢ𝐱ᵢᵀ𝐰* ≥ γ > 0), the Perceptron started at 𝐰 = 𝟎 makes at most 1/γ² updates, whatever the order of the data and however large n and d are. Proof idea: watch 𝐰ᵀ𝐰*, how much 𝐰 points along the perfect direction, and 𝐰ᵀ𝐰, how long 𝐰 is. The first grows fast, the second slowly; they cannot both continue forever.',
    '**Step 1, alignment grows by at least γ:** the update adds y𝐱ᵀ𝐰*, which is at least γ by the margin, so after M updates from 𝟎, 𝐰ᵀ𝐰* ≥ Mγ, a straight line. **Step 2, length² grows by at most 1:** the cross term 2y𝐰ᵀ𝐱 is at most 0 because we only update on a mistake, and y²𝐱ᵀ𝐱 ≤ 1 inside the unit ball, so 𝐰ᵀ𝐰 ≤ M and ‖𝐰‖ grows like √M. **Step 3, squeeze:** Cauchy–Schwarz with ‖𝐰*‖ = 1 gives Mγ ≤ ‖𝐰‖ ≤ √M, so M ≤ 1/γ². In the picture, the line Mγ must stay below the curve √M; they cross at 1/γ², and a bigger gap makes the line steeper.',
    'Remarks: the bound is **independent of n and d**; it counts **updates**, not passes (at most 1/γ² passes with mistakes plus one clean pass); it needs 𝐰₀ = 𝟎 and the rescaling, else M ≤ R²/γ². In angle form cos∠(𝐰, 𝐰*) ≥ √M·γ, and a cosine cannot exceed 1. Large margin means fast learning, the motivation for the SVM.'
  ],
  box: '\\begin{aligned} (\\mathbf w+y\\mathbf x)^\\top\\mathbf w^*&=\\mathbf w^\\top\\mathbf w^*+y\\,\\mathbf x^\\top\\mathbf w^*\\ \\ge\\ \\mathbf w^\\top\\mathbf w^*+\\gamma\\ \\ \\Rightarrow\\ \\ \\mathbf w^\\top\\mathbf w^*\\ge M\\gamma\\\\ (\\mathbf w+y\\mathbf x)^\\top(\\mathbf w+y\\mathbf x)&=\\mathbf w^\\top\\mathbf w+\\underbrace{2y\\,\\mathbf w^\\top\\mathbf x}_{\\le0}+\\underbrace{y^2\\mathbf x^\\top\\mathbf x}_{\\le1}\\ \\ \\Rightarrow\\ \\ \\mathbf w^\\top\\mathbf w\\le M\\\\ M\\gamma\\le\\mathbf w^\\top\\mathbf w^*&\\le\\|\\mathbf w\\|\\,\\|\\mathbf w^*\\|\\le\\sqrt M\\ \\ \\Rightarrow\\ \\ M\\le\\frac1{\\gamma^2}\\ \\ \\Big(\\text{raw data: } M\\le\\frac{R^2}{\\gamma^2}\\Big)\\end{aligned}',
  syms: [['M', 'the number of updates'], ['\\gamma', 'the margin of w*'], ['\\mathbf w', 'the weights after M updates, from 0'], ['\\mathbf w^*', 'the unit separating direction'], ['\\mathbf x,\\,y', 'the mistaken mango and its taste'], ['R', 'max ‖xᵢ‖ when the data are not rescaled']],
  wrong: 'The bound needs 𝐰 initialised at 𝟎, ‖𝐱‖ ≤ 1 and ‖𝐰*‖ = 1, and it bounds the number of updates, not the number of passes or the training time.',
  sum: ['Each update gains at least γ along 𝐰* but at most 1 in squared length.', 'So M ≤ 1/γ²: a wide gap means fast learning.'],
  sticker: 'The line Mγ and the curve √M against M, crossing at M = 1/γ², with the hand-run’s 5 updates against the bound 30.'
},
50306: {
  t: 'XOR: where the Perceptron fails', src: 'CS 4780 L3 · video T03 part 6, 8:28 · Minsky & Papert (1969)',
  for: 'The standard proof that simple data can defeat every hyperplane, which motivates feature maps, kernels and hidden layers.',
  idea: [
    'A variety with a twist is sweet only when exactly one of “yellow” (x₁) and “soft” (x₂) holds: (0, 1) and (1, 0) are +1, (0, 0) and (1, 1) are −1, so the sweet mangoes sit on **opposite corners** of the feature square. Turn any straight line and there is always a sweet and a sour mango on the same side. **Proof (Minsky and Papert):** a separating w₁x₁ + w₂x₂ + b needs four strict inequalities. Adding the two sour rows gives w₁ + w₂ + 2b < 0; adding the two sweet rows gives the very same expression > 0. A number cannot be both: XOR is **not linearly separable**.',
    'Run the Perceptron on features (x₁, x₂, 1) from 𝐰 = 𝟎: in pass 1 every one of the four mangoes is a mistake, and after the fourth update the weights are back to exactly 𝟎. Every pass is identical, so the loop “until m = 0” never ends. The Perceptron does not detect non-separability; it just never stops.',
    '**The fix: add the feature x₁x₂**, which is 1 only when both traits hold. On φ(𝐱) = (x₁, x₂, x₁x₂, 1), from 𝟎 and in the same order, the Perceptron converges after 12 passes to 𝐰 = (2, 2, −5, −1). The corners score −1, +1, +1, −2, all correct, and in the original square the boundary is **curved**: linear in the new features, non-linear in the old. Later fixes: kernels, decision trees and neural networks with a hidden layer. XOR helped cause the first AI winter.'
  ],
  box: '\\begin{aligned} (0,0)\\mapsto-1:&\\ b<0, & (1,1)\\mapsto-1:&\\ w_1+w_2+b<0\\\\ (0,1)\\mapsto+1:&\\ w_2+b>0, & (1,0)\\mapsto+1:&\\ w_1+b>0\\\\ \\text{sour rows: }&w_1+w_2+2b<0, & \\text{sweet rows: }&w_1+w_2+2b>0\\ \\ \\text{contradiction}\\\\ \\phi(\\mathbf x)=(x_1,&\\,x_2,\\,x_1x_2,\\,1), & s=2x_1&+2x_2-5x_1x_2-1\\end{aligned}',
  syms: [['x_1,x_2', 'yellow? soft? (0 or 1)'], ['w_1,w_2', 'the weights on the two traits'], ['b', 'the bias'], ['\\phi(\\mathbf x)', 'the features with the product x₁x₂ added'], ['s', 'the learned score on φ(x)']],
  wrong: 'The failure belongs to the features, not the labels: with the extra feature x₁x₂ the same labels are separable. And the Perceptron does not report non-separability; it loops forever.',
  sum: ['No line separates XOR; the Perceptron loops forever.', 'One extra feature x₁x₂ makes it separable, with a curved boundary.'],
  sticker: 'The unit square with sweet mangoes on (0,1), (1,0), sour on (0,0), (1,1), a crossed-out line, and the curved boundary of the fixed score.'
}
});
