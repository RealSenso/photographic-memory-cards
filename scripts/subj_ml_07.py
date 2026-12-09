"""ML topic 07 (lecture note 7): gradient descent, step size, Adagrad, Newton's method.
Mango picture: adjusting the picking rule's weights step by step, downhill on the basket's loss."""
from ml_lib import *

TOPIC = 7

def H(x):  # height of the loss above the axis at screen x (a bowl with a little wiggle)
    return 10 + ((x - 130) / 100) ** 2 * 90 + 5 * math.sin((x - 40) / 18)

def Y(x): return 118 - H(x)

def dY(x, h=0.01): return (Y(x + h) - Y(x - h)) / (2 * h)

def d1():
    w0 = 64
    g = dY(w0); c = (dY(w0 + 0.5) - dY(w0 - 0.5))
    tang = L(w0 - 26, Y(w0) - g * 26, w0 + 36, Y(w0) + g * 36, 0.8, "4 2")
    quad = curve(lambda x: Y(w0) + g * (x - w0) + 0.5 * c * (x - w0) ** 2, 38, 128, d="1 2")
    return (ax(24, 118, 226, 16) + curve(Y, 30, 226) + tang + quad + C(w0, Y(w0), 2.2, "#000")
            + N(w0 + 6, Y(w0) + 4, "w", 6.5, "start") + N(210, 34, "ℓ(w)", 6.5)
            + N(118, 132, "1st order: ℓ(w) + g(w)ᵀs   2nd order: + ½ sᵀH(w)s", 6.3)
            + N(120, 22, "loss of the picking rule on the basket", 6.3))

def d2():
    pts = [44]
    for _ in range(7):
        w = pts[-1]; pts.append(w + 9 * (-dY(w)) * -1 if False else w - 12 * (-dY(w)))
    out = ax(24, 118, 226, 16) + curve(Y, 30, 226)
    for a, b in zip(pts, pts[1:]):
        out += arrow(a, Y(a), b, Y(b), 0.8)
    out += "".join(C(x, Y(x), 1.8, "#000") for x in pts)
    return (out + N(44, Y(44) - 8, "w₀", 6.5) + N(170, 30, "s = −α g(w)", 6.8)
            + N(120, 134, "ℓ(w − α g) ≈ ℓ(w) − α gᵀg < ℓ(w) for small α > 0", 6.5))

def d3():
    out = ""
    for k, (x0, alpha, lab, n) in enumerate([(20, 0.08, "α too small: crawls", 4), (96, 0.42, "α right", 4), (164, 1.06, "α too large: diverges", 3)]):
        c = x0 + 34
        fx = lambda x, c=c: 100 - ((x - c) / 30) ** 2 * 50
        out += curve(fx, x0 + 4, x0 + 64, 30)
        w = x0 + 10
        for _ in range(n):
            w2 = w - alpha * 2 * (w - c)
            out += arrow(w, fx(w), w2, fx(w2), 0.7)
            w = w2
        out += N(c, 114, lab, 6)
    return out + N(120, 134, "safe choice: αₜ = c / t, which eventually is small enough", 6.5)

def d4():
    out = E(120, 66, 90, 22, 0, "none", 0.6) + E(120, 66, 56, 13, 0, "none", 0.6) + E(120, 66, 22, 5, 0, "none", 0.6)
    gd = [(40, 50), (62, 82), (78, 52), (96, 78), (108, 58)]
    ad = [(40, 50), (72, 58), (98, 63), (114, 65)]
    out += poly(gd, 0.9) + poly(ad, 0.9, "4 2") + C(120, 66, 1.8, "#000")
    return (out + N(40, 42, "start", 6.3) + N(120, 104, "plain GD zig-zags along the steep feature (solid)", 6.3)
            + N(120, 114, "Adagrad: zₐ ← zₐ + gₐ², wₐ ← wₐ − α gₐ / √(zₐ + ε) (dashed)", 6.3)
            + N(120, 132, "big steady gradients → small steps, rare features → big steps", 6.3))

def d5():
    w0 = 70
    g = dY(w0); c = 2 * 90 / 100 ** 2 * 0.75
    par = lambda x: Y(w0) + g * (x - w0) - 0.5 * c * (x - w0) ** 2
    wn = w0 + g / c
    return (ax(24, 118, 226, 16) + curve(Y, 30, 226) + curve(par, 34, 190, d="4 2") + C(w0, Y(w0), 2.2, "#000")
            + C(wn, par(wn), 2, "#fff") + arrow(w0 + 2, Y(w0) + 3, wn - 3, par(wn) + 1, 0.8)
            + N(w0 - 4, Y(w0) - 4, "w", 6.5, "end") + N(wn, par(wn) + 11, "w − H⁻¹g", 6.5)
            + N(60, 30, "local parabola (dashed)", 6.3, "start") + N(120, 134, "Newton jumps to the parabola's minimum", 6.5))

CARDS = {
1: dict(cat="IDEA", title="Taylor Approximation: Pretend the Loss Is Simple", d=d1, kind="DEFINITION",
  stmt=st("Local approximations of a loss.", [
      "To minimise a convex, continuous, differentiable $\\ell(\\mathbf w)$, iterate $\\mathbf w^{t+1}=\\mathbf w^t+\\mathbf s$ until $\\|\\mathbf w^{t+1}-\\mathbf w^t\\|\\lt\\epsilon$.",
      "For small $\\|\\mathbf s\\|$:",
      "> first order: $\\ell(\\mathbf w+\\mathbf s)\\approx\\ell(\\mathbf w)+g(\\mathbf w)^\\top\\mathbf s$,",
      "> second order: $\\ell(\\mathbf w+\\mathbf s)\\approx\\ell(\\mathbf w)+g(\\mathbf w)^\\top\\mathbf s+\\frac12\\mathbf s^\\top H(\\mathbf w)\\mathbf s$,",
      "where $g(\\mathbf w)=\\nabla\\ell(\\mathbf w)$ is the gradient and $H(\\mathbf w)=\\nabla^2\\ell(\\mathbf w)$ the Hessian."], "CS 4780 lecture 7"),
  hint="You cannot see the whole loss of your picking rule. What simple shape can you trust right around your current weights?",
  bd=["<strong>$g(\\mathbf w)^\\top\\mathbf s$ = the slope term.</strong> How the loss changes if you move the weights by $\\mathbf s$, to first order.",
      "<strong>$\\frac12\\mathbf s^\\top H\\mathbf s$ = the curvature term.</strong> How the slope itself bends; needs twice-differentiability.",
      "<strong>small $\\|\\mathbf s\\|$ = only valid nearby.</strong> Both approximations are local."],
  conn="<strong>Tweaking the rule a little.</strong> If you raise the weight on yellowness slightly, how many more mangoes in your basket does the rule get wrong? For small tweaks, a straight line (slope) or a parabola (slope and bend) predicts this well.",
  cap="The loss ℓ(w) of the picking rule (solid), its first-order approximation ℓ(w) + g(w)ᵀs (dashed tangent) and its second-order approximation with ½ sᵀH(w)s (dotted parabola) at the current w.",
  core=["<strong>Hill-climbing template:</strong> repeat $\\mathbf w\\leftarrow\\mathbf w+\\mathbf s$ until the change is below $\\epsilon$.",
        "<strong>Gradient descent</strong> uses the first-order model; <strong>Newton</strong> the second-order one.",
        "<strong>Trade-off:</strong> the Hessian is more accurate but costs $d\\times d$."],
  math="$$\\ell(\\mathbf w+\\mathbf s)\\approx\\ell(\\mathbf w)+g(\\mathbf w)^\\top\\mathbf s+\\tfrac12\\mathbf s^\\top H(\\mathbf w)\\mathbf s$$",
  trap="The approximation is only trusted for small $\\|\\mathbf s\\|$; a step that leaves that region can increase the loss."),
2: dict(cat="ALGORITHM", title="Gradient Descent: Step Against the Gradient", d=d2, kind="THEOREM",
  stmt=st("Gradient descent decreases the loss.", [
      "Choose $\\mathbf s=-\\alpha g(\\mathbf w)$ for a small $\\alpha\\gt0$.",
      "Then, to first order,",
      "> $\\ell(\\mathbf w-\\alpha g(\\mathbf w))\\approx\\ell(\\mathbf w)-\\alpha\\,g(\\mathbf w)^\\top g(\\mathbf w)\\lt\\ell(\\mathbf w)$",
      "whenever $g(\\mathbf w)\\ne\\mathbf 0$, since $g^\\top g=\\|g\\|^2\\gt0$."], "CS 4780 lecture 7"),
  hint="On a hillside in fog, which way do you step to go down, and how far?",
  bd=["<strong>$-g(\\mathbf w)$ = steepest downhill.</strong> The gradient points uphill; go the other way.",
      "<strong>$\\alpha$ = the step size (learning rate).</strong> Small enough that the linear approximation still holds.",
      "<strong>$\\alpha g^\\top g\\gt0$ = guaranteed decrease.</strong> Unless you are already at a stationary point."],
  conn="<strong>Fixing the rule bit by bit.</strong> Count how the basket loss changes for a small nudge of each weight, then nudge every weight the way that lowers the loss. Repeat until nothing improves: you have walked downhill to the best rule.",
  cap="Starting at w₀, each step s = −α g(w) moves downhill on the loss. For small α the loss drops by about α gᵀg at every step.",
  core=["<strong>Update:</strong> $\\mathbf w\\leftarrow\\mathbf w-\\alpha\\nabla\\ell(\\mathbf w)$.",
        "<strong>Stop:</strong> when $\\|\\mathbf w^{t+1}-\\mathbf w^t\\|\\lt\\epsilon$.",
        "<strong>Convex loss:</strong> the stationary point reached is the global minimum."],
  math="$$\\ell(\\mathbf w-\\alpha g)\\approx\\ell(\\mathbf w)-\\alpha\\,\\|g(\\mathbf w)\\|^2\\lt\\ell(\\mathbf w)$$",
  trap="The decrease is only guaranteed to first order, i.e. for sufficiently small $\\alpha$; a large $\\alpha$ can overshoot and increase the loss."),
3: dict(cat="TUNING", title="The Learning Rate: a Dark Art", d=d3, kind="PROPOSITION",
  stmt=st("Choosing the step size.", [
      "Gradient descent converges only if $\\alpha$ is sufficiently small.",
      "If $\\alpha$ is too large, the iterates can diverge.",
      "A safe (but sometimes slow) schedule is $\\alpha_t=\\frac c{t}$ for a constant $c\\gt0$:",
      "> it eventually becomes small enough to converge, from any starting point."], "CS 4780 lecture 7"),
  hint="Nudging the weights too timidly, or too boldly: what happens in each case?",
  bd=["<strong>small $\\alpha$ = tiny careful steps.</strong> Always downhill, but it may take forever.",
      "<strong>large $\\alpha$ = overshoot.</strong> Jumps across the valley, each time higher up the other side.",
      "<strong>$\\alpha_t=c/t$ = shrink over time.</strong> Big steps early, small steps later."],
  conn="<strong>How hard to adjust.</strong> After each bad mango you could change your rule a tiny bit (you learn painfully slowly) or a lot (you swing between “only yellow ones” and “only green ones”). Shrinking your adjustments as the season goes on is the safe middle.",
  cap="Three step sizes on the same loss: too small creeps toward the minimum, a good α gets there, too large bounces out. A decaying αₜ = c/t is a safe choice.",
  core=["<strong>Too small:</strong> slow convergence.",
        "<strong>Too large:</strong> oscillation or divergence.",
        "<strong>Schedules and adaptivity:</strong> $c/t$ decay, or per-feature rates (Adagrad)."],
  math="$$\\alpha_t=\\frac ct,\\qquad \\mathbf w^{t+1}=\\mathbf w^t-\\alpha_t\\,g(\\mathbf w^t)$$",
  trap="Divergence is not a bug in the gradient; it is usually a step size that is too large for the curvature of the loss."),
4: dict(cat="ALGORITHM", title="Adagrad: a Step Size per Feature", d=d4, kind="ALGORITHM",
  stmt=st("Adagrad.", [
      "Initialise $\\mathbf w=\\mathbf 0$ and $z_d=0$ for every feature $d$.",
      "Repeat until $\\|\\mathbf w^{t+1}-\\mathbf w^t\\|\\lt\\delta$:",
      "> $\\mathbf g=\\partial\\ell(\\mathbf w)/\\partial\\mathbf w$;",
      "> for all $d$: $z_d\\leftarrow z_d+g_d^2$, $w_d^{t+1}\\leftarrow w_d^t-\\alpha\\frac{g_d}{\\sqrt{z_d+\\epsilon}}$."], "CS 4780 lecture 7"),
  hint="Softness readings swing wildly while the smell score barely moves. Should both weights get the same step?",
  bd=["<strong>$z_d$ = running sum of squared gradients.</strong> How much feature $d$ has been pushed so far.",
      "<strong>$g_d/\\sqrt{z_d+\\epsilon}$ = normalised step.</strong> Features with large gradients get small steps, quiet ones large steps.",
      "<strong>$\\epsilon$ = avoids division by zero.</strong> For features whose gradient has been zero."],
  conn="<strong>Different features, different nerves.</strong> Softness readings vary a lot and push the weights hard; a rare clue such as a sticky stem barely ever appears. Adagrad calms the loud feature and listens harder to the rare one.",
  cap="On a loss that is steep in one feature and flat in the other, plain gradient descent zig-zags (solid). Adagrad divides each step by √(zₐ + ε) and heads straight in (dashed).",
  core=["<strong>Per-feature learning rates</strong> adapt to each feature's gradient history.",
        "<strong>Useful</strong> when features differ in scale or frequency (common vs rare words).",
        "<strong>Steps shrink</strong> automatically as $z_d$ grows."],
  math="$$z_d\\leftarrow z_d+g_d^2,\\qquad w_d\\leftarrow w_d-\\alpha\\frac{g_d}{\\sqrt{z_d+\\epsilon}}$$",
  trap="$z_d$ only grows, so Adagrad's steps keep shrinking; on long runs it can stall (later methods such as RMSprop/Adam use decaying averages)."),
5: dict(cat="ALGORITHM", title="Newton's Method: Jump to the Parabola's Minimum", d=d5, kind="ALGORITHM",
  stmt=st("Newton's method.", [
      "For twice-differentiable convex $\\ell$, the Hessian $H(\\mathbf w)$ is symmetric positive semi-definite.",
      "Minimise the second-order model: $\\operatorname{argmin}_{\\mathbf s}\\ell(\\mathbf w)+g^\\top\\mathbf s+\\frac12\\mathbf s^\\top H\\mathbf s$.",
      "Setting the derivative to zero: $g(\\mathbf w)+H(\\mathbf w)\\mathbf s=\\mathbf 0\\Rightarrow\\mathbf s=-[H(\\mathbf w)]^{-1}g(\\mathbf w)$.",
      "Very fast near the optimum; can diverge where $\\ell$ is nearly flat (tiny curvature, huge steps).",
      "Practice: diagonal Hessian approximations, or start with gradient descent and finish with Newton."], "CS 4780 lecture 7"),
  hint="If the loss near your weights looks like a bowl, why not jump straight to the bottom of the bowl?",
  bd=["<strong>$H(\\mathbf w)$ = the local bend.</strong> All second derivatives; $d\\times d$ and expensive.",
      "<strong>$-H^{-1}g$ = the bowl's bottom.</strong> No step size: the step comes from the curvature.",
      "<strong>Flat directions = danger.</strong> Near-zero curvature makes $H^{-1}$ huge and the step leaves the region where the parabola is accurate."],
  conn="<strong>Reading the shape, not just the slope.</strong> Knowing both how fast the loss changes and how that change bends, you can guess where the best weights are and jump there. Near the best rule this is very fast; far away the guess can send you somewhere absurd.",
  cap="At w the loss (solid) is replaced by its local parabola (dashed); Newton's step w − H⁻¹g lands at the parabola's minimum, close to the true minimum when the approximation is good.",
  core=["<strong>Quadratic model:</strong> exact for quadratic losses (one step solves least squares).",
        "<strong>Convergence:</strong> very fast when the approximation is accurate, e.g. 8 iterations vs 100+ for GD.",
        "<strong>Hybrid:</strong> a few GD steps first, then Newton near the optimum."],
  math="$$\\mathbf s=-[H(\\mathbf w)]^{-1}g(\\mathbf w)$$",
  trap="Newton's method has no step size that guarantees small steps; unlike gradient descent it can diverge on flat regions."),
}

STORY = {
50701: story("STORY 7 · STEP 1 · LOCAL PICTURE", "Logistic regression has no closed form, so we <b>approximate the loss locally</b> by its Taylor expansion.", [(50602, "no closed form")], [(50702, "first order: gradient descent"), (50705, "second order: Newton")]),
50702: story("STORY 7 · STEP 2 · DOWNHILL", "Step along <b>−αg</b>: for small α the loss always drops.", [(50701, "first-order model"), (50604, "the log-loss gradient")], [(50703, "how big a step"), (51602, "descent in function space")]),
50703: story("STORY 7 · STEP 3 · STEP SIZE", "Too small crawls, too large diverges; <b>αₜ = c/t</b> is safe.", [(50702, "gradient descent")], [(50704, "a step size per feature"), (51204, "early stopping")]),
50704: story("STORY 7 · STEP 4 · PER FEATURE", "<b>Adagrad</b> divides each feature's step by its gradient history.", [(50703, "one global α")], [(50705, "using curvature instead")]),
50705: story("STORY 7 · STEP 5 · USE THE BEND", "<b>Newton</b> jumps to the minimum of the local parabola: fast but can diverge.", [(50701, "second-order model"), (50704, "adaptive steps")], [(50803, "a closed form for least squares")]),
}
