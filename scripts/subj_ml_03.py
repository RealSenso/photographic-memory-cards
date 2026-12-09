"""ML topic 03 (lecture note 3): the Perceptron. Mango picture: a weighted score of colour and softness;
every mango you get wrong nudges the weights towards it."""
from ml_lib import *

TOPIC = 3

SW = [(60, 40, True), (90, 34, True), (130, 30, True), (100, 52, True), (150, 46, True)]
SO = [(56, 84, False), (86, 98, False), (130, 92, False), (170, 100, False), (176, 76, False)]

def d1():
    return (plane() + mangoes(SW + SO) + L(30, 84, 220, 52, 1) + arrow(130, 67.2, 126.8, 50, 1)
            + N(140, 56, "w", 7, "start") + N(212, 46, "wᵀx + b = 0", 6.5, "end")
            + N(36, 30, "h(x) = sign(wᵀx + b)", 6.8, "start")
            + N(120, 136, "absorb b: x → [x; 1], w → [w; b], then wᵀx", 6.5))

def d2():
    return (plane() + mangoes(SW + SO) + L(30, 84, 220, 52, 1) + arrow(130, 67.2, 126.8, 50, 1)
            + N(214, 34, "yᵢ wᵀxᵢ > 0: correct side", 6.5, "end") + N(214, 112, "yᵢ wᵀxᵢ ≤ 0: mistake", 6.5, "end")
            + mango(160, 82, True) + circ(160, 82, 9, "none", 0.7, "2 2") + N(150, 70, "sweet, wrong side", 6, "end"))

def d3():
    return (plane() + mangoes(SW + SO) + L(30, 96, 220, 60, 1, "4 2") + L(30, 80, 220, 54, 1)
            + mango(104, 76, True) + circ(104, 76, 8, "none", 0.7, "2 2") + N(100, 66, "missed sweet x", 6, "end")
            + arrow(150, 70, 150, 58, 0.9) + N(156, 62, "w ← w + yx", 6.5, "start")
            + N(212, 30, "old boundary dashed, new solid", 6.3, "end"))

def d4():
    return (circ(80, 72, 46, "none", 0.9) + N(80, 22, "‖x‖ ≤ 1 for every mango", 6.5)
            + L(40, 102, 120, 42, 1) + arrow(80, 72, 92, 88, 1) + N(98, 92, "w*", 6.5, "start")
            + L(52, 90, 108, 48, 0.6, "3 2") + L(28, 114, 52, 96, 0.6) + mango(64, 64, True, 0.8) + mango(98, 80, False, 0.8)
            + N(150, 50, "‖w*‖ = 1", 6.8, "start") + N(150, 64, "γ = minᵢ |xᵢᵀw*|", 6.8, "start")
            + N(150, 78, "distance from the", 6.3, "start") + N(150 , 87, "boundary to the", 6.3, "start") + N(150, 96, "closest mango", 6.3, "start")
            + N(120, 136, "yᵢ xᵢᵀw* = |xᵢᵀw*| ≥ γ", 6.8))

def d5():
    out = ax(24, 118, 226, 18) + curve(lambda x: 118 - (x - 24) * 0.5, 24, 210) + curve(lambda x: 118 - 9.6 * math.sqrt(max(x - 24, 0)) , 24, 210, d="4 2")
    return (out + N(200, 30, "Mγ", 6.8) + N(206, 64, "√M", 6.8)
            + N(60, 30, "wᵀw* ≥ Mγ   (grows ≥ γ per update)", 6.5, "start") + N(60, 42, "wᵀw ≤ M     (grows ≤ 1 per update)", 6.5, "start")
            + L(212, 118, 212, 16, 0.6, "2 2") + N(212, 128, "M = 1/γ²", 6.8) + N(224, 140, "updates M", 6.3, "end")
            + N(120, 136, "Mγ ≤ ‖w‖ ≤ √M", 6.5))

def d6():
    return (ax(40, 112, 140, 16) + mango(60, 96, False, 1.2) + mango(120, 36, False, 1.2)
            + mango(60, 36, True, 1.2) + mango(120, 96, True, 1.2)
            + N(60, 122, "0", 6.5) + N(120, 122, "1", 6.5) + N(34, 98, "0", 6.5) + N(34, 38, "1", 6.5)
            + N(160, 40, "sweet iff exactly one", 6.5, "start") + N(160, 50, "of the two traits holds", 6.5, "start")
            + N(160, 70, "no line separates", 6.5, "start") + N(160, 80, "grey from white:", 6.5, "start")
            + N(160, 92, "the Perceptron loops", 6.5, "start") + N(160, 102, "forever", 6.5, "start")
            + N(120, 138, "XOR (Minsky & Papert 1969)", 6.5))

CARDS = {
1: dict(cat="MODEL", title="Linear Classifier: sign(wᵀx + b)", d=d1, kind="DEFINITION",
  stmt=st("Linear classifier.", [
      "Binary labels $y_i\\in\\{-1,+1\\}$.",
      "$h(\\mathbf x_i)=\\operatorname{sign}(\\mathbf w^\\top\\mathbf x_i+b)$; the hyperplane $\\{\\mathbf x:\\mathbf w^\\top\\mathbf x+b=0\\}$ separates the classes.",
      "Absorbing the bias: $\\mathbf x_i\\mapsto\\begin{bmatrix}\\mathbf x_i\\\\1\\end{bmatrix}$, $\\mathbf w\\mapsto\\begin{bmatrix}\\mathbf w\\\\b\\end{bmatrix}$ gives",
      "> $\\begin{bmatrix}\\mathbf x_i\\\\1\\end{bmatrix}^\\top\\begin{bmatrix}\\mathbf w\\\\b\\end{bmatrix}=\\mathbf w^\\top\\mathbf x_i+b$, so $h(\\mathbf x_i)=\\operatorname{sign}(\\mathbf w^\\top\\mathbf x_i)$."], "CS 4780 lecture 3"),
  hint="How would you turn colour and softness into one number that says sweet or sour?",
  bd=["<strong>$\\mathbf w$ = how much each feature counts.</strong> A large weight on colour means yellowness matters a lot; $\\mathbf w$ is normal to the boundary.",
      "<strong>$b$ = the threshold.</strong> Without it the boundary must pass through the origin.",
      "<strong>$[\\mathbf x;1]$ = the bias trick.</strong> A constant feature 1 carries $b$ inside $\\mathbf w$."],
  conn="<strong>A sweetness score.</strong> Score = 3 × yellowness + 2 × softness − 4. Positive score: buy, it is sweet. The line where the score is zero splits your feature plane into a sweet side and a sour side.",
  cap="Sweet and sour mangoes in the colour–softness plane, split by the line wᵀx + b = 0 with normal w. The bias is absorbed by adding a constant feature 1.",
  core=["<strong>Hyperplane:</strong> $\\mathbf w$ is the normal vector, $b$ shifts it away from the origin.",
        "<strong>Bias absorbed:</strong> add a constant dimension; from now on $h(\\mathbf x)=\\operatorname{sign}(\\mathbf w^\\top\\mathbf x)$.",
        "<strong>Assumption:</strong> the data is linearly separable."],
  math="$$h(\\mathbf x)=\\operatorname{sign}(\\mathbf w^\\top\\mathbf x+b)=\\operatorname{sign}\\Big(\\begin{bmatrix}\\mathbf w\\\\b\\end{bmatrix}^\\top\\begin{bmatrix}\\mathbf x\\\\1\\end{bmatrix}\\Big)$$",
  trap="Without the bias (or the constant feature) a 1-d data set such as sour at 1, sweet at 3 cannot be separated by a hyperplane through the origin."),
2: dict(cat="MODEL", title="Correct Side ⇔ yᵢ wᵀxᵢ > 0", d=d2, kind="PROPOSITION",
  stmt=st("Correct classification.", [
      "With labels $y_i\\in\\{-1,+1\\}$ and the bias absorbed,",
      "> $y_i(\\mathbf w^\\top\\mathbf x_i)\\gt0\\iff\\mathbf x_i$ is classified correctly,",
      "i.e. $\\mathbf x_i$ lies on the side of the hyperplane that $\\mathbf w$ assigns to $y_i$.",
      "This needs $y_i\\in\\{-1,+1\\}$; it fails for $y_i\\in\\{0,+1\\}$."], "CS 4780 lecture 3"),
  hint="How do you check, with one multiplication, whether the score of a mango agrees with how it tasted?",
  bd=["<strong>$\\mathbf w^\\top\\mathbf x_i$ = the mango's score.</strong> Its sign is the prediction.",
      "<strong>$y_i$ = the taste, ±1.</strong> Multiplying by it flips the score of sour mangoes.",
      "<strong>$\\gt0$ = agree.</strong> Same sign means right; zero or negative means a mistake."],
  conn="<strong>Score times taste.</strong> A sweet mango (+1) with score +2.5 gives +2.5: right. A sweet mango with score −1 gives −1: your rule would have left it on the stall. One sign check covers both kinds of mistake.",
  cap="Above the line yᵢ wᵀxᵢ > 0 for sweet mangoes, below it for sour ones. The circled sweet mango on the sour side has yᵢ wᵀxᵢ ≤ 0: a mistake.",
  core=["<strong>One test for both classes:</strong> $y_i\\mathbf w^\\top\\mathbf x_i\\gt0$.",
        "<strong>Magnitude:</strong> $|\\mathbf w^\\top\\mathbf x_i|$ grows with the distance to the boundary (scaled by $\\|\\mathbf w\\|$).",
        "<strong>Reused later:</strong> margins, hinge loss and logistic loss are all functions of $y_i\\mathbf w^\\top\\mathbf x_i$."],
  math="$$y_i(\\mathbf w^\\top\\mathbf x_i)\\gt0\\iff h(\\mathbf x_i)=y_i$$",
  trap="With labels in $\\{0,1\\}$ the product is 0 for every negative example, so the test says nothing. Convert to ±1 first."),
3: dict(cat="ALGORITHM", title="The Perceptron Algorithm", d=d3, kind="ALGORITHM",
  stmt=st("Perceptron (Rosenblatt 1958).", [
      "Initialise $\\mathbf w=\\mathbf 0$.",
      "Repeat:",
      "> $m=0$; for each $(\\mathbf x,y)\\in D$:",
      ">> if $y(\\mathbf w^\\top\\mathbf x)\\le0$: $\\mathbf w\\leftarrow\\mathbf w+y\\mathbf x$, $m\\leftarrow m+1$.",
      "> until $m=0$ (a full pass without mistakes).",
      "If $D$ is linearly separable it stops; otherwise it loops forever."], "CS 4780 lecture 3"),
  hint="Your rule called a sweet mango sour. Which way should you nudge the weights?",
  bd=["<strong>$y(\\mathbf w^\\top\\mathbf x)\\le0$ = a mistake.</strong> Only misclassified (or boundary) mangoes trigger an update.",
      "<strong>$\\mathbf w\\leftarrow\\mathbf w+y\\mathbf x$ = move toward the right answer.</strong> Adding a sweet mango's features raises its score by $\\|\\mathbf x\\|^2$; a sour one is subtracted.",
      "<strong>$m=0$ = a clean pass.</strong> Stop when every tasted mango is on the right side."],
  conn="<strong>Learning from each disappointment.</strong> You passed on a mango that turned out sweet: add its features to your weights, so mangoes like it score higher next time. You bought a sour one: subtract them. Repeat until your rule agrees with every mango in the basket.",
  cap="A sweet mango x was on the sour side of the old (dashed) boundary. The update w ← w + yx tilts the boundary (solid) so that x is now classified correctly.",
  core=["<strong>Mistake-driven:</strong> correct points never change $\\mathbf w$.",
        "<strong>Final $\\mathbf w$:</strong> a sum of $y_i\\mathbf x_i$ over mistakes, a linear combination of inputs (the seed of kernels).",
        "<strong>Effect of one update:</strong> $y(\\mathbf w+y\\mathbf x)^\\top\\mathbf x=y\\mathbf w^\\top\\mathbf x+\\|\\mathbf x\\|^2$, closer to positive."],
  math="$$\\text{if }y\\,\\mathbf w^\\top\\mathbf x\\le0:\\quad \\mathbf w\\leftarrow\\mathbf w+y\\,\\mathbf x$$",
  trap="One update does not guarantee that point is now correct; it only increases $y\\mathbf w^\\top\\mathbf x$ by $\\|\\mathbf x\\|^2$. On non-separable data the loop never ends."),
4: dict(cat="SETUP", title="Margin of a Separating Hyperplane", d=d4, kind="DEFINITION",
  stmt=st("Margin (Perceptron setup).", [
      "Suppose $\\exists\\mathbf w^*$ with $y_i(\\mathbf x_i^\\top\\mathbf w^*)\\gt0$ for all $(\\mathbf x_i,y_i)\\in D$.",
      "Rescale so that $\\|\\mathbf w^*\\|=1$ and $\\|\\mathbf x_i\\|\\le1$ for all $i$.",
      "The margin of $\\mathbf w^*$ is $\\gamma=\\min_{(\\mathbf x_i,y_i)\\in D}|\\mathbf x_i^\\top\\mathbf w^*|$.",
      "Then for all $i$: $y_i(\\mathbf x_i^\\top\\mathbf w^*)=|\\mathbf x_i^\\top\\mathbf w^*|\\ge\\gamma$."], "CS 4780 lecture 3"),
  hint="If a perfect line exists, how close does the nearest mango come to it?",
  bd=["<strong>$\\|\\mathbf w^*\\|=1,\\ \\|\\mathbf x_i\\|\\le1$ = a fixed scale.</strong> Every mango lies in the unit ball, the perfect normal is a unit vector.",
      "<strong>$\\gamma=\\min|\\mathbf x_i^\\top\\mathbf w^*|$ = the closest call.</strong> With $\\|\\mathbf w^*\\|=1$ this is the distance from the boundary to the nearest mango.",
      "<strong>$y_i\\mathbf x_i^\\top\\mathbf w^*\\ge\\gamma$ = every mango clears the gap.</strong> All are on the right side by at least $\\gamma$."],
  conn="<strong>How clear-cut is your basket?</strong> If the sweetest-looking sour mango and the sourest-looking sweet mango are far apart, a perfect line has room to spare: a large margin. If one sour mango looks almost exactly like a sweet one, the margin is tiny.",
  cap="Mangoes inside the unit ball ‖x‖ ≤ 1, separated by the unit normal w*. The margin γ = minᵢ |xᵢᵀw*| is the distance from the boundary to the closest mango (dashed parallel line).",
  core=["<strong>Separability:</strong> assumed, with some unit $\\mathbf w^*$.",
        "<strong>Normalisation:</strong> scaling all inputs into the unit ball does not change separability.",
        "<strong>Margin:</strong> large $\\gamma$ means an easy problem; it controls the Perceptron's mistake bound."],
  math="$$\\|\\mathbf w^*\\|=1,\\quad \\|\\mathbf x_i\\|\\le1,\\quad \\gamma=\\min_i|\\mathbf x_i^\\top\\mathbf w^*|\\le y_i\\mathbf x_i^\\top\\mathbf w^*$$",
  trap="The margin is defined for the fixed (unknown) $\\mathbf w^*$, not for the Perceptron's current $\\mathbf w$; and it only makes sense after the normalisation."),
5: dict(cat="THEOREM", title="Perceptron Convergence: At Most 1/γ² Mistakes", d=d5, kind="THEOREM",
  stmt=st("Perceptron convergence (Novikoff 1962).", [
      "Under the margin setup, the Perceptron makes at most $1/\\gamma^2$ updates.",
      "Each update $\\mathbf w\\leftarrow\\mathbf w+y\\mathbf x$ on a mistake ($y\\mathbf x^\\top\\mathbf w\\le0$) gives",
      "> $\\mathbf w^\\top\\mathbf w^*$ grows by $y\\mathbf x^\\top\\mathbf w^*\\ge\\gamma$,",
      "> $\\mathbf w^\\top\\mathbf w$ grows by $2y\\mathbf w^\\top\\mathbf x+\\mathbf x^\\top\\mathbf x\\le1$.",
      "After $M$ updates from $\\mathbf w=\\mathbf 0$: $M\\gamma\\le\\mathbf w^\\top\\mathbf w^*\\le\\|\\mathbf w\\|\\le\\sqrt M$, so $M\\le1/\\gamma^2$."], "CS 4780 lecture 3"),
  hint="Each mistake brings your weights closer to the perfect direction but barely makes them longer. Why must the mistakes run out?",
  bd=["<strong>$\\mathbf w^\\top\\mathbf w^*\\ge M\\gamma$ = alignment grows linearly.</strong> Every update adds at least $\\gamma$ along the perfect direction.",
      "<strong>$\\mathbf w^\\top\\mathbf w\\le M$ = length grows slowly.</strong> The cross term is $\\le0$ (it was a mistake) and $\\|\\mathbf x\\|^2\\le1$, so $\\|\\mathbf w\\|\\le\\sqrt M$.",
      "<strong>$M\\gamma\\le\\sqrt M$ = squeeze.</strong> Cauchy–Schwarz ($\\mathbf w^\\top\\mathbf w^*\\le\\|\\mathbf w\\|$) gives $M\\le1/\\gamma^2$."],
  conn="<strong>A bounded number of disappointments.</strong> If a clean line between sweet and sour exists with margin γ, nudging your weights after each wrong call can disappoint you at most 1/γ² times, however many mangoes you see. A basket with a wide gap is learned in a few mistakes.",
  cap="After M updates, wᵀw* ≥ Mγ grows linearly (solid) while ‖w‖ ≤ √M grows like a square root (dashed). Since Mγ ≤ ‖w‖, the lines must cross by M = 1/γ².",
  core=["<strong>Two potentials:</strong> track $\\mathbf w^\\top\\mathbf w^*$ (up by $\\ge\\gamma$) and $\\mathbf w^\\top\\mathbf w$ (up by $\\le1$).",
        "<strong>Independent of $n$ and $d$:</strong> only the margin matters.",
        "<strong>Large margin = fast:</strong> motivates the SVM, which maximises $\\gamma$."],
  math="$$M\\gamma\\le\\mathbf w^\\top\\mathbf w^*\\le\\|\\mathbf w\\|=\\sqrt{\\mathbf w^\\top\\mathbf w}\\le\\sqrt M\\ \\Rightarrow\\ M\\le\\frac1{\\gamma^2}$$",
  trap="The bound needs $\\mathbf w$ initialised at $\\mathbf 0$, $\\|\\mathbf x\\|\\le1$, $\\|\\mathbf w^*\\|=1$. It bounds the number of updates, not the number of passes."),
6: dict(cat="LIMITATION", title="XOR: Where the Perceptron Fails", d=d6, kind="WORKED EXAMPLE",
  stmt=st("XOR is not linearly separable (Minsky & Papert 1969).", [
      "Points $(0,0),(1,1)$ have label $-1$; points $(0,1),(1,0)$ have label $+1$.",
      "Suppose $w_1x_1+w_2x_2+b$ separated them. Then $b\\lt0$, $w_1+w_2+b\\lt0$, $w_2+b\\gt0$, $w_1+b\\gt0$.",
      "Adding the last two: $w_1+w_2+2b\\gt0$, but adding the first two: $w_1+w_2+2b\\lt0$. Contradiction.",
      "So the Perceptron never converges on XOR; it contributed to the first A.I. winter."], "CS 4780 lecture 3"),
  hint="A mango is sweet when it is yellow but firm, or green but soft, and sour otherwise. Can one straight line sort them?",
  bd=["<strong>$(0,1),(1,0)\\mapsto+1$ = exactly one trait.</strong> The sweet mangoes sit on opposite corners.",
      "<strong>Four inequalities = the separating line would need.</strong> Two for each class, from $y(\\mathbf w^\\top\\mathbf x+b)\\gt0$.",
      "<strong>$w_1+w_2+2b$ both $\\gt0$ and $\\lt0$ = impossible.</strong> No linear rule works; the Perceptron loops forever."],
  conn="<strong>A variety with a twist.</strong> Imagine a variety that is sweet only when exactly one of “yellow” and “soft” holds. The sweet mangoes sit in opposite corners of your feature square, and no straight line puts both corners on one side.",
  cap="The XOR pattern: sweet (grey) at opposite corners (0, 1) and (1, 0), sour (white) at (0, 0) and (1, 1). No line separates grey from white, so the Perceptron never stops.",
  core=["<strong>Linear separability is essential</strong> for convergence.",
        "<strong>Fixes:</strong> feature expansion ($x_1x_2$), kernels, trees, or neural networks.",
        "<strong>History:</strong> the 1958 excitement (“digital brains”) turned into the A.I. winter after XOR."],
  math="$$b\\lt0,\\ w_1+w_2+b\\lt0,\\ w_1+b\\gt0,\\ w_2+b\\gt0\\ \\Rightarrow\\ \\text{contradiction}$$",
  trap="Adding the feature $x_1x_2$ makes XOR separable; failure is a property of the features, not of the labels alone."),
}

STORY = {
50301: story("STORY 3 · STEP 1 · A STRAIGHT LINE", "Assume the sweet and sour mangoes can be split by a <b>hyperplane</b>: score with $\\mathbf w$, threshold with $b$.", [(50207, "hyperplanes in high d"), (50106, "an assumption")], [(50302, "checking a prediction")]),
50302: story("STORY 3 · STEP 2 · ONE SIGN CHECK", "With ±1 labels, <b>$y\\mathbf w^\\top\\mathbf x\\gt0$</b> means correct, for either class.", [(50301, "the linear classifier")], [(50303, "fixing mistakes"), (51002, "losses as functions of yw⊤x")]),
50303: story("STORY 3 · STEP 3 · LEARN FROM MISTAKES", "On each mistake add <b>$y\\mathbf x$</b> to $\\mathbf w$; stop after a clean pass.", [(50302, "the mistake test")], [(50304, "the margin"), (51302, "w as a sum of inputs")]),
50304: story("STORY 3 · STEP 4 · THE GAP", "The <b>margin γ</b> measures how clean the split is, after scaling into the unit ball.", [(50303, "the algorithm")], [(50305, "the mistake bound"), (50901, "the SVM maximises it")]),
50305: story("STORY 3 · STEP 5 · MISTAKES RUN OUT", "Alignment grows like $M\\gamma$, length like $\\sqrt M$: at most <b>$1/\\gamma^2$ mistakes</b>.", [(50304, "margin")], [(50306, "when no line exists"), (50902, "maximising the margin")]),
50306: story("STORY 3 · STEP 6 · XOR", "Without a separating line the Perceptron <b>loops forever</b>; XOR is the classic case.", [(50305, "needs separability")], [(50401, "a probabilistic view"), (51301, "feature expansion fixes XOR")]),
}
