"""DSA topic 09: priority queues: binary heaps (array layout, insert / deletemin, buildheap in O(n)), binomial trees and
binomial queues (merge as binary addition, amortized insert), lazy binomial queues and Fibonacci heaps.
Library picture: the holds list: every reserved book waits with a priority number (smaller = more urgent); the desk always
serves the most urgent hold first."""
from dsa_lib import *

SUBJECT = "DSA"
TP = 9

HEAP = [None, 13, 21, 16, 24, 31, 19, 68, 65, 26, 32]
HPOS = {1: (120, 18), 2: (72, 42), 3: (168, 42), 4: (48, 66), 5: (96, 66), 6: (144, 66), 7: (192, 66),
        8: (36, 90), 9: (60, 90), 10: (84, 90)}


def heap_tree(vals, fill=None, r=7.5, sz=6.2, n=None, pos=None):
    pos = pos or HPOS
    n = n or len(vals) - 1
    p = {i: pos[i] for i in range(1, n + 1)}
    return tree(p, [(i // 2, i) for i in range(2, n + 1)], r=r, sz=sz, labels={i: str(vals[i]) for i in p}, fill=fill or {})


# ---------- 9.01 Binary heap ----------
parts = [heap_tree(HEAP, fill={1: GREY}),
         cells(32, 112, [str(v) for v in HEAP[1:]], w=17, h=13, idx=1, sz=6.2, isz=5.4),
         N(120, 140, "parent ≤ children · children of slot i: 2i and 2i + 1", 6.2),
         N(150, 18, "min at the root", 6, "start")]
c1 = card(TP, 1, "HEAP", "Binary Heaps: Heap Order in a Complete Tree Stored as an Array",
    parts,
    "The holds list as a binary heap: every hold's priority is at most its children's, so the most urgent (13) is at the root. The "
    "tree is complete, so it lives in an array with no pointers: the children of slot i are slots 2i and 2i + 1.",
    ["<strong>Priority queue ADT:</strong> Insert$(x)$, Deletemin, Findmin (plus Makenull, and Merge and Decreasekey in richer versions).",
     "<strong>Binary heap:</strong> a complete binary tree with heap order: key$(\\text{parent}(x))\\le$ key$(x)$, so the minimum is at the root; height $\\lfloor\\log_2 n\\rfloor$.",
     "<strong>Array layout:</strong> root in slot 1, node $i$ has children $2i$, $2i+1$ and parent $\\lfloor i/2\\rfloor$; Findmin is $O(1)$."],
    "$$A[\\lfloor i/2\\rfloor]\\ \\le\\ A[i]\\quad (2\\le i\\le n),\\qquad h=\\lfloor\\log_2 n\\rfloor$$",
    "<strong>The holds list.</strong> Reserved books wait with a priority number, smaller meaning more urgent (a course reserve beats a "
    "casual request). The desk only ever needs the most urgent one. Keeping the list as a heap puts it on top, without sorting "
    "the rest.",
    "Treating a heap as sorted, or searching it like a BST: heap order relates a node only to its ancestors and descendants. Siblings "
    "and cousins are in no particular order, so finding an arbitrary key takes O(n).",
    "DEFINITION",
    stmt("Binary heap.",
         [ln("A priority queue supports Insert, Deletemin and Findmin on a set of keys."),
          ln("A binary heap is a complete binary tree in which every node's key is at most the keys of its children."),
          ln("It is stored in an array $A[1..n]$ with the children of $A[i]$ in $A[2i]$, $A[2i+1]$ and its parent in $A[\\lfloor i/2\\rfloor]$;"),
          ln("the minimum is $A[1]$ and the height is $\\lfloor\\log_2 n\\rfloor$.", True)],
         "IISc DSA notes 6.1, 6.2; CLRS 6.1"),
    "The desk only ever needs the most urgent hold. How do you keep the holds list so that the most urgent is always on top, without sorting everything?",
    ["<strong>$A[\\lfloor i/2\\rfloor]\\le A[i]$ = heap order.</strong> Each hold is at least as urgent as the ones below it.",
     "<strong>Complete tree = no gaps in the array.</strong> Slots 1 … n, children by arithmetic.",
     "<strong>$h=\\lfloor\\log_2 n\\rfloor$ = the cost of repairs.</strong> Insert and Deletemin walk one root-to-leaf path."])
story(c1, "HEAP", "The priority queue behind Huffman, Dijkstra, Prim and heapsort; a complete tree means a plain array.",
      f=[(70502, "complete trees and level numbering"), (70204, "the FIFO queue")], n=[(70902, "insert and deletemin"), (70903, "building a heap in O(n)")])

# ---------- 9.02 Insert / deletemin ----------
H2 = [None, 13, 14, 16, 24, 21, 19, 68, 65, 26, 32, 31]
pos2 = dict(HPOS); pos2[11] = (108, 90)
parts = [heap_tree(H2, fill={11: "#ffffff", 5: GREY, 2: GREY}, n=11, pos=pos2),
         N(14, 110, "insert 14 at slot 11, then", 6, "start"), N(14, 120, "swap with parent while smaller", 6, "start"),
         N(186, 92, "deletemin: last", 6, "start"), N(186, 102, "key to the root,", 6, "start"), N(186, 112, "percolate down", 6, "start"),
         N(120, 138, "both walk one path: O(log n)", 6.4)]
c2 = card(TP, 2, "HEAP OPS", "Insert Percolates Up, Deletemin Percolates Down: O(log n)",
    parts,
    "Inserting priority 14 into the holds heap: it starts in the next free slot (11, under 31) and swaps upwards while smaller than its "
    "parent: past 31 (slot 5) and 21 (slot 2), stopping under 13. The shaded slots are where the values moved.",
    ["<strong>Insert$(x)$:</strong> put $x$ in slot $n+1$ (keeps the tree complete), then percolate up: swap with the parent while smaller.",
     "<strong>Deletemin:</strong> return $A[1]$, move $A[n]$ to the root, then percolate down: swap with the smaller child while larger than it.",
     "<strong>Cost:</strong> each step moves one level, so both take $O(\\log n)$; deletemin uses about $2\\log_2 n$ comparisons (two children per level)."],
    "$$T_{\\text{insert}}=T_{\\text{deletemin}}=O(\\log n),\\qquad T_{\\text{findmin}}=O(1)$$",
    "<strong>A new urgent hold.</strong> A course-reserve hold (priority 14) joins the list at the bottom and climbs past every less urgent "
    "hold above it. When the desk serves the top hold, the last hold on the list is moved to the top and sinks to its rightful place.",
    "Percolating down by swapping with either child: always swap with the smaller child, otherwise the larger child ends up above "
    "the smaller one and heap order breaks.",
    "ALGORITHM",
    stmt("Heap insert and deletemin.",
         [ln("Insert$(x)$: place $x$ in $A[n+1]$ and, while $x$ is smaller than its parent, swap it with its parent."),
          ln("Deletemin: save $A[1]$, move $A[n]$ to $A[1]$ and, while it is larger than its smaller child, swap it with that child."),
          ln("Each operation follows one root-to-leaf path and takes $O(\\log n)$ time.")],
         "IISc DSA notes 6.2; CLRS 6.2, 6.5"),
    "A course-reserve hold arrives with priority 14, and later the desk serves the top hold. How does the heap repair itself each time?",
    ["<strong>Up = insert.</strong> The new key only conflicts with its ancestors.",
     "<strong>Down = deletemin.</strong> The moved key only conflicts with its descendants.",
     "<strong>$O(\\log n)$ = one path.</strong> The height of a complete tree."])
story(c2, "HEAP OPS", "Percolation is the whole machinery of a binary heap; Dijkstra and Prim call it once per edge or vertex.",
      f=[(70901, "the heap layout")], n=[(70903, "buildheap"), (71305, "heapsort")])

# ---------- 9.03 Buildheap O(n) ----------
parts = [heap_tree(HEAP, n=10),
         N(206, 18, "height 3: 1 node", 6, "end"), N(232, 42, "height 2: 2", 6, "end"), N(232, 66, "height 1: 4", 6, "end"),
         N(232, 90, "height 0: rest", 6, "end"),
         N(120, 112, "percolate down slots n/2 … 1 (bottom-up)", 6.2),
         N(120, 124, "cost ≤ Σ heights = 2ʰ⁺¹ − 1 − (h + 1) < n", 6.2),
         N(120, 136, "so buildheap is O(n), not O(n log n)", 6.2)]
c3 = card(TP, 3, "BUILDHEAP", "Buildheap in O(n): Most Nodes Are Near the Bottom",
    parts,
    "Building a heap from an unordered array: percolate down each internal node from the last (slot n/2) up to the root. A node's cost "
    "is its height, and half the nodes have height 0, a quarter height 1 … so the total is the sum of heights, less than n.",
    ["<strong>Algorithm:</strong> for $i=\\lfloor n/2\\rfloor$ down to 1, percolate $A[i]$ down; each subtree is a heap when its root is processed.",
     "<strong>Cost:</strong> percolating node $i$ costs $O(\\text{height}(i))$; for a perfect tree of height $h$ with $n=2^{h+1}-1$ nodes, $\\sum$ heights $=\\sum_{j=0}^h 2^j(h-j)=2^{h+1}-1-(h+1)$.",
     "<strong>Result:</strong> $\\sum$ heights $=n-(h+1)<n$, so buildheap is $O(n)$; $n$ inserts one by one would cost $O(n\\log n)$."],
    "$$\\sum_{j=0}^{h}2^{j}(h-j)=2^{h+1}-1-(h+1)=n-\\log_2(n+1)\\ \\Longrightarrow\\ O(n)$$",
    "<strong>Turning a pile of request slips into a holds list.</strong> At opening time a stack of overnight requests must become a heap. "
    "Fixing small groups at the bottom first and working upwards is cheap: most slips are near the bottom and barely move.",
    "Arguing buildheap is O(n log n) because there are n/2 percolations of O(log n) each: true but not tight. Most nodes have small "
    "height, and the sum of heights is less than n.",
    "THEOREM",
    stmt("Buildheap.",
         [ln("Given $n$ keys in $A[1..n]$, percolating down $A[i]$ for $i=\\lfloor n/2\\rfloor,\\dots,1$ produces a binary heap."),
          ln("For a perfect binary tree of height $h$ with $n=2^{h+1}-1$ nodes, the sum of the heights of the nodes is $2^{h+1}-1-(h+1)$."),
          ln("Hence buildheap takes $O(n)$ time.")],
         "IISc DSA notes 6.2.3; CLRS 6.3"),
    "Overnight requests arrive as an unsorted pile. How fast can the desk turn them into a holds heap?",
    ["<strong>$2^j$ = nodes at depth $j$.</strong> Their height is $h-j$.",
     "<strong>$\\sum 2^j(h-j)$ = total work.</strong> Dominated by the many short subtrees at the bottom.",
     "<strong>$n-(h+1)$ = less than $n$.</strong> Linear, which heapsort exploits."])
story(c3, "BUILDHEAP", "Bottom-up construction is linear; heapsort is buildheap plus n deletemins.",
      f=[(70902, "percolate down")], n=[(70904, "binomial trees"), (71305, "heapsort")])

# ---------- 9.04 Binomial trees ----------
def layout(k, x, y, sx, sy):
    """positions for B_k: the root's children B_{k-1}, …, B_0 are laid out right to left under it"""
    pts, edges = {}, []
    def width(j):
        return 2 ** (j - 1) if j > 0 else 1
    def build(k, x, y, name):
        pts[name] = (x, y)
        cx = x
        for j in range(k - 1, -1, -1):
            ch = name + str(j)
            edges.append((name, ch))
            build(j, cx, y + sy, ch)
            cx += width(j) * sx
    build(k, x, y, "r")
    return pts, edges


parts = []
for k, x0, lab in [(0, 16, "B₀"), (1, 34, "B₁"), (2, 58, "B₂"), (3, 104, "B₃")]:
    pts, edges = layout(k, x0, 26, 12, 16)
    parts.append(tree(pts, edges, r=3.6, sz=5, labels={}, w=0.9))
    parts.append(N(x0, 14, lab, 6.4))
pts, edges = layout(4, 166, 26, 9, 16)
parts.append(tree(pts, edges, r=3.2, sz=5, labels={}, w=0.9))
parts.append(N(152, 14, "B₄", 6.4))
parts += [N(20, 112, "Bₖ = two Bₖ₋₁, one root under the other", 6.2, "start"),
          N(20, 123, "2ᵏ nodes, height k, C(k, d) nodes at depth d", 6.2, "start"),
          N(20, 134, "root's children: Bₖ₋₁, …, B₁, B₀", 6.2, "start"),
          N(232, 14, "depths: 1 4 6 4 1", 6, "end")]
c4 = card(TP, 4, "BINOMIAL TREE", "Binomial Trees: 2ᵏ Nodes, C(k, d) at Depth d",
    parts,
    "Binomial trees B₀ … B₄. Bₖ is two copies of Bₖ₋₁ with one root made a child of the other, so it has 2ᵏ nodes and height k, and "
    "its root's children are Bₖ₋₁, …, B₀. Depth d holds C(k, d) nodes: 1, 4, 6, 4, 1 for B₄.",
    ["<strong>Definition:</strong> $B_0$ is a single node; $B_k$ is formed by linking two $B_{k-1}$, making one root the leftmost child of the other.",
     "<strong>Properties:</strong> $B_k$ has $2^k$ nodes and height $k$; its root has degree $k$ with subtrees $B_{k-1},\\dots,B_0$.",
     "<strong>Depth counts:</strong> $B_k$ has $\\binom kd$ nodes at depth $d$, since $\\binom kd=\\binom{k-1}{d}+\\binom{k-1}{d-1}$ (the two linked copies)."],
    "$$|B_k|=2|B_{k-1}|=2^k,\\qquad \\#\\{\\text{depth }d\\}=\\binom{k-1}{d}+\\binom{k-1}{d-1}=\\binom{k}{d}$$",
    "<strong>Holds lists of power-of-two size.</strong> Each branch's holds list is kept in blocks of 1, 2, 4, 8 … holds. Two blocks of the "
    "same size merge in one step: the less urgent head goes under the more urgent one. Bigger blocks are always made of two "
    "equal halves.",
    "Confusing binomial trees with binary trees: a node of Bₖ can have up to k children. The degree of the root is k = log₂ of the "
    "tree's size, not 2.",
    "PROPOSITION",
    stmt("Binomial trees.",
         [ln("$B_0$ is a single node; $B_k$ consists of two copies of $B_{k-1}$, the root of one being made the leftmost child of the other."),
          ln("$B_k$ has $2^k$ nodes and height $k$, and exactly $\\binom kd$ nodes at depth $d$ for $0\\le d\\le k$."),
          ln("The root of $B_k$ has degree $k$, and its children are roots of $B_{k-1},B_{k-2},\\dots,B_0$.")],
         "IISc DSA notes 6.3; CLRS (2nd ed.) 19.1"),
    "Holds lists come in blocks of 1, 2, 4, 8 holds, each built from two equal halves. How many holds sit at each level of a block of 16?",
    ["<strong>$2|B_{k-1}|$ = two equal halves.</strong> Linking is one pointer change and one comparison.",
     "<strong>$\\binom{k-1}{d}$ = nodes at depth $d$ in the upper copy.</strong> It keeps its depths.",
     "<strong>$\\binom{k-1}{d-1}$ = the lower copy.</strong> Pushed one level down; Pascal's rule gives $\\binom kd$."])
story(c4, "BINOMIAL TREE", "Binomial trees are the building blocks of a priority queue that merges fast.",
      f=[(70903, "binary heaps")], n=[(70905, "binomial queues")])

# ---------- 9.05 Binomial queue merge ----------
parts = [N(14, 16, "queue with 13 = 1101₂ holds:  B₃ B₂ B₀", 6.4, "start"),
         N(14, 30, "queue with  7 = 0111₂ holds:  B₂ B₁ B₀", 6.4, "start"),
         L(14, 36, 226, 36, 0.6),
         N(14, 50, "B₀ + B₀ → B₁ (carry)", 6.2, "start"),
         N(14, 62, "B₁ + B₁ → B₂ (carry)", 6.2, "start"),
         N(14, 74, "B₂ + B₂ + carry B₂ → B₂, carry B₃", 6.2, "start"),
         N(14, 86, "B₃ + carry B₃ → B₄", 6.2, "start"),
         N(14, 100, "merged queue: 20 = 10100₂ holds:  B₄ B₂", 6.4, "start"),
         N(120, 120, "merge = binary addition, O(log n) links", 6.4),
         N(120, 132, "insert = merge with B₀: O(1) amortized", 6.4)]
c5 = card(TP, 5, "BINOMIAL QUEUE", "Binomial Queues: Merge Is Binary Addition, O(log n)",
    parts,
    "A binomial queue holds at most one Bₖ for each k, matching the binary digits of its size. Merging queues of 13 and 7 holds works "
    "exactly like adding 1101 and 0111: two trees of the same size link into one of the next size, a carry.",
    ["<strong>Binomial queue:</strong> a forest of heap-ordered binomial trees with at most one $B_k$ per $k$; $n$ items use the trees of the 1-bits of $n$, at most $\\lfloor\\log_2 n\\rfloor+1$ trees.",
     "<strong>Merge:</strong> add the forests like binary numbers; linking two $B_k$ (smaller root on top) is $O(1)$, so merge is $O(\\log n)$. Deletemin removes the smallest root and merges its children back: $O(\\log n)$.",
     "<strong>Insert:</strong> merge with a one-node $B_0$; worst case $O(\\log n)$, but with potential = number of trees the amortized cost is $O(1)$ (the binary counter)."],
    "$$\\text{trees}(n)=\\#\\text{1-bits of }n\\le\\lfloor\\log_2 n\\rfloor+1,\\qquad a_{\\text{insert}}=t+\\Delta(\\#\\text{trees})=O(1)$$",
    "<strong>Merging two branches' holds lists.</strong> When two branches combine their holds, blocks of equal size are paired up, the "
    "more urgent head on top, and passed on as one block of double size: exactly carrying in binary addition.",
    "Assuming a binomial queue can hold two trees of the same order: never after a merge completes, because they are linked (a carry). "
    "The tree orders present are exactly the 1-bits of n.",
    "THEOREM",
    stmt("Binomial queues.",
         [ln("A binomial queue is a collection of heap-ordered binomial trees with at most one tree of each order;"),
          ln("a queue of $n$ items contains $B_k$ exactly when bit $k$ of $n$ is 1.", True),
          ln("Merge, Insert and Deletemin take $O(\\log n)$ worst-case time; Findmin takes $O(\\log n)$, or $O(1)$ with a pointer to the minimum."),
          ln("A sequence of $n$ Inserts into an empty queue takes $O(n)$ time: Insert is $O(1)$ amortized.")],
         "IISc DSA notes 6.3, 6.4; CLRS (2nd ed.) 19.2"),
    "Two branches with 13 and 7 holds merge their lists. Which blocks combine, and what does the merged list look like?",
    ["<strong>1-bits of $n$ = trees present.</strong> 13 = 1101₂ means $B_3$, $B_2$, $B_0$.",
     "<strong>Link = carry.</strong> Two $B_k$ make a $B_{k+1}$ in one comparison.",
     "<strong>$\\Delta(\\#\\text{trees})$ = the counter's 1-bits.</strong> Same amortized argument as the binary counter."])
story(c5, "BINOMIAL QUEUE", "Fast merge is what binary heaps lack; binomial queues get it from binary arithmetic.",
      f=[(70904, "binomial trees"), (70703, "the binary counter")], n=[(70906, "lazy queues and Fibonacci heaps")])

# ---------- 9.06 Lazy binomial queues / Fibonacci heaps ----------
rows = [("operation", "binary heap", "binomial", "Fibonacci*"),
        ("insert", "O(log n)", "O(1)*", "O(1)"),
        ("findmin", "O(1)", "O(log n)", "O(1)"),
        ("deletemin", "O(log n)", "O(log n)", "O(log n)"),
        ("merge", "O(n)", "O(log n)", "O(1)"),
        ("decreasekey", "O(log n)", "O(log n)", "O(1)")]
xs = [14, 98, 150, 202]
parts = []
for i, r in enumerate(rows):
    y = 18 + i * 15
    if i == 5:
        parts.append(R(10, y - 10, 222, 14, GREY, 0.6))
    for j, v in enumerate(r):
        parts.append(N(xs[j], y, v, 6.2, "start" if j == 0 else "middle"))
    if i == 0:
        parts.append(L(10, y + 4, 232, y + 4, 0.7))
parts += [N(120, 112, "lazy: insert and merge just add trees to a list,", 6.2),
          N(120, 123, "deletemin consolidates (links equal degrees)", 6.2),
          N(120, 136, "* amortized · Dijkstra / Prim: O(e + n log n)", 6.2)]
c6 = card(TP, 6, "LAZY QUEUES", "Lazy Binomial Queues and Fibonacci Heaps: Pay at Deletemin",
    parts,
    "Costs of priority-queue operations. Lazy versions do nothing clever on insert or merge: they just add trees to the root list. "
    "Deletemin then links trees of equal degree until at most one per degree remains. Fibonacci heaps add O(1) amortized decreasekey.",
    ["<strong>Lazy binomial queue:</strong> Insert and Merge concatenate root lists in $O(1)$; Deletemin removes the min root, adds its children, and consolidates so that at most one tree per degree remains.",
     "<strong>Amortization:</strong> with potential = number of trees, consolidation is paid by the trees it removes, so Deletemin is $O(\\log n)$ amortized and Insert, Merge $O(1)$.",
     "<strong>Fibonacci heaps:</strong> Decreasekey cuts the node off (cascading cuts after a second child loss) in $O(1)$ amortized; degrees stay $O(\\log n)$, giving Dijkstra and Prim $O(e+n\\log n)$."],
    "$$\\Phi=\\#\\text{trees}\\ (+2\\,\\#\\text{marked}),\\qquad \\text{Dijkstra: } O(n\\log n+e)\\ \\text{with Fibonacci heaps}$$",
    "<strong>Filing holds at the end of the day.</strong> During the rush, new holds are just dropped in a tray: no sorting at all. "
    "Only when the desk needs the most urgent hold is the tray tidied, pairing blocks of equal size. The tidying is paid for by the "
    "cheap drops before it.",
    "Quoting Fibonacci-heap bounds as worst case: they are amortized. A single Deletemin can take Θ(n) after many lazy inserts. And "
    "Deletemin stays O(log n) even for Fibonacci heaps: sorting lower bounds forbid making it faster.",
    "THEOREM",
    stmt("Lazy queues.",
         [ln("In a lazy binomial queue, Insert and Merge add trees to the root list in $O(1)$ time, and Deletemin consolidates"),
          ln("by repeatedly linking two trees of equal degree; Deletemin takes $O(\\log n)$ amortized time.", True),
          ln("A Fibonacci heap also supports Decreasekey in $O(1)$ amortized time, so Dijkstra's and Prim's algorithms"),
          ln("run in $O(e+n\\log n)$ time on a graph with $n$ vertices and $e$ edges.", True)],
         "IISc DSA notes 6.5; CLRS (2nd ed.) 20; Fredman–Tarjan (1987)"),
    "During the rush, holds are dropped in a tray unsorted. When is the tray tidied, and who pays for the tidying?",
    ["<strong>$\\Phi$ = number of trees.</strong> Every lazy insert deposits one unit for later consolidation.",
     "<strong>Consolidation = linking equal degrees.</strong> Each link removes a tree, paid for by its unit.",
     "<strong>$O(e+n\\log n)$ = Dijkstra's best bound.</strong> $e$ cheap decreasekeys, $n$ deletemins."])
story(c6, "LAZY QUEUES", "Lazy merging plus amortization gives the fastest priority queues, which speed up the graph algorithms ahead.",
      f=[(70905, "binomial queues"), (70702, "the credit method")], n=[(71002, "Dijkstra's algorithm")])
