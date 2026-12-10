"""DSA topic 01: complexity, O / Ω / Θ, worst / average / amortized cost, the mergesort recurrence and the master theorem.
Library picture: n = the number of books in the library; f(n) = the steps a librarian needs to find, shelve or sort them."""
from dsa_lib import *

SUBJECT = "DSA"
TP = 1

# ---------- 1.01 Big-O ----------
f = lambda n: 2 * n * n + 4 * n + 10
x0, y0, sx, sy = 30, 120, 18, 0.3
c1 = card(TP, 1, "ASYMPTOTIC UPPER BOUND", "Big-O: An Upper Bound That Holds From Some n₀ On",
    [axes(x0, y0, 226, 14),
     curve(lambda n: 3 * n * n, 0, 10.6, x0, y0, sx, sy, w=1.1, d="4 3"),
     curve(f, 0, 10.6, x0, y0, sx, sy, w=1.2),
     L(x0 + 6 * sx, y0, x0 + 6 * sx, y0 - f(6) * sy, 0.8, d="2 2"), N(x0 + 6 * sx, y0 + 9, "n₀ = 6", 6.6),
     N(x0 + 9.3 * sx, y0 - 3 * 9.3 ** 2 * sy - 6, "C·g(n) = 3n²", 6.6, "end"),
     N(222, 102, "solid: f(n) = 2n² + 4n + 10", 6.6, "end"),
     N(x0 + 2.4 * sx, 52, "for n ≥ n₀ the solid curve", 6.2), N(x0 + 2.4 * sx, 60, "stays under the dashed one", 6.2),
     N(x0 + 3, 12, "steps to shelve n books", 6.4, "start"), N(222, y0 + 9, "n books", 6.4, "end")],
    "The librarian's steps f(n) = 2n² + 4n + 10 against the bound C·g(n) = 3n². From n₀ = 6 on, f(n) ≤ 3n², so f(n) is O(n²). "
    "Before n₀ the bound may fail, and that is allowed.",
    ["<strong>Definition:</strong> $f(n)=O(g(n))$ iff there are a real $C\\gt 0$ and an integer $n_0$ with $f(n)\\le C\\,g(n)$ for all $n\\ge n_0$.",
     "<strong>A class of functions:</strong> $O(g)$ is a set; $2n^2+4n+10\\in O(n^2)\\subset O(n^3)$, but it is not $O(n)$.",
     "<strong>Sum rule:</strong> if $f_1=O(g_1)$ and $f_2=O(g_2)$ then $f_1+f_2=O(\\max(g_1,g_2))$."],
    "$$f(n)=O(g(n))\\iff\\exists\\,C\\gt 0,\\ n_0:\\ f(n)\\le C\\,g(n)\\ \\ \\forall n\\ge n_0$$",
    "<strong>How long to shelve the returns.</strong> A librarian who compares every returned book with every other one takes about "
    "$2n^2+4n+10$ steps for $n$ books. Saying it is $O(n^2)$ means: past some pile size, the steps never exceed a fixed multiple of $n^2$. "
    "The constant 3 and the threshold 6 are whatever makes the inequality true; neither is unique.",
    "Treating O as “equals”. f = O(n²) does not mean f grows like n²; a linear f is also O(n²). For a tight statement use Θ. "
    "And the constant C may not depend on n.",
    "DEFINITION",
    stmt("Big-O (asymptotic upper bound).",
         [ln("Let $f,g$ be positive functions of the input size $n$."),
          ln("$f(n)$ is $O(g(n))$ if and only if there exist a real constant $C\\gt 0$ and an integer $n_0\\ge 1$ such that"),
          ln("$f(n)\\le C\\,g(n)$ for all $n\\ge n_0$.", True),
          ln("Example: $2n^2+4n+10\\le 3n^2$ for all $n\\ge 6$, so $2n^2+4n+10$ is $O(n^2)$.")],
         "IISc DSA notes 1.2.1, 1.2.7; CLRS 3.1"),
    "Shelving n returned books takes 2n² + 4n + 10 steps. Past which pile size can you promise “at most 3n²”?",
    ["<strong>$C$ = a fixed multiple.</strong> One number chosen once, for all $n$; machine speed and constant factors hide in it.",
     "<strong>$n_0$ = “from this pile size on”.</strong> Small piles may break the bound; only large $n$ counts.",
     "<strong>$f(n)\\le C\\,g(n)$ = $g$ caps the growth.</strong> An upper bound only: $f$ may grow much more slowly than $g$."])
story(c1, "UPPER BOUND", "Every cost in this course is compared through O, Ω and Θ: this card fixes what “at most” means for large inputs.",
      n=[(70102, "add the matching lower bound"), (70103, "use it to rank growth rates")])

# ---------- 1.02 Omega and Theta ----------
g = lambda n: n * n
x0, y0, sx, sy = 30, 120, 18, 0.28
c2 = card(TP, 2, "TIGHT BOUND", "Big-Ω and Big-Θ: Lower and Tight Bounds",
    [axes(x0, y0, 226, 14),
     curve(lambda n: 4 * g(n), 0, 10.6, x0, y0, sx, sy, w=1, d="4 3"),
     curve(lambda n: 2 * n * n + 4 * n + 10, 0, 10.6, x0, y0, sx, sy, w=1.2),
     curve(lambda n: 2 * g(n), 0, 10.6, x0, y0, sx, sy, w=1, d="4 3"),
     N(x0 + 6.9 * sx - 4, y0 - 4 * 6.9 ** 2 * sy, "C₂ g(n) = 4n²", 6.4, "end"),
     N(222, y0 - 2 * 10.6 ** 2 * sy + 22, "C₁ g(n) = 2n²", 6.4, "end"),
     N(222, 44, "f(n) = 2n² + 4n + 10", 6.4, "end"),
     L(x0 + 4 * sx, y0, x0 + 4 * sx, y0 - 4 * 16 * sy, 0.8, d="2 2"), N(x0 + 4 * sx, y0 + 9, "n₀ = 4", 6.4),
     N(x0 + 3, 12, "steps to shelve n books", 6.4, "start"), N(222, y0 + 9, "n books", 6.4, "end")],
    "f(n) = 2n² + 4n + 10 stays between C₁g(n) = 2n² and C₂g(n) = 4n² from n₀ = 4 on, so f is Θ(n²): "
    "O(n²) from the upper curve, Ω(n²) from the lower one.",
    ["<strong>Ω:</strong> $f=\\Omega(g)$ iff $\\exists C\\gt 0,n_0$ with $f(n)\\ge Cg(n)$ for all $n\\ge n_0$ (the notes also allow “for infinitely many $n$”).",
     "<strong>Θ:</strong> $f=\\Theta(g)$ iff $\\exists C_1,C_2\\gt 0,n_0$ with $C_1g(n)\\le f(n)\\le C_2g(n)$ for all $n\\ge n_0$.",
     "<strong>Link:</strong> $f=\\Theta(g)\\iff f=O(g)$ and $f=\\Omega(g)$; every degree-$k$ polynomial with positive leading coefficient is $\\Theta(n^k)$."],
    "$$C_1\\,g(n)\\le f(n)\\le C_2\\,g(n)\\quad\\forall n\\ge n_0\\iff f(n)=\\Theta(g(n))$$",
    "<strong>No faster, no slower.</strong> “Shelving takes $O(n^2)$” only promises it is not worse. “It takes $\\Omega(n^2)$” "
    "says it is not better either. Together, $\\Theta(n^2)$: doubling the pile of returns roughly quadruples the work, whatever the constants.",
    "Writing Ω when a worst case is meant. Ω, O and Θ are statements about functions, not about cases: the worst-case time of "
    "insertion sort is Θ(n²) and its best-case time is Θ(n). Do not say “insertion sort is Ω(n²)”.",
    "DEFINITION",
    stmt("Big-Ω and Big-Θ.",
         [ln("$f(n)$ is $\\Omega(g(n))$ if there exist $C\\gt 0$ and $n_0$ such that $f(n)\\ge C\\,g(n)$ for all $n\\ge n_0$."),
          ln("$f(n)$ is $\\Theta(g(n))$ if there exist $C_1,C_2\\gt 0$ and $n_0$ such that"),
          ln("$C_1\\,g(n)\\le f(n)\\le C_2\\,g(n)$ for all $n\\ge n_0$.", True),
          ln("Hence $f=\\Theta(g)$ if and only if $f=O(g)$ and $f=\\Omega(g)$.")],
         "IISc DSA notes 1.2.6; CLRS 3.1 (Theorem 3.1)"),
    "You know shelving is never worse than 4n² steps. What extra promise turns “at most n²” into “exactly order n²”?",
    ["<strong>$C_1g(n)$ = the floor.</strong> The Ω part: from $n_0$ on, the work is at least a fixed fraction of $g$.",
     "<strong>$C_2g(n)$ = the ceiling.</strong> The O part: from $n_0$ on, the work is at most a fixed multiple of $g$.",
     "<strong>Same $n_0$ for both.</strong> Take the larger of the two thresholds; past it $f$ is squeezed between the two curves."])
story(c2, "TIGHT BOUND", "With a floor and a ceiling, a running time gets one growth rate: Θ is what exam answers should state.",
      f=[(70101, "the upper half of Θ")], n=[(70103, "compare growth rates and constants"), (71503, "Ω(n log n) for sorting by comparisons")])

# ---------- 1.03 Growth rates and the constant ----------
x0, y0 = 30, 120
c3 = card(TP, 3, "GROWTH RATES", "Growth Rates and the Role of the Constant",
    [axes(x0, y0, 226, 14),
     curve(lambda t: 100 * t / 10, 0, 19, x0, y0, 10, 0.55, w=1),
     curve(lambda t: 5 * t * t / 10, 0, 19, x0, y0, 10, 0.55, w=1, d="4 3"),
     curve(lambda t: 2 ** t / 10, 0, 19, x0, y0, 10, 0.55, w=1.2),
     N(x0 + 19 * 10, y0 - 190 * 0.55 - 3, "100n", 6.6, "end"),
     N(x0 + 13.6 * 10 - 2, y0 - 5 * 13.6 ** 2 / 10 * 0.55 - 8, "5n²", 6.6, "end"),
     N(x0 + 11.9 * 10 - 8, 24, "2ⁿ", 6.6, "end"),
     L(x0 + 10 * 10, y0, x0 + 10 * 10, y0 - 100 * 0.55, 0.7, d="2 2"), N(x0 + 100, y0 + 9, "n = 10", 6.2),
     N(x0 + 4, 12, "steps (÷10)", 6.2, "start"), N(222, y0 + 9, "n books", 6.4, "end"),
     N(40, 34, "small n: the constant decides", 6.2, "start"), N(40, 42, "large n: the growth rate decides", 6.2, "start")],
    "Three ways of shelving n books: 100n, 5n² and 2ⁿ steps. For n below about 10 the exponential method is cheapest; "
    "past the crossings the order is fixed for good: 100n < 5n² < 2ⁿ.",
    ["<strong>Order:</strong> $1\\prec\\log n\\prec n\\prec n\\log n\\prec n^2\\prec n^3\\prec 2^n\\prec n!\\prec n^n$ for large $n$.",
     "<strong>Constant:</strong> O hides it, so an $O(n^2)$ method with a small constant can beat an $O(n)$ method on the inputs that occur.",
     "<strong>Speed-up:</strong> with 10× more time an $O(n)$ method handles 10× more data, an $O(n^2)$ one about 3×, an $O(2^n)$ one only a few more items."],
    "$$\\lim_{n\\to\\infty}\\frac{f(n)}{g(n)}=0\\ \\Rightarrow\\ f=O(g),\\ f\\ne\\Omega(g);\\qquad \\text{e.g. } \\frac{100n}{5n^2}\\to 0$$",
    "<strong>A faster computer at the circulation desk.</strong> A desk computer that runs 10 times faster lets the linear "
    "method handle 10 times as many books in the same minute, the $5n^2$ method only about 3 times as many, and the $2^n$ method only 3 more books. "
    "Better hardware helps; a better growth rate helps far more.",
    "Comparing by the constant instead of the growth: 1000n is O(n) and beats n² only for n > 1000. Also, 3ⁿ is not O(2ⁿ) "
    "(the ratio (3/2)ⁿ is unbounded), and log(nᵏ) = k log n is Θ(log n) while (log n)ᵏ is not.",
    "PROPOSITION",
    stmt("Comparing growth rates.",
         [ln("If $\\lim_{n\\to\\infty}f(n)/g(n)=0$, then $f=O(g)$ but $f\\ne\\Omega(g)$."),
          ln("If the limit is a constant $c$ with $0\\lt c\\lt\\infty$, then $f=\\Theta(g)$."),
          ln("For constants $k\\ge 1$, $a\\gt 1$, $\\varepsilon\\gt 0$:"),
          ln("$\\log n\\prec n^{\\varepsilon}$, $\\ n^k\\prec a^n$, $\\ a^n\\prec n!\\prec n^n$.", True),
          ln("The constant in O depends on algorithm, machine and compiler; only the growth rate is machine-independent.")],
         "IISc DSA notes 1.2.2-1.2.4 (Table 1.1); CLRS 3.2"),
    "A desk computer gets 10× faster. How many more books can each of three shelving methods handle in the same minute?",
    ["<strong>$f/g\\to 0$ = $f$ is eventually negligible.</strong> Then $f=O(g)$ and never $\\Theta(g)$.",
     "<strong>$n^k\\prec a^n$ = any polynomial loses to an exponential.</strong> The crossing may be late, but it always comes.",
     "<strong>The constant = where the crossing is.</strong> It moves the crossing point, not the final order."])
story(c3, "GROWTH ORDER", "Ranking growth rates is the everyday use of O: it says which method wins once the library is large.",
      f=[(70101, "the definition behind the ranking"), (70102, "Θ for a tight comparison")],
      n=[(70104, "which input the bound is about"), (71601, "polynomial versus exponential: tractable or not")])

# ---------- 1.04 Worst / average / amortized ----------
costs = [1, 2, 1, 3, 1, 2, 1, 4, 1, 2, 1, 3, 1, 2, 1, 5]
x0, y0, bw = 30, 112, 11.5
parts = [axes(x0 - 6, y0, 226, 20)]
for i, cc in enumerate(costs):
    parts.append(R(f1(x0 + i * bw), f1(y0 - cc * 15), bw - 3, cc * 15, GREY if cc > 2 else "#ffffff", 0.8))
parts += [L(x0 - 6, y0 - 2 * 15, 222, y0 - 2 * 15, 0.9, d="4 3"), N(122, 50, "dashed: amortized < 2 per return", 6.2, "start"),
          N(x0 + 15 * bw + 4, y0 - 5 * 15 - 4, "worst: 5", 6.2, "end"),
          N(x0 - 4, 14, "steps for each returned book", 6.2, "start"), N(222, y0 + 10, "16 returns in a row", 6.2, "end"),
          N(120, 132, "a few expensive steps, paid for by many cheap ones", 6.2)]
c4 = card(TP, 4, "COST MODELS", "Worst-Case, Average-Case and Amortized Cost",
    parts,
    "The steps for 16 returns in a row: mostly 1 or 2, now and then 3, 4 or 5. The worst single return costs 5, but the total for the "
    "16 returns is 31, under 2 per return: that is the amortized cost.",
    ["<strong>Worst case:</strong> $T_{\\max}(n)=\\max_{|x|=n}T(x)$, a guarantee for every input of size $n$.",
     "<strong>Average case:</strong> $T_{\\rm avg}(n)=\\sum_{|x|=n}\\Pr(x)\\,T(x)$; needs a model of the inputs, usually all equally likely.",
     "<strong>Amortized:</strong> the total actual cost of any sequence of $m$ operations, divided by $m$; a worst-case guarantee for the sequence, no probability."],
    "$$\\frac1m\\sum_{i=1}^m t_i\\ \\le\\ \\bar a\\quad\\text{for every sequence of } m \\text{ operations}$$",
    "<strong>Busy evening at the returns desk.</strong> Most returns go straight onto the cart; now and then the cart is full and the "
    "whole cart must be reshelved. The worst single return is slow, the average one depends on how readers behave, and the "
    "amortized cost says: whatever they do, 100 returns never cost more than 200 steps.",
    "Confusing amortized with average case. Average case averages over random inputs and can be beaten by a bad input; "
    "amortized averages over a sequence of operations on one worst-case input and holds always. Quicksort is O(n log n) on average, not amortized.",
    "DEFINITION",
    stmt("Worst-case, average-case and amortized running time.",
         [ln("Worst case: $T_{\\max}(n)=\\max\\{T(x): |x|=n\\}$, an upper bound for every input of size $n$."),
          ln("Average case: $T_{\\rm avg}(n)=\\sum_{|x|=n}\\Pr(x)\\,T(x)$ for a given distribution of the inputs."),
          ln("Amortized: for a sequence of $m$ operations with actual costs $t_1,\\dots,t_m$,"),
          ln("the amortized cost per operation is a bound $\\bar a$ with $\\sum_{i=1}^m t_i\\le m\\,\\bar a$ for every such sequence.", True)],
         "IISc DSA notes 1.2.5, 4.6; CLRS 2.2, 17"),
    "The returns cart is reshelved only when full. Is one return cheap, expensive, or cheap “on balance”, and what is the difference?",
    ["<strong>$\\max_{|x|=n}$ = the worst reader.</strong> A guarantee nobody can break; quicksort's is $\\Theta(n^2)$.",
     "<strong>$\\Pr(x)$ = a model of the readers.</strong> Change the model and the average changes; quicksort's is $\\Theta(n\\log n)$.",
     "<strong>$\\sum t_i\\le m\\bar a$ = the whole evening.</strong> Expensive steps are paid by the cheap ones before them; no probability at all."])
story(c4, "WHICH INPUT", "A bound is about one input model: worst, average or a whole sequence. Later cards use all three.",
      f=[(70103, "growth rates to state the cost in")],
      n=[(70702, "amortized cost made precise with a credit balance"), (71403, "quicksort: a bad worst case, a good average")])

# ---------- 1.05 Mergesort recurrence ----------
parts = []
lv = [(1, "cn"), (2, "c n/2"), (4, "c n/4"), (8, "")]
for d, (k, lab) in enumerate(lv):
    y = 22 + d * 26
    w = 150 / k
    for j in range(k):
        x = 40 + j * w
        parts.append(R(f1(x + 1), y, f1(w - 2), 12, GREY if d < 3 else "#ffffff", 0.8))
        if lab and k <= 4:
            parts.append(N(f1(x + w / 2), y + 8.5, lab, 6))
    parts.append(N(196, y + 8.5, "= cn" if d < 3 else "n leaves: cn", 6.4, "start"))
parts += [N(115, 15, "a cart of n returns, split in half again and again", 6.4),
          L(32, 22, 32, 112, 0.8, ar=True), N(4, 66, "log₂ n", 6.2, "start"), N(4, 74, "levels", 6.2, "start"),
          N(115, 128, "T(n) = 2T(n/2) + cn  ⇒  cn log₂ n + cn = O(n log n)", 6.8)]
c5 = card(TP, 5, "RECURRENCE", "The Mergesort Recurrence: T(n) = 2T(n/2) + cn",
    parts,
    "The recursion tree of mergesort on a cart of n returns: each level splits every pile in half and merges back with cn work "
    "in total; there are log₂ n levels, so T(n) = cn log₂ n + cn.",
    ["<strong>Recurrence:</strong> $T(1)=c_1$, $T(n)=2T(n/2)+c_2n$ for $n\\gt 1$ (split, sort both halves, merge).",
     "<strong>Unrolling:</strong> for $n=2^k$, $T(n)=2^kT(1)+c_2k2^k=c_1n+c_2n\\log_2n$.",
     "<strong>Result:</strong> $T(n)=\\Theta(n\\log n)$; the merge at each level touches every book once."],
    "$$T(n)=2T\\!\\left(\\tfrac n2\\right)+c_2n\\ \\Rightarrow\\ T(2^k)=2^kT(1)+c_2\\,k\\,2^k=\\Theta(n\\log n)$$",
    "<strong>Two helpers, then two more.</strong> Split the cart of returns between two helpers, each of whom splits theirs again, down to "
    "single books; then every pair of sorted piles is merged. Each round of merging handles all $n$ books once, and halving $n$ "
    "books takes only $\\log_2 n$ rounds.",
    "Forgetting the level count: the work per level is cn, but there are log n levels, not n. And T(n) = 2T(n/2) + 1 is Θ(n), "
    "not Θ(log n): the leaves alone cost n.",
    "WORKED EXAMPLE",
    stmt("Solving the mergesort recurrence.",
         [ln("Let $T(1)=c_1$ and $T(n)=2T(n/2)+c_2n$ for $n=2^k\\gt 1$."),
          ln("Unrolling $i$ times gives $T(n)=2^iT(n/2^i)+i\\,c_2n$."),
          ln("With $i=k=\\log_2n$:"),
          ln("$T(n)=c_1n+c_2\\,n\\log_2n$, hence $T(n)=\\Theta(n\\log n)$.", True)],
         "IISc DSA notes 1.2.3, 9.10; CLRS 2.3.2"),
    "A cart of n returns is split in half until single books remain, then merged back. How many rounds, and how much work per round?",
    ["<strong>$2T(n/2)$ = two half-carts.</strong> Two independent sub-problems of half the size.",
     "<strong>$c_2n$ = the merge.</strong> Merging two sorted piles looks at each book once: linear work per level.",
     "<strong>$\\log_2n$ = the number of levels.</strong> Halving $n$ reaches 1 after $\\log_2 n$ steps; levels × work per level."])
story(c5, "RECURRENCE", "Divide-and-conquer costs are written as recurrences; the recursion tree turns one into a sum.",
      f=[(70103, "n log n in the growth order")], n=[(70106, "the master theorem solves the whole family"), (71404, "mergesort itself")])

# ---------- 1.06 Master theorem ----------
parts = []
for j, (title, ws, note) in enumerate([("a = 4, f = n", [1, 2, 4, 8], "leaves win"),
                                       ("a = 2, f = n", [4, 4, 4, 4], "all equal"),
                                       ("a = 2, f = n²", [8, 4, 2, 1], "root wins")]):
    cx = 42 + j * 78
    parts.append(N(cx, 16, title, 6.4))
    for d, wv in enumerate(ws):
        parts.append(R(f1(cx - wv * 4), 24 + d * 16, wv * 8, 10, GREY, 0.8))
    parts.append(N(cx, 100, note, 6.4))
parts += [N(42, 112, "Θ(n²)", 6.8), N(120, 112, "Θ(n log n)", 6.8), N(198, 112, "Θ(n²)", 6.8),
          N(120, 130, "T(n) = aT(n/b) + f(n): f(n) against the leaves, n^(log a / log b)", 6.6)]
c6 = card(TP, 6, "RECURRENCE", "The Master Theorem for T(n) = aT(n/b) + f(n)",
    parts,
    "Work per level of the recursion tree in three cases: growing towards the leaves (a = 4, b = 2, f = n), the same on every level "
    "(mergesort), and shrinking (f = n²). Whichever end dominates gives the answer.",
    ["<strong>Case 1:</strong> $f(n)=O(n^{\\log_ba-\\varepsilon})$ ⇒ $T(n)=\\Theta(n^{\\log_ba})$ (the leaves dominate).",
     "<strong>Case 2:</strong> $f(n)=\\Theta(n^{\\log_ba})$ ⇒ $T(n)=\\Theta(n^{\\log_ba}\\log n)$ (every level equal).",
     "<strong>Case 3:</strong> $f(n)=\\Omega(n^{\\log_ba+\\varepsilon})$ and $af(n/b)\\le cf(n)$ for some $c\\lt 1$ ⇒ $T(n)=\\Theta(f(n))$."],
    "$$T(n)=aT(n/b)+f(n):\\ \\ \\text{compare } f(n) \\text{ with } n^{\\log_b a}$$",
    "<strong>Splitting the reshelving job.</strong> Split a cart into $b$ equal parts, give them to $a$ helpers, and spend $f(n)$ "
    "dividing and combining. If combining is cheap, the helpers at the bottom do most of the work; if it is expensive, the "
    "head librarian at the top does; if they balance, every level costs the same and a $\\log n$ appears.",
    "Applying it when it does not fit: T(n) = 2T(n/2) + n log n falls between cases 2 and 3 (the answer is Θ(n log² n)), and "
    "T(n) = T(n − 1) + n is not of the form aT(n/b) at all (it is Θ(n²) by summing).",
    "THEOREM",
    stmt("Master theorem.",
         [ln("Let $a\\ge 1$, $b\\gt 1$, $f(n)\\ge 0$, and $T(n)=aT(n/b)+f(n)$ (with $n/b$ read as $\\lfloor n/b\\rfloor$ or $\\lceil n/b\\rceil$)."),
          ln("1. If $f(n)=O(n^{\\log_ba-\\varepsilon})$ for some $\\varepsilon\\gt 0$, then $T(n)=\\Theta(n^{\\log_ba})$."),
          ln("2. If $f(n)=\\Theta(n^{\\log_ba})$, then $T(n)=\\Theta(n^{\\log_ba}\\log n)$."),
          ln("3. If $f(n)=\\Omega(n^{\\log_ba+\\varepsilon})$ for some $\\varepsilon\\gt 0$ and $af(n/b)\\le cf(n)$ for some $c\\lt 1$ and all large $n$,"),
          ln("then $T(n)=\\Theta(f(n))$.", True)],
         "CLRS 4.5 (Theorem 4.1); recurrences of IISc DSA notes 1.4"),
    "Four helpers each reshelve half a cart and combining costs n. Who does most of the work: the bottom helpers or the head librarian?",
    ["<strong>$n^{\\log_ba}$ = the leaves.</strong> $a^{\\log_bn}=n^{\\log_ba}$ sub-problems of size 1 at the bottom of the tree.",
     "<strong>$f(n)$ = the root.</strong> The work to divide and combine at the top level.",
     "<strong>$af(n/b)\\le cf(n)$ = shrinking levels.</strong> The regularity condition that makes the per-level sums a decreasing geometric series."])
story(c6, "MASTER THEOREM", "One rule settles most divide-and-conquer recurrences in the course: mergesort, quicksort's best case, median of medians.",
      f=[(70105, "the recursion tree it generalises")], n=[(71502, "selection: T(n) ≤ T(n/5) + T(3n/4) + cn, outside the theorem")])
