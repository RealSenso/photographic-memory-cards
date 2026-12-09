"""ML topic 14 (lecture notes 17–18): decision trees. Consistent trees, Gini impurity, entropy, ID3, myopia on XOR,
CART regression trees. Mango picture: a checklist of yes/no questions a stall-keeper asks about a mango."""
from ml_lib import *

TOPIC = 14

def d1():
    out = node(120, 24, 72, 16, "colour > 0.6 ?") + node(60, 64, 72, 16, "soft > 0.4 ?") + node(180, 64, 60, 16, "sour")
    out += node(30, 106, 44, 16, "sweet") + node(96, 106, 44, 16, "sour")
    out += L(104, 32, 72, 56, 0.9) + L(136, 32, 170, 56, 0.9) + L(50, 72, 34, 98, 0.9) + L(70, 72, 92, 98, 0.9)
    out += N(82, 42, "yes", 6, "end") + N(158, 42, "no", 6, "start") + N(36, 86, "yes", 6, "end") + N(86, 86, "no", 6, "start")
    out += mango(22, 122, True, 0.8) + mango(34, 124, True, 0.8) + mango(92, 122, False, 0.8) + mango(104, 124, False, 0.8)
    out += mango(174, 80, False, 0.8) + mango(186, 82, False, 0.8)
    return out + N(180, 112, "split until every", 6.5) + N(180, 122, "leaf is pure", 6.5)

def d2():
    out = bars([0.5, 0.5], 46, 100, 30, 60, labels=["sweet", "sour"], fill=MID) + N(61, 30, "G = 0.5", 6.5)
    out += bars([0.9, 0.1], 150, 100, 30, 60, labels=["sweet", "sour"], fill=MID) + N(165, 30, "G = 0.18", 6.5)
    return (out + N(61, 120, "mixed basket", 6.3) + N(165, 120, "nearly pure", 6.3)
            + N(120, 138, "G(S) = ∑ₖ pₖ(1 − pₖ), split cost = weighted average", 6))

def d3():
    out = ax(24, 112, 226, 18)
    H = lambda p: 0 if p <= 0 or p >= 1 else -(p * math.log2(p) + (1 - p) * math.log2(1 - p))
    G = lambda p: 2 * p * (1 - p)
    out += curve(lambda x: 112 - 84 * H((x - 24) / 202), 25, 225)
    out += curve(lambda x: 112 - 84 * G((x - 24) / 202), 25, 225, d="4 2")
    return (out + N(222, 124, "p, share of sweet (0 to 1)", 6.3, "end") + N(125, 22, "entropy H (solid), max at p = ½", 6.2)
            + N(125, 94, "2 × Gini (dashed)", 6.2) + N(24, 124, "0", 6.3)
            + N(120, 138, "both are 0 for a pure basket", 6.3))

def d4():
    steps = ["if all labels equal → leaf", "if all x equal → leaf (majority)", "else: try every feature f and cut t",
             "pick the split with least impurity", "recurse on the left and right parts"]
    out = ""
    for i, s in enumerate(steps):
        out += R(30, 18 + i * 20, 180, 16, LIGHT if i < 2 else MID, 0.8, 3) + N(120, 29 + i * 20, s, 6.5)
    return out + N(120, 128, "greedy, top-down: never revisits a split", 6.5)

def d5():
    out = plane(24, 112, 128, 18, xl="colour", yl="softness")
    for x, y, s in [(46, 40, True), (100, 90, True), (50, 92, False), (104, 38, False), (40, 58, True), (90, 100, True), (58, 74, False), (110, 52, False)]:
        out += mango(x, y, s)
    out += dash(76, 112, 76, 22, 0.8) + dash(24, 66, 124, 66, 0.8)
    return (out + N(150, 30, "every single cut leaves", 6.3, "start") + N(150, 40, "half sweet on each side:", 6.3, "start")
            + N(150, 50, "no impurity gain", 6.3, "start") + N(150, 72, "yet two cuts together", 6.3, "start") + N(150, 82, "separate perfectly", 6.3, "start")
            + N(120, 136, "ID3 is myopic: XOR needs a look-ahead", 6.3))

def d6():
    out = ax(24, 112, 226, 18)
    pts = [(34, 92), (46, 96), (58, 88), (72, 76), (84, 70), (96, 74), (110, 50), (124, 46), (140, 52), (160, 38), (176, 34), (196, 42), (212, 36)]
    out += "".join(C(x, y, 1.6, "#000") for x, y in pts)
    segs = [(24, 64, 92), (64, 104, 73), (104, 150, 49), (150, 226, 37.5)]
    for a, b, v in segs:
        out += L(a, v, b, v, 1.2)
    out += "".join(dash(b, 112, b, 26, 0.5, "2 2") for _, b, _ in segs[:-1])
    return (out + N(222, 124, "yellowness", 6.3, "end") + N(30, 18, "°Brix", 6.3, "start")
            + N(120, 136, "each leaf predicts the average °Brix of its mangoes", 6.3))

CARDS = {
1: dict(cat="IDEA", title="Decision Trees: Consistent but Not Unique", d=d1, kind="DEFINITION",
  stmt=st("Decision trees.", [
      "A tree of binary questions $x_f\\le t$; each leaf predicts a label (or a value).",
      "If no two training points share $\\mathbf x$ with different labels, a consistent tree (zero training error) always exists:",
      "> keep splitting until every leaf is pure.",
      "Finding the smallest consistent tree is NP-hard, so trees are grown greedily, top down, using an impurity function."], "CS 4780 lecture 17"),
  hint="How does an experienced seller decide on a mango with a few quick yes/no checks?",
  bd=["<strong>$x_f\\le t$ = one question.</strong> One feature, one threshold.",
      "<strong>pure leaf = consistent.</strong> All training mangoes in it share a label.",
      "<strong>NP-hard = go greedy.</strong> Choose the locally best question at each node."],
  conn="<strong>The seller's checklist.</strong> “Is it yellow?” If not, sour. If so, “is it soft?” and so on, each question splitting the basket until every pile is all sweet or all sour. Many checklists fit the basket; the short ones tend to work best on new mangoes.",
  cap="A decision tree asks yes/no questions on single features (colour > 0.6?, soft > 0.4?) and ends in leaves labelled sweet or sour. Splitting until every leaf is pure gives zero training error.",
  core=["<strong>Interpretable:</strong> a readable sequence of tests.",
        "<strong>Fast at test time:</strong> depth-many comparisons.",
        "<strong>Prone to overfitting</strong> if grown to purity."],
  math="$$h(\\mathbf x)=\\text{label of the leaf reached by }x_{f_1}\\le t_1,\\ x_{f_2}\\le t_2,\\ldots$$",
  trap="Zero training error is easy for a tree; it says nothing about test error. Deep trees have high variance."),
2: dict(cat="IMPURITY", title="Gini Impurity", d=d2, kind="DEFINITION",
  stmt=st("Gini impurity.", [
      "For a set $S$ with label fractions $p_k=|S_k|/|S|$: $G(S)=\\sum_{k=1}^cp_k(1-p_k)$.",
      "Impurity of a split into $S_L,S_R$: $G^T(S)=\\frac{|S_L|}{|S|}G(S_L)+\\frac{|S_R|}{|S|}G(S_R)$.",
      "$G(S)=0$ iff $S$ is pure; for two classes it is maximal ($\\frac12$) at $p=\\frac12$."], "CS 4780 lecture 17"),
  hint="Pick a mango from the pile at random, then guess its label at random by the pile's proportions. How often are you wrong?",
  bd=["<strong>$p_k(1-p_k)$ = chance of a wrong random guess for class $k$.</strong>",
      "<strong>$\\frac{|S_L|}{|S|}$ = weight by size.</strong> A big impure pile matters more than a tiny one.",
      "<strong>minimise $G^T$ = choose the split.</strong> Over all features and thresholds."],
  conn="<strong>A mixed pile.</strong> A pile that is half sweet and half sour has Gini 0.5: guessing by proportion is wrong half the time. A pile that is 90% sweet has Gini 0.18. The best question is the one that leaves the purest piles, weighted by their size.",
  cap="A mixed basket (half sweet) has Gini impurity 0.5; a nearly pure one (90% sweet) has 0.18. A split is scored by the size-weighted average of the two sides' impurities.",
  core=["<strong>Impurity:</strong> how mixed the labels in a node are.",
        "<strong>Split choice:</strong> lowest weighted impurity after the split.",
        "<strong>Cheap:</strong> just class counts."],
  math="$$G(S)=\\sum_kp_k(1-p_k),\\qquad G^T(S)=\\tfrac{|S_L|}{|S|}G(S_L)+\\tfrac{|S_R|}{|S|}G(S_R)$$",
  trap="The split impurity is a weighted average, not a plain average: weight each side by its share of the points."),
3: dict(cat="IMPURITY", title="Entropy and Information Gain", d=d3, kind="DEFINITION",
  stmt=st("Entropy impurity.", [
      "$H(S)=-\\sum_kp_k\\log p_k$; $H^T(S)=\\frac{|S_L|}{|S|}H(S_L)+\\frac{|S_R|}{|S|}H(S_R)$.",
      "The worst case is the uniform distribution $q_k=\\frac1c$. Measuring distance from it with",
      "> $KL(p\\,\\|\\,q)=\\sum_kp_k\\log\\frac{p_k}{q_k}=\\sum_kp_k\\log p_k+\\log c$,",
      "> maximising this distance is the same as minimising $H(S)$.",
      "Information gain = $H(S)-H^T(S)$; ID3 picks the split with the largest gain."], "CS 4780 lecture 17"),
  hint="How surprised are you, on average, by the taste of a mango drawn from this pile?",
  bd=["<strong>$-\\sum p_k\\log p_k$ = average surprise.</strong> 0 for a pure pile, maximal for a 50/50 pile.",
      "<strong>$KL(p\\|q)$ = distance from “no idea”.</strong> The uniform pile is the least informative.",
      "<strong>information gain = drop in entropy.</strong> How much the question tells you."],
  conn="<strong>Surprise.</strong> From a pile that is all sweet, no bite surprises you. From a 50/50 pile, every bite is a coin flip. A good question about colour or softness turns coin-flip piles into predictable ones; entropy measures how much.",
  cap="Entropy H (solid) and twice the Gini impurity (dashed) against the share of sweet mangoes p. Both are 0 for a pure pile and largest at p = ½.",
  core=["<strong>Entropy vs Gini:</strong> very similar curves; results rarely differ.",
        "<strong>KL view:</strong> push the label distribution away from uniform.",
        "<strong>Information gain:</strong> the ID3 splitting criterion."],
  math="$$H(S)=-\\sum_kp_k\\log p_k,\\qquad \\text{gain}=H(S)-\\Big(\\tfrac{|S_L|}{|S|}H(S_L)+\\tfrac{|S_R|}{|S|}H(S_R)\\Big)$$",
  trap="Splits are chosen to minimise $H$ (purer leaves), i.e. to maximise the KL divergence from the uniform distribution, not to minimise it."),
4: dict(cat="ALGORITHM", title="ID3: Growing the Tree", d=d4, kind="ALGORITHM",
  stmt=st("ID3 algorithm.", [
      "$\\text{ID3}(S)$: if all labels in $S$ are equal, return a leaf with that label;",
      "> if all $\\mathbf x$ in $S$ are equal (no split possible), return a leaf with the most common label (or the mean, for regression).",
      "Otherwise try every feature $f$ and threshold $t$ (between consecutive sorted values),",
      "> pick $(f,t)$ minimising the split impurity, and set $S_L=\\{x_f\\le t\\}$, $S_R=\\{x_f\\gt t\\}$.",
      "Return the node with children $\\text{ID3}(S_L)$ and $\\text{ID3}(S_R)$."], "CS 4780 lecture 17"),
  hint="Write the seller's checklist as a recursive recipe. When does the recursion stop?",
  bd=["<strong>pure $S$ = leaf.</strong> Nothing left to separate.",
      "<strong>identical $\\mathbf x$ = leaf.</strong> No question can separate them; take the majority.",
      "<strong>thresholds between sorted values.</strong> Only $n-1$ cuts per feature are worth trying."],
  conn="<strong>Building the checklist.</strong> Look at all the tasted mangoes, find the single question that best separates sweet from sour, split the basket, and repeat on each half. Stop when a pile is all one taste or the remaining mangoes are indistinguishable.",
  cap="ID3: stop with a leaf if the labels agree or all inputs are equal; otherwise try every feature and cut, keep the split with the least impurity, and recurse on the left and right parts.",
  core=["<strong>Greedy:</strong> each split is chosen once and never revisited.",
        "<strong>Cost:</strong> sorting makes each node $O(dn\\log n)$.",
        "<strong>Limit depth</strong> or prune to control overfitting."],
  math="$$(f^*,t^*)=\\operatorname*{argmin}_{f,t}\\ \\tfrac{|S_L|}{|S|}G(S_L)+\\tfrac{|S_R|}{|S|}G(S_R)$$",
  trap="ID3 stops at pure leaves, which can mean a leaf per training point; use a depth limit or minimum leaf size to avoid overfitting."),
5: dict(cat="LIMITATION", title="Greedy Trees Are Myopic (XOR)", d=d5, kind="EXAMPLE",
  stmt=st("Myopia of greedy splitting.", [
      "On XOR-like data, every single split leaves both children with the same label proportions,",
      "> so no split reduces impurity and the greedy criterion sees no reason to split.",
      "Yet two splits together classify perfectly: ID3 does not look ahead.",
      "Practical fix: keep splitting even without gain (e.g. random or fixed depth), or use ensembles."], "CS 4780 lecture 17"),
  hint="Sweet mangoes are yellow-and-firm or green-and-soft. Which single question helps?",
  bd=["<strong>no single-split gain.</strong> Each half is still 50/50 sweet.",
      "<strong>two splits = perfect.</strong> The structure needs a pair of questions.",
      "<strong>greedy = myopic.</strong> It judges each question alone."],
  conn="<strong>A two-part rule.</strong> Suppose sweet mangoes are either yellow and firm or green and soft. Asking only about colour, or only about softness, leaves both piles half sweet. Only asking both questions in sequence reveals the pattern.",
  cap="Sweet and sour mangoes in an XOR pattern: every single cut on colour or softness leaves half sweet on each side, so there is no impurity gain, yet the two dashed cuts together separate them perfectly.",
  core=["<strong>Local criterion,</strong> global failure.",
        "<strong>Same XOR</strong> that defeats the perceptron.",
        "<strong>Ensembles</strong> of deep trees work around it."],
  math="$$G^T(S)=G(S)\\ \\text{for every single split on XOR data}$$",
  trap="“No split improves impurity” does not mean the data are inseparable by a tree; a depth-2 tree is perfect on XOR."),
6: dict(cat="REGRESSION", title="CART: Regression Trees", d=d6, kind="DEFINITION",
  stmt=st("CART (Classification and Regression Trees).", [
      "For regression, use squared loss as the impurity: $L(S)=\\frac1{|S|}\\sum_{(\\mathbf x,y)\\in S}(y-\\bar y_S)^2$, $\\bar y_S=\\frac1{|S|}\\sum_{(\\mathbf x,y)\\in S}y$.",
      "Each leaf predicts the average label $\\bar y_S$ of its training points.",
      "Splits minimise $\\frac{|S_L|}{|S|}L(S_L)+\\frac{|S_R|}{|S|}L(S_R)$; depth is limited to control variance.",
      "Trees have low bias but high variance: the motivation for bagging and boosting."], "CS 4780 lecture 18"),
  hint="Instead of sweet/sour, predict °Brix with a checklist. What number does each leaf give?",
  bd=["<strong>$\\bar y_S$ = leaf prediction.</strong> The average °Brix of the mangoes that reached it.",
      "<strong>$L(S)$ = variance in the leaf.</strong> Split to make each leaf's °Brix values agree.",
      "<strong>piecewise constant.</strong> The prediction is a staircase in each feature."],
  conn="<strong>Sweetness by bands.</strong> A regression tree splits mangoes into colour bands and predicts each band's average °Brix. Fine bands follow the basket closely but change a lot with a new basket: low bias, high variance.",
  cap="A regression tree predicts °Brix as a staircase: the dashed cuts split the yellowness axis, and each leaf predicts the average °Brix of its mangoes.",
  core=["<strong>Squared-loss impurity:</strong> within-leaf variance.",
        "<strong>Prediction:</strong> leaf mean.",
        "<strong>High variance:</strong> fixed by averaging many trees."],
  math="$$L(S)=\\frac1{|S|}\\sum_{(\\mathbf x,y)\\in S}(y-\\bar y_S)^2,\\qquad h(\\mathbf x)=\\bar y_{\\text{leaf}(\\mathbf x)}$$",
  trap="A fully grown regression tree interpolates the training labels (one point per leaf): zero training error, high variance."),
}

STORY = {
51401: story("STORY 14 · STEP 1 · THE CHECKLIST", "A tree of <b>yes/no questions</b> on single features; finding the smallest is NP-hard.", [(51307, "another non-linear model"), (50202, "k-NN partitions space too")], [(51402, "score a split")]),
51402: story("STORY 14 · STEP 2 · GINI", "Score a split by the <b>weighted impurity</b> of its two piles.", [(51401, "trees")], [(51403, "entropy instead")]),
51403: story("STORY 14 · STEP 3 · ENTROPY", "Entropy = <b>average surprise</b>; split to gain information.", [(51402, "Gini")], [(51404, "the full algorithm")]),
51404: story("STORY 14 · STEP 4 · ID3", "Greedy recursion: <b>best split, then recurse</b>, until pure.", [(51403, "impurity")], [(51405, "where greedy fails")]),
51405: story("STORY 14 · STEP 5 · MYOPIA", "On XOR <b>no single split helps</b>, though two do.", [(51404, "ID3"), (50306, "XOR for the perceptron")], [(51406, "regression trees")]),
51406: story("STORY 14 · STEP 6 · CART", "Squared-loss impurity, <b>leaf means</b>: low bias, high variance.", [(51404, "ID3"), (51104, "bias–variance")], [(51501, "average trees: bagging")]),
}
