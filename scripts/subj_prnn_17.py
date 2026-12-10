"""PRNN topic 17: attention and transformers (Week 10, Lectures 19-20).
Mango stall: the daily colour record of one mango (one reading per day until sale) is the sequence; attention decides
which days matter for today's call."""
import math, re
from prnn_lib import *

T17 = 17
CARDS = []
def card(k, **kw): CARDS.append(make(T17, k, **kw))

_HW = dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ", [667, 667, 722, 722, 667, 611, 778, 722, 278, 500, 667, 556, 833, 722, 778,
                                                 667, 778, 722, 667, 611, 722, 667, 944, 667, 667, 611]))
_HW.update(zip("abcdefghijklmnopqrstuvwxyz", [556, 556, 500, 556, 556, 278, 556, 556, 222, 222, 500, 222, 833, 556, 556,
                                              556, 556, 333, 500, 278, 556, 500, 722, 500, 500, 500]))
_HW.update({" ": 278, "(": 333, ")": 333, "[": 278, "]": 278, "/": 278, ",": 278, ".": 278, "=": 584, "+": 584,
            "−": 584, "…": 1000, "θ": 556, "ψ": 700})


def _w(s, sz):
    """approximate Helvetica advance width, used to place hand-made subscripts"""
    return sum(0 if "\u0300" <= ch <= "\u036f" else _HW.get(ch, 556 if ch.isdigit() else (380 if "\u2080" <= ch <= "\u209c" or "\u1d62" <= ch <= "\u1d6a" else 600))
               for ch in s) / 1000 * sz


def _lint_w(s, sz):
    """the build script's own width estimate (it counts a combining accent as a full letter)"""
    return sum(0.32 if ch in "il.,:;|!'()[] ₁₂₃₄₅₆₇₈₉₀ᵢⱼₖₜ" else 0.56 for ch in s) * sz


def rich(x, y, segs, sz=6.6, a="middle"):
    """a label with hand-made subscripts/superscripts for letters Unicode lacks (q, z, θ, ψ):
    segs = ["text", ("q", "s"), ("2k/d", "^"), ...]"""
    parts = []
    for sg in segs:   # words are placed one by one, so SVG's collapsing of spaces cannot shift what follows
        if isinstance(sg, str):
            parts += [(w, "") for w in re.split(r"( +)", sg) if w]
        else:
            parts.append(sg)
    small = sz * 0.74
    adv = lambda s, z: max(_w(s, z), _lint_w(s, z) - 1.45)   # never closer than the build's overlap check allows
    width = sum(adv(s, small if md else sz) for s, md in parts)
    x0 = x - width / 2 if a == "middle" else (x - width if a == "end" else x)
    out = ""
    for s, md in parts:
        z = small if md else sz
        dy = 2.0 if md == "s" else (-4.6 if md == "^" else 0)
        if s.strip():
            out += N(x0, y + dy, s, z, "start")
        x0 += adv(s, z)
    return out


def shade(i):
    """fill for the mango on day i (0..4): it ripens from white to grey"""
    return [RAW, G1, G3, G4, RIPE][i]


def day_mango(x, y, i, r=4.2):
    return E(x, y, r * 1.25, r, -25, shade(i), 0.8) + L(x + 1.2, y - r, x + 2.6, y - r - 2.2, 0.8)


# ---------- 17.01 seq2seq attention ----------
BX = [16, 44, 72, 100, 128]          # encoder boxes (left x), width 20, y 60..72
AL = [0.05, 0.10, 0.15, 0.45, 0.25]  # attention weights for today's call
PX, PY = 110, 30                     # the ⊕ that mixes the states
parts = []
for i, bx in enumerate(BX):
    cx = bx + 10
    parts += [box(bx, 60, 20, 12, f"h{'₁₂₃₄₅'[i]}", 6.6), day_mango(cx, 90, i),
              A(cx, 84, cx, 73, 0.7), N(cx, 105, f"x{'₁₂₃₄₅'[i]}", 6.6)]
    if i < 4:
        parts.append(A(bx + 20, 66, bx + 28, 66, 0.7))
    dx, dy = PX - cx, PY - 60
    k = 4.6 / math.hypot(dx, dy)
    parts.append(L(cx, 60, PX - dx * k, PY - dy * k, min(1.2, 0.35 + 1.9 * AL[i])))
lab = [(23, 54, "αₛ₁", "end"), (48, 50, "αₛ₂", "end"), (74, 46, "αₛ₃", "end"), (107, 50, "αₛ₄", "end"), (136, 52, "αₛ₅", "start")]
parts += [N(x, y, s, 6.2, a) for x, y, s, a in lab]
parts += [C(PX, PY, 4.6, "#ffffff", 0.9), L(PX - 2.6, PY, PX + 2.6, PY, 0.8), L(PX, PY - 2.6, PX, PY + 2.6, 0.8),
          N(PX - 7, PY - 6, "cₛ", 6.6, "end"),
          A(PX + 4.6, PY, 159, PY, 0.9), box(160, 22, 40, 16, "decoder F", 6.4),
          A(180, 22, 180, 9, 0.9), N(184, 11, "yₛ: ripe today?", 6.2, "start"),
          A(212, 54, 201, 38, 0.8), N(214, 58, "yₛ₋₁", 6.2, "start"),
          L(148, 66, 170, 38.5, 0.7, "3 2"), N(150, 82, "no attention: only h₅", 6.0, "start"),
          N(82, 115, "daily colour record of one mango, day 1 … 5", 6.2),
          N(120, 128, "cₛ = Σₜ αₛₜ hₜ,   αₛₜ ≥ 0,   Σₜ αₛₜ = 1", 6.8),
          N(120, 140, "yₛ = F(yₛ₋₁, cₛ): a fresh weighting at every output step s", 6.6)]
card(1, cat="ARCHITECTURE", title="Attention in Seq2Seq: a Weighted Look Back at Every Encoder State",
     parts=parts,
     cap="Five days of one mango's colour are encoded into states h₁…h₅. For today's call the decoder mixes them with "
         "weights αₛₜ (thicker line, larger weight) into cₛ, instead of relying on the last state h₅ alone (dashed).",
     core=[r"<strong>Plain seq2seq:</strong> an RNN encoder reads $x_1,\dots,x_T$ and hands the decoder only its last state $h_T$; early days must survive $T$ steps of squeezing.",
           r"<strong>Attention:</strong> keep every encoder state and, at each decoder step $s$, form $c_s=\sum_{t=1}^T\alpha_{s,t}h_t$ with $\alpha_{s,t}\ge0$, $\sum_t\alpha_{s,t}=1$ (a softmax of learnt scores).",
           r"<strong>Decoder:</strong> $y_s=F(y_{s-1},c_s)$; the weights are recomputed for every output, so each output can look at different days."],
     math_=r"$$y_s=F\Big(y_{s-1},\ \sum_{t=1}^{T}\alpha_{s,t}\,h_t\Big),\qquad \alpha_{s,t}\ge0,\ \ \sum_{t=1}^T\alpha_{s,t}=1$$",
     conn="<strong>Which days matter for today's call?</strong> The vendor's notebook has one colour reading per day. "
          "Instead of trusting only yesterday's summary, flip back through the whole notebook and weigh each day by how "
          "useful it is for the question asked now.",
     trap="Thinking the weights are fixed per input day: $\\alpha_{s,t}$ depends on the output step $s$ too, so the same "
          "day can matter a lot for one prediction and not at all for the next.",
     kind="DEFINITION",
     statement=stmt("Attention in an encoder–decoder.",
                    ["Let an encoder map $x_1,\\dots,x_T$ to states $h_1,\\dots,h_T$.",
                     "At decoder step $s$, attention weights $\\alpha_{s,t}\\ge0$ with $\\sum_t\\alpha_{s,t}=1$ give the context",
                     ("$c_s=\\sum_{t=1}^T\\alpha_{s,t}h_t$,", 1),
                     "and the decoder outputs $y_s=F(y_{s-1},c_s)$ instead of using $h_T$ alone."],
                    "Week 10, Lecture 19"),
     hint="The decoder used to see only the last day's summary. What does it see with attention, and how are the days combined?",
     bd=[r"<strong>$h_t$ = day $t$'s encoder state.</strong> All of them are kept, not only $h_T$.",
         r"<strong>$\alpha_{s,t}$ = how much day $t$ matters now.</strong> Nonnegative, summing to one over the days.",
         r"<strong>$c_s=\sum_t\alpha_{s,t}h_t$ = the context.</strong> A weighted average fed to the decoder with $y_{s-1}$."])

# ---------- 17.02 self-attention ----------
AW = [0.06, 0.08, 0.12, 0.34, 0.40]
parts = [R(10, 24, 26, 50, G1, 0.9)]
for r_ in range(1, 5):
    parts.append(L(10, 24 + 10 * r_, 36, 24 + 10 * r_, 0.4))
parts += [N(23, 18, "X", 7), N(23, 84, "T × d", 6.2), N(23, 92, "row t = day t", 5.8)]
for yy, nm, sub in [(18, "Q = XW", "q"), (42, "K = XW", "k"), (66, "V = XW", "v")]:
    parts += [R(52, yy, 36, 14, "#ffffff", 0.9, 2), rich(70, yy + 9.5, [nm, (sub, "s")], 6.4), A(37, 49, 51, yy + 7, 0.6)]
# score bars for today's row (day 5)
x0b, base = 108, 74
for j, a_ in enumerate(AW):
    xb = x0b + j * 13
    parts += [R(xb, base - 110 * a_, 8, 110 * a_, G3 if j == 4 else G2, 0.7), N(xb + 4, base + 8, str(j + 1), 6.0)]
parts += [L(104, base, 174, base, 0.8), N(141, 92, "day j", 6.0),
          N(141, 14, "α₅ⱼ = softmax(q₅kⱼᵀ / √dₖ)", 6.4),
          A(89, 25, 104, 32, 0.6), A(89, 49, 104, 46, 0.6)]
# output Z with row 5 shaded
parts += [R(200, 24, 26, 50, G1, 0.9), R(200, 64, 26, 10, G3, 0.6)]
for r_ in range(1, 5):
    parts.append(L(200, 24 + 10 * r_, 226, 24 + 10 * r_, 0.4))
parts += [N(213, 18, "Z", 7), N(213, 84, "T × dᵥ", 6.2), A(176, 62, 199, 68, 0.8),
          P("M 70 81 L 70 104 L 213 104 L 213 92", "none", 0.7, ar=True),
          N(141, 114, "z₅ = Σⱼ α₅ⱼ vⱼ  (values mixed by the weights)", 6.2),
          N(120, 128, "Z = softmax(QKᵀ / √dₖ) V   (softmax along each row)", 6.8),
          N(120, 140, "X: T × d  →  Z: T × dᵥ;  every day attends to every day", 6.6)]
card(2, cat="ARCHITECTURE", title="Self-Attention: softmax(QKᵀ/√dₖ)V",
     parts=parts,
     cap="Each day of the colour record X is projected to a query, a key and a value. Day 5's query is compared with "
         "every key, the scaled scores go through a softmax (bars), and day 5's output z₅ is the weighted mix of the values.",
     core=[r"<strong>Projections:</strong> stack the $T$ tokens as rows of $X\in\mathbb R^{T\times d}$; $Q=XW_q$, $K=XW_k$, $V=XW_v$ with $W_q,W_k\in\mathbb R^{d\times d_k}$, $W_v\in\mathbb R^{d\times d_v}$, all learnt.",
           r"<strong>One row:</strong> for query $q$, scores $s_j=qk_j^\top$ measure similarity to every token; $\hat s=s/\sqrt{d_k}$; $\alpha=\mathrm{softmax}(\hat s)\in\mathbb R^T$; output $\sum_j\alpha_jv_j$.",
           r"<strong>All rows at once:</strong> $Z=\mathrm{softmax}(QK^\top/\sqrt{d_k})\,V$, row-wise softmax, mapping $X_{T\times d}\to Z_{T\times d_v}$."],
     math_=r"$$\mathrm{Attention}(Q,K,V)=\mathrm{softmax}\Big(\frac{QK^\top}{\sqrt{d_k}}\Big)V,\qquad Q=XW_q,\ K=XW_k,\ V=XW_v$$",
     conn="<strong>Each day asks the others.</strong> Day 5 asks 'who looks like what I need?' (query), every day "
          "advertises what it holds (key), and day 5 takes a blend of their readings (values) weighted by how well "
          "the two match.",
     trap="Dividing by $d_k$ or forgetting the scale: it is $\\sqrt{d_k}$, because a dot product of $d_k$ unit-variance "
          "terms has variance $d_k$; unscaled scores saturate the softmax and kill its gradients.",
     kind="DEFINITION",
     statement=stmt("Scaled dot-product self-attention.",
                    ["Let $X\\in\\mathbb R^{T\\times d}$ hold the tokens $x_1,\\dots,x_T$ as rows, and $W_q,W_k\\in\\mathbb R^{d\\times d_k}$, $W_v\\in\\mathbb R^{d\\times d_v}$.",
                     "With $Q=XW_q$, $K=XW_k$, $V=XW_v$, self-attention is",
                     ("$Z=\\mathrm{softmax}\\big(QK^\\top/\\sqrt{d_k}\\big)V\\in\\mathbb R^{T\\times d_v}$,", 1),
                     "the softmax taken along each row; row $i$ is $\\sum_j\\alpha_{ij}v_j$."],
                    "Week 10, Lecture 19"),
     hint="Three learnt projections of the same record, one similarity table, one softmax. Write the formula and its shapes.",
     bd=[r"<strong>$QK^\top$ = the $T\times T$ similarity table.</strong> Entry $(i,j)$: how well day $i$'s query matches day $j$'s key.",
         r"<strong>$/\sqrt{d_k}$ = keep scores moderate.</strong> Stops the softmax from saturating as $d_k$ grows.",
         r"<strong>$\mathrm{softmax}(\cdot)V$ = weighted mix of values.</strong> Each row's weights sum to one."])

# ---------- 17.03 multi-head attention ----------
parts = [R(8, 42, 18, 44, G1, 0.9), N(17, 36, "X", 7), N(17, 96, "T × d", 6.0)]
heads = [(22, "head 1: last few days", "z₁"), (48, "head 2: harvest day", "z₂"), (90, "head m: dark spots", "zₘ")]
for yy, lab, z in heads:
    parts += [A(27, 64, 37, yy + 6, 0.6), box(38, yy, 64, 13, lab, 5.8), A(103, yy + 6.5, 113, yy + 6.5, 0.6)]
parts.append(N(70, 78, "⋮", 7))
for i, (yy, lab, z) in enumerate(heads):
    xx = 114 + i * 14 if i < 2 else 150
    parts += [R(xx, 30, 12, 60, G2 if i != 1 else G3, 0.8), N(xx + 6, 25, z, 6.4)]
parts += [N(144, 62, "…", 7), brace_h(114, 162, 98, "", 6), N(138, 110, "T × m dᵥ", 6.0),
          N(172, 63, "×", 8), R(180, 45, 22, 26, G1, 0.9), rich(191, 61, ["W", ("z", "s")], 6.8),
          N(191, 82, "m dᵥ × dᵥ", 5.8), N(208, 63, "=", 8),
          R(214, 30, 14, 60, G3, 0.8), N(221, 25, "Z", 6.8), N(221, 100, "T × dᵥ", 5.8),
          rich(120, 128, ["MHA(X) = [z₁ z₂ … zₘ] W", ("z", "s"), ",   zⱼ = Attentionⱼ(X)"], 6.8),
          N(120, 140, "(T × m dᵥ)(m dᵥ × dᵥ) = T × dᵥ;  each head has its own projections", 6.2)]
card(3, cat="ARCHITECTURE", title="Multi-Head Attention: Several Looks, Concatenated and Mixed",
     parts=parts,
     cap="m attention heads read the same colour record, each with its own projections, so each can attend to "
         "something different. Their outputs z₁…zₘ are placed side by side and multiplied by a learnt mixing matrix back to width dᵥ.",
     core=[r"<strong>Heads:</strong> learn $m$ separate attention projections $(W_q^j,W_k^j,W_v^j)$ on the same $X$; $z_j=\mathrm{Attention}_j(X)\in\mathbb R^{T\times d_v}$.",
           r"<strong>Concatenate:</strong> $[z_1\cdots z_m]\in\mathbb R^{T\times md_v}$ keeps every head's view of every token.",
           r"<strong>Mix:</strong> $\mathrm{MHA}(X)=[z_1\cdots z_m]W_z$ with $W_z\in\mathbb R^{md_v\times d_v}$ learnt, giving $T\times d_v$ again."],
     math_=r"$$\mathrm{MHA}(X)=\underbrace{\big[z_1\ \cdots\ z_m\big]}_{T\times md_v}\ \underbrace{W_z}_{md_v\times d_v}\in\mathbb R^{T\times d_v},\qquad z_j=\mathrm{Attention}_j(X)$$",
     conn="<strong>Several inspectors, one verdict.</strong> One inspector checks the last few days, another compares "
          "with the harvest day, a third looks for dark spots. Their notes are laid side by side and summarised into one "
          "report per day.",
     trap="Averaging the heads: they are concatenated and then multiplied by a learnt $W_z$; shapes are "
          "$(T\\times md_v)(md_v\\times d_v)$, not $(T\\times d_v)$ summed $m$ times.",
     kind="DEFINITION",
     statement=stmt("Multi-head attention.",
                    ["Let $z_j=\\mathrm{Attention}_j(X)\\in\\mathbb R^{T\\times d_v}$, $j=1,\\dots,m$, each with its own learnt $W_q^j,W_k^j,W_v^j$.",
                     "Multi-head attention is",
                     ("$\\mathrm{MHA}(X)=[z_1\\ \\cdots\\ z_m]\\,W_z$, with $W_z\\in\\mathbb R^{md_v\\times d_v}$,", 1),
                     "so $\\mathrm{MHA}(X)\\in\\mathbb R^{T\\times d_v}$."],
                    "Week 10, Lecture 19"),
     hint="One attention picks one pattern of days. How do you let the model watch several patterns, and what are the shapes?",
     bd=[r"<strong>$z_j$ = head $j$'s output.</strong> One full self-attention with its own projections.",
         r"<strong>$[z_1\cdots z_m]$ = side by side.</strong> Width $md_v$; nothing is averaged away.",
         r"<strong>$W_z$ = the mixer.</strong> Learnt $md_v\times d_v$ matrix that maps back to width $d_v$."])

# ---------- 17.04 batch norm vs layer norm ----------
def ngrid(x, y, hl_col=None, hl_row=None):
    def fl(i, j):
        if hl_col is not None and j == hl_col: return G3
        if hl_row is not None and i == hl_row: return G3
        return "#ffffff"
    return grid(x, y, 6, 5, 9, None, fl)

parts = [ngrid(42, 28, hl_col=2), ngrid(148, 28, hl_row=1),
         N(69, 16, "batch norm", 6.8), N(175, 16, "layer norm", 6.8),
         N(69, 82, "features →", 5.8), N(175, 82, "features →", 5.8),
         N(38, 51, "mangoes", 5.8, "end"), N(38, 59, "in batch ↓", 5.8, "end"),
         N(69, 94, "μ, σ of one feature", 6.2), N(69, 103, "over the batch", 6.2),
         N(175, 94, "μ, σ of one mango", 6.2), N(175, 103, "over its features", 6.2),
         N(120, 114, "then γ, β (learnt) rescale and shift", 6.2),
         N(120, 128, "ẑ = γ (z − μ) / σ + β,   μ = (1/B) Σᵢ zᵢ,  σ² = Var(zᵢ)", 6.8),
         N(120, 140, "γ = σ, β = μ undoes it; transformers use layer norm", 6.4)]
card(4, cat="REGULARISATION", title="Batch Norm and Layer Norm: ẑ = γ(z − μ)/σ + β",
     parts=parts,
     cap="Hidden activations z for a batch of mangoes (rows) and features (columns). Batch norm standardises each "
         "feature over the batch (shaded column); layer norm standardises each mango over its features (shaded row).",
     core=[r"<strong>Why:</strong> $h_\theta(x)=w_2\sigma(w_1x)=w_2z$; we regularise $\theta$, and normalisation regularises the activations $z$ (it also counters covariate shift between layers).",
           r"<strong>Batch norm:</strong> $\mu_z=\frac1B\sum_iz_i$, $\sigma_z^2=\mathrm{Var}(z_i)$ over the $B$ examples of the batch, per feature; then $\hat z=\gamma\frac{z-\mu_z}{\sigma_z}+\beta$.",
           r"<strong>Layer norm:</strong> the same formula with $\mu,\sigma$ computed across the dimensions of one example; $\gamma,\beta$ are learnt, and $\gamma=\sigma$, $\beta=\mu$ undoes the normalisation."],
     math_=r"$$\hat z=\gamma\,\frac{z-\mu_z}{\sigma_z}+\beta,\qquad \mu_z=\frac1B\sum_{i=1}^Bz_i,\quad \sigma_z^2=\mathrm{Var}(z_i),\quad \gamma,\beta\ \text{learnt}$$",
     conn="<strong>Grading on the same scale.</strong> Colour readings drift with the light each morning. Re-centre "
          "and re-scale them, either across today's crate (batch) or across one mango's own readings (layer), before "
          "the next stage judges them.",
     trap="Swapping the axes: batch norm averages one feature over the examples of a batch (so it depends on batch "
          "size); layer norm averages over the features of one example (so it works with batch size 1 and in transformers).",
     kind="DEFINITION",
     statement=stmt("Batch and layer normalisation.",
                    ["Let $z$ be an activation and $\\gamma,\\beta$ learnt parameters. Normalisation replaces $z$ by",
                     ("$\\hat z=\\gamma\\,(z-\\mu_z)/\\sigma_z+\\beta$.", 1),
                     "Batch norm: $\\mu_z,\\sigma_z$ are the mean and standard deviation over the examples of the batch.",
                     "Layer norm: $\\mu_z,\\sigma_z$ are taken across the dimensions of a single example."],
                    "Week 10, Lecture 19"),
     hint="Same formula, two choices of which numbers to average. Which axis does each norm use?",
     bd=[r"<strong>$(z-\mu_z)/\sigma_z$ = standardise.</strong> Zero mean, unit spread over the chosen axis.",
         r"<strong>$\mu_z,\sigma_z$ = batch or features.</strong> Over the batch for BN, over one example's features for LN.",
         r"<strong>$\gamma,\beta$ = learnt scale and shift.</strong> Let the network restore any range it needs."])

# ---------- 17.05 transformer block ----------
def plus(x, y, r=4):
    return C(x, y, r, "#ffffff", 0.8) + L(x - 2.3, y, x + 2.3, y, 0.7) + L(x, y - 2.3, x, y + 2.3, 0.7)

Y0 = 66   # main line
parts = [N(10, Y0 + 2.5, "x", 7), A(14, Y0, 19, Y0, 0.7),
         R(20, Y0 - 9, 22, 18, G1, 0.9, 2), N(31, Y0 - 1, "input", 5.6), N(31, Y0 + 6, "embed", 5.6),
         A(42, Y0, 47, Y0, 0.7), plus(51, Y0), A(51, Y0 + 16, 51, Y0 + 4.5, 0.7), N(51, Y0 + 24, "PE", 6.0),
         A(55, Y0, 63, Y0, 0.7),
         box(64, Y0 - 9, 24, 18, "MHA", 6.4), A(88, Y0, 95, Y0, 0.7), plus(99, Y0),
         P(f"M 59 {Y0} L 59 {Y0 - 22} L 99 {Y0 - 22} L 99 {Y0 - 4.5}", "none", 0.8, ar=True),
         A(103, Y0, 108, Y0, 0.7), box(109, Y0 - 9, 18, 18, "LN", 6.4),
         A(127, Y0, 135, Y0, 0.7), box(136, Y0 - 9, 22, 18, "FCL", 6.4), A(158, Y0, 165, Y0, 0.7), plus(169, Y0),
         P(f"M 131 {Y0} L 131 {Y0 - 22} L 169 {Y0 - 22} L 169 {Y0 - 4.5}", "none", 0.8, ar=True),
         A(173, Y0, 178, Y0, 0.7), box(179, Y0 - 9, 18, 18, "LN", 6.4),
         A(197, Y0, 203, Y0, 0.7), R(204, Y0 - 9, 24, 18, G2, 0.9, 2), N(216, Y0 - 1, "linear", 5.6), N(216, Y0 + 6, "softmax", 5.6),
         A(216, Y0 - 9, 216, Y0 - 24, 0.7), N(216, Y0 - 28, "ŷ", 7),
         N(79, Y0 - 26, "residual", 5.8), N(150, Y0 - 26, "residual", 5.8),
         brace_h(57, 199, Y0 + 22, "", 6, up=True), N(128, Y0 + 34, "one block; stack N of them", 6.2),
         N(10, 20, "x: daily colour record, ŷ: ripe call", 6.0, "start"),
         N(120, 128, "h = LN(x̂ + MHA(x̂)),   out = LN(h + FCL(h))", 6.8),
         N(120, 140, "x̂ = embed(x) + PE;  N blocks, then linear + softmax", 6.6)]
card(5, cat="ARCHITECTURE", title="The Transformer Block: MHA, Residual, LayerNorm, FCL",
     parts=parts,
     cap="The colour record is embedded and given positional codes, then passes through blocks of multi-head attention "
         "and a fully connected layer, each wrapped in a residual connection and a layer norm. A linear layer and softmax give the call ŷ.",
     core=[r"<strong>Input:</strong> learnt embeddings of the tokens plus positional embeddings, $\hat x=\mathrm{embed}(x)+\mathrm{PE}$.",
           r"<strong>Block:</strong> $h=\mathrm{LN}(\hat x+\mathrm{MHA}(\hat x))$, then $\mathrm{out}=\mathrm{LN}(h+\mathrm{FCL}(h))$: each sub-layer has a residual (skip) path and a layer norm.",
           r"<strong>Stack and read out:</strong> several blocks are stacked one on top of another; a final linear layer and softmax give $\hat y$."],
     math_=r"$$h=\mathrm{LN}\big(\hat x+\mathrm{MHA}(\hat x)\big),\qquad \mathrm{out}=\mathrm{LN}\big(h+\mathrm{FCL}(h)\big),\qquad \hat y=\mathrm{softmax}(W\,\mathrm{out})$$",
     conn="<strong>An assembly line for the record.</strong> At each station the days first compare notes (MHA), then "
          "each day is processed on its own (FCL); a copy of the input skips each station and is added back, and the "
          "result is re-scaled before the next station.",
     trap="Dropping the residual adds: each sub-layer outputs $x+\\mathrm{SubLayer}(x)$ before the norm. Without them deep "
          "stacks train badly, exactly as without the additive path in an LSTM.",
     kind="DEFINITION",
     statement=stmt("Transformer encoder block.",
                    ["Input: $\\hat x=\\mathrm{embed}(x)+\\mathrm{PE}$ (token embeddings plus positional embeddings).",
                     "One block maps $\\hat x\\mapsto$",
                     ("$h=\\mathrm{LN}(\\hat x+\\mathrm{MHA}(\\hat x))$, $\\ \\mathrm{out}=\\mathrm{LN}(h+\\mathrm{FCL}(h))$.", 1),
                     "Blocks are stacked; a linear layer with softmax produces $\\hat y$."],
                    "Week 10, Lecture 19"),
     hint="Name the boxes from input to output, and say where the two skip connections and the two norms go.",
     bd=[r"<strong>$\mathrm{MHA}(\hat x)$ = days talk to each other.</strong> The only place where tokens mix.",
         r"<strong>$\hat x+\cdot$ = residual.</strong> Adds the input back so gradients have a direct path.",
         r"<strong>$\mathrm{LN},\ \mathrm{FCL}$ = normalise, then per-token MLP.</strong> FCL acts on each day separately."])

# ---------- 17.06 sinusoidal positional embedding ----------
X0, X1 = 52, 226
ID = 150                      # the day shown
rows = [(30, 0.30, math.sin, "k = 0, sin"), (58, 0.30, math.cos, "k = 0, cos"), (98, 0.075, math.sin, "k = d/2 − 1, sin")]
parts = [A(X0, 112, X1, 112, 0.9), N(X1, 121, "day i →", 6.2, "end")]
for yc, fr, fn, lab in rows:
    parts += [L(X0, yc, X1, yc, 0.3, "1 2"), curve(lambda x, yc=yc, fr=fr, fn=fn: yc - 9 * fn(fr * (x - X0)), X0, X1, 1.0, n=120),
              N(X0 - 3, yc + 2.5, lab, 5.8, "end")]
    v = yc - 9 * fn(fr * (ID - X0))
    parts.append(C(ID, v, 1.8))
parts += [N(30, 80, "⋮", 7), L(ID, 17, ID, 112, 0.7, "3 2"), N(ID, 12, "day i: read the dots → t̂ᵢ ∈ ℝᵈ", 6.0)]
parts += [rich(120, 129, ["t̂(i,2k) = sin(i / N", ("2k/d", "^"), "),   t̂(i,2k+1) = cos(i / N", ("2k/d", "^"), ")"], 6.6),
          N(120, 141, "x̂ᵢ = xᵢ + t̂ᵢ  (fixed, same width d; slower waves for larger k)", 6.4)]
card(6, cat="ARCHITECTURE", title="Positional Embeddings: Sinusoids Tell Attention the Order",
     parts=parts,
     cap="Each coordinate pair of the code is a sine and a cosine of the day number, with slower waves for higher "
         "coordinates. Reading all the waves at day i (dots) gives the vector t̂ᵢ that is added to that day's input.",
     core=[r"<strong>Problem:</strong> attention treats $\{x_1,\dots,x_T\}$ as a set; the order that an RNN gets for free is lost. Appending a scalar $t$ would be drowned out in high dimension.",
           r"<strong>Fix:</strong> map the position to a fixed vector $f:i\mapsto\hat t_i\in\mathbb R^d$ and add it: $\hat x_i=x_i+\hat t_i$.",
           r"<strong>Sinusoidal choice:</strong> $\hat t(i,2k)=\sin(i/N^{2k/d})$, $\hat t(i,2k+1)=\cos(i/N^{2k/d})$: many frequencies, so nearby days get similar codes and every day a distinct one."],
     math_=r"$$\hat t(i,2k)=\sin\!\Big(\frac{i}{N^{2k/d}}\Big),\qquad \hat t(i,2k+1)=\cos\!\Big(\frac{i}{N^{2k/d}}\Big),\qquad \hat x_i=x_i+\hat t_i$$",
     conn="<strong>A date stamp the inspectors can read.</strong> Shuffle the notebook pages and attention would not "
          "notice. So each page gets a stamp made of clock hands turning at different speeds; the pattern of hands "
          "tells which day it is.",
     trap="Concatenating the code or using the raw index: the code is added, has the same width $d$ as $x_i$, and is "
          "fixed (not learnt) in the sinusoidal version. In the lecture the coordinate index is written $t$; here it is $k$, "
          "to keep $t$ for time.",
     kind="DEFINITION",
     statement=stmt("Sinusoidal positional embedding.",
                    ["Self-attention is invariant to the order of $x_1,\\dots,x_T$.",
                     "Define $\\hat t_i\\in\\mathbb R^d$ by, for $k=0,\\dots,d/2-1$,",
                     ("$\\hat t(i,2k)=\\sin(i/N^{2k/d})$, $\\ \\hat t(i,2k+1)=\\cos(i/N^{2k/d})$,", 1),
                     "and feed $\\hat x_i=x_i+\\hat t_i$ to the transformer."],
                    "Week 10, Lecture 20"),
     hint="Attention can't tell day 2 from day 5. What fixed vector do you add to each day, and how is it built?",
     bd=[r"<strong>$i$ = the position (day).</strong> The argument of every wave.",
         r"<strong>$N^{2k/d}$ = the wavelength.</strong> Grows with $k$: early coordinates turn fast, later ones slowly.",
         r"<strong>$x_i+\hat t_i$ = stamped input.</strong> Same width $d$, added, not learnt."])

STORY = {
    61701: ("STORY 17 · STEP 1 · LOOK BACK", "Keep every encoder state and let the decoder take a <b>weighted average</b> Σ αₜhₜ.",
            [[61606, "LSTM encoders"], [61601, "the RNN cell"]], [[61702, "self-attention"]]),
    61702: ("STORY 17 · STEP 2 · SELF-ATTENTION", "Queries, keys and values: <b>softmax(QKᵀ/√dₖ)V</b>, every day against every day.",
            [[61701, "attention weights"], [60904, "softmax"]], [[61703, "several heads"]]),
    61703: ("STORY 17 · STEP 3 · HEADS", "Run m attentions, <b>concatenate</b>, and mix with a learnt matrix.",
            [[61702, "one head"]], [[61704, "normalisation"], [61705, "the block"]]),
    61704: ("STORY 17 · STEP 4 · NORMALISE", "Standardise activations over the batch or over the features; <b>γ, β</b> learnt.",
            [[61101, "regularisation"], [61703, "MHA outputs"]], [[61705, "inside the block"]]),
    61705: ("STORY 17 · STEP 5 · THE BLOCK", "<b>MHA → add → LN → FCL → add → LN</b>, stacked, then linear + softmax.",
            [[61703, "MHA"], [61704, "layer norm"], [61604, "additive paths"]], [[61706, "order"]]),
    61706: ("STORY 17 · STEP 6 · ORDER", "Attention ignores order; add a <b>sinusoidal position code</b> to each token.",
            [[61705, "the input"]], [[61801, "next: how to train it"]]),
}
