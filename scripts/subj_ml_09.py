"""ML topic 09 (lecture note 9): support vector machines. Distance to a hyperplane, margin, hard-margin SVM,
support vectors, soft margin with slack, the hinge-loss form. Mango picture: the widest gap between the sweet and sour piles."""
from ml_lib import *

TOPIC = 9

SW = [(70, 34, True), (100, 30, True), (140, 26, True), (118, 46, True), (170, 40, True), (196, 30, True)]
SO = [(46, 82, False), (80, 98, False), (112, 92, False), (150, 100, False), (90, 70, False), (182, 92, False)]

def bline(off=0, d=None):
    return L(30, 88 + off, 220, 30 + off, 1 if not d else 0.7, d)

def d1():
    x = (150, 40)
    return (plane() + bline() + C(*x, 2.2, "#000") + N(156, 36, "x", 6.5, "start")
            + dash(150, 40, 153.2, 50.4, 0.8) + C(153.2, 50.4, 1.8, "#fff") + N(158, 60, "xₚ", 6.5, "start")
            + N(146, 48, "d", 6.5, "end") + arrow(100, 66.6, 95.4, 51.3, 0.9) + N(92, 50, "w", 6.5, "end")
            + N(120, 134, "‖d‖ = |wᵀx + b| / ‖w‖", 6.8))

def d2():
    return (plane() + mangoes(SW + SO) + bline() + bline(-16, "4 2") + bline(16, "4 2")
            + L(160, 48, 165, 64, 0.6) + N(171, 58, "γ", 7, "start")
            + N(120, 134, "γ(w, b) = min over D of |wᵀx + b| / ‖w‖", 6.5))

def d3():
    return (plane() + mangoes(SW + SO) + bline() + bline(-16, "4 2") + bline(16, "4 2")
            + N(120, 134, "min wᵀw s.t. yᵢ(wᵀxᵢ + b) ≥ 1; dashed: wᵀx + b = ±1", 6.5))

def d4():
    sv = [(118, 46), (90, 70)]
    return (plane() + mangoes(SW + SO) + bline() + bline(-16, "4 2") + bline(16, "4 2")
            + "".join(circ(x, y, 9, "none", 0.8) for x, y in sv)
            + N(120, 134, "circled: support vectors, yᵢ(wᵀxᵢ + b) = 1", 6.5))

def d5():
    return (plane() + mangoes(SW + SO + [(120, 74, True), (150, 54, False)]) + bline() + bline(-16, "4 2") + bline(16, "4 2")
            + L(121, 79, 112, 104, 0.5) + N(100, 111, "ξ > 1: wrong side", 6, "start")
            + L(155, 57, 194, 81, 0.5) + N(196, 85, "0 < ξ < 1", 6, "start")
            + N(120, 134, "min wᵀw + C ∑ ξᵢ, yᵢ(wᵀxᵢ + b) ≥ 1 − ξᵢ, ξᵢ ≥ 0", 6.3))

def d6():
    hinge = lambda x: 112 - max(0, 1 - (x - 70) / 50) * 50
    return (ax(24, 112, 226, 16) + curve(hinge, 30, 220, 80) + L(120, 116, 120, 30, 0.5, "2 2")
            + N(120, 124, "1", 6.3) + N(70, 124, "0", 6.3) + L(70, 110, 70, 114, 0.8)
            + N(222, 124, "yᵢ(wᵀxᵢ + b)", 6.3, "end") + N(60, 40, "max[1 − yᵢ(wᵀxᵢ + b), 0]", 6.3, "start")
            + N(160, 100, "outside the margin: 0", 6.3, "start")
            + N(120, 140, "min wᵀw + C ∑ hinge: ℓ2-regularizer + hinge loss", 6.3))

def d7():
    out = ""
    for k, (C_, off) in enumerate([("C small", 30), ("C large", 14)]):
        x0 = 8 + k * 116
        sx = lambda x: x0 + (x - 24) * 0.5
        sy = lambda y: 20 + (y - 16) * 0.85
        out += R(x0, 18, 108, 92, "#fff", 0.6, 3)
        for x, y, s in SW + SO + [(120, 74, True)]:
            out += mango(sx(x), sy(y), s, 0.6)
        out += L(sx(30), sy(88), sx(220), sy(30), 0.9) + L(sx(30), sy(88 - off), sx(220), sy(30 - off), 0.6, "3 2") + L(sx(30), sy(88 + off), sx(220), sy(30 + off), 0.6, "3 2")
        out += N(x0 + 54, 122, C_, 6.5)
    return out + N(64, 134, "wide margin, some slack", 6.2) + N(180, 134, "strict, narrow margin", 6.2)

CARDS = {
1: dict(cat="GEOMETRY", title="Distance from a Mango to the Hyperplane", d=d1, kind="PROPOSITION",
  stmt=st("Distance to a hyperplane.", [
      "Let $H=\\{\\mathbf x:\\mathbf w^\\top\\mathbf x+b=0\\}$ and $\\mathbf x^P$ the projection of $\\mathbf x$ onto $H$, $\\mathbf d=\\mathbf x-\\mathbf x^P$.",
      "Since $\\mathbf d\\parallel\\mathbf w$, $\\mathbf d=\\alpha\\mathbf w$; and $\\mathbf w^\\top\\mathbf x^P+b=0$ gives $\\alpha=\\frac{\\mathbf w^\\top\\mathbf x+b}{\\mathbf w^\\top\\mathbf w}$.",
      "Hence $\\|\\mathbf d\\|_2=\\sqrt{\\alpha^2\\mathbf w^\\top\\mathbf w}=\\frac{|\\mathbf w^\\top\\mathbf x+b|}{\\|\\mathbf w\\|_2}$."], "CS 4780 lecture 9"),
  hint="How far is a mango from the sweet/sour line, measured straight across?",
  bd=["<strong>$\\mathbf x^P$ = the foot of the perpendicular.</strong> The closest point of the boundary to the mango.",
      "<strong>$\\mathbf d=\\alpha\\mathbf w$ = straight across.</strong> The shortest path is along the normal $\\mathbf w$.",
      "<strong>$|\\mathbf w^\\top\\mathbf x+b|/\\|\\mathbf w\\|$ = the score, normalised.</strong> Dividing by $\\|\\mathbf w\\|$ makes it a true distance."],
  conn="<strong>How sure is the call?</strong> A mango far from the boundary is an obvious sweet or obvious sour; one right next to it is a coin flip. The score divided by the length of the weight vector measures that distance in real feature units.",
  cap="A mango x, its projection xₚ on the boundary and the vector d = x − xₚ parallel to the normal w. Its length is ‖d‖ = |wᵀx + b| / ‖w‖.",
  core=["<strong>Three facts:</strong> $\\mathbf x^P=\\mathbf x-\\mathbf d$, $\\mathbf d=\\alpha\\mathbf w$, $\\mathbf w^\\top\\mathbf x^P+b=0$.",
        "<strong>Solve for $\\alpha$</strong> and take the norm.",
        "<strong>Scale invariant:</strong> $(\\beta\\mathbf w,\\beta b)$ gives the same distance."],
  math="$$\\|\\mathbf d\\|_2=\\frac{|\\mathbf w^\\top\\mathbf x+b|}{\\|\\mathbf w\\|_2}$$",
  trap="$|\\mathbf w^\\top\\mathbf x+b|$ alone is not a distance; it grows if you scale $\\mathbf w$. Divide by $\\|\\mathbf w\\|$."),
2: dict(cat="GEOMETRY", title="The Margin and the Maximum-Margin Question", d=d2, kind="DEFINITION",
  stmt=st("Margin of a hyperplane.", [
      "The margin of $H=(\\mathbf w,b)$ with respect to $D$ is $\\gamma(\\mathbf w,b)=\\min_{\\mathbf x\\in D}\\frac{|\\mathbf w^\\top\\mathbf x+b|}{\\|\\mathbf w\\|_2}$.",
      "It is scale invariant: $\\gamma(\\beta\\mathbf w,\\beta b)=\\gamma(\\mathbf w,b)$ for all $\\beta\\ne0$.",
      "Max-margin classifier: $\\max_{\\mathbf w,b}\\gamma(\\mathbf w,b)$ s.t. $y_i(\\mathbf w^\\top\\mathbf x_i+b)\\ge0\\ \\forall i$.",
      "At the optimum the hyperplane lies in the middle: equally far from the closest point of each class."], "CS 4780 lecture 9"),
  hint="Many lines separate the sweet and sour piles. Which one would you trust most with the next mango?",
  bd=["<strong>$\\min_{\\mathbf x\\in D}$ = the closest mango.</strong> The margin is set by the most borderline mango.",
      "<strong>$\\max\\gamma$ = widest gap.</strong> Push the boundary as far as possible from both piles.",
      "<strong>$y_i(\\mathbf w^\\top\\mathbf x_i+b)\\ge0$ = still separating.</strong> Every mango on its correct side."],
  conn="<strong>The widest path between two piles.</strong> On the table, the sweet mangoes are on one side and the sour on the other. Of all the straight paths between them, take the widest one and walk its centre line: a new mango has the most room for error.",
  cap="The maximum-margin boundary (solid) between the sweet and sour mangoes, with the parallel lines (dashed) touching the closest mango of each class at distance γ.",
  core=["<strong>Perceptron:</strong> finds some separating hyperplane; <strong>SVM:</strong> the one with maximum margin.",
        "<strong>Infinitely many</strong> separating hyperplanes usually exist.",
        "<strong>Large margin</strong> = robustness to small changes of a test point."],
  math="$$\\gamma(\\mathbf w,b)=\\min_{\\mathbf x\\in D}\\frac{|\\mathbf w^\\top\\mathbf x+b|}{\\|\\mathbf w\\|_2},\\qquad \\max_{\\mathbf w,b}\\gamma(\\mathbf w,b)\\ \\text{s.t. }y_i(\\mathbf w^\\top\\mathbf x_i+b)\\ge0$$",
  trap="The margin uses the closest point over both classes; maximising it centres the boundary between the two closest points of different classes."),
3: dict(cat="OPTIMISATION", title="Hard-Margin SVM: min wᵀw s.t. yᵢ(wᵀxᵢ + b) ≥ 1", d=d3, kind="THEOREM",
  stmt=st("Hard-margin SVM.", [
      "Fix the scale so that $\\min_{\\mathbf x\\in D}|\\mathbf w^\\top\\mathbf x+b|=1$; then $\\gamma=1/\\|\\mathbf w\\|$, and maximising $\\gamma$ means minimising $\\mathbf w^\\top\\mathbf w$.",
      "For the optimal solution the constraints are equivalent to the simpler ones:",
      "> $\\min_{\\mathbf w,b}\\mathbf w^\\top\\mathbf w$ s.t. $\\forall i:\\ y_i(\\mathbf w^\\top\\mathbf x_i+b)\\ge1$.",
      "This is a quadratic program (quadratic objective, linear constraints)",
      "> with a unique solution whenever a separating hyperplane exists."], "CS 4780 lecture 9"),
  hint="Instead of maximising the gap directly, what is the simplest weight vector that still keeps every mango a full unit away?",
  bd=["<strong>$\\min|\\mathbf w^\\top\\mathbf x+b|=1$ = fixing the scale.</strong> Allowed because the hyperplane is scale invariant.",
      "<strong>$\\mathbf w^\\top\\mathbf w$ = inverse margin squared.</strong> Smaller weights, wider margin.",
      "<strong>$y_i(\\mathbf w^\\top\\mathbf x_i+b)\\ge1$ = every mango clears the margin.</strong> On the correct side, at least one unit of score away."],
  conn="<strong>Gentlest rule with a safety gap.</strong> Ask for the weights with the smallest size such that every tasted mango scores at least +1 if sweet and at most −1 if sour. Small weights mean the score changes slowly, which is the same as a wide gap.",
  cap="Constraints yᵢ(wᵀxᵢ + b) ≥ 1 keep sweet mangoes above the dashed line wᵀx + b = +1 and sour ones below wᵀx + b = −1. Minimising wᵀw makes the strip between them as wide as possible.",
  core=["<strong>Scale trick</strong> turns max-min into a clean QP.",
        "<strong>Equivalence:</strong> at the optimum some constraint is tight, so “$\\ge1$” implies “$\\min=1$”.",
        "<strong>Solvers:</strong> any QP solver; unique optimum if separable."],
  math="$$\\min_{\\mathbf w,b}\\ \\mathbf w^\\top\\mathbf w\\quad\\text{s.t.}\\quad y_i(\\mathbf w^\\top\\mathbf x_i+b)\\ge1\\ \\ \\forall i$$",
  trap="The margin is $1/\\|\\mathbf w\\|$ (the gap between the dashed lines is $2/\\|\\mathbf w\\|$). If the data is not separable, this problem has no solution."),
4: dict(cat="STRUCTURE", title="Support Vectors", d=d4, kind="PROPOSITION",
  stmt=st("Support vectors.", [
      "At the optimal $(\\mathbf w,b)$ some training points satisfy $y_i(\\mathbf w^\\top\\mathbf x_i+b)=1$:",
      "> if all constraints were strict, $\\mathbf w,b$ could be scaled down to a lower objective.",
      "These points are the support vectors; they alone determine the hyperplane.",
      "Moving a support vector changes the solution; moving another point slightly does not."], "CS 4780 lecture 9"),
  hint="Which few mangoes actually decide where the boundary goes?",
  bd=["<strong>$y_i(\\mathbf w^\\top\\mathbf x_i+b)=1$ = on the margin.</strong> These constraints are tight.",
      "<strong>Some must be tight = a scaling argument.</strong> Otherwise shrinking $\\mathbf w$ would still be feasible and better.",
      "<strong>Only they matter.</strong> The others could be removed without changing the boundary."],
  conn="<strong>The borderline mangoes decide.</strong> The obviously sweet and obviously sour mangoes far from the gap do not affect where it runs. Only the few borderline ones touching the edges of the gap, the support vectors, hold it in place.",
  cap="The circled mangoes lie on the dashed margin lines, yᵢ(wᵀxᵢ + b) = 1: they are the support vectors and determine the boundary. Moving any other mango a little changes nothing.",
  core=["<strong>Sparse solution:</strong> typically few support vectors.",
        "<strong>Dual view:</strong> only support vectors get nonzero dual variables $\\alpha_i$ (kernel SVM).",
        "<strong>Robustness:</strong> points far from the margin are irrelevant."],
  math="$$\\text{support vectors: }\\{\\mathbf x_i:\\ y_i(\\mathbf w^\\top\\mathbf x_i+b)=1\\}$$",
  trap="A non-support vector moved enough to cross the margin becomes a support vector and does change the solution; “irrelevant” holds only for small moves."),
5: dict(cat="OPTIMISATION", title="Soft-Margin SVM: Slack Variables", d=d5, kind="DEFINITION",
  stmt=st("Soft-margin SVM.", [
      "When no separating hyperplane exists, allow violations with slack variables $\\xi_i$:",
      "> $\\min_{\\mathbf w,b}\\mathbf w^\\top\\mathbf w+C\\sum_{i=1}^n\\xi_i$",
      "> s.t. $\\forall i:\\ y_i(\\mathbf w^\\top\\mathbf x_i+b)\\ge1-\\xi_i$, $\\xi_i\\ge0$.",
      "$\\xi_i$ lets $\\mathbf x_i$ sit inside the margin ($0\\lt\\xi_i\\le1$) or on the wrong side ($\\xi_i\\gt1$), at a cost $C\\xi_i$.",
      "Large $C$: strict, few violations; small $C$: loose, simpler (smaller $\\|\\mathbf w\\|$) solutions."], "CS 4780 lecture 9"),
  hint="One sweet mango sits deep in the sour pile. Should it be allowed to wreck the boundary?",
  bd=["<strong>$\\xi_i$ = how far mango $i$ breaks the rule.</strong> 0 if it clears the margin, more the further it intrudes.",
      "<strong>$C\\sum\\xi_i$ = the price of exceptions.</strong> Each unit of slack costs $C$.",
      "<strong>$C$ = strictness.</strong> Large $C$ fights every exception; small $C$ sacrifices a few for a wider gap."],
  conn="<strong>Allowing a few odd mangoes.</strong> Real baskets have a sour mango that looks perfectly sweet. Rather than bending the whole boundary around it, you let it break the rule and pay a fine proportional to how badly it does.",
  cap="Two mangoes violate the margin: one inside it (0 < ξ < 1) and one on the wrong side (ξ > 1). The soft-margin SVM trades wᵀw against the total slack C∑ξᵢ.",
  core=["<strong>Feasible always:</strong> large enough $\\xi_i$ satisfy every constraint.",
        "<strong>$C\\to\\infty$:</strong> recovers the hard margin (if separable).",
        "<strong>$C$ is a hyperparameter:</strong> chosen by validation."],
  math="$$\\min_{\\mathbf w,b,\\boldsymbol\\xi}\\ \\mathbf w^\\top\\mathbf w+C\\sum_i\\xi_i\\quad\\text{s.t. }y_i(\\mathbf w^\\top\\mathbf x_i+b)\\ge1-\\xi_i,\\ \\xi_i\\ge0$$",
  trap="$C$ multiplies the slack, not the regularizer: a large $C$ means weak regularization (the opposite of $\\lambda$)."),
6: dict(cat="OPTIMISATION", title="Unconstrained SVM: ℓ2-Regularizer + Hinge Loss", d=d6, kind="THEOREM",
  stmt=st("Hinge-loss form of the SVM.", [
      "At the optimum each slack is as small as possible:",
      "> $\\xi_i=1-y_i(\\mathbf w^\\top\\mathbf x_i+b)$ if $y_i(\\mathbf w^\\top\\mathbf x_i+b)\\lt1$, else $0$; i.e. $\\xi_i=\\max(1-y_i(\\mathbf w^\\top\\mathbf x_i+b),0)$.",
      "Substituting gives the unconstrained problem",
      "> $\\min_{\\mathbf w,b}\\underbrace{\\mathbf w^\\top\\mathbf w}_{\\ell_2\\text{-regularizer}}+C\\sum_{i=1}^n\\underbrace{\\max[1-y_i(\\mathbf w^\\top\\mathbf x_i+b),0]}_{\\text{hinge loss}}$,",
      "which can be minimised like logistic regression (e.g. (sub)gradient descent)."], "CS 4780 lecture 9"),
  hint="If the slack is always as small as allowed, can you write it as a formula and drop the constraints?",
  bd=["<strong>$\\max[1-y_i(\\cdot),0]$ = the hinge loss.</strong> Zero beyond the margin, linear inside it.",
      "<strong>$\\mathbf w^\\top\\mathbf w$ = the regularizer.</strong> Keeps the rule simple and the margin wide.",
      "<strong>Same shape as logistic regression.</strong> Only the loss differs: hinge vs log-loss."],
  conn="<strong>A fine only for borderline mangoes.</strong> A confidently correct mango costs nothing; one inside the safety gap or on the wrong side costs in proportion to how far it intrudes. Add a penalty on complicated weights and you have the SVM as one unconstrained objective.",
  cap="The hinge loss max[1 − yᵢ(wᵀxᵢ + b), 0] against the margin yᵢ(wᵀxᵢ + b): zero beyond 1, rising linearly below. The SVM minimises wᵀw + C∑hinge.",
  core=["<strong>ERM form:</strong> loss + regularizer, the template of the next lecture.",
        "<strong>Hinge vs log-loss:</strong> hinge is exactly zero for confident points (sparse support vectors).",
        "<strong>Not differentiable at 1:</strong> use subgradients."],
  math="$$\\min_{\\mathbf w,b}\\ \\mathbf w^\\top\\mathbf w+C\\sum_{i=1}^n\\max\\big[1-y_i(\\mathbf w^\\top\\mathbf x_i+b),\\,0\\big]$$",
  trap="The hinge is zero only for $y_i(\\mathbf w^\\top\\mathbf x_i+b)\\ge1$, not $\\ge0$: correctly classified points inside the margin still cost."),
7: dict(cat="WORKED EXAMPLE", title="The Effect of C", d=d7, kind="WORKED EXAMPLE",
  stmt=st("Varying $C$ on the same data.", [
      "Training soft-margin SVMs with $C=0.01,0.1,1,10,100$ on the same data:",
      "> small $C$: wide margin, several points inside it or misclassified, small $\\|\\mathbf w\\|$;",
      "> large $C$: narrow margin, few violations, the boundary bends toward outliers.",
      "$C$ trades training error against simplicity; it is chosen by validation."], "CS 4780 lecture 9"),
  hint="With a lenient or a strict fine for exceptions, how does the gap between the piles change?",
  bd=["<strong>small $C$ = cheap exceptions.</strong> The SVM sacrifices a few mangoes for a wide, simple margin.",
      "<strong>large $C$ = expensive exceptions.</strong> It squeezes the margin to classify nearly every mango correctly.",
      "<strong>choose $C$ by validation.</strong> Neither extreme is best in general."],
  conn="<strong>A lenient or a strict seller.</strong> A lenient seller accepts that one odd sour-looking sweet mango breaks the rule and keeps a wide safety gap; a strict one contorts the boundary to fit every mango and ends up with a thin, nervous gap.",
  cap="The same mangoes with a small C (wide margin, one mango allowed inside) and a large C (narrow margin, strict). The dashed lines mark the margin on each side.",
  core=["<strong>Bias–variance:</strong> small $C$ = more bias, large $C$ = more variance.",
        "<strong>Relation to λ:</strong> $C$ behaves like $1/\\lambda$.",
        "<strong>Model selection:</strong> pick $C$ on a validation set or by cross-validation."],
  math="$$C\\downarrow\\ \\Rightarrow\\ \\|\\mathbf w\\|\\downarrow,\\ \\text{margin}\\uparrow;\\qquad C\\uparrow\\ \\Rightarrow\\ \\sum\\xi_i\\downarrow,\\ \\text{margin}\\downarrow$$",
  trap="A larger $C$ is not “more regularization”; it is less. Low training error from a large $C$ can mean overfitting."),
}

STORY = {
50901: story("STORY 9 · STEP 1 · HOW FAR", "Back to classification: the <b>distance to the boundary</b> is the score divided by ‖w‖.", [(50805, "regression done"), (50207, "points near hyperplanes")], [(50902, "the closest mango sets the margin")]),
50902: story("STORY 9 · STEP 2 · WIDEST GAP", "Of all separating lines, the SVM takes the one with the <b>largest margin</b>.", [(50901, "distance"), (50304, "the Perceptron's margin")], [(50903, "as a quadratic program")]),
50903: story("STORY 9 · STEP 3 · THE QP", "Fixing the scale turns it into <b>min wᵀw s.t. yᵢ(wᵀxᵢ + b) ≥ 1</b>.", [(50902, "max margin")], [(50904, "who is tight"), (50905, "when no line exists")]),
50904: story("STORY 9 · STEP 4 · SUPPORT VECTORS", "Only the <b>mangoes on the margin</b> decide the boundary.", [(50903, "the hard-margin SVM")], [(51307, "support vectors in the dual")]),
50905: story("STORY 9 · STEP 5 · SLACK", "Allow exceptions with <b>slack ξᵢ</b>, priced by C.", [(50903, "hard margin")], [(50906, "slack as hinge loss"), (50907, "the effect of C")]),
50906: story("STORY 9 · STEP 6 · HINGE", "The slack is a <b>hinge loss</b>: SVM = ℓ2 regularizer + hinge, like regularized LR.", [(50905, "slack"), (50603, "MAP logistic regression")], [(51001, "ERM: any loss + regularizer")]),
50907: story("STORY 9 · STEP 7 · TUNING C", "Small C: wide, forgiving margin; large C: <b>strict and narrow</b>.", [(50905, "the role of C")], [(51101, "bias and variance"), (51201, "choosing C by validation")]),
}
