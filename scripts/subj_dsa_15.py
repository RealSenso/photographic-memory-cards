"""DSA topic 15: order statistics (heap selection, quickselect, median of medians), lower bounds for comparison sorting
(worst case and average case via decision trees), bin and radix sorting.
Library picture: finding the k-th oldest book on the cart without sorting it; sorting returns by bins (one bin per shelf
section) instead of by comparisons."""
from dsa_lib import *

SUBJECT = "DSA"
TP = 15

# ---------- 15.01 Selection: heap and quickselect ----------
parts = [N(14, 14, "k-th smallest of n keys:", 6.4, "start"),
         N(14, 30, "sort first:", 6.2, "start"), N(226, 30, "O(n log n)", 6.2, "end"),
         N(14, 44, "buildheap, k deletemins:", 6.2, "start"), N(226, 44, "O(n + k log n)", 6.2, "end"),
         N(14, 58, "quickselect (average):", 6.2, "start"), N(226, 58, "O(n)", 6.2, "end"),
         L(10, 66, 230, 66, 0.6),
         cells(20, 76, ["4", "3", "2", "1", "5", "9", "8", "7"], w=20, h=13, hl=(4,), sz=6.4),
         brace(20, 100, 96, "4 keys < 5"), brace(120, 180, 96, "larger"),
         N(14, 120, "k = 6: rank 6 > 5, so recurse only on the right part", 6, "start"),
         N(14, 132, "T(n) = T(about n/2) + n: n + n/2 + … ≤ 2n", 6, "start")]
c1 = card(TP, 1, "SELECTION", "Finding the k-th Smallest: Heap Selection and Quickselect",
    parts,
    "Three ways to find the k-th smallest call number. Sorting is overkill. A heap gives O(n + k log n). Quickselect partitions like "
    "quicksort but recurses only into the part that holds rank k: on average the parts shrink geometrically and the total is O(n).",
    ["<strong>Heap:</strong> buildheap in $O(n)$, then $k$ deletemins at $O(\\log n)$: $O(n+k\\log n)$, which is $O(n)$ when $k=O(n/\\log n)$.",
     "<strong>Quickselect:</strong> partition around a pivot $v$ into $S_1$ ($<v$), $S_2$ ($=v$), $S_3$ ($>v$); recurse into $S_1$ if $k\\le|S_1|$, return $v$ if $k\\le|S_1|+|S_2|$, else into $S_3$ with $k-|S_1|-|S_2|$.",
     "<strong>Cost:</strong> average $O(n)$ (about $2n$–$4n$ comparisons, one recursive call per level), worst case $\\Theta(n^2)$ with bad pivots."],
    "$$T_{\\text{avg}}(n)\\le n+\\frac1n\\sum_{i=1}^{n}T_{\\text{avg}}\\big(\\max(i-1,n-i)\\big)=O(n)$$",
    "<strong>The median due date.</strong> The desk wants the median due date of today's returns, not the whole cart sorted. Split the cart "
    "around one book's date, see which side the middle position falls on, and discard the other side entirely.",
    "Recursing into both parts as in quicksort: selection needs only the part containing rank k. That single recursion is why the "
    "average drops from n log n to n.",
    "ALGORITHM",
    stmt("Selection of the $k$-th smallest key.",
         [ln("With a binary heap: build a heap on the $n$ keys and perform $k$ deletemins; this takes $O(n+k\\log n)$ time."),
          ln("Quickselect: partition about a pivot $v$ into $S_1<v$, $S_2=v$, $S_3>v$, and continue in the one part containing rank $k$."),
          ln("Quickselect takes $O(n)$ time on average and $\\Theta(n^2)$ in the worst case.")],
         "IISc DSA notes 9.8; CLRS 9.2"),
    "The desk needs the median due date of today's returns, not the whole cart sorted. How fast can it be found?",
    ["<strong>$n$ = one partition.</strong> Compare every key with the pivot.",
     "<strong>$\\max(i-1,n-i)$ = the worse remaining part.</strong> Only one part is searched further.",
     "<strong>$O(n)$ on average.</strong> Sizes shrink geometrically: $n+\\tfrac34n+\\dots$"])
story(c1, "SELECTION", "Selection needs only one side of each split; a clever pivot makes it linear even in the worst case.",
      f=[(70903, "buildheap"), (71401, "partition")], n=[(71502, "median of medians")])

# ---------- 15.02 Median of medians ----------
cols = 7
parts = []
for c in range(cols):
    x = 24 + c * 28
    for r in range(5):
        y = 22 + r * 14
        mid = r == 2
        big = c >= 3 and r >= 2
        small = c <= 3 and r <= 2
        f = DARK if (c == 3 and mid) else (GREY if (small and not (c == 3 and mid)) else "#ffffff")
        parts.append(C(x, y, 4.5, f, 0.7))
    parts.append(L(x, 22, x, 78, 0.4))
parts += [L(14, 50, 204, 50, 0.5, d="2 2"),
          N(232, 26, "small", 5.6, "end"), N(232, 53, "medians", 5.6, "end"),
          N(118, 92, "groups of 5, sorted · dark: median of medians", 6),
          N(14, 106, "shaded keys ≤ m: at least about 3n/10, so", 6, "start"),
          N(14, 117, "each side has at most 3n/4 keys (n ≥ 75)", 6, "start"),
          N(14, 130, "T(n) ≤ T(n/5) + T(3n/4) + cn, 1/5 + 3/4 < 1", 6, "start"),
          N(14, 141, "so T(n) ≤ 20cn: linear in the worst case", 6, "start")]
c2 = card(TP, 2, "MEDIAN OF MEDIANS", "Median of Medians: Selection in O(n) Worst Case",
    parts,
    "Split the keys into groups of 5 (columns, sorted), take each group's median (middle row) and recursively find the median m of those "
    "medians (dark). At least the shaded quarter of all keys is ≤ m, and as many are ≥ m, so m is a good pivot: neither side exceeds 3n/4.",
    ["<strong>Pivot:</strong> divide into $\\lceil n/5\\rceil$ groups of 5, find each median in $O(1)$, and select the median $m$ of the medians recursively: $T(n/5)$.",
     "<strong>Guarantee:</strong> half the medians are $\\le m$, each with two more keys below it, so $\\ge 3\\lfloor n/10\\rfloor$ keys are $\\le m$ (and $\\ge m$); for $n\\ge75$ each part has at most $3n/4$ keys.",
     "<strong>Recurrence:</strong> $T(n)\\le cn+T(n/5)+T(3n/4)$; since $\\frac15+\\frac34=\\frac{19}{20}<1$, induction gives $T(n)\\le 20cn$."],
    "$$T(n)\\le cn+T\\!\\left(\\frac n5\\right)+T\\!\\left(\\frac{3n}{4}\\right)\\ \\Longrightarrow\\ T(n)\\le 20\\,c\\,n$$",
    "<strong>A guaranteed good dividing book.</strong> Split the returns into piles of five, take each pile's middle due date, and find the "
    "middle of those. That date is guaranteed to have at least a quarter of the cart on each side, so every split throws away at "
    "least a quarter of the books.",
    "Using groups of 3: then 1/3 + 2/3 = 1 and the recurrence is no longer linear. Groups of 5 (or more) make the two recursive sizes "
    "sum to less than n; the master theorem does not apply to this recurrence directly.",
    "THEOREM",
    stmt("Linear-time selection (median of medians).",
         [ln("Divide the $n$ keys into groups of 5, find the median of each group, and let $m$ be the median of these medians, found recursively."),
          ln("Partition about $m$ and continue in the part containing rank $k$. For $n\\ge75$ each part has at most $3n/4$ keys, so"),
          ln("$T(n)\\le cn+T(n/5)+T(3n/4)$, and $T(n)\\le 20cn$: selection takes $O(n)$ time in the worst case.", True)],
         "IISc DSA notes 9.8.2; CLRS 9.3; Blum–Floyd–Pratt–Rivest–Tarjan (1973)"),
    "How do you choose a dividing book that always leaves at least a quarter of the cart on each side?",
    ["<strong>$T(n/5)$ = finding $m$.</strong> Selection on the $n/5$ medians.",
     "<strong>$T(3n/4)$ = the remaining part.</strong> At most three quarters survive.",
     "<strong>$\\frac15+\\frac34<1$ = shrinking total.</strong> The work per level decreases geometrically."])
story(c2, "MEDIAN OF MEDIANS", "A recurrence the master theorem cannot handle, solved by substitution: worst-case linear selection.",
      f=[(71501, "quickselect"), (70106, "recurrences")], n=[(71503, "lower bounds for sorting")])

# ---------- 15.03 Decision tree lower bound ----------
pos = {"r": (120, 16), "l": (66, 44), "rr": (174, 44), "ll": (34, 72), "lr": (98, 72), "rl": (150, 72), "rrr": (204, 72),
       "lrl": (78, 100), "lrr": (118, 100), "rll": (184, 100), "rlr": (224, 100)}
edges_ = [("r", "l"), ("r", "rr"), ("l", "ll"), ("l", "lr"), ("lr", "lrl"), ("lr", "lrr"), ("rr", "rl"), ("rr", "rrr"),
          ("rrr", "rll"), ("rrr", "rlr")]
labels = {"r": "a<b", "l": "b<c", "rr": "a<c", "ll": "abc", "lr": "a<c", "rl": "bac", "rrr": "b<c",
          "lrl": "acb", "lrr": "cab", "rll": "bca", "rlr": "cba"}
leaves = {"ll", "lrl", "lrr", "rl", "rll", "rlr"}
parts = [tree(pos, edges_, r=10, sz=5.6, labels=labels, fill={k: GREY for k in leaves}),
         N(90, 26, "yes", 5.4, "end"), N(150, 26, "no", 5.4, "start"),
         N(14, 124, "3 keys: 3! = 6 leaves, height ≥ ⌈log₂ 6⌉ = 3", 6.2, "start"),
         N(14, 136, "n keys: height ≥ log₂ n! ≥ (n/2) log₂(n/2)", 6.2, "start")]
c3 = card(TP, 3, "LOWER BOUND", "The Decision-Tree Lower Bound: Ω(n log n) Comparisons in the Worst Case",
    parts,
    "Any comparison sort of three keys a, b, c is a binary tree of comparisons whose leaves are the 3! = 6 possible orders. A binary tree "
    "with 6 leaves has height at least 3. For n keys the tree has n! leaves, so some input needs at least log₂ n! ≈ n log₂ n comparisons.",
    ["<strong>Model:</strong> a comparison sort on $n$ keys is a binary decision tree: internal nodes are comparisons $a_i<a_j$, leaves are output orders; each of the $n!$ permutations must reach its own leaf.",
     "<strong>Height:</strong> a binary tree of height $h$ has at most $2^h$ leaves, so $2^h\\ge n!$ and $h\\ge\\log_2 n!$.",
     "<strong>Estimate:</strong> $n!\\ge(n/2)^{n/2}$, so $\\log_2 n!\\ge\\frac n2\\log_2\\frac n2=\\Omega(n\\log n)$; hence heapsort and mergesort are asymptotically optimal."],
    "$$2^h\\ \\ge\\ n!\\ \\Longrightarrow\\ h\\ \\ge\\ \\log_2 n!\\ \\ge\\ \\frac n2\\log_2\\frac n2=\\Omega(n\\log n)$$",
    "<strong>Twenty questions for a cart.</strong> Each comparison of two call numbers is a yes/no question. A cart of $n$ books can be in "
    "any of $n!$ orders, and $h$ yes/no questions can tell apart at most $2^h$ of them. So some cart needs about $n\\log_2 n$ "
    "questions, however clever the method.",
    "Applying the bound to radix or bin sort: it holds only for algorithms that learn about the keys by comparing them. Bin and radix "
    "sorting use the key values as addresses and can run in O(n).",
    "THEOREM",
    stmt("Lower bound for comparison sorting.",
         [ln("Any algorithm that sorts $n$ distinct keys using only comparisons between keys corresponds to a binary decision tree with at least $n!$ leaves."),
          ln("Its height, the worst-case number of comparisons, is at least $\\lceil\\log_2 n!\\rceil=\\Omega(n\\log n)$.")],
         "IISc DSA notes 9.9; CLRS 8.1 (Theorem 8.1)"),
    "Each comparison of two call numbers is a yes/no question. How many questions must some cart of n books need?",
    ["<strong>$n!$ = possible orders.</strong> Each needs its own leaf.",
     "<strong>$2^h$ = leaves of a tree of height $h$.</strong> Each comparison at most doubles the outcomes.",
     "<strong>$\\log_2 n!=\\Theta(n\\log n)$.</strong> By Stirling, or the half-product estimate."])
story(c3, "LOWER BOUND", "The limit of comparison sorting; the next card shows it holds on average too.",
      f=[(70102, "Ω notation"), (71404, "mergesort")], n=[(71504, "average-case lower bound"), (71505, "radix sort sidesteps it")])

# ---------- 15.04 Average-case lower bound ----------
parts = [tree({"r": (60, 22), "a": (36, 50), "b": (84, 50), "c": (72, 78), "d": (96, 78)}, [("r", "a"), ("r", "b"), ("b", "c"), ("b", "d")],
              r=6, sz=5.6, labels={}, fill={"a": GREY, "c": GREY, "d": GREY}),
         N(60, 104, "leaf depths 1, 2, 2", 6), N(60, 114, "average 5/3", 6),
         tree({"r": (178, 22), "a": (156, 50), "b": (200, 50), "c": (144, 78), "d": (168, 78), "e": (188, 78), "f": (212, 78)},
              [("r", "a"), ("r", "b"), ("a", "c"), ("a", "d"), ("b", "e"), ("b", "f")], r=6, sz=5.6, labels={},
              fill={k: GREY for k in "cdef"}),
         N(178, 104, "balanced: all at log₂ K", 6),
         N(120, 128, "K leaves: average leaf depth ≥ log₂ K", 6.2),
         N(120, 140, "K = n!: average comparisons ≥ log₂ n! = Ω(n log n)", 6.2)]
c4 = card(TP, 4, "AVERAGE BOUND", "The Average-Case Lower Bound: Average Leaf Depth ≥ log₂ K",
    parts,
    "Among binary trees with K leaves, the average leaf depth is smallest when the tree is balanced, and it is never below log₂ K. With "
    "K = n! orders equally likely, any comparison sort needs Ω(n log n) comparisons on average, not just in the worst case.",
    ["<strong>Lemma:</strong> in any binary tree with $K$ leaves, the sum of leaf depths is at least $K\\log_2 K$, so the average depth is at least $\\log_2 K$.",
     "<strong>Proof idea:</strong> induction: a root with subtrees of $K_1$ and $K_2=K-K_1$ leaves gives $D(K)\\ge K+\\min_{K_1}[K_1\\log_2K_1+K_2\\log_2K_2]$, minimised at $K_1=K/2$.",
     "<strong>Theorem:</strong> with all $n!$ input orders equally likely, a comparison sort makes on average at least $\\log_2 n!=\\Omega(n\\log n)$ comparisons; quicksort's $1.39n\\log_2n$ is optimal up to the constant."],
    "$$D(K)\\ \\ge\\ K\\log_2 K\\ \\Longrightarrow\\ \\text{average depth}\\ \\ge\\ \\log_2 K=\\log_2 n!\\ \\ \\ (K=n!)$$",
    "<strong>No lucky shortcut on average.</strong> One might hope that most carts can be sorted with few questions and only rare ones need "
    "many. The leaf-depth lemma rules this out: averaged over all orders of the cart, you still need about $n\\log_2 n$ yes/no questions.",
    "Thinking the worst-case bound leaves room for an O(n) average comparison sort: the average-case bound is the same order, Ω(n log n). "
    "Only non-comparison methods (bins, radix) beat it.",
    "THEOREM",
    stmt("Average-case lower bound.",
         [ln("In any binary tree with $K$ leaves, the average depth of a leaf is at least $\\log_2 K$."),
          ln("Hence any comparison sort, with all $n!$ orderings of its input equally likely, makes at least $\\log_2 n!=\\Omega(n\\log n)$"),
          ln("comparisons on average.", True)],
         "IISc DSA notes 9.9.2; Aho–Hopcroft–Ullman 8.6"),
    "Could most carts be sorted with few comparisons, and only a few need many? What does the shape of the decision tree say?",
    ["<strong>$D(K)$ = total leaf depth.</strong> Divided by $K$, the average number of comparisons.",
     "<strong>$K\\log_2 K$ = the balanced tree.</strong> Unbalancing only increases the sum.",
     "<strong>$K=n!$ = all orders equally likely.</strong> Gives $\\Omega(n\\log n)$ on average."])
story(c4, "AVERAGE BOUND", "Comparison sorting is Θ(n log n) on average as well; only key-as-address methods go faster.",
      f=[(71503, "the worst-case bound"), (71403, "quicksort's average")], n=[(71505, "bin and radix sort")])

# ---------- 15.05 Bin and radix sort ----------
keys1 = ["91", "06", "85", "15", "92", "35", "30", "22", "39"]
parts = [N(14, 14, "keys 0 … 99, base 10: two passes", 6.2, "start"),
         N(14, 28, "pass 1 by last digit:", 6, "start"),
         N(14, 40, "0: 30 · 1: 91 · 2: 92 22 · 5: 85 15 35 · 6: 06 · 9: 39", 5.8, "start"),
         N(14, 56, "concatenate: 30 91 92 22 85 15 35 06 39", 6, "start"),
         N(14, 72, "pass 2 by first digit (stable):", 6, "start"),
         N(14, 84, "0: 06 · 1: 15 · 2: 22 · 3: 30 35 39 · 8: 85 · 9: 91 92", 5.8, "start"),
         N(14, 100, "result: 06 15 22 30 35 39 85 91 92", 6.2, "start"),
         N(14, 118, "bin sort: O(n + m) for keys in 0 … m − 1", 6.2, "start"),
         N(14, 130, "radix, k fields of sizes sᵢ: O(kn + Σ sᵢ)", 6.2, "start"),
         N(14, 142, "keys 0 … n² − 1: base n, 2 passes, O(n)", 6.2, "start")]
c5 = card(TP, 5, "RADIX SORT", "Bin and Radix Sort: Linear Time by Using Keys as Addresses",
    parts,
    "Radix sort on two-digit keys: distribute into ten bins by the last digit, concatenate, then distribute again by the first digit, "
    "keeping each bin in arrival order. Two linear passes sort the list; no key is ever compared with another.",
    ["<strong>Bin sort:</strong> keys in $0..m-1$: put each record in bin $B[\\text{key}]$ (a list), then concatenate the bins: $O(n+m)$, stable if bins are FIFO.",
     "<strong>Radix sort:</strong> keys with $k$ fields (digits) of ranges $s_1,\\dots,s_k$: bin-sort on the least significant field first, up to the most significant: $O(\\sum_i(n+s_i))=O(kn+\\sum s_i)$.",
     "<strong>Why it works:</strong> each pass is stable, so ties on a field keep the order from the less significant fields; e.g. $n$ keys in $0..n^2-1$ sort in 2 passes, base $n$, in $O(n)$."],
    "$$T_{\\text{bin}}=O(n+m),\\qquad T_{\\text{radix}}=O\\Big(kn+\\sum_{i=1}^{k}s_i\\Big)$$",
    "<strong>Sorting returns into pigeonholes.</strong> Instead of comparing call numbers, drop each returned book into the pigeonhole of its "
    "last digit, gather them in order, then do the same by the first digit. Two sweeps of the cart, however many books there are.",
    "Running radix sort from the most significant digit with a single bin pass each: the passes must go least significant first, and "
    "each pass must be stable. And the O(n) needs the number of fields and the field ranges to stay small relative to n.",
    "ALGORITHM",
    stmt("Bin and radix sorting.",
         [ln("Bin sort: for keys in $\\{0,\\dots,m-1\\}$, append each record to bin $B[\\text{key}]$ and concatenate $B[0],\\dots,B[m-1]$: $O(n+m)$ time."),
          ln("Radix sort: for keys with fields $f_1,\\dots,f_k$ ($f_k$ least significant) of ranges $s_1,\\dots,s_k$, bin-sort stably on"),
          ln("$f_k$, then $f_{k-1}$, …, then $f_1$. The result is sorted, in $O(kn+\\sum_i s_i)$ time.", True)],
         "IISc DSA notes 9.10; CLRS 8.3"),
    "Instead of comparing call numbers, you drop each book into a pigeonhole by one digit at a time. In which order of digits, and how fast is it?",
    ["<strong>$n+m$ = one bin pass.</strong> Place $n$ records, sweep $m$ bins.",
     "<strong>$kn$ = $k$ passes.</strong> One per field, least significant first.",
     "<strong>$\\sum s_i$ = the bins.</strong> Small field ranges keep the total linear."])
story(c5, "RADIX SORT", "Sorting without comparisons escapes Ω(n log n); it closes the sorting arc before NP-completeness.",
      f=[(71504, "the average lower bound"), (70302, "pigeonholes as lists")], n=[(71601, "tractable and intractable problems")])
