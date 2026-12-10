"""PRNN topic 16: recurrent networks, BPTT, vanishing gradients, GRU and LSTM (Week 9 L18, Tutorial 15).
Mango stall: one mango's colour is read once a day until it is sold; the network keeps a running memory h of what it
has seen so far and, each day, guesses the mango's grade."""
import math
from prnn_lib import *

T16 = 16
CARDS = []
def card(k, **kw): CARDS.append(make(T16, k, **kw))

DAY_RIPE = [False, False, True, True]


def op(x, y, s="×", r=4.5):
    """a pointwise operation node: × (Hadamard product) or +"""
    return C(x, y, r, "#ffffff", 0.8) + N(x, y + 2.3, s, 6.4)


def gate(x, y, s="σ", r=7):
    return C(x, y, r, G2, 0.9) + N(x, y + (2.3 if s == "σ" else 1.7), s, 6.4 if s == "σ" else 4.6)


# ---------- 16.01 the RNN cell ----------
cxs = [52, 100, 148, 196]
card(1, cat="ARCHITECTURE", title="The Recurrent Cell: One Set of Weights Shared over Time",
     parts=[A(14, 59, 38.5, 59, 0.9), N(20, 54, "h₀", 6.4),
            "".join(R(cx - 13, 50, 26, 18, G1, 0.9, 2) + N(cx, 61.5, "σ", 7) for cx in cxs),
            "".join(A(cx + 13, 59, cx + 34.5, 59, 0.9) + N(cx + 24, 54.5, "w₁", 6.0) + N(cx + 24, 67, f"h{'₁₂₃'[i]}", 6.0)
                    for i, cx in enumerate(cxs[:3])),
            A(209, 59, 228, 59, 0.9), N(220, 67, "h₄", 6.0),
            "".join(A(cx, 88, cx, 68.5, 0.9) + N(cx + 3, 81, "w₂", 6.0, "start") for cx in cxs),
            "".join(A(cx, 49.5, cx, 30, 0.9) + N(cx + 3, 42, "w₃", 6.0, "start") + N(cx, 25, f"ŷ{'₁₂₃₄'[i]}", 6.6)
                    for i, cx in enumerate(cxs)),
            "".join(mango(cx, 97, 4.5, DAY_RIPE[i]) + N(cx, 113, f"x{'₁₂₃₄'[i]} (day {i + 1})", 5.8)
                    for i, cx in enumerate(cxs)),
            N(120, 127, "zₜ = w₁hₜ₋₁ + w₂xₜ + b₁,   hₜ = σ(zₜ),   ŷₜ = w₃hₜ + b₂", 6.5),
            N(120, 140, "the same w₁ (h × h), w₂ (h × d), w₃ (k × h) on every day", 6.3)],
     cap="One mango's colour xₜ is read each day. The same cell, with the same weights w₁, w₂, w₃, updates the memory "
         "hₜ from yesterday's memory and today's colour, and outputs today's guess ŷₜ.",
     core=[r"<strong>Sequential data:</strong> one data point is $x=\{x_1,\dots,x_T\}$, $x_t\in\mathbb R^d$, and $T$ varies between points, so a fixed-input MLP cannot take it.",
           r"<strong>Cell:</strong> $z_t=w_1h_{t-1}+w_2x_t+b_1$, $h_t=\sigma(z_t)\in\mathbb R^h$, $\hat y_t=w_3h_t+b_2\in\mathbb R^k$; the same weights at every $t$ (parameter sharing across time).",
           r"<strong>Shapes:</strong> $w_1\in\mathbb R^{h\times h}$, $w_2\in\mathbb R^{h\times d}$, $w_3\in\mathbb R^{k\times h}$; a batch is $X\in\mathbb R^{b\times T\times d}$. Tasks: sequence classification, seq2seq (encoder–decoder); stack cells for depth."],
     math_=r"$$z_t=w_1h_{t-1}+w_2x_t+b_1,\qquad h_t=\sigma(z_t),\qquad \hat y_t=w_3h_t+b_2,\qquad t=1,\dots,T$$",
     conn="<strong>A ripening diary.</strong> Every morning the vendor glances at the mango's colour and updates a mental "
          "note of how it has been changing. The note, not the whole diary, is carried to the next day, and the same habit "
          "of updating is used every day, however many days the mango stays at the stall.",
     trap="Mixing up the weight names: the lecture's $w_1$ multiplies $h_{t-1}$ ($h\\times h$) and $w_2$ multiplies $x_t$ "
          "($h\\times d$); Tutorial 15 swaps them. Check the shapes, not the subscripts.",
     kind="DEFINITION",
     statement=stmt("Recurrent neural network (single cell).",
                    ["Input $x=\\{x_1,\\dots,x_T\\}$, $x_t\\in\\mathbb R^d$; hidden state $h_t\\in\\mathbb R^h$; output $\\hat y_t\\in\\mathbb R^k$.",
                     "For $t=1,\\dots,T$:",
                     ("$z_t=w_1h_{t-1}+w_2x_t+b_1$, $h_t=\\sigma(z_t)$, $\\hat y_t=w_3h_t+b_2$,", 1),
                     "with $w_1\\in\\mathbb R^{h\\times h}$, $w_2\\in\\mathbb R^{h\\times d}$, $w_3\\in\\mathbb R^{k\\times h}$ shared across all $t$."],
                    "Week 9, Lecture 18; Tutorial 15"),
     hint="Each mango stays a different number of days. What do you carry from one day to the next, and what stays fixed?",
     bd=[r"<strong>$w_1h_{t-1}$ = yesterday's memory.</strong> The recurrent term; it links the days.",
         r"<strong>$w_2x_t$ = today's colour.</strong> The new reading enters here.",
         r"<strong>$w_3h_t+b_2$ = today's guess.</strong> A linear read-out of the memory."])

# ---------- 16.02 BPTT ----------
bx = [34, 80, 126, 172]
card(2, cat="ALGORITHM", title="Backpropagation Through Time: Two Gradient Paths",
     parts=[A(8, 57, 20.5, 57, 0.9),
            "".join(R(cx - 13, 52, 26, 18, G1, 0.9, 2) + N(cx, 63.5, "σ", 7) for cx in bx),
            "".join(A(cx + 13, 57, cx + 32.5, 57, 0.9) + A(cx + 33, 65, cx + 13.5, 65, 0.9, "2.5 1.5")
                    for cx in bx[:3]),
            "".join(A(cx - 4, 51.5, cx - 4, 32, 0.9) + A(cx + 4, 32, cx + 4, 51.5, 0.9, "2.5 1.5")
                    + N(cx, 26, f"L{'₁₂₃₄'[i]}", 6.8) for i, cx in enumerate(bx)),
            N(232, 26, "L = Σ Lₜ", 6.4, "end"),
            "".join(A(cx, 88, cx, 70.5, 0.9) + N(cx, 96, f"x{'₁₂₃₄'[i]}", 6.4) + mango(cx, 106, 3.6, DAY_RIPE[i])
                    for i, cx in enumerate(bx)),
            N(234, 82, "solid: forward", 5.8, "end"), N(234, 93, "dashed: gradient", 5.8, "end"),
            N(120, 127, "∂L/∂w₁ = Σₜ Σₖ≤ₜ (∂Lₜ/∂hₜ)(Πⱼ ∂hⱼ₊₁/∂hⱼ)(∂⁺hₖ/∂w₁)", 6.4),
            N(120, 140, "gradients flow right to left (through time) and top to bottom (from each Lₜ)", 6.0)],
     cap="The unrolled network over four days. Each day's loss Lₜ sends gradient down into its cell, and every cell "
         "passes gradient back to the previous day through hₜ (dashed arrows).",
     core=[r"<strong>Unroll:</strong> over $T$ steps the RNN is a deep feed-forward net whose layers share $w_1,w_2,w_3$; the loss is $L=\sum_tL_t$.",
           r"<strong>Two paths:</strong> gradient reaches $h_k$ from its own loss (top to bottom) and from every later step through $h_{k+1},h_{k+2},\dots$ (right to left).",
           r"<strong>Shared weights:</strong> $\partial L/\partial w$ is the sum of the contributions of every time step; this is backprop through time (BPTT)."],
     math_=r"$$\frac{\partial L}{\partial w_1}=\sum_{t=1}^T\sum_{k=1}^t\frac{\partial L_t}{\partial h_t}\Big(\prod_{j=k}^{t-1}\frac{\partial h_{j+1}}{\partial h_j}\Big)\frac{\partial^+h_k}{\partial w_1},\qquad L=\sum_{t=1}^TL_t$$",
     conn="<strong>Blaming earlier mornings.</strong> If today's guess is wrong, part of the blame goes to how the vendor "
          "read today's colour, and part travels back to how the memory was updated on every earlier day.",
     trap="Treating each time step as having its own weights: there is one $w_1$, so its gradient is the sum over all "
          "steps $k$ of the immediate derivative $\\partial^+h_k/\\partial w_1$, each weighted by how $h_k$ affects later losses.",
     kind="ALGORITHM",
     statement=stmt("Backpropagation through time (BPTT).",
                    ["Unroll the RNN over $t=1,\\dots,T$ and set $L=\\sum_tL_t$.",
                     "Forward: compute $h_1,\\dots,h_T$ and $L_1,\\dots,L_T$.",
                     "Backward, for $t=T,\\dots,1$: $\\frac{\\partial L}{\\partial h_t}=\\frac{\\partial L_t}{\\partial h_t}+\\frac{\\partial L}{\\partial h_{t+1}}\\frac{\\partial h_{t+1}}{\\partial h_t}$.",
                     "Accumulate $\\frac{\\partial L}{\\partial w}=\\sum_t\\frac{\\partial L}{\\partial h_t}\\frac{\\partial^+h_t}{\\partial w}$ for each shared weight $w$."],
                    "Week 9, Lecture 18"),
     hint="Today's wrong guess depends on every earlier day's update. Along which two directions does the gradient travel?",
     bd=[r"<strong>$\partial L_t/\partial h_t$ = top to bottom.</strong> Day $t$'s own loss.",
         r"<strong>$\prod_j\partial h_{j+1}/\partial h_j$ = right to left.</strong> Carries it back from day $t$ to day $k$.",
         r"<strong>$\sum_t\sum_{k\le t}$ = shared weights.</strong> Every (loss, step) pair contributes to the one $w_1$."])

# ---------- 16.03 vanishing / exploding ----------
gx = lambda g: 30 + g * 9
vy = lambda v: 100 - 22 * v
card(3, cat="THEOREM", title="Vanishing and Exploding Gradients in RNNs",
     parts=[axes(26, 108, 226, 14, "gap n = T − t days", "bound on ‖∂hₜ₊ₙ/∂hₜ‖"),
            N(22, 80, "1", 6.0, "end"), L(24, 78, 28, 78, 0.8),
            curve(lambda x: vy(1.12 ** ((x - 30) / 9)), gx(0), gx(11.5), 1.1),
            curve(lambda x: vy(1.0), gx(0), gx(20), 1.0, "4 2"),
            curve(lambda x: vy(0.8 ** ((x - 30) / 9)), gx(0), gx(20), 1.1),
            N(140, 26, "λₘₐₓ > 1: explodes", 6.2, "start"),
            N(222, 73, "λₘₐₓ = 1", 6.2, "end"),
            N(150, 94, "λₘₐₓ < 1: vanishes", 6.2, "start"),
            N(120, 127, "∂hₖ₊₁/∂hₖ = diag(σ′(zₖ₊₁)) w₁,   ‖diag σ′‖ ≤ 1,   ‖w₁‖ = λₘₐₓ", 6.3),
            N(120, 140, "‖∂hₜ₊ₙ/∂hₜ‖ ≤ Πₖ ‖diag σ′(zₖ₊₁)‖ ‖w₁‖ ≤ λₘₐₓⁿ", 6.5)],
     cap="The bound λₘₐₓⁿ on how strongly the memory n days later depends on today's memory. Below 1 it dies away "
         "geometrically, above 1 it blows up; only exactly 1 keeps early days in play.",
     core=[r"<strong>Chain:</strong> $\frac{\partial h_T}{\partial h_t}=\prod_{k=t}^{T-1}\frac{\partial h_{k+1}}{\partial h_k}$, and for $h_{k+1}=\sigma(w_1h_k+w_2x_{k+1})$ each factor is $\mathrm{diag}(\sigma'(z_{k+1}))\,w_1$.",
           r"<strong>Cauchy–Schwarz:</strong> $\big\|\frac{\partial h_T}{\partial h_t}\big\|\le\prod_k\|\mathrm{diag}\,\sigma'(z_{k+1})\|\,\|w_1\|$, with $\|\mathrm{diag}\,\sigma'\|\le1$ and $\|w_1\|=\lambda_{\max}$, its largest singular value.",
           r"<strong>So:</strong> $\big\|\frac{\partial h_T}{\partial h_t}\big\|\le\lambda_{\max}^{T-t}$: it decays exponentially in the gap $T-t$ (vanishing) or can grow (exploding), so long-range dependences are hard to learn."],
     math_=r"$$\Big\|\frac{\partial h_T}{\partial h_t}\Big\|=\Big\|\prod_{k=t}^{T-1}\mathrm{diag}\big(\sigma'(z_{k+1})\big)\,w_1\Big\|\le\prod_{k=t}^{T-1}\big\|\mathrm{diag}\,\sigma'(z_{k+1})\big\|\,\|w_1\|\le\lambda_{\max}^{\,T-t}$$",
     conn="<strong>The first morning fades.</strong> The colour on day 1 says when the mango was picked, which matters on "
          "day 20. But its effect on day 20's memory has been multiplied by a number below 1 on each of 19 mornings, so "
          "training barely notices it.",
     trap="Blaming only the activation: even with $\\|\\mathrm{diag}\\,\\sigma'\\|=1$ the factor $\\lambda_{\\max}^{T-t}$ "
          "remains. The cure is to change the update so that $\\partial h_{k+1}/\\partial h_k\\approx I$.",
     kind="PROPOSITION",
     statement=stmt("Vanishing gradients in a vanilla RNN.",
                    ["Let $h_{k+1}=\\sigma(z_{k+1})$, $z_{k+1}=w_1h_k+w_2x_{k+1}$, with $|\\sigma'|\\le1$.",
                     "Let $\\lambda_{\\max}$ be the largest singular value of $w_1$. Then",
                     ("$\\big\\|\\frac{\\partial h_T}{\\partial h_t}\\big\\|\\le\\prod_{k=t}^{T-1}\\|\\mathrm{diag}\\,\\sigma'(z_{k+1})\\|\\,\\|w_1\\|\\le\\lambda_{\\max}^{T-t}$,", 1),
                     "which decays exponentially in $T-t$ when $\\lambda_{\\max}\\lt1$ and may explode when $\\lambda_{\\max}\\gt1$."],
                    "Week 9, Lecture 18"),
     hint="The gradient from day 20 back to day 1 is a product of 19 factors. What happens to a product of numbers below 1?",
     bd=[r"<strong>$\mathrm{diag}(\sigma'(z_{k+1}))w_1$ = one day's factor.</strong> The Jacobian of one update.",
         r"<strong>$\|w_1\|=\lambda_{\max}$ = its stretch.</strong> The largest singular value of the recurrent weight.",
         r"<strong>$\lambda_{\max}^{T-t}$ = the bound.</strong> Geometric in the number of days between."])

# ---------- 16.04 additive update ----------
card(4, cat="ARCHITECTURE", title="Additive State Updates: Highway, GRU and LSTM",
     parts=[N(14, 26, "hₜ₋₁", 6.6, "start"), L(28, 34, 65.5, 34, 1.0), L(16, 34, 28, 34, 1.0),
            op(70, 34), L(74.5, 34, 115.5, 34, 1.0), op(120, 34, "+"), A(124.5, 34, 146, 34, 1.0),
            N(148, 37, "hₜ", 6.6, "start"),
            A(70, 16, 70, 29.5, 0.8), N(76, 19, "αₜ", 6.6, "start"),
            L(26, 70, 90.5, 70, 1.0), N(26, 80, "h̃ₜ candidate", 6.0, "start"),
            op(95, 70), A(95, 88, 95, 74.5, 0.8), N(95, 96, "βₜ", 6.6),
            L(98, 66.5, 117, 37.8, 1.0),
            A(108, 42, 20, 42, 0.7, "3 2"), N(64, 52, "∂hₜ/∂hₜ₋₁ ≈ diag(αₜ)", 6.0),
            N(160, 66, "βₜ = 1: highway", 6.2, "start"),
            N(160, 80, "βₜ = 1 − αₜ: GRU", 6.2, "start"),
            N(160, 94, "αₜ, βₜ learnt: LSTM", 6.2, "start"),
            N(120, 127, "hₜ = αₜ ⊙ hₜ₋₁ + βₜ ⊙ h̃ₜ,   h̃ₜ = σ(w₂xₜ + w₁hₜ₋₁)", 6.5),
            N(120, 140, "∂hₜ/∂hₜ₋₁ = diag(αₜ) + εₜ ≈ I  ⇒  ‖∂hₜ₊ₙ/∂hₜ‖ ≲ 1", 6.5)],
     cap="Yesterday's memory hₜ₋₁ is scaled by αₜ and today's candidate h̃ₜ by βₜ, and the two are added. Along the top "
         "line the gradient (dashed) only meets the factor diag(αₜ), not a full matrix product.",
     core=[r"<strong>General recurrence:</strong> $h_t=F(h_{t-1},x_t)$; vanishing comes from $\partial h_{k+1}/\partial h_k=\mathrm{diag}(\sigma')w$. The fix is to make it $\approx I$.",
           r"<strong>Additive update:</strong> $h_t=\alpha_t\odot h_{t-1}+\beta_t\odot\tilde h_t$, $\tilde h_t=\sigma(w_2x_t+w_1h_{t-1})$, with modulators $\alpha_t,\beta_t$.",
           r"<strong>Gradient:</strong> $\frac{\partial h_t}{\partial h_{t-1}}=\mathrm{diag}(\alpha_t)+\epsilon_t(w_1,w_2)$, so with $\alpha_t\approx1$, $\big\|\frac{\partial h_T}{\partial h_t}\big\|\le\prod(\approx I)\approx1$. $\beta_t=1$: highway; $\beta_t=1-\alpha_t$: GRU; both learnt: LSTM."],
     math_=r"$$h_t=\alpha_t\odot h_{t-1}+\beta_t\odot\tilde h_t,\qquad \frac{\partial h_t}{\partial h_{t-1}}=\mathrm{diag}(\alpha_t)+\epsilon_t(w_1,w_2)\approx I$$",
     conn="<strong>Keep the note, add to it.</strong> Instead of rewriting the memory every morning, the vendor keeps most "
          "of yesterday's note (αₜ) and adds a little about today (βₜ). What was noted on day 1 can then survive to day 20.",
     trap="Thinking the gates remove the recurrent weights: $\\tilde h_t$ still uses $w_1$, but the gradient now has a "
          "direct path $\\mathrm{diag}(\\alpha_t)$ that skips the matrix product.",
     kind="PROPOSITION",
     statement=stmt("Additive state update.",
                    ["Let $h_t=\\alpha_t\\odot h_{t-1}+\\beta_t\\odot\\tilde h_t$, $\\tilde h_t=\\sigma(w_2x_t+w_1h_{t-1})$, $\\alpha_t,\\beta_t\\in\\mathbb R^h$.",
                     "Then $\\frac{\\partial h_t}{\\partial h_{t-1}}=\\mathrm{diag}(\\alpha_t)+\\epsilon_t(w_1,w_2)$.",
                     "If this is $\\approx I$, then $\\big\\|\\frac{\\partial h_T}{\\partial h_t}\\big\\|\\lesssim1$ and gradients neither vanish nor explode.",
                     "$\\beta_t=1$: highway network; $\\beta_t=1-\\alpha_t$: GRU; $\\alpha_t,\\beta_t$ both learnt: LSTM."],
                    "Week 9, Lecture 18"),
     hint="How should today's memory be built from yesterday's so that the gradient back to day 1 does not shrink?",
     bd=[r"<strong>$\alpha_t\odot h_{t-1}$ = what is kept.</strong> Elementwise, so each memory unit decides alone.",
         r"<strong>$\beta_t\odot\tilde h_t$ = what is added.</strong> Today's candidate update.",
         r"<strong>$\mathrm{diag}(\alpha_t)$ = the gradient path.</strong> Near $I$ when $\alpha_t\approx1$."])

# ---------- 16.05 GRU ----------
card(5, cat="ARCHITECTURE", title="The Gated Recurrent Unit (GRU)",
     parts=[N(14, 20, "hₜ₋₁", 6.4, "start"), L(14, 28, 55.5, 28, 1.0), op(60, 28), L(64.5, 28, 145.5, 28, 1.0),
            op(150, 28, "+"), A(154.5, 28, 226, 28, 1.0), N(224, 21, "hₜ", 6.6, "end"),
            L(24, 28, 24, 104, 0.9), L(24, 104, 150, 104, 0.9), A(40, 118, 40, 104.5, 0.8), N(34, 120, "xₜ", 6.4, "end"),
            N(100, 115, "[xₜ ; hₜ₋₁]", 6.0),
            L(60, 104, 60, 85, 0.8), L(100, 104, 100, 85, 0.8), L(150, 104, 150, 85, 0.8), L(124, 104, 124, 82.5, 0.8),
            gate(60, 78), gate(100, 78), gate(150, 78, "tanh"),
            A(60, 71, 60, 33, 0.9),
            L(60, 46, 94, 46, 0.8), R(94, 41, 14, 10, "#ffffff", 0.8, 2), N(101, 48.3, "1 −", 5.6), L(108, 46, 145.5, 46, 0.8),
            op(150, 46), L(150, 71, 150, 50.5, 0.9), L(150, 41.5, 150, 32.5, 0.9),
            L(107, 78, 119.5, 78, 0.8), op(124, 78), A(128.5, 78, 142.5, 78, 0.8),
            N(52, 69, "αₜ", 6.6, "end"), N(92, 69, "rₜ", 6.6, "end"), N(157, 66, "h̃ₜ", 6.6, "start"),
            N(166, 82, "α: update gate", 6.0, "start"), N(166, 94, "r: reset gate", 6.0, "start"),
            N(120, 128, "αₜ, rₜ = σ(W[xₜ; hₜ₋₁] + b),   h̃ₜ = tanh(Wₕ[xₜ; rₜ ⊙ hₜ₋₁] + bₕ)", 6.0),
            N(120, 140, "hₜ = αₜ ⊙ hₜ₋₁ + (1 − αₜ) ⊙ h̃ₜ", 6.6)],
     cap="The GRU cell. The update gate αₜ keeps part of yesterday's memory and lets 1 − αₜ of today's candidate h̃ₜ in; "
         "the reset gate rₜ decides how much of hₜ₋₁ the candidate may look at.",
     core=[r"<strong>Gates:</strong> $\alpha_t=\sigma(W_\alpha[x_t;h_{t-1}]+b_\alpha)$ (update), $r_t=\sigma(W_r[x_t;h_{t-1}]+b_r)$ (reset); $[x_t;h_{t-1}]\in\mathbb R^{d+h}$, $W\in\mathbb R^{h\times(d+h)}$.",
           r"<strong>Candidate:</strong> $\tilde h_t=\tanh(W_h[x_t;\,r_t\odot h_{t-1}]+b_h)$ (Tutorial 15 writes a generic $\sigma$); $r_t\approx0$ lets the candidate ignore the past.",
           r"<strong>Update:</strong> $h_t=\alpha_t\odot h_{t-1}+(1-\alpha_t)\odot\tilde h_t$: the additive update with $\beta_t=1-\alpha_t$; output $y_t=W_3h_t+b_3$."],
     math_=r"$$\alpha_t=\sigma\big(W_\alpha[x_t;h_{t-1}]+b_\alpha\big),\ \ r_t=\sigma\big(W_r[x_t;h_{t-1}]+b_r\big),\ \ \tilde h_t=\tanh\big(W_h[x_t;r_t\odot h_{t-1}]+b_h\big),\ \ h_t=\alpha_t\odot h_{t-1}+(1-\alpha_t)\odot\tilde h_t$$",
     conn="<strong>Keep, or start a fresh note.</strong> On an ordinary morning the vendor keeps yesterday's note "
          "(αₜ near 1). If the mango was moved to a warm shelf, the reset gate lets the vendor write a new note that "
          "ignores the old one (rₜ near 0, αₜ near 0).",
     trap="Using the reset gate on the final mix: $r_t$ acts only inside the candidate $\\tilde h_t$; the mix of old and "
          "new is $\\alpha_t$ versus $1-\\alpha_t$, which always sum to 1.",
     kind="DEFINITION",
     statement=stmt("Gated recurrent unit.",
                    ["With $[x_t;h_{t-1}]\\in\\mathbb R^{d+h}$ and $W_\\alpha,W_r,W_h\\in\\mathbb R^{h\\times(d+h)}$:",
                     ("$\\alpha_t=\\sigma(W_\\alpha[x_t;h_{t-1}]+b_\\alpha)$, $r_t=\\sigma(W_r[x_t;h_{t-1}]+b_r)$,", 1),
                     ("$\\tilde h_t=\\tanh(W_h[x_t;r_t\\odot h_{t-1}]+b_h)$,", 1),
                     ("$h_t=\\alpha_t\\odot h_{t-1}+(1-\\alpha_t)\\odot\\tilde h_t$, $y_t=W_3h_t+b_3$.", 1)],
                    "Tutorial 15; Week 9, Lecture 18"),
     hint="Two gates. One decides how much of yesterday's note to keep; what does the other one decide?",
     bd=[r"<strong>$\alpha_t$ = update gate.</strong> Share of the old memory kept, unit by unit.",
         r"<strong>$r_t\odot h_{t-1}$ = reset.</strong> How much of the past the candidate is allowed to see.",
         r"<strong>$(1-\alpha_t)\odot\tilde h_t$ = new information.</strong> Fills exactly the share not kept."])

# ---------- 16.06 LSTM ----------
card(6, cat="ARCHITECTURE", title="Long Short-Term Memory (LSTM)",
     parts=[N(14, 19, "Cₜ₋₁", 6.4, "start"), L(14, 26, 59.5, 26, 1.0), op(64, 26), L(68.5, 26, 119.5, 26, 1.0),
            op(124, 26, "+"), A(128.5, 26, 226, 26, 1.0), N(224, 19, "Cₜ", 6.6, "end"),
            N(160, 18, "cell state: long memory", 6.0),
            L(14, 104, 160, 104, 0.9), N(14, 99, "hₜ₋₁", 6.4, "start"),
            A(36, 118, 36, 104.5, 0.8), N(30, 120, "xₜ", 6.4, "end"), N(100, 115, "[xₜ ; hₜ₋₁]", 6.0),
            L(64, 104, 64, 85, 0.8), L(100, 104, 100, 85, 0.8), L(124, 104, 124, 85, 0.8), L(160, 104, 160, 85, 0.8),
            gate(64, 78), gate(100, 78), gate(124, 78, "tanh"), gate(160, 78),
            A(64, 71, 64, 30.5, 0.9),
            op(124, 52), L(124, 71, 124, 56.5, 0.9), L(100, 71, 120.6, 54.9, 0.9), L(124, 47.5, 124, 30.5, 0.9),
            L(190, 26, 190, 45, 0.9), gate(190, 52, "tanh"), L(190, 59, 190, 73.5, 0.9),
            L(167, 78, 185.5, 78, 0.9), op(190, 78), A(194.5, 78, 226, 78, 1.0), N(224, 72, "hₜ", 6.6, "end"),
            N(56, 69, "fₜ", 6.6, "end"), N(92, 70, "iₜ", 6.6, "end"), N(131, 70, "C̃ₜ", 6.6, "start"),
            N(152, 69, "oₜ", 6.6, "end"),
            N(120, 128, "fₜ, iₜ, oₜ = σ(W[xₜ; hₜ₋₁] + b),   C̃ₜ = tanh(W[xₜ; hₜ₋₁] + b)", 6.0),
            N(120, 140, "Cₜ = fₜ ⊙ Cₜ₋₁ + iₜ ⊙ C̃ₜ,   hₜ = oₜ ⊙ tanh(Cₜ),   W ∈ ℝʰˣ⁽ᵈ⁺ʰ⁾", 6.0)],
     cap="The LSTM cell. The cell state Cₜ runs along the top and is only scaled by the forget gate fₜ and added to "
         "(input gate iₜ times candidate C̃ₜ); the output gate oₜ decides how much of tanh(Cₜ) becomes hₜ.",
     core=[r"<strong>Gates:</strong> $f_t,i_t,o_t=\sigma(W_{f,i,o}[x_t;h_{t-1}]+b_{f,i,o})$ (forget, input, output), each in $(0,1)^h$; $W\in\mathbb R^{h\times(d+h)}$, $b\in\mathbb R^h$.",
           r"<strong>Cell state:</strong> $\tilde C_t=\tanh(W_c[x_t;h_{t-1}]+b_c)$, $C_t=f_t\odot C_{t-1}+i_t\odot\tilde C_t$: the additive update with $\alpha_t=f_t$, $\beta_t=i_t$, both learnt.",
           r"<strong>Output:</strong> $h_t=o_t\odot\tanh(C_t)$, $y_t=W_3h_t+b_3$ with $W_3\in\mathbb R^{k\times h}$. Two states pass on: $C_t$ (long memory) and $h_t$."],
     math_=r"$$C_t=f_t\odot C_{t-1}+i_t\odot\tilde C_t,\quad \tilde C_t=\tanh\big(W_c[x_t;h_{t-1}]+b_c\big),\quad h_t=o_t\odot\tanh(C_t),\quad f_t,i_t,o_t=\sigma\big(W[x_t;h_{t-1}]+b\big)$$",
     conn="<strong>A ledger and a remark.</strong> The vendor keeps a ledger Cₜ on the mango (when it was picked, how fast "
          "it is turning) and crosses out only what no longer matters (fₜ). Each morning's remark hₜ is just the part of "
          "the ledger worth saying today (oₜ).",
     trap="Counting the wrong shapes: every gate sees the concatenation $[x_t;h_{t-1}]$, so each of $W_f,W_i,W_c,W_o$ is "
          "$h\\times(d+h)$, i.e. $4h(d+h)+4h$ parameters in one LSTM cell.",
     kind="DEFINITION",
     statement=stmt("Long short-term memory cell.",
                    ["With $W_f,W_i,W_c,W_o\\in\\mathbb R^{h\\times(d+h)}$ and $b_f,b_i,b_c,b_o\\in\\mathbb R^h$:",
                     ("$f_t=\\sigma(W_f[x_t;h_{t-1}]+b_f)$, $i_t=\\sigma(W_i[x_t;h_{t-1}]+b_i)$, $o_t=\\sigma(W_o[x_t;h_{t-1}]+b_o)$,", 1),
                     ("$\\tilde C_t=\\tanh(W_c[x_t;h_{t-1}]+b_c)$, $C_t=f_t\\odot C_{t-1}+i_t\\odot\\tilde C_t$,", 1),
                     ("$h_t=o_t\\odot\\tanh(C_t)$, $y_t=W_3h_t+b_3$.", 1)],
                    "Tutorial 15; Week 9, Lecture 18"),
     hint="Two lines run through the cell. Which one carries the long memory, and which three gates touch it?",
     bd=[r"<strong>$f_t\odot C_{t-1}$ = what is kept.</strong> The forget gate scales the old cell state.",
         r"<strong>$i_t\odot\tilde C_t$ = what is written.</strong> The input gate scales today's candidate.",
         r"<strong>$o_t\odot\tanh(C_t)$ = what is shown.</strong> The output gate reads the cell into $h_t$."])

STORY = {
    61601: ("STORY 16 · STEP 1 · THE CELL", "One cell, <b>shared across days</b>: hₜ = σ(w₁hₜ₋₁ + w₂xₜ + b₁), ŷₜ = w₃hₜ + b₂.",
            [[61505, "from photos to sequences"], [61402, "the MLP layer"]], [[61602, "training it"]]),
    61602: ("STORY 16 · STEP 2 · BPTT", "Unroll and backprop: gradients flow <b>right to left</b> and <b>top to bottom</b>.",
            [[61601, "the cell"], [61405, "backprop equations"]], [[61603, "the long products"]]),
    61603: ("STORY 16 · STEP 3 · VANISHING", "‖∂hₜ₊ₙ/∂hₜ‖ ≤ <b>λₘₐₓⁿ</b>: early days fade or explode.",
            [[61602, "BPTT"]], [[61604, "the fix"]]),
    61604: ("STORY 16 · STEP 4 · ADDITIVE UPDATE", "<b>hₜ = αₜ⊙hₜ₋₁ + βₜ⊙h̃ₜ</b> makes ∂hₜ/∂hₜ₋₁ ≈ I.",
            [[61603, "vanishing gradients"]], [[61605, "β = 1 − α: GRU"], [61606, "both learnt: LSTM"]]),
    61605: ("STORY 16 · STEP 5 · GRU", "Update gate αₜ and reset gate rₜ: <b>hₜ = αₜ⊙hₜ₋₁ + (1 − αₜ)⊙h̃ₜ</b>.",
            [[61604, "additive update"]], [[61606, "LSTM"]]),
    61606: ("STORY 16 · STEP 6 · LSTM", "A separate cell state: <b>Cₜ = fₜ⊙Cₜ₋₁ + iₜ⊙C̃ₜ</b>, hₜ = oₜ⊙tanh(Cₜ).",
            [[61604, "additive update"], [61605, "GRU"]], [[61701, "next: attention"]]),
}
