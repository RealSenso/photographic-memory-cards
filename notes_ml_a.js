/* ML notebook pages, topics 1-6. One page per old card id (the key), in the order they are written into the A4 grid notebook.
   Fields: t title · src margin pointer · for (what it is for) · idea (prose paragraphs; **bold** = key term) · box (the one boxed formula, LaTeX)
   · syms ([symbol LaTeX, meaning]) · ex (the problem) · steps · ans · wrong (where it goes wrong) · sum (two-line summary) · sticker (what to draw). */
window.NOTES_ML = Object.assign(window.NOTES_ML || {}, {

/* ---------- Topic 1 · Setup, loss and generalization ---------- */
50101: {
  t: 'Supervised learning', src: 'CS 4780 L1',
  for: 'This fixes the vocabulary of the course: what the data are and what counts as success.',
  idea: [
    'In **supervised learning** we are given a training set D of n labelled pairs. Each pair consists of a **feature vector** 𝐱ᵢ, a point in ℝᵈ that describes one example, and its **label** yᵢ, an element of the label space C.',
    'The pairs are assumed **independent and identically distributed** (i.i.d.) draws from a fixed but unknown distribution P(X, Y), of which we only ever see the sample D. The goal is a function h from ℝᵈ to C such that, for a new pair drawn from P, h(𝐱) equals y with high probability.'
  ],
  box: 'D=\\{(\\mathbf x_1,y_1),\\ldots,(\\mathbf x_n,y_n)\\}\\subseteq\\mathbb R^d\\times\\mathcal C,\\qquad (\\mathbf x_i,y_i)\\overset{\\text{i.i.d.}}{\\sim}P(X,Y)',
  syms: [['D', 'the training set'], ['n', 'the number of training pairs'], ['\\mathbf x_i', 'the feature vector of example i'], ['d', 'the number of features'], ['y_i', 'the label of example i'], ['\\mathcal C', 'the label space'], ['P(X,Y)', 'the unknown joint distribution of inputs and labels']],
  ex: 'Four mangoes are described by (colour score, softness): (0.9, 0.7) sweet, (0.8, 0.6) sweet, (0.2, 0.9) sour, (0.3, 0.2) sour. Write the problem in the notation above.',
  steps: ['There are four pairs, so n = 4.', 'Each feature vector has two coordinates, so d = 2.', 'Encode sweet as +1 and sour as −1, so C = {−1, +1}.', 'We want h from ℝ² to {−1, +1} that labels a new mango such as (0.7, 0.5).'],
  ans: 'n = 4, d = 2, C = {−1, +1}.',
  wrong: 'i.i.d. is an assumption. If new examples come from a different P (another farm, next season), no guarantee about h carries over.',
  sum: ['Supervised learning means learning h from i.i.d. labelled pairs.', 'Success is measured on new draws from P, not on D.'],
  sticker: 'Draw a 2-D feature plane with a few + and − points, and one unlabelled point marked “?”.'
},
50102: {
  t: 'Label spaces and feature vectors', src: 'CS 4780 L1',
  for: 'The type of label decides which kind of problem we are solving, and the shape of the feature vector decides which methods are cheap.',
  idea: [
    'The label space C comes in three standard forms. In **binary classification** C has two elements, written either {0, 1} or {−1, +1}. In **multi-class classification** C = {1, …, K} with K at least 2. In **regression** C = ℝ, so the label is a real number.',
    'A feature vector 𝐱ᵢ has one coordinate per feature, so its j-th coordinate x_ij measures feature j of example i. A feature vector is **dense** when most coordinates are nonzero, as for an image, and **sparse** when most are zero, as for a **bag-of-words** text vector, whose length is the vocabulary size but which counts only the few words that occur.'
  ],
  box: '\\mathbf x_i=(x_{i1},x_{i2},\\ldots,x_{id})^\\top\\in\\mathbb R^d,\\qquad \\mathcal C\\in\\big\\{\\{-1,+1\\},\\ \\{1,\\ldots,K\\},\\ \\mathbb R\\big\\}',
  syms: [['\\mathbf x_i', 'the feature vector of example i'], ['x_{ij}', 'the value of feature j for example i'], ['d', 'the number of features'], ['\\mathcal C', 'the label space'], ['K', 'the number of classes']],
  ex: 'Vocabulary: (ripe, sweet, sour, cheap, mango). Encode the review “sweet sweet mango” as a bag-of-words vector and say whether it is dense or sparse.',
  steps: ['The vocabulary has five words, so d = 5.', 'Count each word: ripe 0, sweet 2, sour 0, cheap 0, mango 1.', 'So 𝐱 = (0, 2, 0, 0, 1).', 'Three of the five coordinates are zero.'],
  ans: '𝐱 = (0, 2, 0, 0, 1). It is sparse; with a real vocabulary of 50 000 words almost every coordinate would be zero.',
  wrong: 'With labels in {0, 1}, the test “yᵢ 𝐰ᵀ𝐱ᵢ > 0 means correct” fails; the Perceptron and the SVM need {−1, +1}.',
  sum: ['Binary, multi-class or regression is decided by C.', 'Features are vectors in ℝᵈ, dense or sparse.'],
  sticker: 'Draw a five-box vector with the word counts written inside and the zero boxes shaded.'
},
50103: {
  t: 'Loss functions', src: 'CS 4780 L1',
  for: 'A loss turns “how good is this h on the data” into a number, so learning becomes minimising that number.',
  idea: [
    'Fix a **hypothesis class** H, the set of functions we are willing to consider. A **loss function** scores each h in H on D, with zero as perfect, and **learning** means choosing the h in H with the smallest loss.',
    'The **zero-one loss** is the fraction of training points that h gets wrong, which is the training error. The **squared loss** averages the squared difference between prediction and label, and its best constant prediction is the mean label. The **absolute loss** averages the absolute difference, and its best constant prediction is the median.'
  ],
  box: 'L_{sq}(h)=\\frac1n\\sum_{i=1}^{n}\\big(h(\\mathbf x_i)-y_i\\big)^2',
  syms: [['L_{sq}(h)', 'the squared loss of hypothesis h'], ['n', 'the number of training points'], ['h(\\mathbf x_i)', 'the prediction for example i'], ['y_i', 'the true label of example i']],
  ex: 'Labels 1, 2, 9. Compare the constant predictions h = 4 (the mean) and h = 2 (the median) under squared and absolute loss.',
  steps: ['Squared loss of h = 4: (9 + 4 + 25)/3 = 38/3 ≈ 12.67.', 'Squared loss of h = 2: (1 + 0 + 49)/3 = 50/3 ≈ 16.67.', 'Absolute loss of h = 4: (3 + 2 + 5)/3 = 10/3 ≈ 3.33.', 'Absolute loss of h = 2: (1 + 0 + 7)/3 = 8/3 ≈ 2.67.'],
  ans: 'The mean wins under squared loss, the median wins under absolute loss.',
  wrong: 'The 0/1 loss is used to evaluate classifiers but not to train them: it is neither continuous nor differentiable.',
  sum: ['A loss scores h on data; learning is argmin of the loss over H.', 'Squared loss leads to the mean, absolute loss to the median.'],
  sticker: 'Draw the three points 1, 2, 9 on a number line and mark where the mean and the median sit.'
},
50104: {
  t: 'Train, validation and test splits', src: 'CS 4780 L1',
  for: 'A classifier is judged on data it has not seen. This page is the protocol that keeps that judgement honest.',
  idea: [
    'Split D into three disjoint parts: the **training set** (typically 80 %), the **validation set** (10 %) and the **test set** (10 %). We fit h by minimising the average loss on the training set. Because a memoriser that returns the stored label of every training point has zero training error, the training loss alone says nothing about new data.',
    'The validation set is used repeatedly to detect overfitting and to choose between models. The test set is used **exactly once**, at the end, to report the error of the chosen h. If the data have a time order, split by time and train on the past; split uniformly at random only when the data are i.i.d.'
  ],
  box: '\\epsilon_{TE}=\\frac{1}{|D_{TE}|}\\sum_{(\\mathbf x,y)\\in D_{TE}}\\ell(\\mathbf x,y\\mid h^*)',
  syms: [['\\epsilon_{TE}', 'the test error'], ['D_{TE}', 'the test set'], ['|D_{TE}|', 'the number of test points'], ['\\ell(\\mathbf x,y\\mid h^*)', 'the loss of h* on one pair'], ['h^*', 'the hypothesis chosen using only training and validation data']],
  ex: '1000 mango records from January to October. Split them and compute the test error if h* misclassifies 7 test points under 0/1 loss.',
  steps: ['The data are time-ordered, so split by time, not at random.', 'Training: the first 800 records (January to August).', 'Validation: the next 100 (September), used to pick the model.', 'Test: the last 100 (October), looked at once.', 'Test error = 7 / 100 = 0.07.'],
  ans: 'ε_TE = 0.07, an honest estimate because October was never used for any choice.',
  wrong: 'Tuning on the test set turns it into a validation set and makes ε_TE optimistic; a random split of time-ordered data leaks the future.',
  sum: ['Train to fit, validate to choose, test once to report.', 'Time-ordered data must be split by time.'],
  sticker: 'Draw a long bar split 80 / 10 / 10, with arrows labelled “fit”, “choose”, “report once”.'
},
50105: {
  t: 'Generalization error and the test error', src: 'CS 4780 L1',
  for: 'We care about the error on all of P, which we cannot compute. This page says why the test error is a fair stand-in.',
  idea: [
    'The **generalization error** of h* is its expected loss on a fresh pair drawn from P. It is the quantity we actually want, but it is an expectation over an unknown distribution.',
    'If the test pairs are drawn i.i.d. from P **independently of h***, each test loss is an independent sample of the random variable whose mean is the generalization error. Their average, the test error, is therefore an **unbiased estimator** of it, and by the **weak law of large numbers** it converges to it as the test set grows. The training error and a re-used validation error fail the independence condition, because h* was chosen to make them small.'
  ],
  box: '\\epsilon=\\mathbb E_{(\\mathbf x,y)\\sim P}\\big[\\ell(\\mathbf x,y\\mid h^*)\\big]',
  syms: [['\\epsilon', 'the generalization error of h*'], ['\\mathbb E_{(\\mathbf x,y)\\sim P}', 'the expectation over a fresh pair from P'], ['\\ell(\\mathbf x,y\\mid h^*)', 'the loss of h* on that pair']],
  ex: 'A classifier has true error ε = 0.10. On a test set of 400 independent points, what is the expected test error and its standard deviation under 0/1 loss?',
  steps: ['Each test loss is 1 with probability 0.10 and 0 otherwise.', 'Its mean is 0.10, so E[ε_TE] = 0.10 (unbiased).', 'Its variance is 0.10 × 0.90 = 0.09.', 'The average of 400 of them has variance 0.09 / 400 = 0.000225.', 'Standard deviation = √0.000225 = 0.015.'],
  ans: 'The test error is 0.10 on average, give or take about 0.015.',
  wrong: 'Unbiasedness needs the test set to be independent of h*; any choice made using it destroys this.',
  sum: ['The generalization error is the expected loss on fresh data.', 'An untouched test set estimates it without bias.'],
  sticker: 'Draw a histogram of test errors from many test sets, centred on ε with a small spread.'
},
50106: {
  t: 'No free lunch', src: 'CS 4780 L1 · Wolpert (1996)',
  for: 'This explains why every learning method carries assumptions, and why choosing a method is choosing an assumption.',
  idea: [
    'The **no free lunch theorem** says, informally, that averaged over all possible distributions P, no learning algorithm predicts unseen inputs better than any other. A finite training set fixes the labels only at the training points; between them, every continuation is consistent with the data.',
    'An algorithm can therefore only succeed by **assuming** something about P, and that assumption is encoded in its hypothesis class H. The most common assumption is **local smoothness**: inputs that are close have similar labels. k-NN, kernels and trees all rely on some version of it.'
  ],
  box: '\\forall\\,\\mathcal A_1,\\mathcal A_2:\\quad \\sum_{P}\\ \\epsilon_{\\text{off-train}}(\\mathcal A_1,P)=\\sum_{P}\\ \\epsilon_{\\text{off-train}}(\\mathcal A_2,P)',
  syms: [['\\mathcal A_1,\\mathcal A_2', 'any two learning algorithms'], ['P', 'a data distribution; the sum runs over all of them'], ['\\epsilon_{\\text{off-train}}', 'the error on inputs outside the training set']],
  ex: 'Training pairs (1, 1), (2, 2), (3, 3), (4, 4), (5, 5). Predict the label at x = 2.5 under two different assumptions.',
  steps: ['Assume the label is a smooth function of x: the straight line y = x fits all five points.', 'Under that assumption, the prediction at 2.5 is 2.5.', 'Assume instead the label is always a whole number equal to x rounded down.', 'That rule also fits all five points exactly.', 'Under it, the prediction at 2.5 is 2.'],
  ans: 'The data alone cannot decide between 2.5 and 2; only the assumption can.',
  wrong: 'No free lunch does not say learning is impossible; it says a method works because its assumptions match the data.',
  sum: ['Without assumptions, no learner beats any other off the training set.', 'Choosing H is choosing what you believe about P.'],
  sticker: 'Draw the five points on a line and two different curves through them that disagree at x = 2.5.'
},

/* ---------- Topic 2 · k-NN and the curse of dimensionality ---------- */
50201: {
  t: 'The k-nearest-neighbour classifier', src: 'CS 4780 L2 · ESL §13.3',
  for: 'k-NN is the simplest classifier that uses the smoothness assumption directly, and it is the baseline for the rest of this topic.',
  idea: [
    'The **k-nearest-neighbour** classifier assumes that similar inputs have similar labels. For a test input 𝐱 it takes the set S of the k training points closest to 𝐱 under a chosen distance, so that every training point outside S is at least as far from 𝐱 as the farthest point inside S.',
    'The prediction is the **mode**, the most common label, among the points in S. There is no training phase: all the work happens at test time, which costs a distance computation to every training point. If the vote is tied, the rule falls back to k-NN with a smaller k.'
  ],
  box: 'h(\\mathbf x)=\\operatorname{mode}\\big(\\{y:(\\mathbf x\',y)\\in S_{\\mathbf x}\\}\\big),\\qquad |S_{\\mathbf x}|=k',
  syms: [['h(\\mathbf x)', 'the predicted label for the test input x'], ['S_{\\mathbf x}', 'the k training pairs nearest to x'], ['k', 'the number of neighbours'], ['\\operatorname{mode}', 'the most frequent value']],
  ex: 'Training points on a line: 1 (+), 2 (+), 4 (−), 5 (−), 6 (−). Classify x = 3.2 with k = 3.',
  steps: ['Distances from 3.2: to 1 is 2.2, to 2 is 1.2, to 4 is 0.8, to 5 is 1.8, to 6 is 2.8.', 'Sort them: 0.8 (−), 1.2 (+), 1.8 (−), 2.2 (+), 2.8 (−).', 'The three nearest are 4 (−), 2 (+) and 5 (−).', 'Votes: two −, one +.'],
  ans: 'h(3.2) = −1.',
  wrong: 'Features on different scales (grams against a 0–1 colour score) let one feature dominate the distance; rescale first.',
  sum: ['k-NN predicts the majority label of the k closest training points.', 'It stores the data and does all its work at test time.'],
  sticker: 'Draw a 2-D scatter of + and −, a test point, and a circle around its 3 nearest neighbours.'
},
50202: {
  t: 'Minkowski distance', src: 'CS 4780 L2',
  for: 'k-NN is only as good as its notion of “near”. This page is the family of distances it usually uses.',
  idea: [
    'For two vectors 𝐱 and 𝐳 in ℝᵈ and a parameter p of at least 1, the **Minkowski distance** sums the p-th powers of the coordinate differences and takes the p-th root.',
    'Three values of p are standard. With p = 1 it is the **Manhattan distance**, the sum of absolute differences. With p = 2 it is the **Euclidean distance**. As p tends to infinity the largest difference dominates, giving the **maximum distance**. For p below 1 the formula is no longer a metric, because the triangle inequality fails.'
  ],
  box: '\\operatorname{dist}(\\mathbf x,\\mathbf z)=\\Big(\\sum_{r=1}^{d}|x_r-z_r|^{p}\\Big)^{1/p}',
  syms: [['\\mathbf x,\\mathbf z', 'the two points being compared'], ['x_r,\\,z_r', 'their r-th coordinates'], ['d', 'the number of coordinates'], ['p', 'the order of the distance, p ≥ 1']],
  ex: 'Compute the distance between 𝐱 = (1, 5) and 𝐳 = (4, 1) for p = 1, p = 2 and p → ∞.',
  steps: ['Coordinate differences: |1 − 4| = 3 and |5 − 1| = 4.', 'p = 1: 3 + 4 = 7.', 'p = 2: √(3² + 4²) = √25 = 5.', 'p → ∞: max(3, 4) = 4.'],
  ans: 'Manhattan 7, Euclidean 5, maximum 4.',
  wrong: 'p → ∞ gives the maximum, not the sum; and p < 1 is not a metric.',
  sum: ['Minkowski distance is a family indexed by p.', 'p = 1, 2 and ∞ give Manhattan, Euclidean and maximum.'],
  sticker: 'Draw the unit “circles” for p = 1 (diamond), p = 2 (circle) and p = ∞ (square) on one set of axes.'
},
50203: {
  t: 'The Bayes optimal classifier', src: 'CS 4780 L2',
  for: 'This is the best any classifier could do with the given features. It is the yardstick, not something we can usually compute.',
  idea: [
    'Suppose we knew the conditional distribution P(y | 𝐱) exactly. The **Bayes optimal classifier** predicts the label y* with the highest conditional probability at 𝐱.',
    'It still makes mistakes whenever the label is not a deterministic function of the features. At 𝐱 its error is the probability that the true label is not y*, which is one minus P(y* | 𝐱). With the same features **no classifier has a lower error**, so this error, the **Bayes error**, is a floor that more data cannot remove; only better features can.'
  ],
  box: 'h_{opt}(\\mathbf x)=y^*=\\operatorname*{argmax}_{y}P(y\\mid\\mathbf x),\\qquad \\epsilon_{BayesOpt}=1-P(y^*\\mid\\mathbf x)',
  syms: [['h_{opt}', 'the Bayes optimal classifier'], ['y^*', 'the most probable label at x'], ['P(y\\mid\\mathbf x)', 'the true probability of label y given x'], ['\\epsilon_{BayesOpt}', 'the error of h_opt at x']],
  ex: 'At some input, P(+1 | 𝐱) = 0.8 and P(−1 | 𝐱) = 0.2. Find the Bayes prediction and its error.',
  steps: ['Compare the two probabilities: 0.8 > 0.2.', 'So y* = +1.', 'The prediction is wrong exactly when the true label is −1.', 'That happens with probability 0.2.'],
  ans: 'h_opt(𝐱) = +1 with error 0.2.',
  wrong: 'The Bayes error is zero only when the label is a deterministic function of the features.',
  sum: ['Predict the most probable label; this is optimal.', 'Its error is the floor for these features.'],
  sticker: 'Draw two overlapping class densities along one axis and shade the overlap as the Bayes error.'
},
50204: {
  t: 'The best constant predictor', src: 'CS 4780 L2',
  for: 'This is the lowest bar: any learned classifier must beat it clearly, or it has learned nothing.',
  idea: [
    'A **constant predictor** returns the same value for every input. For classification, the best constant is the **most common training label**, which is exactly k-NN with k = n.',
    'For regression, the best constant is the value that minimises the training loss: the **mean** label under squared loss and the **median** label under absolute loss. Reporting accuracy without this baseline is meaningless when classes are unbalanced, because the constant can already score very high.'
  ],
  box: 'c^*=\\operatorname*{argmin}_{c}\\ \\frac1n\\sum_{i=1}^{n}\\ell(c,y_i)',
  syms: [['c^*', 'the best constant prediction'], ['c', 'a candidate constant'], ['\\ell(c,y_i)', 'the loss of predicting c when the label is y_i'], ['n', 'the number of training points']],
  ex: '200 mangoes, 190 sweet and 10 sour. A model reaches 94 % test accuracy. Is it any good?',
  steps: ['The most common label is sweet.', 'Predicting sweet for every mango is right 190 times out of 200.', 'So the constant baseline has accuracy 190 / 200 = 95 %.', 'The model scores 94 %, which is below the baseline.'],
  ans: 'No: the model is worse than always saying “sweet”.',
  wrong: 'With unbalanced classes, compare against the constant baseline, never against 50 %.',
  sum: ['The best constant is the majority label, the mean or the median.', 'A learned model is only useful if it beats this clearly.'],
  sticker: 'Draw a bar of 190 sweet and 10 sour, with a dashed line at 95 % labelled “baseline”.'
},
50205: {
  t: 'Cover and Hart: 1-NN is at most twice the Bayes error', src: 'CS 4780 L2 · Cover & Hart (1967)',
  for: 'This is the guarantee that justifies k-NN: with enough data it is never far from optimal.',
  idea: [
    '**Theorem (Cover and Hart, 1967).** As the number of training points n tends to infinity, the error of the 1-nearest-neighbour classifier is at most twice the Bayes optimal error.',
    'The reason is that, with infinitely many points, the nearest neighbour 𝐱_NN of a test point 𝐱_t lies arbitrarily close to it, so their conditional label distributions coincide. 1-NN errs when the two labels differ. Writing out that probability and bounding each factor by one gives the result. Similar guarantees hold for k larger than one.'
  ],
  box: '\\epsilon_{NN}\\le\\big(1-P(y^*\\mid\\mathbf x_{NN})\\big)+\\big(1-P(y^*\\mid\\mathbf x_t)\\big)=2\\,\\epsilon_{BayesOpt}',
  syms: [['\\epsilon_{NN}', 'the asymptotic 1-NN error'], ['\\mathbf x_t', 'the test point'], ['\\mathbf x_{NN}', 'its nearest training neighbour'], ['y^*', 'the Bayes optimal label at x_t'], ['\\epsilon_{BayesOpt}', 'the Bayes error at x_t']],
  ex: 'At a test point P(+1 | 𝐱) = 0.9. Compute the exact asymptotic 1-NN error and compare it with twice the Bayes error.',
  steps: ['The Bayes error is 1 − 0.9 = 0.1.', 'As n → ∞ the neighbour has the same distribution, P(+1) = 0.9.', '1-NN errs if the test label is + and the neighbour’s is −, or the reverse.', 'That probability is 0.9 × 0.1 + 0.1 × 0.9 = 0.18.', 'Twice the Bayes error is 0.2.'],
  ans: 'ε_NN = 0.18 ≤ 0.2 = 2 ε_BayesOpt.',
  wrong: 'It is asymptotic and needs the neighbour distance to go to zero, which fails badly in high dimensions.',
  sum: ['With infinite data, 1-NN is within a factor two of optimal.', 'The guarantee depends on neighbours really being near.'],
  sticker: 'Draw a test point with its nearest neighbour almost on top of it, both with the same 90/10 label split.'
},
50206: {
  t: 'The curse of dimensionality', src: 'CS 4780 L2',
  for: 'This shows exactly where k-NN breaks: in high dimensions the “nearest” neighbours are not near.',
  idea: [
    'Draw n points uniformly in the unit cube [0, 1]ᵈ and let ℓ be the edge length of the smallest cube around a test point that contains its k nearest neighbours. That small cube must hold a fraction k/n of the points, and its volume is ℓᵈ, so ℓᵈ is about k/n.',
    'Solving for ℓ shows that, for fixed k and n, ℓ approaches 1 as d grows: the neighbourhood stretches across almost the whole space. Keeping ℓ small would require a number of points **exponential in d**. This is the **curse of dimensionality**.'
  ],
  box: '\\ell\\approx\\Big(\\frac kn\\Big)^{1/d}',
  syms: [['\\ell', 'the edge of the cube holding the k nearest neighbours'], ['k', 'the number of neighbours'], ['n', 'the number of training points'], ['d', 'the dimension']],
  ex: 'Take k = 10 and n = 1000. Compute ℓ for d = 2, 10 and 100.',
  steps: ['k/n = 10 / 1000 = 0.01.', 'd = 2: 0.01^(1/2) = 0.1.', 'd = 10: 0.01^(1/10) = 10^(−0.2) ≈ 0.63.', 'd = 100: 0.01^(1/100) = 10^(−0.02) ≈ 0.955.'],
  ans: 'ℓ ≈ 0.1, 0.63, 0.955: in 100 dimensions the neighbourhood spans 95 % of each axis.',
  wrong: 'This is for uniform data. Real data such as images often lie near a low-dimensional manifold, where k-NN still works.',
  sum: ['In high d, neighbourhoods must be huge to contain anything.', 'The data needed to stay local grows exponentially in d.'],
  sticker: 'Draw a unit square with a small inner square of edge 0.1, and beside it a unit cube with an inner cube that nearly fills it.'
},
50207: {
  t: 'Distances to hyperplanes in high dimensions', src: 'CS 4780 L2',
  for: 'Points become far from each other in high dimensions, but not from hyperplanes. That is why linear classifiers survive the curse.',
  idea: [
    'Adding a dimension can only increase the distance between two points, because one more non-negative squared difference enters the sum. Pairwise distances therefore grow with d.',
    'The distance from a point to a hyperplane, by contrast, depends only on the component of the point along the hyperplane’s **normal vector**. In d dimensions, d − 1 directions are orthogonal to the normal and do not change that distance. So in high dimensions points are far from each other but **close to hyperplanes**, and data that lie on a low-dimensional subspace keep nearness meaningful.'
  ],
  box: '\\sqrt{\\Delta x^2+\\Delta y^2}\\ \\le\\ \\sqrt{\\Delta x^2+\\Delta y^2+\\Delta z^2}',
  syms: [['\\Delta x,\\Delta y,\\Delta z', 'the differences between two points along each axis']],
  ex: 'Points A = (0, 0, 0) and B = (1, 0, 3). Compare their distance in the first two coordinates, in all three, and the distance of each to the plane x = 0.5.',
  steps: ['Using (x, y) only: √(1² + 0²) = 1.', 'Using (x, y, z): √(1² + 0² + 3²) = √10 ≈ 3.16.', 'The plane x = 0.5 has normal along x only.', 'Distance of A to it: |0 − 0.5| = 0.5; of B: |1 − 0.5| = 0.5.', 'The z-coordinate changed the pairwise distance but not the plane distances.'],
  ans: 'Pairwise distance grew from 1 to 3.16; both plane distances stayed 0.5.',
  wrong: 'Adversarial examples are often blamed on model complexity; the geometry alone already puts every point near the decision plane.',
  sum: ['More dimensions push points apart.', 'Distance to a hyperplane ignores all but one direction.'],
  sticker: 'Draw a plane in 3-D, two points far apart from each other, and short perpendicular drops from each to the plane.'
},

/* ---------- Topic 3 · The Perceptron ---------- */
50301: {
  t: 'The linear classifier', src: 'CS 4780 L3',
  for: 'Every method from the Perceptron to the SVM uses this model; the bias trick here is used everywhere after.',
  idea: [
    'With binary labels in {−1, +1}, a **linear classifier** predicts the sign of 𝐰ᵀ𝐱 + b, where 𝐰 is the **weight vector** and b is the **bias**. The set of points where 𝐰ᵀ𝐱 + b = 0 is a **hyperplane** with normal 𝐰, and the classifier assigns +1 to one side and −1 to the other.',
    'The bias can be **absorbed** into the weights by appending a constant 1 to every feature vector and appending b to 𝐰. The extended inner product equals 𝐰ᵀ𝐱 + b, so from now on we write the classifier without b.'
  ],
  box: 'h(\\mathbf x)=\\operatorname{sign}\\big(\\mathbf w^\\top\\mathbf x+b\\big)=\\operatorname{sign}\\Big(\\begin{bmatrix}\\mathbf w\\\\ b\\end{bmatrix}^{\\!\\top}\\begin{bmatrix}\\mathbf x\\\\ 1\\end{bmatrix}\\Big)',
  syms: [['h(\\mathbf x)', 'the predicted label, −1 or +1'], ['\\mathbf w', 'the weight vector, normal to the hyperplane'], ['b', 'the bias, which shifts the hyperplane'], ['\\mathbf x', 'the input feature vector']],
  ex: 'With 𝐰 = (2, −1) and b = −1, classify 𝐱 = (1, 0.5) and 𝐳 = (0, 1), first directly and then with the bias absorbed.',
  steps: ['𝐰ᵀ𝐱 + b = 2 − 0.5 − 1 = 0.5 > 0, so h(𝐱) = +1.', '𝐰ᵀ𝐳 + b = 0 − 1 − 1 = −2 < 0, so h(𝐳) = −1.', 'Absorbed: 𝐰′ = (2, −1, −1), 𝐱′ = (1, 0.5, 1), 𝐳′ = (0, 1, 1).', '𝐰′ᵀ𝐱′ = 0.5 and 𝐰′ᵀ𝐳′ = −2, the same values.'],
  ans: 'h(𝐱) = +1, h(𝐳) = −1, identical with and without the bias trick.',
  wrong: 'Without a bias or constant feature, data such as sour at 1 and sweet at 3 on a line cannot be separated through the origin.',
  sum: ['A linear classifier takes the sign of 𝐰ᵀ𝐱 + b.', 'Appending a constant 1 absorbs b into 𝐰.'],
  sticker: 'Draw a line separating + and − points, with 𝐰 drawn as an arrow perpendicular to it.'
},
50302: {
  t: 'The correct-side test', src: 'CS 4780 L3',
  for: 'This single inequality is how the Perceptron, logistic regression and the SVM all check whether a point is classified correctly.',
  idea: [
    'With labels in {−1, +1} and the bias absorbed, a point is classified correctly exactly when the sign of 𝐰ᵀ𝐱ᵢ agrees with yᵢ. Two numbers have the same sign exactly when their product is positive.',
    'So the point lies on the side of the hyperplane that 𝐰 assigns to its label if and only if yᵢ times 𝐰ᵀ𝐱ᵢ is strictly positive. The size of this product, the **functional margin**, also tells us how confidently the point is classified. The test needs the labels to be ±1.'
  ],
  box: 'y_i\\,\\mathbf w^\\top\\mathbf x_i>0\\iff\\mathbf x_i\\text{ is classified correctly}',
  syms: [['y_i', 'the label of example i, −1 or +1'], ['\\mathbf w', 'the weight vector (bias absorbed)'], ['\\mathbf x_i', 'the feature vector of example i']],
  ex: 'With 𝐰 = (1, −2), check 𝐱₁ = (3, 1) with y₁ = +1 and 𝐱₂ = (1, 1) with y₂ = +1.',
  steps: ['𝐰ᵀ𝐱₁ = 3 − 2 = 1, so y₁ 𝐰ᵀ𝐱₁ = 1 > 0: correct.', '𝐰ᵀ𝐱₂ = 1 − 2 = −1, so y₂ 𝐰ᵀ𝐱₂ = −1 < 0: wrong.', 'Check directly: sign(−1) = −1, which differs from y₂ = +1.'],
  ans: '𝐱₁ is correct, 𝐱₂ is misclassified.',
  wrong: 'With labels in {0, 1} the product is 0 for every negative example, so the test says nothing; convert to ±1 first.',
  sum: ['Correct means yᵢ 𝐰ᵀ𝐱ᵢ > 0.', 'Its size measures how confident the classification is.'],
  sticker: 'Draw a hyperplane with one correctly placed + point and one + point stranded on the − side.'
},
50303: {
  t: 'The Perceptron algorithm', src: 'CS 4780 L3',
  for: 'This is the first learning algorithm of the course: it finds a separating hyperplane by correcting one mistake at a time.',
  idea: [
    'The **Perceptron** (Rosenblatt, 1958) starts from the zero weight vector and sweeps through the training data. Whenever a point fails the correct-side test, that is, yᵢ 𝐰ᵀ𝐱ᵢ is at most zero, it adds yᵢ𝐱ᵢ to 𝐰.',
    'One update increases yᵢ𝐰ᵀ𝐱ᵢ by ‖𝐱ᵢ‖², which moves the hyperplane towards classifying that point correctly, though not always all the way. The algorithm stops after a full pass with no mistakes. If the data are **linearly separable** it is guaranteed to stop; if not, it loops forever.'
  ],
  box: '\\text{if } y\\,\\mathbf w^\\top\\mathbf x\\le 0:\\qquad \\mathbf w\\leftarrow\\mathbf w+y\\,\\mathbf x',
  syms: [['\\mathbf w', 'the current weight vector, starting at 0'], ['\\mathbf x', 'the training input being checked'], ['y', 'its label, −1 or +1']],
  ex: 'Data (bias absorbed): 𝐱₁ = (1, 1) with +1, 𝐱₂ = (−1, 1) with −1. Run the Perceptron from 𝐰 = (0, 0).',
  steps: ['Pass 1, 𝐱₁: y𝐰ᵀ𝐱 = 0 ≤ 0, mistake. 𝐰 = (0, 0) + (1, 1) = (1, 1).', 'Pass 1, 𝐱₂: 𝐰ᵀ𝐱₂ = −1 + 1 = 0, so y𝐰ᵀ𝐱 = 0, mistake. 𝐰 = (1, 1) − (−1, 1) = (2, 0).', 'Pass 2, 𝐱₁: 1·(2 + 0) = 2 > 0, correct.', 'Pass 2, 𝐱₂: −1·(−2 + 0) = 2 > 0, correct.', 'A full pass with no mistakes, so stop.'],
  ans: '𝐰 = (2, 0) after two updates.',
  wrong: 'A single update does not guarantee that point is now correct, and on non-separable data the loop never ends.',
  sum: ['On every mistake, add yᵢ𝐱ᵢ to 𝐰.', 'It terminates if and only if the data are linearly separable.'],
  sticker: 'Draw the two points, the hyperplane after update 1, and the final hyperplane after update 2.'
},
50304: {
  t: 'The margin of a separating hyperplane', src: 'CS 4780 L3',
  for: 'The margin is the quantity that controls how many mistakes the Perceptron can make; the next page uses it.',
  idea: [
    'Assume the data are linearly separable, so some weight vector 𝐰* classifies every point correctly. Rescale so that 𝐰* has length one and every input has length at most one.',
    'The **margin** γ of 𝐰* is the smallest absolute value of 𝐱ᵢᵀ𝐰* over the training set. Because ‖𝐰*‖ = 1, this is the distance from the hyperplane to the closest training point. Since 𝐰* classifies every point correctly, yᵢ 𝐱ᵢᵀ𝐰* equals that absolute value and is therefore at least γ for every i.'
  ],
  box: '\\gamma=\\min_{(\\mathbf x_i,y_i)\\in D}\\big|\\mathbf x_i^\\top\\mathbf w^*\\big|,\\qquad \\|\\mathbf w^*\\|=1,\\ \\|\\mathbf x_i\\|\\le1',
  syms: [['\\gamma', 'the margin of w*'], ['\\mathbf w^*', 'a fixed separating weight vector of unit length'], ['\\mathbf x_i', 'a training input, scaled to length at most 1'], ['D', 'the training set']],
  ex: 'With 𝐰* = (0.6, 0.8), find the margin of the points (0.5, 0.5), (−0.3, −0.4) and (0.6, 0).',
  steps: ['Check ‖𝐰*‖ = √(0.36 + 0.64) = 1.', '(0.5, 0.5): |0.3 + 0.4| = 0.7.', '(−0.3, −0.4): |−0.18 − 0.32| = 0.5.', '(0.6, 0): |0.36| = 0.36.', 'The smallest is 0.36.'],
  ans: 'γ = 0.36, set by the point (0.6, 0).',
  wrong: 'γ belongs to the fixed unknown 𝐰*, not to the Perceptron’s current 𝐰, and it only means something after the normalisation.',
  sum: ['The margin is the distance from 𝐰*’s hyperplane to the nearest point.', 'Every point satisfies yᵢ𝐱ᵢᵀ𝐰* ≥ γ.'],
  sticker: 'Draw the hyperplane, the closest point, and a double arrow between them labelled γ.'
},
50305: {
  t: 'Perceptron convergence', src: 'CS 4780 L3',
  for: 'This turns “it stops on separable data” into a number: the Perceptron makes at most one over γ² updates.',
  idea: [
    '**Theorem (Novikoff, 1962).** Under the margin setup, starting from 𝐰 = 0, the Perceptron makes at most 1/γ² updates.',
    'The proof tracks two quantities. On each update the inner product 𝐰ᵀ𝐰* grows by y𝐱ᵀ𝐰*, which is at least γ. Meanwhile the squared length 𝐰ᵀ𝐰 grows by 2y𝐰ᵀ𝐱 + 𝐱ᵀ𝐱, which is at most 1, because the first term is not positive on a mistake and ‖𝐱‖ ≤ 1. After M updates, Mγ ≤ 𝐰ᵀ𝐰* ≤ ‖𝐰‖ ≤ √M, by Cauchy–Schwarz. Squaring and dividing gives the bound.'
  ],
  box: 'M\\gamma\\le\\mathbf w^\\top\\mathbf w^*\\le\\|\\mathbf w\\|\\le\\sqrt M\\quad\\Longrightarrow\\quad M\\le\\frac{1}{\\gamma^{2}}',
  syms: [['M', 'the number of updates made'], ['\\gamma', 'the margin of w*'], ['\\mathbf w', 'the Perceptron weights after M updates'], ['\\mathbf w^*', 'the unit-length separating vector']],
  ex: 'The data have margin γ = 0.1. Bound the number of updates, and check the chain of inequalities when M = 100.',
  steps: ['The bound gives M ≤ 1 / 0.1² = 100.', 'After 100 updates, 𝐰ᵀ𝐰* ≥ 100 × 0.1 = 10.', 'And ‖𝐰‖ ≤ √100 = 10.', 'Cauchy–Schwarz needs 𝐰ᵀ𝐰* ≤ ‖𝐰‖, so both equal 10.', 'A 101st update would need 𝐰ᵀ𝐰* ≥ 10.1 > √101 ≈ 10.05, which is impossible.'],
  ans: 'At most 100 updates.',
  wrong: 'The bound needs 𝐰 to start at 0, ‖𝐱‖ ≤ 1 and ‖𝐰*‖ = 1; it bounds updates, not passes through the data.',
  sum: ['Each update gains at least γ along 𝐰* but at most 1 in squared length.', 'So the number of updates is at most 1/γ².'],
  sticker: 'Draw two curves against M: the line Mγ rising and √M rising slower, crossing at M = 1/γ².'
},
50306: {
  t: 'XOR: where the Perceptron fails', src: 'CS 4780 L3',
  for: 'This is the standard proof that some simple data cannot be separated by any hyperplane, which motivates feature maps and kernels.',
  idea: [
    'The **XOR** data put label −1 on (0, 0) and (1, 1) and label +1 on (0, 1) and (1, 0). Suppose a linear function w₁x₁ + w₂x₂ + b separated them.',
    'Each point gives one strict inequality. Adding the two inequalities of the +1 points and the two of the −1 points gives two statements about the same sum w₁ + w₂ + 2b, one saying it is positive and one saying it is negative. That **contradiction** shows XOR is **not linearly separable**, so the Perceptron never converges on it. Adding the product feature x₁x₂ makes it separable.'
  ],
  box: '\\begin{aligned}&b<0,\\quad w_1+w_2+b<0,\\quad w_2+b>0,\\quad w_1+b>0\\end{aligned}',
  syms: [['w_1,w_2', 'the weights on the two inputs'], ['b', 'the bias'], ['x_1,x_2', 'the two binary inputs']],
  ex: 'Derive the contradiction from the four inequalities in the box.',
  steps: ['From (0, 1) and (1, 0): (w₂ + b) + (w₁ + b) > 0, so w₁ + w₂ + 2b > 0.', 'From (0, 0) and (1, 1): b + (w₁ + w₂ + b) < 0, so w₁ + w₂ + 2b < 0.', 'The same number cannot be both positive and negative.', 'Hence no (w₁, w₂, b) exists.'],
  ans: 'XOR is not linearly separable.',
  wrong: 'The failure belongs to the features, not the labels: with the feature x₁x₂ a hyperplane does separate XOR.',
  sum: ['XOR cannot be split by any single line.', 'Richer features fix it; the Perceptron alone cannot.'],
  sticker: 'Draw the unit square with + on two opposite corners and − on the other two, and a crossed-out line.'
},

/* ---------- Topic 4 · MLE, MAP and the Bayesian view ---------- */
50401: {
  t: 'Generative and discriminative learning', src: 'CS 4780 L4',
  for: 'This sorts the probabilistic methods of the next topics into two families by what they choose to estimate.',
  idea: [
    'The Bayes optimal classifier needs P(y | 𝐱). We cannot know it, but we can estimate it from D and plug the estimate into the argmax rule.',
    '**Generative learning** estimates the joint distribution P(X, Y), usually as P(X | Y) times P(Y), and obtains P(y | 𝐱) by Bayes’ rule. Such a model can generate new inputs, which is where the name comes from; naive Bayes is the example. **Discriminative learning** estimates only P(Y | X) and makes no claim about how inputs are distributed; logistic regression is the example.'
  ],
  box: 'P(y\\mid\\mathbf x)=\\frac{P(\\mathbf x\\mid y)\\,P(y)}{\\sum_{y\'}P(\\mathbf x\\mid y\')\\,P(y\')}',
  syms: [['P(y\\mid\\mathbf x)', 'the posterior probability of label y given x'], ['P(\\mathbf x\\mid y)', 'the class-conditional distribution of inputs'], ['P(y)', 'the prior probability of label y']],
  ex: 'A generative model gives P(𝐱 | +1) = 0.02, P(𝐱 | −1) = 0.01, P(+1) = 0.3, P(−1) = 0.7. Compute P(+1 | 𝐱) and the prediction.',
  steps: ['Numerator for +1: 0.02 × 0.3 = 0.006.', 'Numerator for −1: 0.01 × 0.7 = 0.007.', 'Denominator: 0.006 + 0.007 = 0.013.', 'P(+1 | 𝐱) = 0.006 / 0.013 ≈ 0.46.', 'This is below 0.5, so predict −1.'],
  ans: 'P(+1 | 𝐱) ≈ 0.46; the prediction is −1.',
  wrong: '“Generative” does not mean better predictions; it means the model can generate inputs 𝐱. Both families classify.',
  sum: ['Generative models estimate P(𝐱 | y)P(y); discriminative ones estimate P(y | 𝐱).', 'Both end in the same argmax rule.'],
  sticker: 'Draw two class density bumps (generative) beside a single S-shaped curve for P(+1 | x) (discriminative).'
},
50402: {
  t: 'Maximum likelihood estimation', src: 'CS 4780 L4',
  for: 'MLE is the default way to fit the parameters of any probabilistic model; logistic and linear regression both start here.',
  idea: [
    'Assume the data come from a family of distributions P(D; θ) indexed by a parameter θ. The **maximum likelihood estimate** is the θ that makes the observed data most probable.',
    'For a coin with heads probability θ, observing n_H heads and n_T tails has probability proportional to θ^{n_H}(1 − θ)^{n_T}. Taking the logarithm turns the product into a sum, setting the derivative to zero gives n_H/θ = n_T/(1 − θ), and solving gives the observed fraction of heads. The second derivative is negative, so this is a maximum.'
  ],
  box: '\\hat\\theta_{MLE}=\\operatorname*{argmax}_{\\theta}P(D;\\theta)=\\frac{n_H}{n_H+n_T}',
  syms: [['\\hat\\theta_{MLE}', 'the maximum likelihood estimate'], ['\\theta', 'the probability of heads'], ['P(D;\\theta)', 'the likelihood of the data under θ'], ['n_H,\\,n_T', 'the observed numbers of heads and tails']],
  ex: 'Of 10 mangoes from a stall, 7 are sweet. Find the MLE of the probability θ that a mango is sweet.',
  steps: ['Log-likelihood: 7 log θ + 3 log(1 − θ) + constant.', 'Derivative: 7/θ − 3/(1 − θ).', 'Set to zero: 7(1 − θ) = 3θ, so 7 = 10θ.', 'θ = 0.7; the second derivative −7/θ² − 3/(1 − θ)² is negative.'],
  ans: 'θ̂_MLE = 0.7.',
  wrong: 'MLE is only as good as the assumed family, and with few data it can be extreme (see the next page).',
  sum: ['MLE picks the parameter that makes the data most likely.', 'For a coin it is the observed fraction of heads.'],
  sticker: 'Draw the likelihood curve θ⁷(1 − θ)³ on [0, 1] with its peak marked at 0.7.'
},
50403: {
  t: 'When MLE overfits: hallucinated counts', src: 'CS 4780 L4',
  for: 'This shows the failure of MLE on small samples and the simple fix that leads straight to MAP.',
  idea: [
    'With little data MLE **overfits**: five heads in five tosses give an estimate of exactly 1, which claims tails are impossible.',
    'If we believe θ is near one half, we can add m **imaginary heads** and m imaginary tails before computing the fraction. For large n the m extra counts change almost nothing; for small n they pull the estimate towards one half. This is a prior belief written as counts, and the next pages show it is exactly a MAP estimate.'
  ],
  box: '\\hat\\theta=\\frac{n_H+m}{n_H+n_T+2m}',
  syms: [['\\hat\\theta', 'the smoothed estimate of the heads probability'], ['n_H,\\,n_T', 'the observed heads and tails'], ['m', 'the number of imaginary heads and of imaginary tails']],
  ex: 'Five tosses, all heads. Compare the MLE with the estimate using m = 1, then repeat with 500 heads and 0 tails.',
  steps: ['MLE with 5 heads: 5 / 5 = 1.', 'With m = 1: (5 + 1) / (5 + 2) = 6/7 ≈ 0.857.', 'MLE with 500 heads: 500 / 500 = 1.', 'With m = 1: 501 / 502 ≈ 0.998.'],
  ans: 'With 5 tosses the counts matter (1 to 0.857); with 500 they barely do (1 to 0.998).',
  wrong: 'Imaginary counts help only if the belief is reasonable; a wrong prior with small n misleads just as badly.',
  sum: ['MLE overfits small samples.', 'Adding imaginary counts encodes a prior that fades as n grows.'],
  sticker: 'Draw two bars for 5 tosses: the MLE at 1 and the smoothed estimate at 0.86.'
},
50404: {
  t: 'The Bayesian view: prior, likelihood, posterior', src: 'CS 4780 L4 · PRML §2.1.1',
  for: 'Here θ becomes a random variable, which gives a principled source for the hallucinated counts.',
  idea: [
    'In the **Bayesian view** the parameter θ is itself random, with a **prior** distribution P(θ) expressing our belief before seeing data. **Bayes’ rule** combines the prior with the **likelihood** P(D | θ) to give the **posterior** P(θ | D).',
    'For a coin, a convenient prior is the **Beta distribution** with parameters α and β. It is **conjugate** to the binomial likelihood: multiplying them simply adds the observed counts to the exponents, so the posterior is again a Beta distribution, with parameters n_H + α and n_T + β.'
  ],
  box: 'P(\\theta\\mid D)\\ \\propto\\ \\theta^{\\,n_H+\\alpha-1}(1-\\theta)^{\\,n_T+\\beta-1}=\\mathrm{Beta}(n_H+\\alpha,\\ n_T+\\beta)',
  syms: [['P(\\theta\\mid D)', 'the posterior distribution of θ'], ['\\theta', 'the heads probability, now random'], ['\\alpha,\\beta', 'the parameters of the Beta prior'], ['n_H,\\,n_T', 'the observed heads and tails']],
  ex: 'Prior Beta(2, 2). Observe 3 heads and 1 tail. Write the posterior and its mean.',
  steps: ['Posterior parameters: n_H + α = 3 + 2 = 5 and n_T + β = 1 + 2 = 3.', 'So P(θ | D) = Beta(5, 3), proportional to θ⁴(1 − θ)².', 'The mean of Beta(a, b) is a / (a + b).', 'Mean = 5 / 8 = 0.625.'],
  ans: 'Posterior Beta(5, 3) with mean 0.625.',
  wrong: 'The exponents are n_H + α − 1, but the posterior parameters are n_H + α; do not drop or double the −1.',
  sum: ['Posterior ∝ likelihood × prior.', 'A Beta prior with binomial data gives a Beta posterior.'],
  sticker: 'Draw the prior Beta(2, 2) as a low hump and the posterior Beta(5, 3) as a taller hump shifted right.'
},
50405: {
  t: 'Maximum a posteriori (MAP)', src: 'CS 4780 L4',
  for: 'MAP keeps the single-estimate convenience of MLE but adds the prior. In ML this term becomes the regulariser.',
  idea: [
    'The **MAP estimate** is the mode of the posterior: the θ that maximises P(θ | D). Taking logarithms, it maximises the log-likelihood plus the **log-prior**.',
    'With a Beta(α, β) prior for a coin, the objective is (n_H + α − 1) log θ + (n_T + β − 1) log(1 − θ), which has the same shape as the MLE objective. Its maximiser is therefore MLE with α − 1 extra heads and β − 1 extra tails, exactly the hallucinated counts. As n grows the prior’s influence vanishes and MAP approaches MLE.'
  ],
  box: '\\hat\\theta_{MAP}=\\frac{n_H+\\alpha-1}{n_H+n_T+\\alpha+\\beta-2}',
  syms: [['\\hat\\theta_{MAP}', 'the MAP estimate'], ['n_H,\\,n_T', 'the observed heads and tails'], ['\\alpha,\\beta', 'the Beta prior parameters']],
  ex: 'Observe 3 heads and 1 tail. Compute MAP with priors Beta(1, 1) and Beta(2, 2), and compare with MLE.',
  steps: ['MLE: 3 / 4 = 0.75.', 'Beta(1, 1): (3 + 0) / (4 + 0) = 0.75, the same as MLE.', 'Beta(2, 2): (3 + 1) / (4 + 2) = 4/6 ≈ 0.667.'],
  ans: 'Flat prior: 0.75 (equals MLE). Beta(2, 2): 0.667.',
  wrong: 'MAP with α = β = 1 is MLE; the Laplace estimate (n_H + 1)/(n + 2) is MAP with α = β = 2.',
  sum: ['MAP maximises log-likelihood plus log-prior.', 'A Beta prior adds α − 1 heads and β − 1 tails.'],
  sticker: 'Draw the posterior Beta(5, 3) curve with its peak (MAP, 0.667) and its mean (0.625) both marked.'
},
50406: {
  t: 'The posterior predictive', src: 'CS 4780 L4',
  for: 'The fully Bayesian answer does not pick one θ at all; it averages the prediction over every θ.',
  idea: [
    'Instead of committing to one estimate, the **posterior predictive** averages the prediction of every parameter value, weighted by its posterior probability. This uses all the uncertainty that remains about θ.',
    'For the coin with a Beta prior, the probability of heads on the next toss is the integral of θ against the posterior, which is the **posterior mean**. In general the integral has no closed form and is approximated, for example by Monte Carlo sampling; Gaussian processes are a notable exception where it is exact.'
  ],
  box: 'P(\\text{heads}\\mid D)=\\int_0^1\\theta\\,P(\\theta\\mid D)\\,d\\theta=\\frac{n_H+\\alpha}{n_H+n_T+\\alpha+\\beta}',
  syms: [['P(\\text{heads}\\mid D)', 'the predicted probability of heads on the next toss'], ['P(\\theta\\mid D)', 'the posterior over θ'], ['n_H,\\,n_T', 'the observed counts'], ['\\alpha,\\beta', 'the Beta prior parameters']],
  ex: 'Prior Beta(2, 2), data 3 heads and 1 tail. Compare the MLE, the MAP and the posterior predictive.',
  steps: ['MLE: 3 / 4 = 0.75.', 'MAP: (3 + 1) / (4 + 2) = 0.667.', 'Posterior predictive: (3 + 2) / (4 + 2 + 2) = 5/8 = 0.625.'],
  ans: '0.75, 0.667 and 0.625: three different numbers from the same data.',
  wrong: 'The posterior mean (n_H + α)/(n + α + β) and the MAP (n_H + α − 1)/(n + α + β − 2) are different; do not mix them up.',
  sum: ['The Bayesian prediction averages over all θ.', 'For the coin it is the posterior mean.'],
  sticker: 'Draw the posterior curve with three ticks on the θ-axis: MLE 0.75, MAP 0.667, mean 0.625.'
},
50407: {
  t: 'MLE, MAP and Bayes in machine learning', src: 'CS 4780 L4',
  for: 'This lines up the three estimation styles for supervised learning and shows that MAP is where regularisation comes from.',
  idea: [
    'In supervised learning the parameter is usually a weight vector. **MLE** learns it by maximising P(D; θ), treating θ as a fixed unknown. **MAP** maximises P(θ | D), treating θ as random; by Bayes’ rule this is the likelihood times the prior.',
    'The **true Bayesian** approach predicts by integrating P(y | 𝐱, θ) against the posterior, so every model contributes. In log form, MAP equals MLE plus log P(θ), a term that does not depend on the data. Later this term is read as a **regulariser** that penalises model complexity.'
  ],
  box: '\\hat\\theta_{MAP}=\\operatorname*{argmax}_{\\theta}\\Big[\\underbrace{\\log P(D\\mid\\theta)}_{\\text{MLE objective}}+\\underbrace{\\log P(\\theta)}_{\\text{regulariser}}\\Big]',
  syms: [['\\hat\\theta_{MAP}', 'the MAP parameter'], ['\\log P(D\\mid\\theta)', 'the log-likelihood of the data'], ['\\log P(\\theta)', 'the log-prior, independent of the data']],
  ex: 'Take a Gaussian prior P(𝐰) ∝ exp(−‖𝐰‖²/(2σ²)) with σ² = 0.5. Write the term MAP adds to the negative log-likelihood.',
  steps: ['log P(𝐰) = −‖𝐰‖²/(2σ²) + constant.', 'With σ² = 0.5: −‖𝐰‖² / 1 = −‖𝐰‖².', 'Maximising log-likelihood + log-prior is minimising −log-likelihood + ‖𝐰‖².', 'The added penalty is λ‖𝐰‖² with λ = 1/(2σ²) = 1.'],
  ans: 'MAP adds λ‖𝐰‖² with λ = 1 to the loss.',
  wrong: 'Notation signals philosophy: P(D; θ) means θ is not random (MLE); P(D | θ) means it is (MAP).',
  sum: ['MLE, MAP and Bayes differ in how they treat θ.', 'The log-prior in MAP is the regulariser of later topics.'],
  sticker: 'Draw three boxes in a row: MLE (one θ), MAP (one θ plus prior), Bayes (all θ averaged).'
},

/* ---------- Topic 5 · Naive Bayes ---------- */
50501: {
  t: 'The Bayes classifier by counting, and why it fails', src: 'CS 4780 L5',
  for: 'This is the direct attempt to estimate P(y | 𝐱); its failure is the reason for the naive Bayes assumption.',
  idea: [
    'Since the data are i.i.d., the simplest MLE of P(y | 𝐱) is by **counting**: among the training points whose features equal 𝐱 exactly, take the fraction that have label y. Call the set of points with features 𝐱 the set B, and those of them with label y the set C.',
    'This works only if many training points share exactly the features 𝐱. With many features, or continuous ones, almost no training point matches a new 𝐱 exactly, so B is empty or tiny and the estimate is undefined or wildly noisy. This is the curse of dimensionality again.'
  ],
  box: '\\hat P(y\\mid\\mathbf x)=\\frac{\\sum_i I(\\mathbf x_i=\\mathbf x\\wedge y_i=y)}{\\sum_i I(\\mathbf x_i=\\mathbf x)}=\\frac{|C|}{|B|}',
  syms: [['\\hat P(y\\mid\\mathbf x)', 'the counting estimate'], ['I(\\cdot)', 'the indicator, 1 if true and 0 otherwise'], ['B', 'the training points whose features equal x'], ['C', 'the points in B with label y']],
  ex: 'Each mango has 20 yes/no features, and we have 10 000 training mangoes. How many possible feature vectors are there, and how many training points per vector on average?',
  steps: ['Each feature has 2 values, so there are 2²⁰ = 1 048 576 possible vectors.', 'Average points per vector: 10 000 / 1 048 576 ≈ 0.0095.', 'So most feature vectors have no training point at all.', 'For such an 𝐱, |B| = 0 and the estimate is 0/0.'],
  ans: 'About 0.01 points per vector: counting cannot work.',
  wrong: 'The counting estimate is not biased; it is undefined or extremely noisy whenever |B| is zero or tiny.',
  sum: ['Counting estimates P(y | 𝐱) by exact matches.', 'In high dimensions there are no exact matches.'],
  sticker: 'Draw a large grid of feature cells with only a few dots scattered in it, most cells empty.'
},
50502: {
  t: 'The naive Bayes assumption', src: 'CS 4780 L5',
  for: 'One assumption turns an impossible d-dimensional estimate into d easy one-dimensional ones.',
  idea: [
    'By Bayes’ rule it is enough to estimate P(𝐱 | y) and P(y). The class prior P(y) is easy: count the fraction of training points in each class.',
    'The **naive Bayes assumption** says the features are **conditionally independent given the label**, so P(𝐱 | y) factorises into a product of one-dimensional distributions P(x_α | y). Each factor can be estimated from plenty of data. The classifier then picks the label maximising the product, which in practice is computed as a sum of logarithms to avoid underflow.'
  ],
  box: 'h(\\mathbf x)=\\operatorname*{argmax}_{y}\\ \\log P(y)+\\sum_{\\alpha=1}^{d}\\log P(x_\\alpha\\mid y)',
  syms: [['h(\\mathbf x)', 'the naive Bayes prediction'], ['P(y)', 'the class prior'], ['x_\\alpha', 'feature α of x'], ['P(x_\\alpha\\mid y)', 'the distribution of feature α within class y'], ['d', 'the number of features']],
  ex: 'P(sweet) = 0.6, P(sour) = 0.4. P(yellow | sweet) = 0.8, P(soft | sweet) = 0.7; P(yellow | sour) = 0.3, P(soft | sour) = 0.4. Classify a yellow, soft mango.',
  steps: ['Sweet: 0.6 × 0.8 × 0.7 = 0.336.', 'Sour: 0.4 × 0.3 × 0.4 = 0.048.', '0.336 > 0.048.', 'Normalised, P(sweet | 𝐱) = 0.336 / 0.384 = 0.875.'],
  ans: 'Predict sweet, with posterior 0.875.',
  wrong: 'The assumption is independence given the label, not independence of the features overall.',
  sum: ['Naive Bayes assumes features independent given y.', 'Then P(𝐱 | y) is a product of one-feature terms.'],
  sticker: 'Draw a label node y with arrows to separate feature nodes x₁, x₂, x₃ and no arrows between features.'
},
50503: {
  t: 'Categorical naive Bayes and Laplace smoothing', src: 'CS 4780 L5',
  for: 'This is naive Bayes for features that take one of a few values, and it is where smoothing becomes essential.',
  idea: [
    'Let feature α take one of K_α values. Naive Bayes models P(x_α = j | y = c) by a parameter θ_jc for each value j and class c, and the MLE is a count: the fraction of class-c points whose feature α equals j.',
    'If some value never appears with class c, its estimate is zero, and the whole product becomes zero regardless of every other feature. **Laplace smoothing** adds l imaginary observations of every value. With l = 0 the estimate is MLE; with l > 0 it is a MAP estimate, and l = 1 is the usual choice.'
  ],
  box: '[\\hat\\theta_{jc}]_\\alpha=\\frac{\\sum_i I(y_i=c)\\,I(x_{i\\alpha}=j)+l}{\\sum_i I(y_i=c)+l\\,K_\\alpha}',
  syms: [['[\\hat\\theta_{jc}]_\\alpha', 'the estimate of P(x_α = j | y = c)'], ['I(\\cdot)', 'the indicator function'], ['l', 'the smoothing count'], ['K_\\alpha', 'the number of values feature α can take']],
  ex: 'Colour takes 3 values (green, yellow, red). Among 10 sweet mangoes: 0 green, 6 yellow, 4 red. Estimate P(green | sweet) with l = 0 and with l = 1.',
  steps: ['l = 0: 0 / 10 = 0.', 'l = 1: (0 + 1) / (10 + 1 × 3) = 1/13 ≈ 0.077.', 'Check l = 1 for yellow: 7/13, red: 5/13; total 13/13 = 1.'],
  ans: 'Without smoothing 0; with Laplace smoothing 1/13 ≈ 0.077.',
  wrong: 'With l = 0, one unseen value forces P(𝐱 | c) = 0, however strong the other evidence is.',
  sum: ['Categorical NB estimates each value’s frequency per class.', 'Smoothing adds l counts so no probability is exactly zero.'],
  sticker: 'Draw three bars for green, yellow, red within “sweet”, the green bar raised from 0 by a small smoothing block.'
},
50504: {
  t: 'Multinomial naive Bayes', src: 'CS 4780 L5',
  for: 'This is the version of naive Bayes for counts, such as word counts in a text, and it is the classic spam filter.',
  idea: [
    'Here each feature x_α counts how often word α appears, and m is the total length of the document. The model says each class c has its own **d-sided die** with probabilities θ_αc, and a document of class c is m rolls of that die.',
    'The probability of the counts is the **multinomial** distribution. The estimate of θ_αc is the total count of word α in class-c documents divided by the total number of words in class-c documents, smoothed with l. Because the denominator counts words over a vocabulary of size d, the smoothing term is l times d.'
  ],
  box: '\\hat\\theta_{\\alpha c}=\\frac{\\sum_i I(y_i=c)\\,x_{i\\alpha}+l}{\\sum_i I(y_i=c)\\,m_i+l\\,d}',
  syms: [['\\hat\\theta_{\\alpha c}', 'the estimated probability of word α in class c'], ['x_{i\\alpha}', 'the count of word α in document i'], ['m_i', 'the total word count of document i'], ['l', 'the smoothing count'], ['d', 'the vocabulary size']],
  ex: 'Vocabulary (free, mango, win), d = 3. Spam documents together contain free 5, mango 1, win 4. Estimate θ for each word in spam with l = 1.',
  steps: ['Total spam words: 5 + 1 + 4 = 10.', 'Denominator: 10 + 1 × 3 = 13.', 'free: (5 + 1)/13 = 6/13 ≈ 0.46.', 'mango: (1 + 1)/13 = 2/13 ≈ 0.15.', 'win: (4 + 1)/13 = 5/13 ≈ 0.38.'],
  ans: 'θ = (6/13, 2/13, 5/13), which sums to 1.',
  wrong: 'Categorical NB has one die per feature; multinomial NB has one die per class with d sides, so the denominator adds l·d.',
  sum: ['Multinomial NB models a document as rolls of a class-specific die.', 'Each θ is a smoothed word frequency within the class.'],
  sticker: 'Draw two dice labelled “spam” and “ham”, each face showing a word with its probability.'
},
50505: {
  t: 'Gaussian naive Bayes', src: 'CS 4780 L5',
  for: 'This is naive Bayes for real-valued features: each feature in each class is a one-dimensional bell curve.',
  idea: [
    'For a real feature x_α, Gaussian naive Bayes models P(x_α | y = c) as a **normal distribution** with mean μ_αc and variance σ²_αc. Taken together, P(𝐱 | y) is a multivariate Gaussian with a **diagonal covariance matrix**.',
    'The parameters are estimated per class and per feature: μ_αc is the average of feature α over class-c points, and σ²_αc is the average squared deviation from that mean. Classification then plugs these densities into the naive Bayes argmax.'
  ],
  box: 'P(x_\\alpha\\mid y=c)=\\frac{1}{\\sqrt{2\\pi}\\,\\sigma_{\\alpha c}}\\exp\\!\\Big(-\\frac{(x_\\alpha-\\mu_{\\alpha c})^2}{2\\sigma_{\\alpha c}^2}\\Big)',
  syms: [['x_\\alpha', 'feature α'], ['\\mu_{\\alpha c}', 'the mean of feature α in class c'], ['\\sigma_{\\alpha c}^2', 'the variance of feature α in class c'], ['c', 'a class']],
  ex: 'Weights of sweet mangoes (grams): 200, 220, 240. Estimate μ and σ², and evaluate the density at 230 g.',
  steps: ['μ = (200 + 220 + 240) / 3 = 220.', 'Deviations: −20, 0, 20; squares 400, 0, 400.', 'σ² = 800 / 3 ≈ 266.7, so σ ≈ 16.33.', 'At 230: (230 − 220)² / (2 × 266.7) = 100 / 533.3 ≈ 0.1875.', 'Density = exp(−0.1875) / (2.5066 × 16.33) ≈ 0.829 / 40.93 ≈ 0.0203.'],
  ans: 'μ = 220, σ² ≈ 266.7, P(230 | sweet) ≈ 0.020 per gram.',
  wrong: 'The covariance is diagonal: correlated features such as weight and size are double-counted.',
  sum: ['Gaussian NB fits one bell curve per feature per class.', 'Means and variances are simple class averages.'],
  sticker: 'Draw two bell curves along the weight axis, one per class, with their means marked.'
},
50506: {
  t: 'Naive Bayes is a linear classifier', src: 'CS 4780 L5–6',
  for: 'This connects naive Bayes to logistic regression: under common assumptions both have the same form of decision rule.',
  idea: [
    'Take labels ±1 and multinomial features. The log of P(𝐱 | y = ±1) is, up to a constant, 𝐱ᵀ𝐰_± where the entries of 𝐰_± are log θ_α±. Let 𝐰 be the difference 𝐰₊ − 𝐰₋ and b the difference of the log class priors.',
    'Applying Bayes’ rule and dividing numerator and denominator by the numerator gives the posterior as the **sigmoid** of y(𝐰ᵀ𝐱 + b). The decision boundary 𝐰ᵀ𝐱 + b = 0 is therefore a **hyperplane**. The same holds for Gaussian naive Bayes when each feature has equal variance in both classes.'
  ],
  box: 'P(y\\mid\\mathbf x)=\\frac{1}{1+e^{-y(\\mathbf w^\\top\\mathbf x+b)}},\\qquad w_\\alpha=\\log\\frac{\\theta_{\\alpha+}}{\\theta_{\\alpha-}},\\quad b=\\log\\frac{P(+1)}{P(-1)}',
  syms: [['P(y\\mid\\mathbf x)', 'the naive Bayes posterior'], ['w_\\alpha', 'the weight on word α'], ['\\theta_{\\alpha\\pm}', 'the word probabilities in each class'], ['b', 'the log ratio of class priors']],
  ex: 'Two words. θ₊ = (0.6, 0.4), θ₋ = (0.2, 0.8), equal priors. Find 𝐰, b and P(+1 | 𝐱) for counts 𝐱 = (2, 1).',
  steps: ['w₁ = log(0.6/0.2) = log 3 ≈ 1.099.', 'w₂ = log(0.4/0.8) = log 0.5 ≈ −0.693.', 'b = log 1 = 0.', '𝐰ᵀ𝐱 + b = 2(1.099) − 0.693 = 1.505.', 'P(+1 | 𝐱) = 1 / (1 + exp(−1.505)) ≈ 1 / 1.222 ≈ 0.82.'],
  ans: 'P(+1 | 𝐱) ≈ 0.82, from a linear score.',
  wrong: 'If the Gaussian variances differ between classes, the boundary is quadratic, not linear.',
  sum: ['Naive Bayes posteriors are sigmoids of a linear score.', 'So its boundary is a hyperplane, like logistic regression.'],
  sticker: 'Draw two class clouds with a straight boundary and an S-curve of P(+1 | x) across it.'
},

/* ---------- Topic 6 · Logistic regression ---------- */
50601: {
  t: 'Logistic regression', src: 'CS 4780 L6 · PRML §4.3.2',
  for: 'Logistic regression models the posterior directly as a sigmoid of a linear score, with no assumption on how inputs are distributed.',
  idea: [
    '**Logistic regression** is the discriminative counterpart of naive Bayes. With labels ±1 and the bias absorbed, it assumes that P(y | 𝐱) is the **sigmoid function** σ applied to y𝐰ᵀ𝐱, where σ(z) = 1/(1 + e⁻ᶻ) maps any real number into (0, 1).',
    'It makes no assumption about P(𝐱 | y), so it covers the Gaussian, multinomial and any exponential-family case at once. The weight vector 𝐰 is estimated directly from the conditional likelihood, by MLE or MAP, on the next pages.'
  ],
  box: 'P(y\\mid\\mathbf x)=\\sigma(y\\,\\mathbf w^\\top\\mathbf x)=\\frac{1}{1+e^{-y\\,\\mathbf w^\\top\\mathbf x}}',
  syms: [['P(y\\mid\\mathbf x)', 'the modelled probability of label y given x'], ['\\sigma', 'the sigmoid function'], ['y', 'the label, −1 or +1'], ['\\mathbf w', 'the weight vector, bias absorbed']],
  ex: 'With 𝐰 = (1, −0.5, 0.2) (last entry the bias), find P(+1 | 𝐱) for 𝐱 = (2, 1, 1).',
  steps: ['𝐰ᵀ𝐱 = 2 − 0.5 + 0.2 = 1.7.', 'exp(−1.7) ≈ 0.183.', 'P(+1 | 𝐱) = 1 / 1.183 ≈ 0.845.', 'P(−1 | 𝐱) = 1 − 0.845 = 0.155.'],
  ans: 'P(+1 | 𝐱) ≈ 0.85.',
  wrong: 'The sigmoid gives a probability; it is calibrated only if the model is right, and 𝐰ᵀ𝐱 itself is not a probability.',
  sum: ['Logistic regression sets P(y | 𝐱) = σ(y𝐰ᵀ𝐱).', 'It assumes nothing about the distribution of 𝐱.'],
  sticker: 'Draw the sigmoid curve from 0 to 1, with σ(0) = 0.5 and σ(1.7) ≈ 0.85 marked.'
},
50602: {
  t: 'MLE for logistic regression: the log-loss', src: 'CS 4780 L6',
  for: 'Maximising the likelihood of the labels gives the log-loss, which is the training objective of logistic regression.',
  idea: [
    'Assume the labels are independent given the inputs and 𝐰. The likelihood is the product of σ(yᵢ𝐰ᵀ𝐱ᵢ) over all points. Taking the negative logarithm turns maximisation into minimisation and the product into a sum of terms log(1 + exp(−yᵢ𝐰ᵀ𝐱ᵢ)), the **log-loss**.',
    'Setting the gradient to zero gives no closed-form solution. The log-loss is **convex**, however, so gradient descent reaches the global minimum.'
  ],
  box: '\\hat{\\mathbf w}_{MLE}=\\operatorname*{argmin}_{\\mathbf w}\\ \\sum_{i=1}^{n}\\log\\big(1+e^{-y_i\\mathbf w^\\top\\mathbf x_i}\\big)',
  syms: [['\\hat{\\mathbf w}_{MLE}', 'the maximum likelihood weights'], ['y_i', 'the label of example i'], ['\\mathbf x_i', 'the input of example i'], ['n', 'the number of training points']],
  ex: 'Two points with 𝐰ᵀ𝐱 values: point 1 has y = +1 and 𝐰ᵀ𝐱 = 2; point 2 has y = −1 and 𝐰ᵀ𝐱 = 0.5. Compute the log-loss.',
  steps: ['Point 1: y𝐰ᵀ𝐱 = 2, so log(1 + exp(−2)) = log(1.135) ≈ 0.127.', 'Point 2: y𝐰ᵀ𝐱 = −0.5, so log(1 + exp(0.5)) = log(2.649) ≈ 0.974.', 'Total: 0.127 + 0.974 = 1.101.'],
  ans: 'Log-loss ≈ 1.10, most of it from the misclassified point 2.',
  wrong: 'On linearly separable data the MLE does not exist: the loss keeps falling as ‖𝐰‖ grows, so regularise (next page).',
  sum: ['The negative log-likelihood of logistic regression is the log-loss.', 'It is convex and has no closed form.'],
  sticker: 'Draw the log-loss log(1 + e⁻ᶻ) against z = y𝐰ᵀ𝐱: steep for negative z, flat for positive.'
},
50603: {
  t: 'MAP for logistic regression', src: 'CS 4780 L6',
  for: 'A Gaussian prior on 𝐰 adds the squared-norm penalty, which fixes the separable-data problem of MLE.',
  idea: [
    'Put a **Gaussian prior** with mean zero and variance σ² on each weight, so log P(𝐰) is −𝐰ᵀ𝐰/(2σ²) plus a constant. The MAP objective adds this log-prior to the log-likelihood.',
    'In minimisation form, MAP is the log-loss plus λ𝐰ᵀ𝐰 with λ = 1/(2σ²). A tight prior (small σ²) means a large λ and small weights. There is still no closed form, so we minimise the negative log-posterior by gradient descent; it remains convex, now strictly.'
  ],
  box: '\\hat{\\mathbf w}_{MAP}=\\operatorname*{argmin}_{\\mathbf w}\\ \\sum_{i=1}^{n}\\log\\big(1+e^{-y_i\\mathbf w^\\top\\mathbf x_i}\\big)+\\lambda\\,\\mathbf w^\\top\\mathbf w,\\qquad \\lambda=\\frac{1}{2\\sigma^2}',
  syms: [['\\hat{\\mathbf w}_{MAP}', 'the MAP weights'], ['\\lambda', 'the regularisation strength'], ['\\sigma^2', 'the prior variance of each weight'], ['\\mathbf w^\\top\\mathbf w', 'the squared length of w']],
  ex: 'One point with y = +1 and 𝐱 = 1 (one feature). Compare the MLE and MAP objectives at w = 5 with σ² = 0.5.',
  steps: ['λ = 1 / (2 × 0.5) = 1.', 'Log-loss at w = 5: log(1 + exp(−5)) ≈ 0.0067.', 'MLE objective: 0.0067, and it keeps shrinking as w grows.', 'MAP objective: 0.0067 + 1 × 25 = 25.0067.', 'At w = 1 the MAP objective is log(1 + exp(−1)) + 1 ≈ 0.313 + 1 = 1.313, much smaller.'],
  ans: 'MAP prefers small w; MLE would push w to infinity.',
  wrong: 'λ is the inverse of 2σ², so a larger prior variance means weaker regularisation, not stronger.',
  sum: ['A Gaussian prior adds λ𝐰ᵀ𝐰 to the log-loss.', 'This keeps 𝐰 finite and the problem strictly convex.'],
  sticker: 'Draw the MLE objective decreasing forever in w and the MAP objective with a clear minimum.'
},
50604: {
  t: 'The gradient of the log-loss', src: 'CS 4780 L6–7',
  for: 'Gradient descent on logistic regression needs this gradient; its form shows how each point pulls on 𝐰.',
  idea: [
    'Differentiate one term log(1 + e⁻ᶻ) with respect to z: the result is −σ(−z). Applying the **chain rule** with z = yᵢ𝐰ᵀ𝐱ᵢ multiplies by yᵢ𝐱ᵢ.',
    'Summing over the data, the gradient is minus the sum of σ(−yᵢ𝐰ᵀ𝐱ᵢ)yᵢ𝐱ᵢ. Each point pulls 𝐰 towards yᵢ𝐱ᵢ with a weight between 0 and 1: badly classified points get weights near 1, confidently correct ones near 0, but no point is ignored entirely, unlike the Perceptron. The Hessian is positive semi-definite, confirming convexity.'
  ],
  box: '\\nabla_{\\mathbf w}\\,\\ell(\\mathbf w)=-\\sum_{i=1}^{n}\\sigma\\big(-y_i\\mathbf w^\\top\\mathbf x_i\\big)\\,y_i\\,\\mathbf x_i',
  syms: [['\\nabla_{\\mathbf w}\\ell', 'the gradient of the log-loss'], ['\\sigma', 'the sigmoid'], ['y_i,\\mathbf x_i', 'the label and input of example i']],
  ex: 'One feature, w = 0. Points: x = 1 with y = +1 and x = 2 with y = −1. Compute the gradient and one step with step size 0.5.',
  steps: ['At w = 0, σ(0) = 0.5 for both points.', 'Point 1: −0.5 × (+1) × 1 = −0.5.', 'Point 2: −0.5 × (−1) × 2 = +1.0.', 'Gradient: −0.5 + 1.0 = 0.5.', 'Step: w ← 0 − 0.5 × 0.5 = −0.25.'],
  ans: 'Gradient 0.5; new w = −0.25.',
  wrong: 'With a prior, add 2λ𝐰 to the gradient; forgetting it silently turns MAP back into MLE.',
  sum: ['The gradient is a weighted sum of yᵢ𝐱ᵢ.', 'Weights σ(−yᵢ𝐰ᵀ𝐱ᵢ) are large for badly classified points.'],
  sticker: 'Draw the weight σ(−z) against z: near 1 on the left, 0.5 at 0, near 0 on the right.'
},
50605: {
  t: 'Naive Bayes versus logistic regression', src: 'CS 4780 L6',
  for: 'Same decision form, different assumptions. This page says when to prefer which.',
  idea: [
    'Both methods end with P(y | 𝐱) equal to a sigmoid of 𝐰ᵀ𝐱 + b. **Naive Bayes** reaches it by modelling P(𝐱 | y) under the conditional independence assumption and deriving 𝐰. **Logistic regression** fits 𝐰 directly and assumes nothing about P(𝐱 | y).',
    'With little data and assumptions that roughly hold, naive Bayes tends to win, because its estimates are counts that settle quickly. With much data, logistic regression usually wins, because it is not hurt by wrong independence assumptions. If the naive Bayes assumptions hold exactly, both converge to the same classifier, naive Bayes faster.'
  ],
  box: '\\text{NB: } \\hat{\\mathbf w}\\text{ from }\\hat P(\\mathbf x\\mid y),\\hat P(y)\\qquad \\text{LR: } \\hat{\\mathbf w}=\\operatorname*{argmax}_{\\mathbf w}\\prod_i\\sigma(y_i\\mathbf w^\\top\\mathbf x_i)',
  syms: [['\\hat{\\mathbf w}', 'the learned weights'], ['\\hat P(\\mathbf x\\mid y)', 'the class-conditional estimate of NB'], ['\\sigma(y_i\\mathbf w^\\top\\mathbf x_i)', 'the LR probability of the observed label']],
  ex: 'Two features are exact copies (say colour and a duplicated colour column). Which method is hurt, and how?',
  steps: ['NB treats the two copies as independent evidence given y.', 'So it multiplies the same factor in twice, doubling its log-odds contribution.', 'Its posteriors become over-confident.', 'LR can split the weight between the copies, w₁ + w₂ = w, and its predictions are unchanged.'],
  ans: 'Naive Bayes is hurt (double-counting); logistic regression is not.',
  wrong: 'NB is not always worse: with very little data its stronger assumptions often give lower test error.',
  sum: ['Both give a sigmoid of a linear score.', 'NB wins with little data, LR with much data or broken independence.'],
  sticker: 'Draw test error against training-set size: NB lower at the left, LR lower at the right, crossing in between.'
}
});
