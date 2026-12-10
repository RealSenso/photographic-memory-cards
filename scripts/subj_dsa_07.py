"""DSA topic 07: splay trees and amortized analysis (credit / potential method, binary counter, splay rotations,
the access lemma and the m-operation bound). Library picture: the front-desk pile: every book just asked for is moved to the
top, so popular books stay near the top; a coin jar of credits pays for the occasional long dig."""
from dsa_lib import *

SUBJECT = "DSA"
TP = 7

# ---------- 7.01 Splay steps ----------
parts = [N(40, 14, "zig", 6.6), N(120, 14, "zig-zig", 6.6), N(200, 14, "zig-zag", 6.6),
         # zig: x child of root y  ->  x root
         tree({"y": (48, 30), "x": (34, 48)}, [("y", "x")], r=6, sz=6, fill={"x": DARK}),
         arrow(40, 60, 40, 72, 0.8),
         tree({"x": (34, 86), "y": (48, 104)}, [("x", "y")], r=6, sz=6, fill={"x": DARK}),
         # zig-zig: z - y - x all left  ->  x - y - z all right
         tree({"z": (134, 28), "y": (120, 44), "x": (106, 60)}, [("z", "y"), ("y", "x")], r=6, sz=6, fill={"x": DARK}),
         arrow(120, 68, 120, 76, 0.8),
         tree({"x": (106, 84), "y": (120, 100), "z": (134, 116)}, [("x", "y"), ("y", "z")], r=6, sz=6, fill={"x": DARK}),
         # zig-zag: z left child y, y right child x -> x with children y, z
         tree({"z": (212, 28), "y": (196, 44), "x": (208, 60)}, [("z", "y"), ("y", "x")], r=6, sz=6, fill={"x": DARK}),
         arrow(204, 68, 204, 76, 0.8),
         tree({"x": (204, 86), "y": (190, 102), "z": (218, 102)}, [("x", "y"), ("x", "z")], r=6, sz=6, fill={"x": DARK}),
         N(40, 126, "x's parent is the root", 5.8), N(120, 126, "same side: rotate y, then x", 5.8),
         N(200, 126, "opposite sides: x twice", 5.8),
         N(120, 140, "repeat until the accessed book x is on top", 6.4)]
c1 = card(TP, 1, "SPLAY TREE", "Splaying: Zig, Zig-Zig and Zig-Zag Move the Accessed Node to the Root",
    parts,
    "Splaying the accessed node x (dark) to the root. Zig: one rotation when x's parent is the root. Zig-zig: x and its parent are on "
    "the same side, so rotate the parent first, then x. Zig-zag: opposite sides, so rotate x twice. The order in the tree is kept.",
    ["<strong>Splay tree:</strong> a plain BST with no balance information; after every access (search, insert, delete) the accessed node is splayed to the root.",
     "<strong>Steps:</strong> zig (parent is root: one rotation), zig-zig (same side: rotate grandparent edge first, then parent edge), zig-zag (opposite sides: two rotations at $x$).",
     "<strong>Effect:</strong> zig-zig roughly halves the depth of every node on the access path, which is what makes the amortized cost $O(\\log n)$."],
    "$$\\text{access}(x)=\\text{search}(x)+\\text{splay}(x),\\qquad \\text{amortized cost}\\le 1+3\\log_2 n$$",
    "<strong>The front-desk pile.</strong> Every book a reader asks for is put back on top of the desk pile, keeping the pile's call-number "
    "order by a few careful swaps. Books in demand drift to the top and are quick to reach next time; forgotten ones sink.",
    "Splaying by single rotations of x all the way up (move-to-root): it can leave the tree as deep as before, and m operations can then "
    "cost Θ(mn). The zig-zig step, which rotates the grandparent first, is what gives the logarithmic amortized bound.",
    "ALGORITHM",
    stmt("Splaying.",
         [ln("After accessing node $x$ in a binary search tree, repeat until $x$ is the root, with $y$ its parent and $z$ its grandparent:"),
          ln("zig: if $y$ is the root, rotate at $y$;", True),
          ln("zig-zig: if $x$ and $y$ are both left or both right children, rotate at $z$, then at $y$;", True),
          ln("zig-zag: if one is a left child and the other a right child, rotate at $y$, then at $z$ (both rotations move $x$ up).", True),
          ln("Each step keeps the binary search tree property.")],
         "IISc DSA notes 4.5; Sleator–Tarjan (1985)"),
    "A reader asks for a book deep in the desk pile. How do you bring it to the top without breaking the pile's order?",
    ["<strong>search$(x)$ = the ordinary BST walk.</strong> Cost proportional to the depth of $x$.",
     "<strong>splay$(x)$ = rotations up the same path.</strong> Same order of cost as the search, so it at most doubles the work.",
     "<strong>$1+3\\log_2 n$ = amortized, not per operation.</strong> One access can cost $n$; a sequence cannot do that often."])
story(c1, "SPLAY", "Splay trees keep no balance information at all; they pay for occasional long paths with the analysis on the next cards.",
      f=[(70605, "skewed BSTs")], n=[(70702, "amortized analysis"), (70705, "the splay bound")])

# ---------- 7.02 Amortized analysis: credits ----------
xs = [30, 52, 74, 96, 118, 140, 162, 184, 206]
ts = [1, 1, 1, 1, 5, 1, 1, 1, 1]
parts = [N(14, 16, "actual cost tᵢ", 6.2, "start"), N(14, 100, "credits in the jar", 6.2, "start")]
for i, (x, t) in enumerate(zip(xs, ts)):
    parts.append(R(x - 6, 74 - t * 9, 12, t * 9, GREY if t > 1 else "#ffffff", 0.8))
parts.append(L(20, 74, 220, 74, 0.8))
parts.append(L(20, 74 - 2 * 9, 220, 74 - 2 * 9, 0.7, d="3 2"))
parts.append(N(222, 52, "aᵢ = 2", 6.2, "end"))
cred = [1, 2, 3, 4, 1, 2, 3, 4, 5]
for x, c in zip(xs, cred):
    for j in range(c):
        parts.append(C(x, 128 - j * 7, 2.6, "#ffffff", 0.7))
parts += [N(150, 86, "dig: 5 = 2 + 3 saved", 6, "middle"),
          N(120, 141, "Σ tᵢ = Σ aᵢ + C₀ − Cₘ ≤ Σ aᵢ", 6.4)]
c2 = card(TP, 2, "AMORTIZED", "Amortized Analysis: Credits Pay for the Expensive Operations",
    parts,
    "Nine operations at the desk, each charged 2 credits (dashed line). Cheap ones cost 1 and drop the spare credit in the jar; the "
    "fifth costs 5 and is paid by 2 credits plus 3 saved earlier. Because the jar never goes negative, the total actual cost is at "
    "most the total charged.",
    ["<strong>Amortized cost:</strong> the worst-case average cost per operation over any sequence of $m$ operations, without probability.",
     "<strong>Credit (potential) method:</strong> give each operation an amortized cost $a_i$; with $C_i$ the credit after operation $i$, $a_i=t_i+C_i-C_{i-1}$.",
     "<strong>Telescoping:</strong> $\\sum t_i=\\sum a_i+C_0-C_m$, so if $C_m\\ge C_0$ (credit never below its start) the amortized costs bound the real ones."],
    "$$a_i=t_i+C_i-C_{i-1}\\ \\Longrightarrow\\ \\sum_{i=1}^m t_i=\\sum_{i=1}^m a_i+C_0-C_m$$",
    "<strong>The coin jar at the front desk.</strong> Each request is billed 2 coins. Most take 1 coin of work, and the spare coin goes into a "
    "jar. When a request needs a long dig through the pile, the jar pays the difference. As long as the jar never runs dry, the bills "
    "cover all the work.",
    "Confusing amortized with average-case cost: amortized cost is a guarantee for every sequence of operations, worst case, with no "
    "probability involved. Average-case cost averages over random inputs.",
    "DEFINITION",
    stmt("Amortized cost (credit method).",
         [ln("Let operations $1,\\dots,m$ have actual costs $t_1,\\dots,t_m$, and let $C_i$ be the credit (potential) after operation $i$."),
          ln("Define the amortized cost $a_i=t_i+C_i-C_{i-1}$. Then $\\sum_{i=1}^m t_i=\\sum_{i=1}^m a_i+C_0-C_m$."),
          ln("If $C_m\\ge C_0$ for every sequence, the total amortized cost is an upper bound on the total actual cost.")],
         "IISc DSA notes 4.6; CLRS 17.3"),
    "Each request at the desk is billed 2 coins, but one long dig costs 5. Who pays the difference, and when is the billing honest?",
    ["<strong>$t_i$ = the real work of operation $i$.</strong> Mostly small, occasionally large.",
     "<strong>$C_i-C_{i-1}$ = coins saved (or spent) by it.</strong> Cheap operations save; expensive ones spend.",
     "<strong>$C_0-C_m\\le 0$ = the jar never ends below where it started.</strong> Then the charges cover all the work."])
story(c2, "AMORTIZED", "Amortization averages over a sequence, not over inputs; it is the tool for splay trees, table doubling and binomial queues.",
      f=[(70104, "worst, average and amortized"), (70307, "table doubling")], n=[(70703, "the binary counter"), (70705, "splay trees")])

# ---------- 7.03 Binary counter ----------
rows = ["0 0 1 1", "0 1 0 0", "0 1 0 1", "0 1 1 0", "0 1 1 1", "1 0 0 0"]
flips = [None, 3, 1, 2, 1, 4]
ones = [2, 1, 2, 2, 3, 1]
parts = [N(40, 14, "counter", 6.2), N(110, 14, "bits flipped", 6.2), N(186, 14, "1s = credits", 6.2)]
for i, (r, f, o) in enumerate(zip(rows, flips, ones)):
    y = 28 + i * 15
    parts.append(N(40, y, r, 7))
    if f:
        parts.append(N(110, y, str(f), 6.6))
    for j in range(o):
        parts.append(C(172 + j * 9, y - 2.5, 2.8, "#ffffff", 0.7))
parts += [L(16, 112, 224, 112, 0.6),
          N(120, 124, "increment: flip trailing 1s to 0, one 0 to 1", 6.2),
          N(120, 136, "amortized cost 2: the 1s carry the credits", 6.2)]
c3 = card(TP, 3, "AMORTIZED", "The Binary Counter: Amortized Cost 2 per Increment",
    parts,
    "A 4-bit counter incremented from 0011 to 1000. Most increments flip 1 or 2 bits, but 0111 → 1000 flips 4. Keeping one credit on "
    "every 1-bit pays for clearing it later, so each increment needs only 2 credits: m increments flip at most 2m bits in total.",
    ["<strong>Actual cost:</strong> an increment that turns $k$ trailing 1s into 0s and one 0 into 1 costs $t=k+1$, up to $\\log_2 n$ bits.",
     "<strong>Credits:</strong> keep one credit on each 1-bit ($C$ = number of 1s). The increment loses $k$ ones and gains one: $C_i-C_{i-1}=1-k$.",
     "<strong>Amortized:</strong> $a=t+\\Delta C=(k+1)+(1-k)=2$, and $C\\ge0=C_0$, so $m$ increments cost at most $2m$."],
    "$$a_i=t_i+C_i-C_{i-1}=(k_i+1)+(1-k_i)=2\\ \\Longrightarrow\\ \\sum t_i\\le 2m$$",
    "<strong>Numbering the day's returns.</strong> A desk counter stamps each returned book with the next number in binary. Usually only "
    "the last digit changes, sometimes a whole run rolls over. Putting a coin on every 1 pays for its later roll-over: two coins per "
    "stamp cover everything.",
    "Bounding m increments by m · log n: true but loose. The high bits flip rarely: bit j flips once every 2ʲ increments, so the total "
    "is Σ m/2ʲ < 2m.",
    "WORKED EXAMPLE",
    stmt("Binary counter.",
         [ln("Incrementing a binary counter that ends in $k$ ones flips $k+1$ bits."),
          ln("With the number of 1-bits as the credit, every increment has amortized cost 2."),
          ln("Hence any sequence of $m$ increments starting from 0 flips at most $2m$ bits.")],
         "IISc DSA notes 4.6; CLRS 17.1–17.3"),
    "A counter is incremented m times. Why is the total number of bit flips at most 2m, even though one increment can flip all bits?",
    ["<strong>$k_i+1$ = flips of increment $i$.</strong> $k_i$ ones become zeros, one zero becomes a one.",
     "<strong>$1-k_i$ = change in the number of 1s.</strong> The $k_i$ cleared bits release their saved credits.",
     "<strong>$2$ = amortized cost.</strong> Every increment, cheap or expensive."])
story(c3, "COUNTER", "The standard warm-up for amortization; the same carry pattern reappears in binomial queues.",
      f=[(70702, "the credit method")], n=[(70704, "the splay potential"), (70905, "binomial queue merge = binary addition")])

# ---------- 7.04 Splay potential and access lemma ----------
svg_, pos = bst([60, 30, 80, 20, 45, 70, 90, 40, 50], x0=120, y0=20, dx=60, dy=26, r=8, sz=6.2,
                fill={45: DARK})
parts = [svg_,
         N(20, 112, "s(x) = nodes in x's subtree", 6.2, "start"),
         N(20, 123, "r(x) = log₂ s(x): its rank", 6.2, "start"),
         N(20, 134, "credit C = Σ r(x) over all nodes", 6.2, "start"),
         N(154, 86, "s(45) = 3", 6, "start"), N(154, 96, "r(45) = log₂ 3", 6, "start"),
         N(216, 30, "s(60) = 9", 6, "end")]
c4 = card(TP, 4, "SPLAY POTENTIAL", "Ranks and the Access Lemma: a Splay Step Costs at Most 3(r′(x) − r(x))",
    parts,
    "The splay credit: every node x keeps log₂ s(x) coins, where s(x) is the size of its subtree. A deep node in a big subtree is "
    "cheap to store and the root holds log₂ n. One splay step that lifts x costs at most 3 times the rise in x's rank, plus 1 for a zig.",
    ["<strong>Size and rank:</strong> $s(x)$ = number of nodes in the subtree of $x$; $r(x)=\\log_2 s(x)$; total credit $C=\\sum_x r(x)$.",
     "<strong>Step lemma:</strong> a zig-zig or zig-zag step has amortized cost $a\\le 3(r'(x)-r(x))$; a zig step $a\\le 1+3(r'(x)-r(x))$ (primes = after the step).",
     "<strong>Access lemma:</strong> summing over the steps telescopes: splaying $x$ in a tree with root $t$ costs at most $1+3(r(t)-r(x))\\le 1+3\\log_2 n$."],
    "$$a_{\\text{splay}(x)}\\le 1+3\\big(r(t)-r(x)\\big)=1+3\\log_2\\frac{s(t)}{s(x)}\\le 1+3\\log_2 n$$",
    "<strong>Coins by the size of the stack below.</strong> Each book in the desk pile holds as many coins as the log of the number of books "
    "resting under it. Lifting a book to the top changes only the books on its path, and the coins they release pay for the swaps.",
    "Writing the access lemma without the +1: only a zig step (the last one, at most once per splay) carries the extra 1. And the bound "
    "is amortized: a single splay can take Θ(n) rotations.",
    "LEMMA",
    stmt("Access lemma.",
         [ln("Let $s(x)$ be the number of nodes in the subtree of $x$ and $r(x)=\\log_2 s(x)$; the credit is $C=\\sum_x r(x)$."),
          ln("With $r$, $r'$ the ranks before and after a step, a zig-zig or zig-zag step at $x$ has amortized cost at most $3(r'(x)-r(x))$"),
          ln("and a zig step at most $1+3(r'(x)-r(x))$.", True),
          ln("Hence splaying $x$ in a tree with root $t$ has amortized cost at most $1+3(r(t)-r(x))=O(\\log n)$.")],
         "IISc DSA notes 4.5.2; Sleator–Tarjan (1985)"),
    "Lifting a book to the top of the pile can take many swaps. Which coins pay for them?",
    ["<strong>$r(t)=\\log_2 n$ = the root's rank.</strong> The most any node can reach.",
     "<strong>$3(r'(x)-r(x))$ per step = paid by $x$'s rise.</strong> Steps telescope along the path.",
     "<strong>$+1$ = the single zig.</strong> At most one per splay, at the very top."])
story(c4, "ACCESS LEMMA", "The potential that makes splay trees logarithmic: sizes of subtrees, logged.",
      f=[(70703, "credits in action"), (70701, "the splay steps")], n=[(70705, "m operations")])

# ---------- 7.05 m operations ----------
parts = [axes(24, 120, 226, 16),
         curve(lambda t: 1 + 3 * math.log2(max(t, 1)), 1, 64, 24, 120, 3.05, 4.6, n=80, w=1.05),
         N(226, 130, "n", 6.2, "end"), N(30, 18, "amortized cost per access", 6.2, "start"),
         N(150, 62, "1 + 3 log₂ n", 6.4, "start"),
         N(70, 80, "m accesses, starting from any tree:", 6, "start"),
         N(70, 91, "total ≤ m(1 + 3 log₂ n) + n log₂ n", 6, "start"),
         N(70, 102, "(the initial credit is at most n log₂ n)", 6, "start")]
c5 = card(TP, 5, "SPLAY BOUND", "Splay Trees: m Operations in O((m + n) log n) Time",
    parts,
    "Each access is charged at most 1 + 3 log₂ n. Over m accesses the real cost is that total plus the credit the tree held at the "
    "start, at most n log₂ n. So any sequence of m operations costs O((m + n) log n): logarithmic per operation in the long run.",
    ["<strong>Per access:</strong> amortized cost $\\le 1+3\\log_2 n$ by the access lemma; insert and delete are accesses plus $O(\\log n)$ credit change.",
     "<strong>Sequence:</strong> $\\sum t_i\\le\\sum a_i+C_0-C_m\\le m(1+3\\log_2 n)+n\\log_2 n$, since $0\\le C\\le n\\log_2 n$.",
     "<strong>Meaning:</strong> no single operation is guaranteed fast, but any long sequence averages $O(\\log n)$, with no balance fields stored."],
    "$$\\sum_{i=1}^m t_i\\ \\le\\ m\\,(1+3\\log_2 n)+n\\log_2 n=O\\big((m+n)\\log n\\big)$$",
    "<strong>A whole day at the front desk.</strong> One request might need a long dig through the pile, but over a day of $m$ requests "
    "the total work is at most about $3\\log_2 n$ per request plus a one-off start-up cost for however untidy the pile was in the morning.",
    "Quoting O(log n) per operation for splay trees without “amortized”: individual operations can take Θ(n). The guarantee is for "
    "sequences, so splay trees are a poor fit when every single response must be fast.",
    "THEOREM",
    stmt("Splay tree bound.",
         [ln("Starting from any binary search tree with $n$ nodes, any sequence of $m$ splay-tree operations"),
          ln("(search, insert, delete, each followed by a splay) takes $O((m+n)\\log n)$ time;", True),
          ln("precisely, at most $m(1+3\\log_2 n)+n\\log_2 n$ splay steps."),
          ln("The amortized cost of each operation is $O(\\log n)$.")],
         "IISc DSA notes 4.5.2; Sleator–Tarjan (1985)"),
    "Over a day of m requests at the desk pile, what is the total work, even though one request can be very slow?",
    ["<strong>$m(1+3\\log_2 n)$ = the charges.</strong> The access lemma, once per operation.",
     "<strong>$n\\log_2 n$ = the starting credit.</strong> Each of $n$ nodes holds at most $\\log_2 n$.",
     "<strong>$O((m+n)\\log n)$ = the guarantee.</strong> For $m\\ge n$ this is $O(\\log n)$ per operation."])
story(c5, "SPLAY BOUND", "Splay trees match balanced trees in the amortized sense; the next topic gives worst-case guarantees per operation.",
      f=[(70704, "the access lemma")], n=[(70801, "AVL trees: worst-case O(log n)")])
