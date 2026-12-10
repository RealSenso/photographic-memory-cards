"""PRNN topic 18: optimisers, transfer learning, multi-task learning and distillation (Week 10, Lecture 20).
Mango stall: the sorter is trained a handful of mangoes at a time; its learnt layers move to a papaya stall; the big
sorting machine teaches a small phone app."""
import math, random
from prnn_lib import *
from subj_prnn_17 import rich

T18 = 18
CARDS = []
def card(k, **kw): CARDS.append(make(T18, k, **kw))


def papaya(x, y, r=4.5, ripe=True):
    """a papaya: a long pear-shaped oval with a short stalk"""
    return (P(f"M {x - 2.2 * r:.1f} {y:.1f} C {x - 2.2 * r:.1f} {y - 1.1 * r:.1f}, {x + 0.4 * r:.1f} {y - 1.4 * r:.1f}, "
              f"{x + 2 * r:.1f} {y - 0.5 * r:.1f} C {x + 2.6 * r:.1f} {y:.1f}, {x + 2 * r:.1f} {y + 0.5 * r:.1f}, "
              f"{x + 2 * r:.1f} {y + 0.5 * r:.1f} C {x + 0.4 * r:.1f} {y + 1.4 * r:.1f}, {x - 2.2 * r:.1f} {y + 1.1 * r:.1f}, "
              f"{x - 2.2 * r:.1f} {y:.1f} Z", RIPE if ripe else RAW, 0.8)
            + L(x + 2.2 * r, y, x + 2.2 * r + 2.5, y, 0.8))


def net(x, y, w, h, fill=G2, d=None, taper=0.3):
    """a network drawn as a trapezoid narrowing to the right"""
    k = h * taper
    return PG([(x, y), (x + w, y + k), (x + w, y + h - k), (x, y + h)], fill, 0.9, d)


# ---------- 18.01 SGD on mini-batches ----------
rnd = random.Random(5)
Rhat = lambda x: 100 - 0.016 * (x - 168) ** 2      # screen y: up is larger risk, so the bowl opens upward
Rb1 = lambda x: 94 - 0.016 * (x - 150) ** 2
Rb2 = lambda x: 104 - 0.016 * (x - 186) ** 2
steps = [104, 128, 140, 158, 151, 166, 172]
crate_m = [(20, 80, True), (32, 82, False), (44, 79, True), (56, 82, True), (68, 80, False),
           (24, 92, False), (38, 94, True), (52, 92, False), (66, 94, True)]
parts = [R(12, 72, 64, 30, G1, 0.9), N(44, 112, "crate D (n mangoes)", 6.2)]
for x, y, rp in crate_m:
    parts.append(m(x, y, rp, 3.0))
parts += [E(39, 81, 13, 6, 0, "none", 0.8, "3 2"), N(39, 64, "batch B", 6.4),
          A(52, 76, 94, 50, 0.7), N(70, 56, "random", 5.8, "end"),
          axes(100, 112, 228, 14, "θ", "risk"),
          curve(Rhat, 104, 226, 1.1), curve(Rb1, 104, 212, 0.8, "3 2"), curve(Rb2, 122, 226, 0.8, "3 2"),
          N(228, 40, "R̂(θ)", 6.4, "end"), N(110, 22, "R̃ for two batches", 6.0, "start")]
for i, x in enumerate(steps):
    yb = (Rb1 if i % 2 == 0 else Rb2)(x)
    parts.append(C(x, yb, 1.7))
    if i < len(steps) - 1:
        nx = steps[i + 1]
        parts.append(A(x, yb, nx, (Rb1 if (i + 1) % 2 == 0 else Rb2)(nx), 0.5))
parts += [rich(120, 128, ["R̃(θ) = (1/B) Σ", ("(x,y)∈B", "s"), "  l(h", ("θ", "s"), "(x), y),   B ⊂ D drawn at random"], 6.6),
          N(120, 141, "θ ← θ − α ∇R̃(θ):  α fixed across epochs and parameters", 6.6)]
card(1, cat="OPTIMISATION", title="Stochastic Gradient Descent on Mini-Batches",
     parts=parts,
     cap="Instead of the whole crate, each step scoops a random handful B and follows the slope of that handful's "
         "risk R̃ (dashed curves, a different one each step). The steps wobble, but on average they head for the minimum of R̂.",
     core=[r"<strong>Full gradient descent:</strong> $\theta^{t+1}\leftarrow\theta^t-\alpha\nabla_\theta\hat R(\theta)$ needs all $n$ examples per step.",
           r"<strong>Mini-batch risk:</strong> $\tilde R(\theta)=\frac1B\sum_{(x,y)\in B}l(h_\theta(x),y)$ for a random $B\subset D$; its gradient is a cheap, noisy estimate of $\nabla\hat R$ (unbiased when $B$ is drawn uniformly).",
           r"<strong>SGD:</strong> $\theta\leftarrow\theta-\alpha\nabla\tilde R(\theta)$ with a fresh batch each step; the step size $\alpha$ is the same for every epoch and every parameter."],
     math_=r"$$\tilde R(\theta)=\frac1{B}\sum_{(x,y)\in B}l\big(h_\theta(x),y\big),\quad B\subset D\ \text{random},\qquad \theta^{t+1}\leftarrow\theta^t-\alpha\,\nabla_\theta\tilde R(\theta^t)$$",
     conn="<strong>Taste a handful, adjust, repeat.</strong> The vendor doesn't re-check the whole crate before every "
          "tweak of the sorting rule. A random handful gives a rough idea of which way to adjust, and many quick "
          "adjustments beat a few slow ones.",
     trap="Calling the batch gradient exact: it is a random estimate of $\\nabla\\hat R$, so SGD does not settle at the "
          "minimum with fixed $\\alpha$; it jitters around it. Here $B$ is both the batch and its size.",
     kind="ALGORITHM",
     statement=stmt("Stochastic (mini-batch) gradient descent.",
                    ["Given $D$, a loss $l$ and a step size $\\alpha\\gt0$, repeat:",
                     ("draw a batch $B\\subset D$ at random;", 1),
                     ("$\\tilde R(\\theta)=\\frac1B\\sum_{(x,y)\\in B}l(h_\\theta(x),y)$;", 1),
                     ("$\\theta\\leftarrow\\theta-\\alpha\\nabla_\\theta\\tilde R(\\theta)$.", 1)],
                    "Week 10, Lecture 20"),
     hint="Full gradient descent looks at the whole crate every step. What does SGD look at, and what does that cost in accuracy?",
     bd=[r"<strong>$B\subset D$ = a random handful.</strong> Drawn afresh at every step.",
         r"<strong>$\tilde R(\theta)$ = the handful's average loss.</strong> A noisy stand-in for $\hat R$.",
         r"<strong>$\alpha$ = the fixed step size.</strong> Same for all epochs and all parameters; the next cards adapt it."])

# ---------- 18.02 momentum and RMSProp ----------
rnd = random.Random(11)
gx = [30 + 7.5 * t for t in range(13)]
gy = [36 + (-1) ** t * 9 + rnd.gauss(0, 2.5) for t in range(13)]
mv, ms = 36.0 + 9, []
for y in gy:
    mv = 0.75 * mv + 0.25 * y; ms.append(mv)
parts = [N(10, 12, "momentum: average the steps", 6.4, "start"),
         L(26, 36, 126, 36, 0.3, "1 2"), A(26, 56, 128, 56, 0.8), N(128, 64, "t", 6.2, "end")]
for i in range(13):
    parts.append(C(gx[i], gy[i], 1.6, "#ffffff"))
parts += [poly(list(zip(gx, ms)), 1.1), N(20, 30, "gₜ", 6.4, "end"), N(132, 38, "mₜ", 6.4, "start")]
# RMSProp: two parameters, steep and flat
bars = [(152, "colour", 34, 20), (196, "firmness", 6, 20)]
parts += [N(140, 12, "RMSProp: equalise the steps", 6.4, "start"), L(146, 60, 230, 60, 0.8)]
for x, lab, g, st in bars:
    parts += [R(x, 60 - g, 9, g, G2, 0.7), R(x + 12, 60 - st, 9, st, G3, 0.7), N(x + 10.5, 69, lab, 6.0)]
parts += [N(156.5, 22, "|gₜ|", 5.8), N(172, 36, "step", 5.8), N(200.5, 50, "|gₜ|", 5.8), N(216, 36, "step", 5.8),
          N(188, 80, "steep weight: big gₜ², big vₜ", 5.8), N(188, 89, "flat weight: small gₜ², small vₜ", 5.8),
          N(74, 74, "gradients flip sign in a ravine;", 5.8), N(74, 83, "their average mₜ keeps the steady part", 5.8),
          N(120, 112, "steps for the sorter's weights on colour and firmness", 6.0),
          N(120, 128, "mₜ = β₁mₜ₋₁ + (1 − β₁)gₜ,    θ ← θ − α mₜ", 6.8),
          N(120, 141, "vₜ = β₂vₜ₋₁ + (1 − β₂)gₜ²,    θ ← θ − α gₜ / √vₜ", 6.8)]
card(2, cat="OPTIMISATION", title="Momentum and RMSProp: Adaptive Steps",
     parts=parts,
     cap="Left: noisy gradients gₜ (circles) flip sign from step to step; their running average mₜ (line) keeps only the "
         "steady push. Right: dividing by √vₜ shrinks the step of the steep colour weight and enlarges that of the flat firmness weight.",
     core=[r"<strong>Momentum:</strong> $m_t=\beta_1m_{t-1}+(1-\beta_1)g_t$, $g_t=\nabla_\theta\hat R(\theta)$; step $\theta\leftarrow\theta-\alpha m_t$. A moving average of gradients: oscillations cancel, consistent directions add up.",
           r"<strong>RMSProp:</strong> $v_t=\beta_2v_{t-1}+(1-\beta_2)g_t^2$ (elementwise), step $\theta\leftarrow\theta-\frac{\alpha}{\sqrt{v_t}}g_t$: each parameter is scaled by the inverse root of its recent squared gradients.",
           r"<strong>Effect:</strong> the step size now differs per parameter and changes over time, unlike plain SGD's single fixed $\alpha$."],
     math_=r"$$m_t=\beta_1m_{t-1}+(1-\beta_1)g_t,\ \ \theta\leftarrow\theta-\alpha m_t;\qquad v_t=\beta_2v_{t-1}+(1-\beta_2)g_t^2,\ \ \theta\leftarrow\theta-\frac{\alpha}{\sqrt{v_t}}\,g_t$$",
     conn="<strong>Don't overreact to one handful.</strong> If one handful says 'more weight on colour' and the next "
          "says 'less', momentum averages them out. RMSProp notices that the colour weight always gets big pushes "
          "and the firmness weight tiny ones, and evens out their step sizes.",
     trap="Forgetting that $g_t^2$ and $\\sqrt{v_t}$ are elementwise: RMSProp gives each parameter its own effective "
          "step $\\alpha/\\sqrt{v_t}$; it is not one global learning rate. (In practice a small $\\epsilon$ is added under the root.)",
     kind="ALGORITHM",
     statement=stmt("Momentum and RMSProp.",
                    ["Let $g_t=\\nabla_\\theta\\hat R(\\theta_t)$ and $\\beta_1,\\beta_2\\in[0,1)$.",
                     "SGD with momentum: $m_t=\\beta_1m_{t-1}+(1-\\beta_1)g_t$, $\\ \\theta_{t+1}=\\theta_t-\\alpha m_t$.",
                     "RMSProp: $v_t=\\beta_2v_{t-1}+(1-\\beta_2)g_t^2$, $\\ \\theta_{t+1}=\\theta_t-\\frac{\\alpha}{\\sqrt{v_t}}g_t$,",
                     ("with squares, roots and division taken elementwise.", 1)],
                    "Week 10, Lecture 20"),
     hint="One rule averages the gradients, the other averages their squares. Which does what to the step?",
     bd=[r"<strong>$m_t$ = moving average of gradients.</strong> Smooths out the zig-zag.",
         r"<strong>$v_t$ = moving average of $g_t^2$.</strong> How big this parameter's gradients have been lately.",
         r"<strong>$\alpha/\sqrt{v_t}$ = per-parameter step.</strong> Small for steep directions, large for flat ones."])

# ---------- 18.03 Adam ----------
parts = [N(14, 62, "gₜ", 7, "start"), A(24, 60, 40, 60, 0.8), C(42, 60, 1.6),
         P("M 42 60 L 42 30 L 66 30", "none", 0.8, ar=True), P("M 42 60 L 42 90 L 66 90", "none", 0.8, ar=True),
         box(67, 21, 64, 18, "mₜ = β₁mₜ₋₁ + (1−β₁)gₜ", 6.0), box(67, 81, 64, 18, "vₜ = β₂vₜ₋₁ + (1−β₂)gₜ²", 6.0),
         N(99, 16, "direction (momentum)", 6.0), N(99, 108, "scale (RMSProp)", 6.0),
         P("M 131 30 L 150 30 L 150 49", "none", 0.8, ar=True), P("M 131 90 L 150 90 L 150 71", "none", 0.8, ar=True),
         box(132, 50, 40, 20, "α mₜ / √vₜ", 6.8),
         A(172, 60, 184, 60, 0.8), box(185, 50, 44, 20, "θ ← θ − step", 6.2),
         N(207, 84, "one tweak of", 6.0), N(207, 93, "the sorter", 6.0),
         N(120, 128, "θ ← θ − α mₜ / √vₜ", 7.2),
         N(120, 141, "β₁, β₂ hyperparameters (often 0.9, 0.999)", 6.6)]
card(3, cat="OPTIMISATION", title="Adam: Momentum Divided by an RMS Scale",
     parts=parts,
     cap="Each gradient gₜ feeds two running averages: mₜ (of gₜ, the direction) and vₜ (of gₜ², the scale). Adam "
         "steps by α mₜ / √vₜ, combining momentum and RMSProp in one update.",
     core=[r"<strong>Two averages:</strong> $m_t=\beta_1m_{t-1}+(1-\beta_1)g_t$ and $v_t=\beta_2v_{t-1}+(1-\beta_2)g_t^2$.",
           r"<strong>Update:</strong> $\theta^{t+1}\leftarrow\theta^t-\frac{\alpha}{\sqrt{v_t}}m_t$: the smoothed direction of momentum with the per-parameter scaling of RMSProp.",
           r"<strong>Hyperparameters:</strong> $\alpha$, $\beta_1$, $\beta_2$ (common defaults $0.9$, $0.999$); a small $\epsilon$ in the denominator avoids division by zero."],
     math_=r"$$m_t=\beta_1m_{t-1}+(1-\beta_1)g_t,\qquad v_t=\beta_2v_{t-1}+(1-\beta_2)g_t^2,\qquad \theta^{t+1}\leftarrow\theta^t-\frac{\alpha}{\sqrt{v_t}}\,m_t$$",
     conn="<strong>Steady and evenly paced.</strong> Adjust the sorter in the direction the last few handfuls agree on "
          "(momentum), and take smaller adjustments on weights that have been jumpy and bigger ones on weights "
          "that have barely moved (RMSProp).",
     trap="Writing $\\theta\\leftarrow\\theta-\\alpha g_t/\\sqrt{v_t}$ for Adam: that is RMSProp; Adam puts $m_t$ in the "
          "numerator. The original paper also divides $m_t,v_t$ by $1-\\beta^t$ (bias correction); the lecture's version omits it.",
     kind="ALGORITHM",
     statement=stmt("Adam (adaptive moment estimation).",
                    ["Let $g_t=\\nabla_\\theta\\hat R(\\theta_t)$, $m_0=v_0=0$, and $\\beta_1,\\beta_2\\in[0,1)$.",
                     "For $t=1,2,\\dots$:",
                     ("$m_t=\\beta_1m_{t-1}+(1-\\beta_1)g_t$, $\\ v_t=\\beta_2v_{t-1}+(1-\\beta_2)g_t^2$,", 1),
                     ("$\\theta_{t+1}=\\theta_t-\\frac{\\alpha}{\\sqrt{v_t}}m_t$ (elementwise).", 1)],
                    "Week 10, Lecture 20"),
     hint="Take the numerator from one previous rule and the denominator from the other. Which goes where?",
     bd=[r"<strong>$m_t$ = first moment.</strong> Average gradient: which way to move.",
         r"<strong>$v_t$ = second moment.</strong> Average squared gradient: how big moves have been.",
         r"<strong>$\alpha m_t/\sqrt{v_t}$ = the step.</strong> Direction from $m_t$, per-parameter size from $v_t$."])

# ---------- 18.04 transfer and multi-task ----------
parts = [N(8, 10, "transfer: a net trained on mangoes, reused for papayas", 6.4, "start"),
         papaya(22, 40, 3.6), A(34, 40, 45, 40, 0.7), N(22, 54, "x", 6.6),
         net(46, 22, 64, 36, G3), rich(74, 39, ["g", ("φ*", "s")], 7), N(72, 51, "frozen", 5.8),
         L(98, 18, 98, 62, 0.8, "3 2"), N(98, 69, "layer l", 5.8),
         A(111, 40, 124, 40, 0.7), N(117, 36, "z", 6.6),
         PG([(125, 31), (143, 40), (125, 49)], "#ffffff", 0.9), rich(132, 43, ["f", ("θ", "s")], 6.4),
         A(144, 40, 156, 40, 0.7), N(158, 42.5, "papaya ripe?", 6.2, "start"),
         rich(190, 56, ["only f", ("θ", "s"), " is trained"], 5.8),
         L(6, 74, 234, 74, 0.4, "1 3"),
         N(8, 86, "multi-task: one shared body, two heads", 6.4, "start"),
         mango(22, 106, 4), A(30, 106, 45, 106, 0.7),
         net(46, 92, 56, 30, G2, taper=0.2), rich(74, 109, ["g", ("φ", "s")], 7),
         P("M 102 107 L 112 107 L 112 96 L 124 96", "none", 0.7, ar=True),
         P("M 102 107 L 112 107 L 112 116 L 124 116", "none", 0.7, ar=True),
         PG([(125, 89), (139, 96), (125, 103)], "#ffffff", 0.9), rich(130, 98.5, ["f", ("θ", "s")], 5.8),
         PG([(125, 109), (139, 116), (125, 123)], "#ffffff", 0.9), rich(130, 118.5, ["h", ("ψ", "s")], 5.8),
         A(140, 96, 150, 96, 0.7), N(152, 98.5, "ripe / raw (classify)", 6.0, "start"),
         A(140, 116, 150, 116, 0.7), N(152, 118.5, "sweetness (regress)", 6.0, "start"),
         rich(120, 138, ["z = g", ("φ*", "s"), "(x) tapped at layer l;  fit only f", ("θ", "s"),
                         "(z) by ERM;  multi-task: shared g", ("φ", "s")], 6.2)]
card(4, cat="LEARNING SETUP", title="Transfer Learning and Multi-Task Learning",
     parts=parts,
     cap="Top: the network trained on mango photos is frozen, its layer-l output z is tapped, and only a small new head "
         "is trained to call papayas. Bottom: one shared body feeds two heads, one classifying ripeness, one predicting sweetness.",
     core=[r"<strong>Pretrained net:</strong> $g_{\phi^*}:X\to Y$ learnt by ERM on a large task. Being a composition of layers, it can be tapped at any layer: $z=g_{\phi^*}(x)\big|_{\text{layer }l}$, an embedding of $x$.",
           r"<strong>Transfer:</strong> use $z$ for a downstream task: train only a head $f_\theta(z)$ by ERM (or use $\phi^*$ as the initialisation and fine-tune everything).",
           r"<strong>Multi-task:</strong> one shared $g_\phi$ feeds several heads, e.g. $f_\theta$ (classification) and $h_\psi$ (regression), trained together on the sum of their losses."],
     math_=r"$$z=g_{\phi^*}(x)\big|_{\text{layer }l},\qquad \min_\theta\ \frac1n\sum_{i=1}^nl\big(f_\theta(z_i),y_i\big);\qquad \text{multi-task: }f_\theta\big(g_\phi(x)\big),\ h_\psi\big(g_\phi(x)\big)$$",
     conn="<strong>From mangoes to papayas.</strong> A net that learnt to see mango skin, colour patches and blemishes "
          "already knows most of what a papaya stall needs. Keep those layers, and teach only a small new final "
          "stage on a few papayas.",
     trap="Retraining everything from scratch on the small papaya set: that throws away $\\phi^*$ and overfits. Freeze "
          "$g_{\\phi^*}$ up to layer $l$ and fit only $f_\\theta$, or fine-tune gently from $\\phi^*$.",
     kind="DEFINITION",
     statement=stmt("Transfer and multi-task learning.",
                    ["Let $g_{\\phi^*}$ be a network trained by ERM on a source task.",
                     "Transfer: with $z=g_{\\phi^*}(x)|_{l}$ (output of layer $l$), learn $f_\\theta$ on the target task by",
                     ("$\\min_\\theta\\frac1n\\sum_il(f_\\theta(z_i),y_i)$, $\\phi^*$ fixed.", 1),
                     "Multi-task: heads $f_\\theta$, $h_\\psi$ share one body $g_\\phi$ and are trained jointly."],
                    "Week 10, Lecture 20"),
     hint="You have a net trained on mangoes and only a few papayas. Which part do you keep, which part do you train?",
     bd=[r"<strong>$g_{\phi^*}$ = the mango-trained body.</strong> Parameters $\phi^*$ kept fixed.",
         r"<strong>$z=g_{\phi^*}(x)|_l$ = the tapped embedding.</strong> Layer $l$'s output used as features.",
         r"<strong>$f_\theta,\ h_\psi$ = task heads.</strong> Small networks trained by ERM on top of $z$."])

# ---------- 18.05 distillation ----------
parts = [mango(14, 72, 4.5), A(22, 66, 33, 44, 0.7), A(22, 78, 40, 104, 0.7), N(14, 86, "x", 6.6),
         R(34, 14, 78, 40, G3, 0.9, 3), N(67, 28, "big sorting machine", 6.2), rich(67, 40, ["teacher g", ("φ", "s")], 6.2),
         L(104, 16, 104, 52, 0.8, "3 2"), N(104, 62, "layer l", 5.8),
         phone(54, 84, 22, 36),
         L(65, 89, 65, 114, 0.7, "3 2")]
# distributions of the tapped layer: three bars each
pt, ps = [6, 22, 10], [9, 17, 12]
for i, (a_, b_) in enumerate(zip(pt, ps)):
    parts += [R(140 + i * 9, 42 - a_, 7, a_, G3, 0.6), R(140 + i * 9, 112 - b_, 7, b_, G2, 0.6)]
parts += [L(136, 42, 170, 42, 0.6), L(136, 112, 170, 112, 0.6),
          N(153, 51, "p of zₜ", 6.0),
          N(153, 121, "p of zₛ", 6.0),
          P("M 112 34 L 134 34", "none", 0.7, ar=True), P("M 77 105 L 134 105", "none", 0.7, ar=True),
          N(122, 30, "zₜ", 6.4), N(110, 101, "zₛ", 6.4),
          rich(65, 80, ["phone app f", ("θ", "s")], 6.0),
          A(168, 38, 186, 66, 0.7), A(168, 104, 186, 84, 0.7),
          R(176, 68, 54, 14, "#ffffff", 0.9, 2),
          rich(203, 77.5, ["D(p", ("zₜ", "s"), " ‖ p", ("zₛ", "s"), ")"], 6.2),
          N(203, 96, "+ label loss", 6.0), rich(203, 105, ["l(f", ("θ", "s"), "(x), y)"], 6.0),
          rich(120, 138, ["R̂", ("s", "s"), "(θ) = D(p", ("zₜ", "s"), " ‖ p", ("zₛ", "s"), ") + (1/N) Σ l(f", ("θ", "s"), "(x), y),   dim zₜ = dim zₛ"], 6.4)]
card(5, cat="LEARNING SETUP", title="Knowledge Distillation: the Machine Teaches the Phone App",
     parts=parts,
     cap="The same mango goes through the big sorting machine (teacher) and the phone app (student). The app is trained "
         "so that its layer-l output zₛ is distributed like the machine's zₜ, while still fitting the true labels.",
     core=[r"<strong>Setting:</strong> a teacher $g_\phi$ trained on a task with $(X,Y)\sim P_{XY}$, and a student $f_\theta$ with far fewer parameters. Goal: match the teacher's performance.",
           r"<strong>Match a layer:</strong> tap both at a layer with $\dim z_t=\dim z_s$: $z_t=g_{\phi^*}|_l$, $z_s=f_\theta|_l$, and regularise the student so that $D(p_{z_t}\|p_{z_s})$ is small.",
           r"<strong>Objective:</strong> $\hat R_s(\theta)=D(p_{z_t}\|p_{z_s})+\frac1N\sum l(f_\theta(x),y)$: the student learns the teacher's features and the labels together."],
     math_=r"$$\theta^*=\arg\min_\theta\ \hat R_s(\theta),\qquad \hat R_s(\theta)=D\big(p_{z_t}\,\|\,p_{z_s}\big)+\frac1N\sum_{i=1}^Nl\big(f_\theta(x_i),y_i\big)$$",
     conn="<strong>The big machine teaches the phone app.</strong> The stall's warehouse sorter is accurate but huge. A "
          "phone app is trained to see each mango the way the machine sees it at one stage, and to get the ripe/raw "
          "labels right, so a street vendor can carry it.",
     trap="Training the student on the labels alone: that is ordinary ERM and ignores the teacher. Distillation adds "
          "the divergence term, and it needs $\\dim z_t=\\dim z_s$ at the matched layer; $D$ is not symmetric, so the order matters.",
     kind="DEFINITION",
     statement=stmt("Knowledge distillation.",
                    ["Let a teacher $g_{\\phi^*}$ be trained on a task, and a student $f_\\theta$ have fewer parameters.",
                     "Tap both at layer $l$: $z_t=g_{\\phi^*}|_l$, $z_s=f_\\theta|_l$, with $\\dim z_t=\\dim z_s$.",
                     "The student minimises",
                     ("$\\hat R_s(\\theta)=D(p_{z_t}\\|p_{z_s})+\\frac1N\\sum_il(f_\\theta(x_i),y_i)$.", 1)],
                    "Week 10, Lecture 20"),
     hint="The phone app is too small to learn alone as well as the machine. What extra term ties it to the machine?",
     bd=[r"<strong>$z_t,\ z_s$ = layer-$l$ outputs.</strong> Teacher's and student's views of the same mango, same width.",
         r"<strong>$D(p_{z_t}\|p_{z_s})$ = copy the teacher.</strong> A divergence (e.g. KL) between their distributions.",
         r"<strong>$\frac1N\sum l(f_\theta(x),y)$ = fit the labels.</strong> The usual empirical risk."])

STORY = {
    61801: ("STORY 18 · STEP 1 · A HANDFUL AT A TIME", "Train on random <b>mini-batches</b>: cheap, noisy gradient steps.",
            [[60905, "gradient descent"], [61106, "SGD as a regulariser"], [61706, "the transformer to train"]],
            [[61802, "adaptive steps"]]),
    61802: ("STORY 18 · STEP 2 · ADAPTIVE STEPS", "<b>Momentum</b> averages gradients; <b>RMSProp</b> divides by their RMS.",
            [[61801, "plain SGD"]], [[61803, "combine both"]]),
    61803: ("STORY 18 · STEP 3 · ADAM", "Adam steps by <b>α mₜ / √vₜ</b>: momentum's direction, RMSProp's scale.",
            [[61802, "momentum and RMSProp"]], [[61804, "reuse a trained net"]]),
    61804: ("STORY 18 · STEP 4 · REUSE", "Tap a trained net at layer l and <b>train only a head</b>; or share one body across tasks.",
            [[61803, "training the body"], [61402, "layers of an MLP"]], [[61805, "a small student"]]),
    61805: ("STORY 18 · STEP 5 · DISTIL", "A small student matches the teacher's layer via a <b>divergence D</b> between layer-l distributions, plus the label loss.",
            [[61804, "tapping a layer"], [60202, "KL divergence"]], []),
}
