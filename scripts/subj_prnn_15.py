"""PRNN topic 15: convolutional neural networks (Week 9 L17, Tutorial 14).
Mango stall: a camera photo of each mango is a grid of pixels; small filters slide over it to find colour patches and
bruises, pooling shrinks the map, and the last layers decide ripe / raw / overripe."""
from prnn_lib import *

T15 = 15
CARDS = []
def card(k, **kw): CARDS.append(make(T15, k, **kw))


def slab(x, y, w, h, d, fill=G1, sw=0.8):
    """a pseudo-3-D block: front face (x, y, w, h), depth d drawn up and to the right"""
    return (PG([(x, y), (x + d, y - d), (x + w + d, y - d), (x + w, y)], G2, sw)
            + PG([(x + w, y), (x + w + d, y - d), (x + w + d, y + h - d), (x + w, y + h)], G3, sw)
            + R(x, y, w, h, fill, sw))


MANGO_PX = {(1, 2), (1, 3), (2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2), (3, 3), (3, 4), (4, 2), (4, 3)}
photo_fill = lambda i, j: RIPE if (i, j) in MANGO_PX else "#ffffff"

# ---------- 15.01 local receptive field + weight sharing ----------
card(1, cat="ARCHITECTURE", title="A Convolution Layer: Local Receptive Fields and Weight Sharing",
     parts=[N(42, 11, "photo x (6 × 6 pixels)", 6.2),
            grid(12, 16, 6, 6, 10, fill_fn=photo_fill),
            R(12, 16, 30, 30, "none", 1.1), R(42, 46, 30, 30, "none", 1.1, d="3 2"),
            N(180, 16, "feature map z (4 × 4)", 6.2),
            grid(160, 22, 4, 4, 10, fill_fn=lambda i, j: G3 if (i, j) in ((0, 0), (3, 3)) else "#ffffff"),
            A(27, 31, 159, 27, 0.7, "3 2"), A(57, 61, 189, 57, 0.7, "3 2"),
            I(100, 24, "w", 7), I(128, 54, "w", 7),
            grid(96, 78, 3, 3, 9, [["w₁₁", "w₁₂", "w₁₃"], ["w₂₁", "w₂₂", "w₂₃"], ["w₃₁", "w₃₂", "w₃₃"]], lambda i, j: G1, 4.6),
            N(110, 114, "one 3 × 3 filter w, bias b", 6.0),
            N(136, 80, "local: zᵢⱼ sees one 3 × 3 patch", 5.8, "start"),
            N(136, 92, "shared: the same w for every zᵢⱼ", 5.8, "start"),
            N(120, 127, "zᵢⱼ = σ( Σₘ,ₙ wₘₙ xᵢ₊ₘ,ⱼ₊ₙ + b ) = σ(w ⊛ x + b)ᵢⱼ", 6.6),
            N(120, 140, "full MLP layer: 36 · 16 = 576 weights;  conv layer: 9 + 1 = 10", 6.2)],
     cap="The same 3 × 3 filter w is laid on two patches of the mango photo (solid and dashed). Each output zᵢⱼ looks "
         "only at its own patch, and every output uses the same nine weights and bias b.",
     core=[r"<strong>Regularised MLP:</strong> a CNN is an MLP for grid-like data (images, 3-D volumes) with two hard constraints on its parameter space.",
           r"<strong>Local receptive field:</strong> neuron $(i,j)$ connects only to a $k\times k$ patch of the previous layer, not to every input.",
           r"<strong>Parameter sharing:</strong> every neuron of a map uses the same $w$ and $b$; sliding $w$ over $x$ and taking inner products is the convolution $w\circledast x$."],
     math_=r"$$z_{ij}=\sigma\Big(\sum_{m,n=0}^{k-1}w_{mn}\,x_{i+m,\,j+n}+b\Big)=\sigma\big(w\circledast x+b\big)_{ij}$$",
     conn="<strong>One small stamp for the whole photo.</strong> A bruise looks the same wherever it sits on the mango. "
          "So one small 3 × 3 detector, slid over every spot of the photo, does the work of a whole fully connected layer "
          "with a tiny fraction of the weights.",
     trap="Thinking a convolution layer is a new kind of model: it is an MLP layer whose weight matrix is forced to be "
          "sparse (local) and to repeat the same few values (shared). Backprop works unchanged.",
     kind="DEFINITION",
     statement=stmt("Convolutional layer.",
                    ["A CNN is an MLP for grid-like inputs with two constraints on its weights:",
                     ("local receptive field: neuron $(i,j)$ is connected only to a $k\\times k$ patch;", 1),
                     ("parameter sharing: all neurons of one map use the same $w\\in\\mathbb R^{k\\times k}$ and $b$.", 1),
                     "The map is $z_{ij}=\\sigma\\big(\\sum_{m,n}w_{mn}x_{i+m,j+n}+b\\big)$, i.e. $z=\\sigma(w\\circledast x+b)$."],
                    "Week 9, Lecture 17"),
     hint="A bruise looks the same anywhere on the mango photo. What two restrictions on an MLP layer does that suggest?",
     bd=[r"<strong>$x_{i+m,j+n}$ = the patch.</strong> Only the $k\times k$ pixels under the filter feed $z_{ij}$.",
         r"<strong>$w_{mn}$ (no $i,j$) = shared.</strong> The same nine weights at every position.",
         r"<strong>$w\circledast x$ = slide and dot.</strong> Inner product of $w$ with each patch in turn."])

# ---------- 15.02 output size ----------
SX, SC = 64, 16
strip_v = ["0", "2", "5", "7", "4", "1", "0"]
pos = [(0, 38), (2, 50), (4, 38)]
card(2, cat="ARCHITECTURE", title="Output Size, Depth and Parameter Count of a Conv Layer",
     parts=["".join(R(SX + i * SC, 18, SC, 12, G1 if i in (0, 6) else "#ffffff", 0.6, d="2 1" if i in (0, 6) else None)
                    + N(SX + i * SC + SC / 2, 26.5, v, 6.2) for i, v in enumerate(strip_v)),
            "".join(brace_h(SX + s * SC + 2, SX + (s + 3) * SC - 2, y, f"{n}", 6.2, up=True)
                    for n, (s, y) in enumerate(pos, 1)),
            N(58, 27, "H = 5, P = 1", 6.0, "end"), N(58, 47, "F = 3, S = 2", 6.0, "end"),
            N(182, 27, "→ Hₒᵤₜ = 3", 6.2, "start"), N(120, 11, "one row of the photo, zero-padded", 6.0),
            slab(22, 84, 24, 24, 7), N(37, 117, "5 × 5 × 3", 6.0),
            A(58, 95, 80, 95, 0.8),
            slab(86, 78, 11, 11, 4), slab(86, 96, 11, 11, 4),
            N(108, 85, "K = 2 filters", 6.0, "start"), N(108, 103, "each 3 × 3 × 3", 6.0, "start"),
            A(156, 95, 174, 95, 0.8),
            slab(180, 86, 18, 18, 5), N(192, 117, "3 × 3 × 2", 6.0),
            N(112, 117, "3·3·3 + 1 = 28 per filter", 5.8),
            N(120, 129, "Hₒᵤₜ = (H − F + 2P)/S + 1,  Dₒᵤₜ = K", 6.6),
            N(120, 141, "each filter spans the full depth: F·F·Dᵢₙ + 1 parameters", 6.2)],
     cap="Top: one row of the photo, padded with a zero at each end; a width-3 filter moving 2 cells at a time fits 3 "
         "times. Bottom: a 5 × 5 × 3 photo and K = 2 filters of size 3 × 3 × 3 give a 3 × 3 × 2 output.",
     core=[r"<strong>Hyperparameters:</strong> number of filters $K$, filter size $F$, stride $S$ (how far it moves), padding $P$ (zeros added at each border).",
           r"<strong>Spatial size:</strong> $H_{out}=\lfloor(H-F+2P)/S\rfloor+1$, likewise $W_{out}$; with no padding, $\lfloor(p-k)/s\rfloor+1$ as in the lecture.",
           r"<strong>Depth and parameters:</strong> each filter is $F\times F\times D_{in}$ and makes one slice, so $D_{out}=K$; a layer has $K(F^2D_{in}+1)$ parameters."],
     math_=r"$$H_{out}=\Big\lfloor\frac{H-F+2P}{S}\Big\rfloor+1,\qquad D_{out}=K,\qquad \#\text{params}=K\big(F\cdot F\cdot D_{in}+1\big)$$",
     conn="<strong>Counting stamp positions.</strong> Pad the photo edge with a border of zeros and step the stamp across "
          "two pixels at a time; the number of places it lands is the width of the new map. Each colour channel of the "
          "photo gets its own slice of the stamp.",
     trap="Forgetting the input depth in the parameter count: a $3\\times3$ filter on an RGB photo has $3\\cdot3\\cdot3+1=28$ "
          "parameters, not 10. And $D_{out}$ is the number of filters, not $D_{in}$.",
     kind="PROPOSITION",
     statement=stmt("Size of a convolution layer's output.",
                    ["Input $H\\times W\\times D_{in}$; $K$ filters of size $F\\times F\\times D_{in}$; stride $S$, padding $P$.",
                     "Output: $H_{out}\\times W_{out}\\times K$ with",
                     ("$H_{out}=\\lfloor(H-F+2P)/S\\rfloor+1$, $W_{out}=\\lfloor(W-F+2P)/S\\rfloor+1$.", 1),
                     "Parameters: $F\\cdot F\\cdot D_{in}+1$ per filter, $K(F^2D_{in}+1)$ in all."],
                    "Week 9, Lecture 17; Tutorial 14"),
     hint="A stamp of width F walks across a padded row in steps of S. How many places does it land?",
     bd=[r"<strong>$H-F+2P$ = room to move.</strong> Padded width minus the filter's own width.",
         r"<strong>$/S+1$ = landings.</strong> Steps of size $S$, plus the starting position.",
         r"<strong>$D_{out}=K$ = one slice per filter.</strong> Each filter covers all $D_{in}$ channels at once."])

# ---------- 15.03 pooling ----------
PV = [["2", "4", "1", "0"], ["3", "9", "5", "2"], ["1", "1", "6", "8"], ["0", "2", "4", "4"]]
blk = lambda i, j: G1 if (i // 2 + j // 2) % 2 == 0 else "#ffffff"
card(3, cat="ARCHITECTURE", title="Pooling: Max and Average over 2 × 2 Blocks",
     parts=[N(48, 15, "feature map 4 × 4", 6.2),
            grid(20, 22, 4, 4, 14, PV, blk, 6.4),
            L(48, 22, 48, 78, 1.1), L(20, 50, 76, 50, 1.1),
            A(80, 40, 116, 29, 0.8), A(80, 60, 116, 71, 0.8),
            grid(120, 14, 2, 2, 14, [["9", "5"], ["2", "8"]], lambda i, j: G3, 6.4),
            grid(120, 58, 2, 2, 14, [["4.5", "2"], ["1", "5.5"]], lambda i, j: G1, 6.0),
            N(154, 25, "max pool", 6.2, "start"), N(154, 36, "2 × 2, stride 2", 6.0, "start"),
            N(154, 69, "average pool", 6.2, "start"), N(154, 80, "2 × 2, stride 2", 6.0, "start"),
            N(120, 104, "each depth slice is pooled on its own:  p × q × r → p/2 × q/2 × r", 6.0),
            N(120, 127, "max: zᵢⱼ = max of block (i, j);   average: zᵢⱼ = ¼ Σ block (i, j)", 6.2),
            N(120, 140, "no weights to learn: a fixed, hard-coded shrink", 6.2)],
     cap="A 4 × 4 map from the mango photo is cut into four 2 × 2 blocks. Max pooling keeps the largest response in each "
         "block, average pooling the mean; either way height and width halve and depth stays.",
     core=[r"<strong>Pooling:</strong> split each depth slice into $2\times2$ blocks (stride 2) and replace each block by one number.",
           r"<strong>Max or average:</strong> $z_{ij}=\max_{(a,b)\in B_{ij}}x_{ab}$ or $z_{ij}=\frac14\sum_{(a,b)\in B_{ij}}x_{ab}$.",
           r"<strong>Effect:</strong> $p\times q\times r\to\frac p2\times\frac q2\times r$; no parameters; it is hard-coded, and backprop passes through it (to the max entry, or equally to all four)."],
     math_=r"$$z_{ij}=\max_{(a,b)\in B_{ij}}x_{ab}\quad\text{or}\quad z_{ij}=\frac14\sum_{(a,b)\in B_{ij}}x_{ab},\qquad p\times q\times r\ \to\ \tfrac p2\times\tfrac q2\times r$$",
     conn="<strong>Is there a bruise somewhere here?</strong> After the bruise filter, the stall only needs to know whether "
          "each corner of the photo has a strong response, not its exact pixel. Max pooling keeps the strongest response "
          "per block and throws away the rest.",
     trap="Pooling across depth: pooling acts on each slice separately, so the number of channels is unchanged. Only "
          "height and width shrink.",
     kind="DEFINITION",
     statement=stmt("Pooling layer.",
                    ["Split each $p\\times q$ slice into disjoint $2\\times2$ blocks $B_{ij}$ (stride 2).",
                     "Max pooling: $z_{ij}=\\max_{(a,b)\\in B_{ij}}x_{ab}$; average pooling: $z_{ij}=\\frac14\\sum_{B_{ij}}x_{ab}$.",
                     "Each of the $r$ slices is pooled separately: $p\\times q\\times r\\to\\frac p2\\times\\frac q2\\times r$.",
                     "Pooling has no learnable parameters."],
                    "Week 9, Lecture 17"),
     hint="You only need to know whether each quarter of the photo shows a bruise. How do you shrink the map?",
     bd=[r"<strong>$B_{ij}$ = one 2 × 2 block.</strong> Blocks do not overlap when the stride is 2.",
         r"<strong>$\max$ = strongest response.</strong> Keeps whether a feature is present, not exactly where.",
         r"<strong>$\times r$ = depth kept.</strong> Each channel is pooled on its own."])

# ---------- 15.04 worked example (Tutorial 14) ----------
pad_fill = lambda i, j: G3 if i in (0, 6) or j in (0, 6) else "#ffffff"
MP = [["1", "1", "2", "4"], ["5", "6", "7", "8"], ["3", "2", "1", "0"], ["1", "2", "3", "4"]]
card(4, cat="WORKED EXAMPLE", title="Worked Example: Conv Output Size and Max Pooling (Tutorial 14)",
     parts=[grid(12, 22, 7, 7, 7, fill_fn=pad_fill),
            R(12, 22, 21, 21, "none", 1.1), R(26, 22, 21, 21, "none", 0.9, d="2 1.5"),
            N(36, 15, "padded 7 × 7", 6.0), N(36, 80, "P = 1 (grey), S = 2", 5.8),
            N(68, 27, "input 5 × 5 × 3", 6.0, "start"),
            N(68, 38, "K = 2,  F = 3", 6.0, "start"), N(68, 49, "S = 2,  P = 1", 6.0, "start"),
            N(68, 63, "(5 − 3 + 2)/2 + 1 = 3", 6.0, "start"),
            N(68, 74, "→ 3 × 3 × 2", 6.0, "start"),
            N(68, 88, "3·3·3 + 1 = 28", 6.0, "start"), N(68, 99, "per filter", 6.0, "start"),
            grid(152, 18, 4, 4, 11, MP, lambda i, j: G1 if (i // 2 + j // 2) % 2 == 0 else "#ffffff", 5.8),
            L(174, 18, 174, 62, 1.1), L(152, 40, 196, 40, 1.1),
            A(174, 66, 174, 77, 0.8), N(180, 74, "max 2 × 2", 5.8, "start"),
            grid(163, 80, 2, 2, 11, [["6", "8"], ["3", "4"]], lambda i, j: G3, 5.8),
            N(120, 128, "conv: 5 × 5 × 3 → 3 × 3 × 2, with 2 × 28 = 56 parameters", 6.4),
            N(120, 140, "pool: each 2 × 2 block keeps its max → [6 8; 3 4]", 6.4)],
     cap="Left: the 5 × 5 photo padded to 7 × 7; a 3 × 3 filter moving 2 pixels at a time lands 3 times per row. Right: "
         "max pooling the 4 × 4 map keeps 6, 8, 3 and 4.",
     core=[r"<strong>Given:</strong> input $5\times5\times3$, $K=2$ filters, $F=3$, $S=2$, $P=1$.",
           r"<strong>Size:</strong> $H_{out}=W_{out}=\frac{5-3+2}{2}+1=3$ and $D_{out}=K=2$, so the output is $3\times3\times2$; each filter has $3\cdot3\cdot3+1=28$ parameters.",
           r"<strong>Max pool</strong> $2\times2$, stride 2, on $\begin{bmatrix}1&1&2&4\\5&6&7&8\\3&2&1&0\\1&2&3&4\end{bmatrix}$: block maxima $\begin{bmatrix}6&8\\3&4\end{bmatrix}$."],
     math_=r"$$H_{out}=\frac{5-3+2\cdot1}{2}+1=3,\quad D_{out}=2,\quad 3\cdot3\cdot3+1=28;\qquad \mathrm{maxpool}\begin{bmatrix}1&1&2&4\\5&6&7&8\\3&2&1&0\\1&2&3&4\end{bmatrix}=\begin{bmatrix}6&8\\3&4\end{bmatrix}$$",
     conn="<strong>A tiny mango photo, by hand.</strong> A 5 × 5 colour photo of a mango, two 3 × 3 stamps stepping two "
          "pixels at a time over a zero border: 3 × 3 positions per stamp, two stamps, so a 3 × 3 × 2 result.",
     trap="Dropping the padding or the bias: without $P=1$ the size is $(5-3)/2+1=2$, and without the $+1$ the count is "
          "27 per filter. The filter's depth is 3 because the photo has 3 channels.",
     kind="WORKED EXAMPLE",
     statement=stmt("Tutorial 14.",
                    ["(a) Input $5\\times5\\times3$, $K=2$, $F=3$, $S=2$, $P=1$.",
                     ("$H_{out}=W_{out}=(5-3+2)/2+1=3$, $D_{out}=K=2$: output $3\\times3\\times2$.", 1),
                     ("Parameters per filter: $3\\cdot3\\cdot3+1=28$.", 1),
                     "(b) $2\\times2$ max pooling, stride 2, of the $4\\times4$ map gives $\\begin{bmatrix}6&8\\\\3&4\\end{bmatrix}$."],
                    "Tutorial 14, Problems 1–2"),
     hint="5 × 5 × 3 photo, two 3 × 3 filters, stride 2, padding 1. What size comes out, and how many weights per filter?",
     bd=[r"<strong>$5-3+2\cdot1$ = room to move.</strong> Padded width 7 minus filter width 3.",
         r"<strong>$/2+1=3$ = landings.</strong> Positions 0, 2, 4 of the padded row.",
         r"<strong>$3\cdot3\cdot3+1$ = one filter.</strong> Width × height × input depth, plus the bias."])

# ---------- 15.05 classifier vs fully convolutional ----------
def photo(x, y, s=26):
    return R(x, y, s, s, "#ffffff", 0.8) + mango(x + s / 2, y + s / 2 + 1, 6.5, True)


card(5, cat="ARCHITECTURE", title="End-to-End CNNs: Classifiers and Fully Convolutional Networks",
     parts=[photo(10, 16),
            A(38, 29, 46, 29, 0.7),
            R(48, 16, 6, 26, G2, 0.7), R(58, 20, 5, 18, G3, 0.7), R(67, 20, 6, 18, G2, 0.7), R(77, 24, 5, 10, G3, 0.7),
            N(65, 50, "conv–pool …", 5.8),
            A(85, 29, 95, 29, 0.7),
            "".join(C(100, 15 + 4 * i, 1.1, "#ffffff", 0.6) for i in range(8)), N(100, 50, "flatten", 5.8),
            "".join(node(118, 18 + 8 * i, 3) for i in range(4)), N(120, 59, "MLP", 5.8),
            "".join(L(101.5, 15 + 4 * i, 115, 18 + 8 * j, 0.25) for i in (0, 7) for j in range(4)),
            "".join(node(138, 21 + 8 * i, 3, G3 if i == 1 else "#ffffff") for i in range(3)),
            "".join(L(121, 18 + 8 * i, 135, 21 + 8 * j, 0.25) for i in range(4) for j in range(3)),
            N(145, 23, "raw", 5.8, "start"), N(145, 31, "ripe", 5.8, "start"), N(145, 39, "overripe", 5.8, "start"),
            N(232, 30, "classifier", 6.0, "end"),
            photo(10, 74),
            A(38, 87, 46, 87, 0.7),
            R(48, 74, 6, 26, G2, 0.7), R(60, 78, 6, 18, G2, 0.7), R(72, 82, 6, 10, G3, 0.7),
            R(84, 78, 6, 18, G2, 0.7), R(96, 74, 6, 26, G2, 0.7),
            P("M 51 73 Q 75 60 99 73", "none", 0.6, "2 1.5"), P("M 63 77 Q 75 68 87 77", "none", 0.6, "2 1.5"),
            N(66, 110, "encoder → decoder", 5.8),
            A(104, 87, 114, 87, 0.7),
            grid(116, 74, 6, 6, 4.33, fill_fn=lambda i, j: RIPE if (i, j) in MANGO_PX else "#ffffff"),
            N(148, 84, "p × q × K map:", 6.0, "start"), N(148, 95, "a label per pixel", 6.0, "start"),
            N(232, 88, "segmenter", 6.0, "end"),
            N(120, 127, "classify: conv → pool → … → flatten → MLP (LeNet, AlexNet, ResNet)", 6.0),
            N(120, 140, "segment: fully convolutional, p × q × r → p × q × K (FCN, U-Net)", 6.0)],
     cap="Top: conv and pool layers shrink the mango photo, flatten it, and an MLP picks raw, ripe or overripe. Bottom: "
         "a fully convolutional encoder–decoder (dashed skip links, as in U-Net) returns a map with a label for every pixel.",
     core=[r"<strong>Classifier:</strong> conv → pool → conv → pool → … → flatten → MLP → softmax; train all weights end to end by ERM with backprop (LeNet, AlexNet, ResNet, Inception).",
           r"<strong>Fully convolutional:</strong> no flatten or dense layer; the output is itself a grid, e.g. semantic segmentation: image in, image out.",
           r"<strong>U-Net:</strong> an encoder–decoder; the decoder upsamples back to $p\times q$ and outputs $K$ class scores per pixel, $p\times q\times K$."],
     math_=r"$$\underbrace{p\times q\times r\xrightarrow{\text{conv, pool}}\cdots\xrightarrow{\text{flatten}}\mathbb R^m\xrightarrow{\text{MLP}}\mathbb R^K}_{\text{classification}}\qquad \underbrace{p\times q\times r\xrightarrow{\text{encoder}}\cdots\xrightarrow{\text{decoder}}p\times q\times K}_{\text{segmentation}}$$",
     conn="<strong>Grade the mango, or outline it.</strong> The classifier answers one question per photo: raw, ripe or "
          "overripe. The segmenter colours every pixel as mango, bruise or background, for example to measure how much of "
          "the skin is bruised.",
     trap="Expecting a classifier CNN to locate things: flattening throws away the layout. For a per-pixel answer, keep "
          "the network fully convolutional so the output stays a $p\\times q$ grid.",
     kind="DEFINITION",
     statement=stmt("End-to-end CNN architectures.",
                    ["Classification: stacked conv and pool layers, then flatten and an MLP with $K$ outputs;",
                     ("all weights are learnt together by ERM (LeNet, AlexNet, ResNet, Inception).", 1),
                     "Fully convolutional (semantic segmentation): only conv, pool and upsampling layers;",
                     ("an encoder–decoder (U-Net) maps $p\\times q\\times r$ to $p\\times q\\times K$, one label per pixel.", 1)],
                    "Week 9, Lecture 17"),
     hint="One answer per mango photo, or one answer per pixel. Which layer do you have to drop for the second?",
     bd=[r"<strong>$\xrightarrow{\text{flatten}}\mathbb R^m$ = forget the layout.</strong> The grid becomes one long vector for the MLP.",
         r"<strong>$\mathbb R^K$ = class scores.</strong> One per grade; softmax turns them into probabilities.",
         r"<strong>$p\times q\times K$ = per-pixel scores.</strong> The decoder restores the photo's size."])

STORY = {
    61501: ("STORY 15 · STEP 1 · LOCAL AND SHARED", "A CNN is an <b>MLP with two hard constraints</b>: local receptive fields and shared weights.",
            [[61402, "the MLP"], [61406, "trained by backprop"]], [[61502, "how big is the output"]]),
    61502: ("STORY 15 · STEP 2 · SIZES", "Output <b>(H − F + 2P)/S + 1</b> wide and K deep; F·F·Dᵢₙ + 1 weights per filter.",
            [[61501, "the conv layer"]], [[61503, "shrink with pooling"], [61504, "worked example"]]),
    61503: ("STORY 15 · STEP 3 · POOLING", "<b>Max or average</b> over 2 × 2 blocks halves height and width and keeps depth.",
            [[61502, "conv sizes"]], [[61504, "worked example"]]),
    61504: ("STORY 15 · STEP 4 · TUTORIAL 14", "5 × 5 × 3 with K = 2, F = 3, S = 2, P = 1 gives <b>3 × 3 × 2</b>; max pool gives [6 8; 3 4].",
            [[61502, "size formula"], [61503, "pooling"]], [[61505, "whole networks"]]),
    61505: ("STORY 15 · STEP 5 · WHOLE NETWORKS", "Conv–pool stacks end in an <b>MLP</b> (classify) or stay <b>fully convolutional</b> (segment).",
            [[61504, "the layers"], [61402, "the MLP head"]], [[61601, "next: sequences and RNNs"]]),
}
