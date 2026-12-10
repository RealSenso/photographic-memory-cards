"""PRNN topic 14: neural networks, the perceptron, MLPs, universal approximation and backpropagation (Week 8, Lecture 16).
Mango stall: the sorter becomes a layered network; colour and firmness go in, a grade comes out, and training it means
a forward pass through the layers and a backward pass of errors."""
import math
from prnn_lib import *

T14 = 14
CARDS = []
def card(k, **kw): CARDS.append(make(T14, k, **kw))


def edge(a, b, w=0.4, d=None, r=6):
    """a line between two node centres, trimmed by the node radius"""
    (x1, y1), (x2, y2) = a, b
    dx, dy = x2 - x1, y2 - y1
    n = math.hypot(dx, dy)
    return L(x1 + dx * r / n, y1 + dy * r / n, x2 - dx * r / n, y2 - dy * r / n, w, d)


def back(a, b, w=0.8, r=6):
    """a dashed arrow from node a back to node b"""
    (x1, y1), (x2, y2) = a, b
    dx, dy = x2 - x1, y2 - y1
    n = math.hypot(dx, dy)
    return A(x1 + dx * r / n, y1 + dy * r / n, x2 - dx * (r + 2) / n, y2 - dy * (r + 2) / n, w, "3 2")


# ---------- 14.01 perceptron ----------
IN = [(22, 28, "1"), (22, 52, "x₁"), (22, 76, "x₂")]
SG = (78, 52)
RIPE_PC = [(200, 80), (215, 65), (190, 90), (220, 86), (225, 45)]
RAW_PC = [(160, 30), (175, 22), (165, 55), (185, 40), (154, 62)]
MX, MY = 186, 66                      # the ripe mango the old rule gets wrong
card(1, cat="CLASSIFIER", title="The Perceptron: sign(wᵀx) and Its Mistake-Driven Update",
     parts=["".join(node(x, y, 6, "#ffffff", s, 6.2) for x, y, s in IN),
            N(22, 42, "bias", 5.4), N(22, 66, "colour", 5.4), N(22, 90, "firmness", 5.4),
            "".join(edge((x, y), SG, 0.8, r=6) for x, y, s in IN),
            node(SG[0], SG[1], 8, G2, "Σ", 7),
            I(47, 34, "w₀", 6.4), I(49, 48, "w₁", 6.4), I(47, 73, "w₂", 6.4),
            N(78, 70, "wᵀx", 6.2),
            A(86, 52, 95, 52, 0.8), box(96, 44, 26, 16, "sign", 6.4), A(122, 52, 136, 52, 0.8), I(129, 46, "ŷ", 6.8),
            N(72, 103, "x = (1, colour, firmness),  w = (w₀, w₁, w₂)", 6.0),
            R(146, 12, 88, 86, "none", 0.5, 3),
            L(172, 98, 222, 14, 0.8, "4 2"), L(150, 80, 230, 30, 1.1),
            "".join(m(x, y, True, 2.7) for x, y in RIPE_PC), "".join(m(x, y, False, 2.7) for x, y in RAW_PC),
            m(MX, MY, True, 2.7), C(MX, MY, 6, "none", 0.7),
            N(208, 58, "yᵢwᵀxᵢ ≤ 0", 5.8, "start"),
            N(190, 107, "dashed: before, solid: after", 6.0),
            N(120, 126, "h(x) = sign(wᵀx);  on a mistake (yᵢwᵀxᵢ ≤ 0):  w ← w + yᵢxᵢ", 6.4),
            N(120, 139, "separable with margin γ, ‖xᵢ‖ ≤ R  ⇒  at most (R/γ)² updates", 6.4)],
     cap="Left: one neuron weighs bias, colour and firmness with w₀, w₁, w₂, sums them to wᵀx and takes the sign. Right: "
         "the circled ripe mango is on the wrong side of the old line (dashed); adding yᵢxᵢ to w turns the line (solid).",
     core=[r"<strong>Model:</strong> $h(x)=\mathrm{sign}(w^\top x)$ with $x$ augmented by a constant 1 (bias); labels $y\in\{-1,+1\}$.",
           r"<strong>Learning:</strong> sweep the data; whenever $y_iw^\top x_i\le0$ (a mistake) set $w\leftarrow w+y_ix_i$, which raises $y_iw^\top x_i$ by $\|x_i\|^2$.",
           r"<strong>Convergence:</strong> if the data are linearly separable, the algorithm stops after finitely many updates, at most $(R/\gamma)^2$."],
     math_=r"$$h(x)=\mathrm{sign}\big(w^\top x\big),\qquad y_iw^\top x_i\le0\ \Rightarrow\ w\leftarrow w+y_ix_i,\qquad \#\text{updates}\le\Big(\frac R\gamma\Big)^2$$",
     conn="<strong>A sorter that learns from its mistakes.</strong> One rule weighs colour and firmness and calls ripe or raw. "
          "Each time it calls a ripe mango raw, nudge the weights towards that mango; each wrong 'ripe', nudge them away. "
          "If some straight line can sort the tray, the nudging stops.",
     trap="Expecting convergence on non-separable data: the perceptron then cycles forever; it also stops at any "
          "separating line, not the max-margin one the SVM picks.",
     kind="THEOREM",
     statement=stmt("Perceptron convergence.",
                    ["Let $y_i\\in\\{-1,+1\\}$, $\\|x_i\\|\\le R$, and suppose some $w^*$, $\\|w^*\\|=1$, has $y_iw^{*\\top}x_i\\ge\\gamma\\gt0$ for all $i$.",
                     "Start from $w=0$; on each mistake $y_iw^\\top x_i\\le0$ update $w\\leftarrow w+y_ix_i$.",
                     "Then the perceptron makes at most $(R/\\gamma)^2$ updates,",
                     ("i.e. it converges in finitely many steps to a separating $w$.", 1)],
                    "Week 8, Lecture 16"),
     hint="The rule called a ripe mango raw. Which way do you push the weights, and when does the pushing stop?",
     bd=[r"<strong>$\mathrm{sign}(w^\top x)$ = one neuron.</strong> A weighted sum of colour and firmness, then a hard threshold.",
         r"<strong>$w\leftarrow w+y_ix_i$ = the update.</strong> Only on mistakes; it moves $w$ towards the right answer for mango $i$.",
         r"<strong>$(R/\gamma)^2$ = mistake bound.</strong> Small margin $\gamma$ or spread-out data $R$ means more updates."])

# ---------- 14.02 MLP ----------
CX = [26, 82, 138, 194]
CY = [[47, 63], [31, 47, 63, 79], [39, 55, 71], [39, 55, 71]]
net = ""
for c in range(3):
    for y1 in CY[c]:
        for y2 in CY[c + 1]:
            net += edge((CX[c], y1), (CX[c + 1], y2), 0.35, r=4.5)
for c in range(4):
    for y in CY[c]:
        net += node(CX[c], y, 4.5, G2 if c in (1, 2) else "#ffffff")
card(2, cat="MODEL", title="The Multilayer Perceptron h(x) = W₃ᵀσ(W₂ᵀσ(W₁ᵀx))",
     parts=[net,
            N(26, 38, "colour", 5.8), N(26, 76, "firmness", 5.8),
            N(202, 41, "raw", 6.0, "start"), N(202, 57, "ripe", 6.0, "start"), N(202, 73, "overripe", 6.0, "start"),
            N(54, 16, "W₁: d × L₁", 6.2), N(110, 16, "W₂: L₁ × L₂", 6.2), N(166, 16, "W₃: L₂ × k", 6.2),
            N(26, 94, "x ∈ ℝᵈ", 6.2), N(82, 94, "σ(W₁ᵀx)", 6.2), N(138, 94, "σ(W₂ᵀ ·)", 6.2), N(194, 94, "W₃ᵀ ·", 6.2),
            N(26, 106, "d = 2", 6.0), N(82, 106, "L₁ = 4", 6.0), N(138, 106, "L₂ = 3", 6.0), N(194, 106, "k = 3", 6.0),
            N(120, 126, "h(x) = W₃ᵀ σ(W₂ᵀ σ(W₁ᵀ x)),  σ applied elementwise", 6.6),
            N(120, 139, "θ = [W₁, W₂, W₃]: linear map, squash, linear map, squash, linear map", 6.2)],
     cap="The sorter as a layered network: colour and firmness (d = 2) feed 4 hidden units, then 3, then one score per "
         "grade (k = 3). Each gap is a weight matrix; the shaded hidden units apply σ.",
     core=[r"<strong>Composition:</strong> an NN is a composite function alternating linear maps and elementwise nonlinearities, e.g. $h_\theta(x)=\sigma(w_2^\top\sigma(w_1^\top x))$.",
           r"<strong>MLP:</strong> $x\in\mathbb R^d$, $y\in\mathbb R^k$: $h(x)=W_3^\top\sigma(W_2^\top\sigma(W_1^\top x))$ with $W_1\in\mathbb R^{d\times L_1}$, $W_2\in\mathbb R^{L_1\times L_2}$, $W_3\in\mathbb R^{L_2\times k}$.",
           r"<strong>Nonlinearity:</strong> e.g. the sigmoid $\sigma(t)=\frac1{1+e^{-t}}$; parameters $\theta=[W_1,W_2,W_3]$."],
     math_=r"$$h_\theta(x)=W_3^\top\,\sigma\Big(W_2^\top\,\sigma\big(W_1^\top x\big)\Big),\qquad W_1\in\mathbb R^{d\times L_1},\ W_2\in\mathbb R^{L_1\times L_2},\ W_3\in\mathbb R^{L_2\times k}$$",
     conn="<strong>A sorting line with stations.</strong> The first station turns colour and firmness into four rough "
          "impressions, the next combines those into three, and the last gives one score each for raw, ripe and "
          "overripe. Every station mixes linearly, then squashes.",
     trap="Dropping $\\sigma$: without the nonlinearity, $W_3^\\top W_2^\\top W_1^\\top x$ is a single linear map and the "
          "depth buys nothing. Watch the shapes: with $W_1^\\top x$ the inner dimension of $W_1$ is $d$ (the notes "
          "write the transpose and use $W_1x$).",
     kind="DEFINITION",
     statement=stmt("Multilayer perceptron.",
                    ["Let $x\\in\\mathbb R^d$, $y\\in\\mathbb R^k$, and $\\sigma$ an elementwise nonlinearity.",
                     "A two-hidden-layer MLP with widths $L_1,L_2$ is",
                     ("$h_\\theta(x)=W_3^\\top\\sigma\\big(W_2^\\top\\sigma(W_1^\\top x)\\big)$,", 1),
                     "$W_1\\in\\mathbb R^{d\\times L_1}$, $W_2\\in\\mathbb R^{L_1\\times L_2}$, $W_3\\in\\mathbb R^{L_2\\times k}$, $\\theta=[W_1,W_2,W_3]$."],
                    "Week 8, Lecture 16"),
     hint="Colour and firmness go in, one score per grade comes out. What happens at each layer, and what shape is each weight matrix?",
     bd=[r"<strong>$W_1^\top x$ = first station.</strong> $L_1$ weighted sums of colour and firmness.",
         r"<strong>$\sigma(\cdot)$ = squash.</strong> Applied to each entry; makes the whole map nonlinear.",
         r"<strong>$W_3^\top(\cdot)\in\mathbb R^k$ = output.</strong> One score per grade, from the last hidden layer."])

# ---------- 14.03 universal approximation ----------
X0, X1 = 30, 222
sg = lambda t: 1 / (1 + math.exp(-t))
fT = lambda x: 82 - 40 * sg((x - 80) / 14) - 30 * math.exp(-((x - 165) / 22) ** 2)
NS = 12
cs = [X0 + i * (X1 - X0) / NS for i in range(NS + 1)]
hA = lambda x: fT(X0) + sum((fT(cs[i + 1]) - fT(cs[i])) * sg((x - (cs[i] + cs[i + 1]) / 2) / 2.8) for i in range(NS))
EPS = 7
k3 = (cs[5] + cs[6]) / 2
card(3, cat="THEOREM", title="Universal Approximation: One Hidden Layer Is Enough",
     parts=[axes(16, 104, 232, 10, None, "f(x)"),
            curve(lambda x: fT(x) - EPS, X0, X1, 0.6, "3 2"), curve(lambda x: fT(x) + EPS, X0, X1, 0.6, "3 2"),
            curve(fT, X0, X1, 1.1), curve(hA, X0, X1, 0.8, n=200),
            tick(X0, 104, "a"), tick(X1, 104, "b"),
            N(126, 114, "colour x ∈ X = [a, b], compact", 6.0),
            L(142, 80, 154, 80, 1.1), N(158, 82.5, "f: target", 6.2, "start"),
            L(142, 90, 154, 90, 0.8), N(158, 92.5, "h: the network", 6.2, "start"),
            A(212, fT(212), 212, fT(212) + EPS, 0.6), N(216, fT(212) + 6, "ε", 6.6, "start"),
            L(k3, hA(k3) + 3, 140, 97, 0.5, "1.5 1.5"), N(142, 102, "one step: w₂ᵢσ(w₁ᵢᵀx + bᵢ)", 6.0, "start"),
            R(24, 14, 46, 32, "none", 0.5, 2), L(26, 20, 68, 20, 0.4, "1 2"), L(26, 41, 68, 41, 0.4, "1 2"),
            curve(lambda x: 41 - 21 * sg((x - 47) / 4), 26, 68, 0.9), N(28, 33, "σ", 6.4, "start"),
            N(74, 23, "1", 5.8, "start"), N(74, 44, "0", 5.8, "start"),
            N(120, 126, "h(x) = Σᵢ₌₁ᴺ w₂ᵢ σ(w₁ᵢᵀx + bᵢ): one hidden layer, N neurons", 6.4),
            N(120, 139, "∀ f ∈ C(X), ε > 0 ∃ N, w:  sup over X of |h(x) − f(x)| < ε", 6.4)],
     cap="A target f (solid) on the compact interval X, with a tube of width ε around it (dashed). Twelve steep sigmoid "
         "steps w₂ᵢσ(w₁ᵢx + bᵢ) add up to h, which stays inside the tube. The inset is σ: bounded, from 0 to 1.",
     core=[r"<strong>Setting:</strong> $X\subset\mathbb R^d$ compact, $C(X)$ the continuous $f:X\to\mathbb R$; $\sigma$ bounded, continuous, $\sigma(t)\to1$ as $t\to\infty$, $\to0$ as $t\to-\infty$.",
           r"<strong>Claim:</strong> for every $f\in C(X)$ and $\varepsilon\gt0$ there is a one-hidden-layer MLP $h(x)=\sum_{i=1}^Nw_{2i}\sigma(w_{1i}^\top x+b_i)$ with $\sup_{x\in X}|h(x)-f(x)|\lt\varepsilon$.",
           r"<strong>Shallow vs deep:</strong> the theorem uses width $N$; in practice deep, narrow networks are used instead."],
     math_=r"$$\forall f\in C(X),\ \varepsilon\gt0\ \ \exists N,\,w:\quad h(x)=\sum_{i=1}^{N}w_{2i}\,\sigma\big(w_{1i}^\top x+b_i\big),\quad \sup_{x\in X}\big|h(x)-f(x)\big|\lt\varepsilon$$",
     conn="<strong>Enough little steps make any curve.</strong> However the true sweetness rises and dips with colour, "
          "a row of sharp sigmoid steps, each placed and sized by one hidden neuron, can trace it as closely as you like "
          "over the colours the stall ever sees.",
     trap="Reading it as a learning guarantee: it only says such weights exist. $N$ may be huge, and it says nothing "
          "about finding them by gradient descent or about generalising from a finite crate. It also needs $X$ compact.",
     kind="THEOREM",
     statement=stmt("Universal approximation theorem.",
                    ["Let $X\\subset\\mathbb R^d$ be compact and $C(X)$ the space of continuous $f:X\\to\\mathbb R$.",
                     "Let $\\sigma:\\mathbb R\\to\\mathbb R$ be bounded and continuous with $\\sigma(t)\\to1$ as $t\\to\\infty$ and $\\sigma(t)\\to0$ as $t\\to-\\infty$.",
                     "Then for every $f\\in C(X)$ and $\\varepsilon\\gt0$ there exist $N$, $w_1\\in\\mathbb R^{N\\times d}$, $w_2\\in\\mathbb R^N$, $b\\in\\mathbb R^N$ with",
                     ("$\\sup_{x\\in X}\\big|\\sum_{i=1}^Nw_{2i}\\sigma(w_{1i}^\\top x+b_i)-f(x)\\big|\\lt\\varepsilon$.", 1)],
                    "Week 8, Lecture 16"),
     hint="How would you build a wiggly curve out of nothing but shifted, scaled sigmoid steps?",
     bd=[r"<strong>$w_{2i}\sigma(w_{1i}^\top x+b_i)$ = one hidden neuron.</strong> A step placed by $b_i$, sharpened by $w_{1i}$, sized by $w_{2i}$.",
         r"<strong>$\sup_{x\in X}|h-f|\lt\varepsilon$ = uniform closeness.</strong> Within $\varepsilon$ at every colour in $X$, not just on average.",
         r"<strong>$N$ = width.</strong> Grows as $\varepsilon$ shrinks; one layer, but possibly very wide."])

# ---------- 14.04 backprop notation ----------
LA = [(40, 31), (40, 55), (40, 79)]
LB = [(120, 40), (120, 64), (120, 88)]
LC = [(200, 50), (200, 78)]
J, K, Ii = LB[0], LA[1], LC[0]
card(4, cat="NOTATION", title="Backpropagation Notation: zˡⱼ, aˡⱼ and the Error δˡⱼ",
     parts=["".join(edge(p, J, 1.1 if p == K else 0.5) for p in LA),
            "".join(edge(J, q, 0.5) for q in LC),
            "".join(node(x, y, 6, "#ffffff") for x, y in LA + LB + LC if (x, y) not in (J, K, Ii)),
            node(*K, 6, G3, "k", 6.4), node(*J, 6, G3, "j", 6.4), node(*Ii, 6, G3, "i", 6.4),
            N(30, 58, "aˡ⁻¹ₖ", 6.4, "end"),
            N(80, 44, "wˡⱼₖ", 6.4),
            N(120, 20, "zˡⱼ → σ → aˡⱼ", 6.4),
            N(106, 31, "+ bˡⱼ", 6.2, "end"),
            L(198, 26, 127, 38, 0.5, "1.5 1.5"), N(236, 22, "δˡⱼ = ∂R̂/∂zˡⱼ", 6.4, "end"),
            N(40, 104, "layer l − 1 (k)", 6.2), N(120, 104, "layer l (j)", 6.2), N(200, 104, "layer l + 1 (i)", 6.2),
            N(120, 124, "zˡⱼ = Σₖ wˡⱼₖ aˡ⁻¹ₖ + bˡⱼ,    aˡⱼ = σ(zˡⱼ)", 6.6),
            N(120, 138, "δˡⱼ = ∂R̂ / ∂zˡⱼ: how much the risk moves with neuron j's input", 6.2)],
     cap="Three layers of the sorter's network, with only the edges touching neuron j drawn. Neuron j sums the activations "
         "aˡ⁻¹ₖ of the layer below with weights wˡⱼₖ, adds bˡⱼ to get zˡⱼ, and squashes it to aˡⱼ. Its error δˡⱼ is the risk's "
         "sensitivity to zˡⱼ.",
     core=[r"<strong>Indices:</strong> $l$ the current layer; $j$ a neuron in layer $l$, $k$ in layer $l-1$, $i$ in layer $l+1$; $w^l_{jk}$ connects $k$ to $j$, $b^l_j$ is $j$'s bias.",
           r"<strong>Forward quantities:</strong> pre-activation $z^l_j=\sum_kw^l_{jk}a^{l-1}_k+b^l_j$, activation $a^l_j=\sigma(z^l_j)$; the output is $h_\theta(x)_j=a^L_j$.",
           r"<strong>Error:</strong> with $\hat R$ the empirical risk, define $\delta^l_j=\partial\hat R/\partial z^l_j$; we want $\partial\hat R/\partial w^l_{jk}$ for gradient descent."],
     math_=r"$$z^l_j=\sum_kw^l_{jk}\,a^{l-1}_k+b^l_j,\qquad a^l_j=\sigma\big(z^l_j\big),\qquad \delta^l_j=\frac{\partial\hat R}{\partial z^l_j}$$",
     conn="<strong>Name every station on the line.</strong> For one worker j in station l: what it hears from the workers "
          "before it (aˡ⁻¹ₖ, weighted by wˡⱼₖ), the total it forms (zˡⱼ), what it passes on (aˡⱼ), and how much the final "
          "sorting error would change if its total shifted (δˡⱼ).",
     trap="Reversing the weight index: $w^l_{jk}$ goes <b>into</b> neuron $j$ of layer $l$ <b>from</b> neuron $k$ of layer "
          "$l-1$. And $\\delta^l_j$ is the derivative with respect to $z^l_j$, not $a^l_j$.",
     kind="DEFINITION",
     statement=stmt("Backpropagation notation.",
                    ["Layer $l$, neuron $j$; $w^l_{jk}$ is the weight from neuron $k$ in layer $l-1$ to neuron $j$ in layer $l$; $b^l_j$ its bias.",
                     "Pre-activation $z^l_j=\\sum_kw^l_{jk}a^{l-1}_k+b^l_j$; activation $a^l_j=\\sigma(z^l_j)$; output $h_\\theta(x)_j=a^L_j$.",
                     "With $\\hat R$ the empirical risk, the error of neuron $j$ in layer $l$ is",
                     ("$\\delta^l_j=\\partial\\hat R/\\partial z^l_j$.", 1)],
                    "Week 8, Lecture 16"),
     hint="Pick one neuron j in layer l. What does it receive, what does it compute, what does it output, and what is its error?",
     bd=[r"<strong>$z^l_j$ = the weighted total.</strong> Before the squash; the bias $b^l_j$ is added here.",
         r"<strong>$a^l_j=\sigma(z^l_j)$ = what j passes on.</strong> Input to every neuron of layer $l+1$.",
         r"<strong>$\delta^l_j$ = j's error.</strong> Sensitivity of the risk to $z^l_j$; the quantity that is propagated back."])

# ---------- 14.05 backprop equations ----------
PK = (24, 60)
PL = [(84, 32), (84, 60), (84, 88)]
PM = [(150, 36), (150, 60), (150, 84)]
PO = (212, 60)
PJ = PL[1]
card(5, cat="ALGORITHM", title="The Backpropagation Equations",
     parts=[edge(PK, PJ, 1.0),
            "".join(back(q, PJ) for q in PM), "".join(back(PO, q) for q in PM),
            "".join(node(x, y, 6, "#ffffff") for x, y in (PL[0], PL[2])),
            node(*PK, 6, G3, "k", 6.4), node(*PJ, 6, G3, "j", 6.4),
            "".join(node(x, y, 6, G2, "i", 6.2) for x, y in PM), node(*PO, 6, G2),
            N(222, 63, "R̂", 7, "start"),
            A(222, 16, 30, 16, 0.8), N(126, 11, "backward: errors flow from layer L down", 6.2),
            N(150, 25, "δˡ⁺¹ᵢ", 6.4), N(212, 50, "δᴸ", 6.4),
            N(112, 42, "wˡ⁺¹ᵢⱼ", 6.4), N(84, 50, "δˡⱼ", 6.4), N(84, 75, "σ′(zˡⱼ)", 6.2),
            N(54, 55, "aˡ⁻¹ₖ", 6.4), N(212, 76, "∂R̂/∂aᴸ · σ′(zᴸ)", 6.0),
            N(24, 104, "l − 1", 6.2), N(84, 104, "l", 6.2), N(150, 104, "l + 1", 6.2), N(212, 104, "L (output)", 6.2),
            N(120, 124, "δᴸⱼ = ∂R̂/∂aᴸⱼ · σ′(zᴸⱼ);   δˡⱼ = Σᵢ δˡ⁺¹ᵢ wˡ⁺¹ᵢⱼ σ′(zˡⱼ)", 6.4),
            N(120, 138, "∂R̂/∂wˡⱼₖ = δˡⱼ · aˡ⁻¹ₖ,    ∂R̂/∂bˡⱼ = δˡⱼ", 6.6)],
     cap="Errors move right to left (dashed). The output error δᴸ comes straight from the loss; each δˡ⁺¹ᵢ flows back to "
         "neuron j along its weight wˡ⁺¹ᵢⱼ, and the sum is scaled by σ′(zˡⱼ). The weight on the bold edge k → j then gets "
         "gradient δˡⱼ aˡ⁻¹ₖ.",
     core=[r"<strong>Output layer:</strong> $\delta^L_j=\frac{\partial\hat R}{\partial a^L_j}\frac{\partial a^L_j}{\partial z^L_j}=\frac{\partial\hat R}{\partial a^L_j}\sigma'(z^L_j)$, computable from the loss $L(a^L,y)$.",
           r"<strong>Hidden layers:</strong> $z^{l+1}_i=\sum_jw^{l+1}_{ij}\sigma(z^l_j)+b^{l+1}_i$, so $\partial z^{l+1}_i/\partial z^l_j=w^{l+1}_{ij}\sigma'(z^l_j)$ and $\delta^l_j=\sum_i\delta^{l+1}_iw^{l+1}_{ij}\sigma'(z^l_j)$.",
           r"<strong>Weights:</strong> $\partial\hat R/\partial w^l_{jk}=\frac{\partial\hat R}{\partial z^l_j}\frac{\partial z^l_j}{\partial w^l_{jk}}=\delta^l_ja^{l-1}_k$: the error at layer $l$ is a linear combination of the errors at $l+1$."],
     math_=r"$$\delta^L_j=\frac{\partial\hat R}{\partial a^L_j}\,\sigma'(z^L_j),\qquad \delta^l_j=\sum_i\delta^{l+1}_i\,w^{l+1}_{ij}\,\sigma'(z^l_j),\qquad \frac{\partial\hat R}{\partial w^l_{jk}}=\delta^l_j\,a^{l-1}_k$$",
     conn="<strong>Blame flows back up the line.</strong> The last station's blame comes straight from the wrong grade. "
          "Each earlier worker's blame is the blame of the workers it feeds, weighted by how strongly it feeds them, "
          "times how responsive it was. A weight's share is the worker's blame times what came in on that wire.",
     trap="Using $\\sigma'(z^{l+1}_i)$ instead of $\\sigma'(z^l_j)$ in the hidden-layer rule: the derivative is of the "
          "neuron whose error you are computing. Note the transposed role of $w^{l+1}_{ij}$: summed over $i$, the "
          "neurons it feeds.",
     kind="THEOREM",
     statement=stmt("Backpropagation.",
                    ["With $z^l_j=\\sum_kw^l_{jk}a^{l-1}_k+b^l_j$, $a^l_j=\\sigma(z^l_j)$ and $\\delta^l_j=\\partial\\hat R/\\partial z^l_j$:",
                     ("output layer: $\\delta^L_j=\\frac{\\partial\\hat R}{\\partial a^L_j}\\sigma'(z^L_j)$;", 1),
                     ("hidden layers: $\\delta^l_j=\\sum_i\\delta^{l+1}_iw^{l+1}_{ij}\\sigma'(z^l_j)$;", 1),
                     ("gradients: $\\frac{\\partial\\hat R}{\\partial w^l_{jk}}=\\delta^l_ja^{l-1}_k$, $\\frac{\\partial\\hat R}{\\partial b^l_j}=\\delta^l_j$.", 1)],
                    "Week 8, Lecture 16"),
     hint="Neuron j feeds every neuron i of the next layer. Apply the chain rule through all of them.",
     bd=[r"<strong>$\frac{\partial\hat R}{\partial a^L_j}\sigma'(z^L_j)$ = output error.</strong> Loss slope times the squash slope.",
         r"<strong>$\sum_i\delta^{l+1}_iw^{l+1}_{ij}$ = errors sent back.</strong> Each neuron it feeds returns its error along the same weight.",
         r"<strong>$\delta^l_ja^{l-1}_k$ = weight gradient.</strong> Error at the head of the edge times activation at its tail."])

# ---------- 14.06 one gradient step ----------
BARS = [(58, 30, 86, "W₁", "δ¹"), (92, 38, 78, "W₂", "δ²"), (126, 46, 70, "W₃", "δ³")]
bars = "".join(R(x - 2, y0, 4, y1 - y0, G3, 0.7) + N(x, y0 - 4, lw, 6.4) + N(x, y1 + 9, ld, 6.4) for x, y0, y1, lw, ld in BARS)
card(6, cat="ALGORITHM", title="One Gradient Step = Forward Pass + Backward Pass",
     parts=[mango(18, 58, 6, True), N(18, 76, "x", 6.8),
            bars,
            A(26, 58, 54, 58, 0.8), A(62, 58, 88, 58, 0.8), A(96, 58, 122, 58, 0.8), A(130, 58, 148, 58, 0.8),
            N(75, 53, "a¹", 6.2), N(109, 53, "a²", 6.2), N(139, 53, "a³", 6.2),
            N(162, 61, "h(x)", 6.6), A(176, 58, 184, 58, 0.8),
            box(185, 48, 48, 20, "L(h(x), y)", 6.2), N(209, 78, "y = ripe", 6.2),
            A(18, 20, 226, 20, 0.9), N(122, 15, "1. forward pass: compute and store a¹, a², a³", 6.2),
            A(226, 104, 18, 104, 0.9), N(122, 113, "2. backward pass: δ³, then δ², then δ¹", 6.2),
            N(120, 126, "∂R̂/∂wˡⱼₖ = δˡⱼ aˡ⁻¹ₖ:  δ from pass 2, a from pass 1", 6.4),
            N(120, 139, "3. θ ← θ − α ∇R̂(θ),   R̂(θ) = (1/n) Σᵢ L(h(xᵢ), yᵢ)", 6.4)],
     cap="A mango goes forward through W₁, W₂, W₃, and every activation aˡ is stored; the loss against its true grade is "
         "sent backward to give every error δˡ. Each weight's gradient is a product of one stored a and one δ; then all "
         "weights take one step of size α.",
     core=[r"<strong>ERM:</strong> $\theta^*=\arg\min_\theta\hat R(\theta)$, $\hat R(\theta)=\frac1n\sum_iL(h_\theta(x_i),y_i)$; no closed form, so use $\theta^{t+1}=\theta^t-\alpha\nabla_\theta\hat R(\theta^t)$.",
           r"<strong>Forward pass:</strong> from $x$, compute and store $z^l,a^l$ layer by layer up to $a^L=h_\theta(x)$ and the loss.",
           r"<strong>Backward pass:</strong> compute $\delta^L$, then $\delta^{L-1},\dots,\delta^1$; every gradient is $\partial\hat R/\partial w^l_{jk}=\delta^l_ja^{l-1}_k$; then update $\theta$."],
     math_=r"$$\theta^{t+1}=\theta^t-\alpha\,\nabla_\theta\hat R(\theta^t),\qquad \frac{\partial\hat R}{\partial w^l_{jk}}=\underbrace{\delta^l_j}_{\text{backward}}\cdot\underbrace{a^{l-1}_k}_{\text{forward}}$$",
     conn="<strong>Run the mango through, then walk the blame back.</strong> Send a mango down the line and note what "
          "every station passed on. Compare the final grade with the true one, walk back station by station working out "
          "each one's blame, and adjust every dial a little against its blame.",
     trap="Updating weights during the backward pass: $\\delta^l$ uses the current $w^{l+1}$, so compute all gradients "
          "first, then step. And the forward activations must be stored, or the backward pass cannot form $\\delta^l_ja^{l-1}_k$.",
     kind="ALGORITHM",
     statement=stmt("Gradient descent by backpropagation.",
                    ["Given $\\theta^t$ and data $\\{(x_i,y_i)\\}$:",
                     ("1. Forward pass: compute and store $z^l_j,a^l_j$ for $l=1,\\dots,L$.", 1),
                     ("2. Backward pass: $\\delta^L$ from the loss, then $\\delta^l$ for $l=L-1,\\dots,1$; set $\\frac{\\partial\\hat R}{\\partial w^l_{jk}}=\\delta^l_ja^{l-1}_k$.", 1),
                     ("3. Update $\\theta^{t+1}=\\theta^t-\\alpha\\nabla_\\theta\\hat R(\\theta^t)$.", 1)],
                    "Week 8, Lecture 16"),
     hint="Which quantities come from running the mango forward, which from running the error back, and how do they combine?",
     bd=[r"<strong>$a^{l-1}_k$ = from the forward pass.</strong> Stored activations, left to right.",
         r"<strong>$\delta^l_j$ = from the backward pass.</strong> Errors, right to left.",
         r"<strong>$\theta-\alpha\nabla_\theta\hat R$ = the step.</strong> All weights move together after both passes."])

STORY = {
    61401: ("STORY 14 · STEP 1 · ONE NEURON", "The <b>perceptron</b> sign(wᵀx) learns from mistakes and stops if the tray is separable.",
            [[61304, "kernel SVM"], [61201, "separability"]], [[61402, "stack layers"]]),
    61402: ("STORY 14 · STEP 2 · LAYERS", "An <b>MLP</b> alternates linear maps and squashes: W₃ᵀσ(W₂ᵀσ(W₁ᵀx)).",
            [[61401, "one neuron"], [60903, "the sigmoid"]], [[61403, "how much can it express?"]]),
    61403: ("STORY 14 · STEP 3 · UNIVERSAL", "One wide hidden layer can approximate <b>any continuous f</b> on a compact set.",
            [[61402, "the MLP"]], [[61404, "how to train it"]]),
    61404: ("STORY 14 · STEP 4 · NOTATION", "Name each neuron's <b>zˡⱼ</b>, <b>aˡⱼ</b> and its error <b>δˡⱼ = ∂R̂/∂zˡⱼ</b>.",
            [[61403, "existence"], [60905, "gradient descent"]], [[61405, "the equations"]]),
    61405: ("STORY 14 · STEP 5 · BACKPROP", "Errors flow back: <b>δˡ = Σ δˡ⁺¹ w σ′</b>, and ∂R̂/∂w = δ·a.",
            [[61404, "notation"]], [[61406, "one full step"]]),
    61406: ("STORY 14 · STEP 6 · ONE STEP", "A gradient step is a <b>forward pass</b> (a's) plus a <b>backward pass</b> (δ's).",
            [[61405, "backprop"], [60905, "θ ← θ − α∇R̂"]], [[61501, "next: convolutional networks"], [61801, "better optimisers"]]),
}
