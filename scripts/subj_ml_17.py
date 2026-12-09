"""ML topic 17 (lecture notes 20–22): neural networks. MLPs and ReLU, backpropagation and SGD, convolutions,
pooling / batch norm / residual connections, transformers (tokens, self-attention, layers) and LLMs.
Mango picture: photos and short descriptions of mangoes as inputs; the network learns its own clues."""
from ml_lib import *

TOPIC = 17

def layer(x, ys, r=4):
    return "".join(circ(x, y, r, "#fff", 0.9) for y in ys)

def d1():
    L0, L1, L2 = [36, 60, 84], [28, 48, 68, 88], [58]
    out = ""
    for a in L0:
        for b in L1:
            out += L(54, a, 116, b, 0.4)
    for b in L1:
        out += L(124, b, 186, 58, 0.4)
    out += layer(50, L0) + layer(120, L1) + layer(190, L2)
    out += N(50, 104, "x: colour,", 6) + N(50, 112, "soft, smell", 6) + N(120, 104, "φ(x) = σ(W₁x)", 6.3) + N(190, 104, "h(x)", 6.3)
    out += L(150, 128, 170, 128, 0.8) + L(170, 128, 190, 116, 1.2) + N(146, 130, "ReLU", 6.2, "end")
    return out + N(120, 20, "h(x) = W₂ σ(W₁x): the hidden layer learns the clues", 6.3) + N(60, 136, "σ(z) = max(z, 0)", 6.3)

def d2():
    xs = [34, 84, 134, 184]
    out = ""
    for i, x in enumerate(xs):
        out += node(x, 48, 34, 16, ["x", "z₁", "z₂", "ℓ"][i])
        if i < 3:
            out += arrow(x + 18, 44, xs[i + 1] - 18, 44, 0.8) + arrow(xs[i + 1] - 18, 54, x + 18, 54, 0.8, "3 2")
    return (out + N(120, 24, "forward: aₗ = Wₗzₗ₋₁, zₗ = σ(aₗ)", 6.3) + N(120, 78, "backward (dashed): δₗ = σ′(aₗ) ∘ Wₗ₊₁ᵀδₗ₊₁", 6.3)
            + N(120, 92, "∂ℓ/∂Wₗ = δₗ zₗ₋₁ᵀ", 6.5) + N(120, 114, "SGD: step on a small random mini-batch", 6.3)
            + N(120, 130, "chain rule, reusing each layer's δ", 6.3))

def d3():
    out = ""
    for i in range(6):
        for j in range(6):
            out += R(24 + j * 12, 30 + i * 12, 12, 12, MID if (i in (2, 3) and j in (3, 4)) else "#fff", 0.4)
    out += R(24 + 36, 30 + 24, 36, 36, "none", 1.2)
    out += arrow(100, 66, 134, 66, 0.9) + N(117, 60, "filter", 6.2)
    for i in range(4):
        for j in range(4):
            out += R(140 + j * 12, 42 + i * 12, 12, 12, SWEET if (i, j) in ((1, 2), (2, 2)) else "#fff", 0.4)
    return (out + N(60, 24, "photo of a mango", 6.3) + N(164, 36, "feature map", 6.3)
            + N(120, 118, "the same 3×3 weights slide over every position", 6.3) + N(120, 132, "a blemish is found wherever it is", 6.3))

def d4():
    out = node(46, 36, 56, 14, "conv + ReLU", sz=6) + node(46, 64, 56, 14, "batch norm", sz=6) + node(46, 92, 56, 14, "max pool 2×2", sz=6)
    out += arrow(46, 43, 46, 57, 0.7) + arrow(46, 71, 46, 85, 0.7)
    out += node(170, 56, 44, 16, "f(x)", sz=6.5) + arrow(132, 56, 148, 56, 0.8) + arrow(192, 56, 208, 56, 0.8) + N(216, 59, "+", 8)
    out += P("M 136 56 L 136 30 L 216 30 L 216 50", w=0.8) + N(176, 26, "skip", 6.2) + N(128, 59, "x", 6.5, "end")
    return (out + N(176, 84, "x ← x + f(x)", 6.8) + N(46, 112, "normalise, then shrink", 6.2)
            + N(176, 104, "gradients flow through the skip", 6.2) + N(120, 134, "the building blocks of deep image networks", 6.3))

def d5():
    toks = ["soft", "yellow", "and", "fragrant"]
    out = ""
    for i, t in enumerate(toks):
        x = 42 + i * 52
        out += node(x, 100, 44, 14, t, sz=6.2) + arrow(x, 92, x, 76, 0.7) + node(x, 66, 40, 16, "e + p", sz=6.2)
        out += N(x, 48, f"z{'₁₂₃₄'[i]}", 6.5)
    return (out + N(120, 24, "each token → an embedding e plus a position code p", 6.3)
            + N(120, 126, "word order is only known through p", 6.3) + N(120, 140, "tokens from a seller's description of a mango", 6))

def d6():
    out = ""
    w = [0.1, 0.6, 0.05, 0.25]
    for j, wt in enumerate(w):
        x = 40 + j * 52
        out += node(x, 104, 36, 14, ["soft", "yellow", "and", "fragrant"][j], sz=6) + L(x, 96, 120, 50, round(0.4 + 1.3 * wt, 2))
        out += N(x + (8 if j < 2 else -8), 84, f"{wt:.2f}", 6, "end" if j < 2 else "start")
    out += node(120, 40, 70, 16, "new z for “fragrant”", sz=6)
    return (out + N(120, 20, "sᵢⱼ = qᵢᵀkⱼ/√d, uᵢⱼ = softmax over j", 6.3)
            + N(120, 126, "zᵢ ← ∑ⱼ uᵢⱼ vⱼ + zᵢ", 6.8) + N(120, 140, "q = Qz, k = Kz, v = Vz", 6.2))

def d7():
    out = node(60, 30, 80, 14, "z ← z + SA(LN(z))", sz=6) + node(60, 58, 80, 14, "z ← z + FFN(LN(z))", sz=6)
    out += arrow(60, 37, 60, 51, 0.7) + N(60, 80, "× L layers", 6.3)
    probs = [("sweet", 0.55), ("ripe", 0.25), ("sour", 0.12), ("blue", 0.08)]
    for i, (t, p) in enumerate(probs):
        y = 26 + i * 16
        out += R(160, y - 8, p * 100, 10, MID if i < 2 else "#fff", 0.7) + N(156, y, t, 6.2, "end") + N(162 + p * 100, y, f"{p:.2f}", 5.8, "start")
    return (out + N(176, 96, "top-p, p = 0.8: sample from", 6) + N(176, 105, "the smallest set with mass ≥ 0.8", 6)
            + N(120, 124, "“this mango tastes …” → next-token probabilities", 6.2) + N(120, 138, "LLM: train to predict the next token", 6.3))

CARDS = {
1: dict(cat="MODEL", title="Multi-Layer Perceptrons and ReLU", d=d1, kind="DEFINITION",
  stmt=st("Multi-layer perceptron (MLP).", [
      "Learn the feature map instead of fixing it: $\\phi(\\mathbf x)=\\sigma(W_1\\mathbf x+\\mathbf b_1)$ and $h(\\mathbf x)=W_2\\phi(\\mathbf x)+\\mathbf b_2$.",
      "Deep: $h(\\mathbf x)=W_L\\,\\sigma(W_{L-1}\\cdots\\sigma(W_1\\mathbf x))$, with a non-linear transition function $\\sigma$.",
      "ReLU: $\\sigma(z)=\\max(z,0)$; the network is then piecewise linear.",
      "Universal approximation: one hidden layer with enough units can approximate any continuous function on a compact set.",
      "Without $\\sigma$ the layers collapse into a single linear map."], "CS 4780 lecture 20"),
  hint="Kernels fix the clues in advance. Could the rule invent its own clues from colour, softness and smell?",
  bd=["<strong>$\\sigma(W_1\\mathbf x)$ = learned features.</strong> Each hidden unit is a new clue.",
      "<strong>$\\max(z,0)$ = ReLU.</strong> Cheap, and its gradient does not vanish for $z\\gt0$.",
      "<strong>depth = composition.</strong> Clues built from clues."],
  conn="<strong>Inventing clues.</strong> Instead of telling the rule to use “colour squared”, a network learns hidden clues such as “yellow and soft” or “strong smell despite green skin”, then combines them. Each hidden unit is one such learned clue.",
  cap="An MLP: inputs (colour, softness, smell) feed a hidden layer φ(x) = σ(W₁x) that learns its own clues, then the output h(x) = W₂σ(W₁x). The ReLU σ(z) = max(z, 0) is the non-linearity.",
  core=["<strong>Learned φ:</strong> the network fits features and classifier together.",
        "<strong>Non-convex</strong> training, yet works well with SGD.",
        "<strong>ReLU</strong> is the standard transition function."],
  math="$$h(\\mathbf x)=W_L\\,\\sigma\\big(W_{L-1}\\cdots\\sigma(W_1\\mathbf x)\\big),\\qquad \\sigma(z)=\\max(z,0)$$",
  trap="Stacking linear layers without a non-linearity gives just one linear map, no matter how many layers."),
2: dict(cat="TRAINING", title="Backpropagation and SGD", d=d2, kind="ALGORITHM",
  stmt=st("Backpropagation.", [
      "Forward pass: $\\mathbf a_\\ell=W_\\ell\\mathbf z_{\\ell-1}$, $\\mathbf z_\\ell=\\sigma(\\mathbf a_\\ell)$, $\\mathbf z_0=\\mathbf x$; compute the loss $\\ell$.",
      "Backward pass: $\\boldsymbol\\delta_L=\\frac{\\partial\\ell}{\\partial\\mathbf a_L}$, then $\\boldsymbol\\delta_\\ell=\\sigma'(\\mathbf a_\\ell)\\circ W_{\\ell+1}^\\top\\boldsymbol\\delta_{\\ell+1}$.",
      "Gradients: $\\frac{\\partial\\ell}{\\partial W_\\ell}=\\boldsymbol\\delta_\\ell\\,\\mathbf z_{\\ell-1}^\\top$; cost about twice a forward pass.",
      "Training: stochastic gradient descent on random mini-batches, $W\\leftarrow W-s\\,\\nabla_W\\frac1{|B|}\\sum_{i\\in B}\\ell_i$."], "CS 4780 lecture 20"),
  hint="A wrong °Brix prediction: how much is each weight, deep inside the network, to blame?",
  bd=["<strong>$\\boldsymbol\\delta_\\ell$ = blame at layer $\\ell$.</strong> Passed back from the layer above.",
      "<strong>$\\boldsymbol\\delta_\\ell\\mathbf z_{\\ell-1}^\\top$ = weight gradient.</strong> Blame times the input that flowed through.",
      "<strong>mini-batch = SGD.</strong> Noisy but cheap steps; the noise even helps."],
  conn="<strong>Passing back the blame.</strong> When a predicted °Brix is wrong, the output layer works out its share of the error and passes the rest back to the clues that fed it, layer by layer. Each weight is nudged by its share, a few mangoes at a time.",
  cap="Forward pass x → z₁ → z₂ → ℓ (solid arrows), then the backward pass (dashed) computes δₗ = σ′(aₗ) ∘ Wₗ₊₁ᵀδₗ₊₁ and ∂ℓ/∂Wₗ = δₗzₗ₋₁ᵀ. SGD steps on small random mini-batches.",
  core=["<strong>Chain rule,</strong> organised to reuse work.",
        "<strong>Linear cost</strong> in the number of weights.",
        "<strong>SGD + mini-batches</strong> scale to huge data sets."],
  math="$$\\boldsymbol\\delta_\\ell=\\sigma'(\\mathbf a_\\ell)\\circ W_{\\ell+1}^\\top\\boldsymbol\\delta_{\\ell+1},\\qquad \\frac{\\partial\\ell}{\\partial W_\\ell}=\\boldsymbol\\delta_\\ell\\,\\mathbf z_{\\ell-1}^\\top$$",
  trap="The loss surface is non-convex: gradient descent finds a local minimum and the result depends on the initialisation."),
3: dict(cat="ARCHITECTURE", title="Convolutional Networks: Weight Sharing", d=d3, kind="DEFINITION",
  stmt=st("Convolutional layer.", [
      "For images, a fully connected layer has too many weights and ignores locality.",
      "A convolution slides a small filter (e.g. 3×3) over every position: $z_{ij}=\\sigma\\big(\\sum_{a,b}w_{ab}\\,x_{i+a,j+b}+b\\big)$.",
      "Weight sharing: the same filter weights are used at every position, so a pattern is detected wherever it appears.",
      "Many filters give many feature maps; deeper layers combine them into larger patterns."], "CS 4780 lecture 21"),
  hint="A dark blemish can appear anywhere on a mango photo. Should the network learn a separate detector for every spot?",
  bd=["<strong>$w_{ab}$ = one small filter.</strong> Few weights, shared across the image.",
      "<strong>sliding = translation equivariance.</strong> Move the blemish, the response moves with it.",
      "<strong>feature map = where the pattern is.</strong> One map per filter."],
  conn="<strong>One blemish detector.</strong> A dark spot means the same thing on the left or right of a mango photo. A convolution learns one small spot detector and slides it everywhere, rather than learning a separate one for each position.",
  cap="A 3 × 3 filter slides over a mango photo; where it meets the dark blemish (grey pixels) the feature map responds. The same weights are used at every position.",
  core=["<strong>Local connectivity</strong> and <strong>weight sharing</strong>.",
        "<strong>Far fewer parameters</strong> than fully connected layers.",
        "<strong>Hierarchy:</strong> edges → textures → parts → objects."],
  math="$$z_{ij}=\\sigma\\Big(\\sum_{a,b}w_{ab}\\,x_{i+a,\\,j+b}+b\\Big)$$",
  trap="Convolution is translation equivariant (the map shifts with the input), not invariant; invariance comes from pooling."),
4: dict(cat="ARCHITECTURE", title="Pooling, Batch Normalization, Residual Connections", d=d4, kind="DEFINITION",
  stmt=st("Building blocks of deep networks.", [
      "Max pooling: replace each small window by its maximum; shrinks the map and adds local translation invariance.",
      "Batch normalization: normalise each unit to zero mean and unit variance over the mini-batch, then rescale with learned $\\gamma,\\beta$.",
      "Residual connection: $\\mathbf x\\leftarrow\\mathbf x+f(\\mathbf x)$; the layer learns a correction,",
      "> and gradients flow through the identity path, which makes very deep networks trainable."], "CS 4780 lecture 21"),
  hint="A hundred layers deep, the gradient barely reaches the first layer. What simple wiring lets it through?",
  bd=["<strong>max pool = keep the strongest response.</strong> Exact position matters less.",
      "<strong>batch norm = steady inputs per layer.</strong> Faster, more stable training.",
      "<strong>$\\mathbf x+f(\\mathbf x)$ = learn a correction.</strong> Doing nothing is easy: $f=0$."],
  conn="<strong>Small corrections.</strong> A residual block does not redraw the picture of the mango; it adds a small correction to what it received. If a block has nothing to add it can pass the input straight through, which keeps very deep networks from losing the signal.",
  cap="Left: conv + ReLU, batch norm and 2 × 2 max pooling. Right: a residual block x ← x + f(x); the skip path lets gradients flow straight through.",
  core=["<strong>Pooling:</strong> downsampling and invariance.",
        "<strong>BatchNorm:</strong> stabilises activations.",
        "<strong>Residuals:</strong> enable depth (ResNets, transformers)."],
  math="$$\\mathbf x\\leftarrow\\mathbf x+f(\\mathbf x),\\qquad \\hat z=\\gamma\\,\\frac{z-\\mu_B}{\\sigma_B}+\\beta$$",
  trap="Batch norm uses mini-batch statistics during training but running averages at test time."),
5: dict(cat="TRANSFORMERS", title="Tokens and Positional Embeddings", d=d5, kind="DEFINITION",
  stmt=st("Transformer input.", [
      "Split the input (text, image patches, …) into tokens; map each token to a vector $\\mathbf e_i\\in\\mathbb R^d$ (learned embedding).",
      "Add a positional embedding $\\mathbf p_i$: $\\mathbf z_i=\\mathbf e_i+\\mathbf p_i$.",
      "The rest of the transformer treats the tokens as a set; order enters only through $\\mathbf p_i$."], "CS 4780 lecture 22"),
  hint="“Soft yellow” and “yellow soft” use the same words. How does a model that looks at a set of words tell the order?",
  bd=["<strong>$\\mathbf e_i$ = what the token is.</strong> A learned vector per word or patch.",
      "<strong>$\\mathbf p_i$ = where it is.</strong> Learned or sinusoidal position codes.",
      "<strong>$\\mathbf z_i$ = the token's starting state.</strong> Updated by every layer."],
  conn="<strong>A seller's description.</strong> “Soft, yellow and fragrant” becomes four tokens, each turned into a vector. A position code is added so the model knows which word came first; without it the description would be a bag of words.",
  cap="Tokens of a seller's description of a mango (soft, yellow, and, fragrant) each become an embedding e plus a position code p, giving z₁, …, z₄.",
  core=["<strong>Tokens:</strong> the units the transformer works with.",
        "<strong>Embeddings:</strong> learned lookup vectors.",
        "<strong>Positions:</strong> added, since attention ignores order."],
  math="$$\\mathbf z_i=\\mathbf e_i+\\mathbf p_i\\in\\mathbb R^d$$",
  trap="Self-attention is permutation-equivariant; without positional embeddings a transformer cannot tell word order."),
6: dict(cat="TRANSFORMERS", title="Self-Attention", d=d6, kind="DEFINITION",
  stmt=st("Self-attention.", [
      "Queries, keys, values: $\\mathbf q_i=Q\\mathbf z_i$, $\\mathbf k_i=K\\mathbf z_i$, $\\mathbf v_i=V\\mathbf z_i$ (learned matrices).",
      "Scores $s_{ij}=\\mathbf q_i^\\top\\mathbf k_j/\\sqrt d$; weights $u_{ij}=\\dfrac{e^{s_{ij}}}{\\sum_{j'}e^{s_{ij'}}}$ (softmax over $j$).",
      "Update with a skip connection: $\\mathbf z_i\\leftarrow\\sum_ju_{ij}\\mathbf v_j+\\mathbf z_i$.",
      "Multi-head attention runs several such maps in parallel and concatenates the results."], "CS 4780 lecture 22"),
  hint="To understand “fragrant” in this description, which other words should it look at?",
  bd=["<strong>$\\mathbf q_i^\\top\\mathbf k_j$ = relevance.</strong> How much token $i$ wants token $j$.",
      "<strong>$\\sqrt d$ = scaling.</strong> Keeps the softmax from saturating.",
      "<strong>$\\sum_ju_{ij}\\mathbf v_j$ = weighted mix.</strong> Each token gathers information from the relevant ones."],
  conn="<strong>Words looking at words.</strong> To update its meaning, “fragrant” asks every other word how relevant it is: “yellow” answers strongly (a ripe mango), “and” hardly at all. It then mixes in the others' information in proportion.",
  cap="Self-attention for the token “fragrant”: scores sᵢⱼ = qᵢᵀkⱼ/√d become softmax weights uᵢⱼ (yellow 0.60, fragrant 0.25, …), and the new zᵢ = ∑ⱼuᵢⱼvⱼ + zᵢ.",
  core=["<strong>Content-based mixing:</strong> weights depend on the data.",
        "<strong>All pairs:</strong> $O(n^2)$ in the sequence length.",
        "<strong>Skip connection</strong> as in residual networks."],
  math="$$u_{ij}=\\operatorname{softmax}_j\\Big(\\frac{\\mathbf q_i^\\top\\mathbf k_j}{\\sqrt d}\\Big),\\qquad \\mathbf z_i\\leftarrow\\sum_ju_{ij}\\mathbf v_j+\\mathbf z_i$$",
  trap="The softmax runs over the keys $j$ for each query $i$, so each row of $u$ sums to 1, not each column."),
7: dict(cat="TRANSFORMERS", title="Transformer Layers and Language Models", d=d7, kind="DEFINITION",
  stmt=st("Transformer layer and LLMs.", [
      "Layer: $\\mathbf z\\leftarrow\\mathbf z+\\text{SA}(\\text{LN}(\\mathbf z))$, then $\\mathbf z\\leftarrow\\mathbf z+\\text{FFN}(\\text{LN}(\\mathbf z))$",
      "> (LN = layer normalization, FFN = a small MLP applied to each token); stack $L$ layers.",
      "Language model: predict the next token, $\\Pr(t_{n+1}\\mid t_1,\\ldots,t_n)=\\operatorname{softmax}(W\\mathbf z_n)$,",
      "> trained with cross-entropy, attending only to earlier tokens (causal mask).",
      "Generation: sample token by token; top-p sampling draws from the smallest set of tokens with total probability ≥ $p$."], "CS 4780 lecture 22"),
  hint="“This mango tastes …”: how does a model pick the next word without always saying the same thing?",
  bd=["<strong>SA then FFN = one layer.</strong> Mix across tokens, then process each token.",
      "<strong>$\\operatorname{softmax}(W\\mathbf z_n)$ = next-token distribution.</strong> One probability per vocabulary word.",
      "<strong>top-p = trim the tail.</strong> Never sample very unlikely words."],
  conn="<strong>Finishing the sentence.</strong> Given “this mango tastes”, the model gives “sweet” 0.55, “ripe” 0.25, “sour” 0.12 and “blue” 0.08. With top-p = 0.8 it samples only from sweet and ripe, so it varies its answer but never says blue.",
  cap="A transformer layer applies self-attention then a feed-forward net, each with layer norm and a skip; L layers are stacked. An LLM outputs next-token probabilities, and top-p sampling (p = 0.8) keeps only sweet and ripe.",
  core=["<strong>Pre-norm residual blocks</strong> stacked $L$ times.",
        "<strong>Self-supervised:</strong> next-token prediction needs no labels.",
        "<strong>Sampling:</strong> temperature and top-p control variety."],
  math="$$\\mathbf z\\leftarrow\\mathbf z+\\text{SA}(\\text{LN}(\\mathbf z)),\\quad \\mathbf z\\leftarrow\\mathbf z+\\text{FFN}(\\text{LN}(\\mathbf z)),\\quad \\Pr(t_{n+1}\\mid t_{1:n})=\\operatorname{softmax}(W\\mathbf z_n)$$",
  trap="Top-p keeps the smallest set whose probabilities sum to at least p; it is not the top p fraction of the vocabulary."),
}

STORY = {
51701: story("STORY 17 · STEP 1 · LEARN THE FEATURES", "Instead of a fixed φ, <b>learn φ(x) = σ(Wx)</b>: a neural network.", [(51606, "boosting"), (51301, "fixed feature maps")], [(51702, "how to train it")]),
51702: story("STORY 17 · STEP 2 · BACKPROP", "The chain rule, organised: <b>δ flows backwards</b>; SGD on mini-batches.", [(51701, "MLP"), (50702, "gradient descent")], [(51703, "networks for images")]),
51703: story("STORY 17 · STEP 3 · CONVOLUTION", "One small filter, <b>shared across positions</b>.", [(51702, "backprop")], [(51704, "pooling, norms, skips")]),
51704: story("STORY 17 · STEP 4 · DEEP BLOCKS", "Pooling, batch norm and <b>x + f(x)</b> make depth trainable.", [(51703, "CNNs")], [(51705, "sequences: transformers")]),
51705: story("STORY 17 · STEP 5 · TOKENS", "Tokens become vectors <b>e + p</b>; order only via p.", [(51704, "residual blocks")], [(51706, "self-attention")]),
51706: story("STORY 17 · STEP 6 · ATTENTION", "Each token <b>mixes in the relevant ones</b>: softmax(qᵀk/√d).", [(51705, "tokens")], [(51707, "layers and LLMs")]),
51707: story("STORY 17 · STEP 7 · LLMs", "Stack layers, <b>predict the next token</b>, sample with top-p.", [(51706, "attention"), (50601, "softmax / logistic outputs")], [(50101, "back to the start: setup")]),
}
