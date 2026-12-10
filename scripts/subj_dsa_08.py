"""DSA topic 08: balanced search trees: AVL (definition, Fibonacci bound, rotations), red-black trees (definition,
height bound, insertion), 2-3 trees and B-trees. Library picture: the catalogue kept tidy by re-hanging drawers (rotations);
the drawer cabinet of the stacks (B-tree: one drawer = one disk block of index cards)."""
from dsa_lib import *

SUBJECT = "DSA"
TP = 8

# ---------- 8.01 AVL definition and height ----------
pos = {"8": (120, 20), "5": (78, 46), "11": (162, 46), "3": (54, 72), "7": (102, 72), "10": (148, 72), "2": (40, 98)}
parts = [tree(pos, [("8", "5"), ("8", "11"), ("5", "3"), ("5", "7"), ("3", "2"), ("11", "10")], r=7.5, sz=6.4,
              fill={"8": GREY}),
         N(132, 14, "+1", 5.8, "start"), N(66, 40, "+1", 5.8, "end"), N(174, 40, "+1", 5.8, "start"), N(42, 66, "+1", 5.8, "end"),
         N(170, 92, "balance = h(L) − h(R)", 6, "start"), N(170, 102, "∈ {−1, 0, +1}", 6, "start"),
         N(20, 120, "fewest nodes for height h: N(h) = N(h−1) + N(h−2) + 1", 6, "start"),
         N(20, 131, "N = 1, 2, 4, 7, 12, 20 …: Fibonacci − 1", 6, "start"),
         N(20, 142, "so h < 1.44 log₂(n + 2)", 6, "start")]
c1 = card(TP, 1, "AVL", "AVL Trees: Balance in {−1, 0, +1} Gives Height < 1.44 log₂ n",
    parts,
    "A Fibonacci tree: the AVL tree of height 3 with the fewest nodes, 7. Every node's subtrees differ in height by at most 1 (here "
    "the left is always one taller). Fewest nodes grow like Fibonacci numbers, so an AVL tree on n nodes has height below 1.44 log₂ n.",
    ["<strong>Definition:</strong> a BST in which, at every node, the heights of the left and right subtrees differ by at most 1 (empty tree: height −1).",
     "<strong>Fibonacci trees:</strong> the fewest nodes in an AVL tree of height $h$ satisfy $N(h)=N(h-1)+N(h-2)+1$, $N(0)=1$, $N(1)=2$, so $N(h)=F_{h+3}-1$.",
     "<strong>Height bound:</strong> $F_k\\approx\\varphi^k/\\sqrt5$ with $\\varphi=1.618$ gives $h<1.4404\\log_2(n+2)-0.328$, so all operations are $O(\\log n)$ worst case."],
    "$$N(h)=N(h-1)+N(h-2)+1=F_{h+3}-1\\ \\Longrightarrow\\ h<1.44\\log_2(n+2)$$",
    "<strong>A catalogue that never leans.</strong> The catalogue manager checks that at every index card the two drawers below are within "
    "one level of each other in depth. Even the most lopsided catalogue allowed then needs only about 44% more card comparisons than "
    "a perfect one.",
    "Requiring the balance condition only at the root: it must hold at every node. A root with two long paths as subtrees has balance "
    "0 there but height about n/2.",
    "THEOREM",
    stmt("AVL trees.",
         [ln("An AVL tree is a binary search tree in which, for every node, the heights of its left and right subtrees differ by at most 1."),
          ln("The minimum number of nodes in an AVL tree of height $h$ is $N(h)=N(h-1)+N(h-2)+1=F_{h+3}-1$."),
          ln("Hence an AVL tree with $n$ nodes has height $h<1.4404\\log_2(n+2)-0.328$,"),
          ln("and search, insert and delete take $O(\\log n)$ time in the worst case.", True)],
         "IISc DSA notes 5.1; Adelson-Velskii–Landis (1962); Knuth vol. 3, 6.2.3"),
    "The catalogue keeps the two drawers under every card within one level of each other. How tall can it get with n cards?",
    ["<strong>$N(h-1)+N(h-2)$ = the two subtrees of a sparsest tree.</strong> One of height $h-1$, the other as short as allowed, $h-2$.",
     "<strong>$+1$ = the root.</strong> The recurrence is Fibonacci's, shifted.",
     "<strong>$1.44\\log_2 n$ = the worst AVL height.</strong> $1/\\log_2\\varphi=1.44$."])
story(c1, "AVL", "The first worst-case balanced tree: balance is kept by rotations after each insert and delete.",
      f=[(70605, "the skewed BST"), (70401, "skip lists: balance by coin flips")], n=[(70802, "rotations"), (70803, "red-black trees")])

# ---------- 8.02 AVL rotations ----------
left = {"k3": (56, 22), "k1": (34, 48), "k2": (52, 74)}
right = {"k2": (178, 34), "k1": (154, 62), "k3": (202, 62)}
parts = [tree(left, [("k3", "k1"), ("k1", "k2")], r=8, sz=6, labels={"k3": "30", "k1": "10", "k2": "20"}, fill={"k2": DARK}),
         N(70, 18, "balance +2", 5.8, "start"), N(70, 92, "new key 20:", 6, "middle"), N(70, 102, "left-right case", 6, "middle"),
         arrow(96, 50, 136, 50, 0.9), N(116, 44, "double", 5.8), N(116, 62, "rotation", 5.8),
         tree(right, [("k2", "k1"), ("k2", "k3")], r=8, sz=6, labels={"k3": "30", "k1": "10", "k2": "20"}, fill={"k2": DARK}),
         N(178, 88, "balanced, height restored", 6),
         N(14, 118, "LL, RR (outside): single rotation at the unbalanced node", 6, "start"),
         N(14, 129, "LR, RL (inside): double rotation (child, then node)", 6, "start"),
         N(14, 140, "insert: one (single or double) rotation suffices", 6, "start")]
c2 = card(TP, 2, "AVL INSERT", "AVL Insertion: Single and Double Rotations Restore Balance",
    parts,
    "Inserting 20 under 10 under 30 makes 30 unbalanced by 2, in the inside (left-right) case. A double rotation lifts 20 above both: "
    "20 becomes the root with 10 and 30 as children, inorder order is kept and the subtree regains its old height.",
    ["<strong>After an insert:</strong> walk back up from the new leaf; the first node $\\alpha$ with balance $\\pm2$ is rebalanced.",
     "<strong>Four cases:</strong> insertion into the left subtree of the left child (LL) or the right of the right (RR): single rotation; into the right of the left child (LR) or the left of the right (RL): double rotation.",
     "<strong>Cost:</strong> after one rotation the subtree has its pre-insert height, so one rebalancing suffices for insert: $O(\\log n)$ in all; delete may need $O(\\log n)$ rotations."],
    "$$\\text{LL, RR: single rotation at }\\alpha;\\qquad \\text{LR, RL: rotate at the child, then at }\\alpha$$",
    "<strong>Re-hanging three cards.</strong> Cards 30, 10 and 20 hang in a zig-zag chain after the new card 20 arrives. The fix is to put "
    "the middle call number, 20, on top with 10 and 30 below it. The same three cards, same shelf order, one level shorter.",
    "Using a single rotation in the inside (LR or RL) case: it only moves the imbalance to the other side. The inside case needs a "
    "double rotation.",
    "ALGORITHM",
    stmt("AVL insertion.",
         [ln("Insert as in a binary search tree; let $\\alpha$ be the deepest node on the path whose balance becomes $\\pm2$."),
          ln("If the insertion was into the outer subtree of a child of $\\alpha$ (left-left or right-right), perform a single rotation at $\\alpha$;"),
          ln("if it was into the inner subtree (left-right or right-left), perform a double rotation.", True),
          ln("The rebalanced subtree has the same height as before the insertion, so insertion takes $O(\\log n)$ time.")],
         "IISc DSA notes 5.1.2; Weiss 4.4"),
    "Three index cards hang in a zig-zag chain 30 → 10 → 20 after an insert. How do you re-hang them?",
    ["<strong>$\\alpha$ = the deepest unbalanced node.</strong> Fixing it fixes every ancestor above.",
     "<strong>Single = outside case.</strong> The heavy grandchild is on the outer edge.",
     "<strong>Double = inside case.</strong> The middle key of the three goes on top."])
story(c2, "ROTATIONS", "Rotations are the local repair used by AVL, red-black and splay trees alike.",
      f=[(70801, "AVL balance")], n=[(70803, "red-black trees")])

# ---------- 8.03 Red-black trees ----------
pos = {"13": (120, 20), "8": (72, 46), "17": (168, 46), "1": (48, 72), "11": (96, 72), "15": (144, 72), "25": (192, 72),
       "6": (60, 98), "22": (180, 98), "27": (204, 98)}
red = {"8", "17", "6", "22", "27"}
parts = [tree(pos, [("13", "8"), ("13", "17"), ("8", "1"), ("8", "11"), ("17", "15"), ("17", "25"), ("1", "6"), ("25", "22"), ("25", "27")],
              r=7.5, sz=6, fill={k: (DARK if k not in red else "#ffffff") for k in pos}),
         N(20, 118, "dark = black, white = red · no red has a red child", 6, "start"),
         N(20, 129, "every root-to-NIL path: same number of blacks", 6, "start"),
         N(20, 140, "so h ≤ 2 log₂(n + 1)", 6, "start")]
c3 = card(TP, 3, "RED-BLACK", "Red-Black Trees: Equal Black Heights Give h ≤ 2 log₂(n + 1)",
    parts,
    "A red-black tree (dark = black, white = red). No red node has a red child, and every path from the root to an empty leaf passes "
    "the same number of black nodes. So the longest path is at most twice the shortest, and the height is at most 2 log₂(n + 1).",
    ["<strong>Properties:</strong> every node is red or black; the root and all NIL leaves are black; a red node has black children; all paths from a node to its descendant NILs have the same number of black nodes, its black-height bh$(x)$.",
     "<strong>Lemma:</strong> the subtree of $x$ has at least $2^{\\text{bh}(x)}-1$ internal nodes (induction on height).",
     "<strong>Height:</strong> at least half the nodes on any root-to-leaf path are black, so bh$(\\text{root})\\ge h/2$ and $n\\ge 2^{h/2}-1$: $h\\le 2\\log_2(n+1)$."],
    "$$n\\ \\ge\\ 2^{\\text{bh(root)}}-1\\ \\ge\\ 2^{h/2}-1\\ \\Longrightarrow\\ h\\le 2\\log_2(n+1)$$",
    "<strong>Two colours of index card.</strong> Mark each catalogue card black or red. Every route from the top drawer to an empty slot "
    "passes the same number of black cards, and red cards never follow each other. Then no route is more than twice as long as "
    "another, and the catalogue stays shallow.",
    "Counting red nodes in the black-height, or forgetting the NIL leaves: black-height counts black nodes below $x$ down to a NIL, "
    "not including $x$. And the bound 2 log₂(n + 1) is weaker than AVL's 1.44 log₂ n: red-black trees are less strictly balanced, "
    "but cheaper to update.",
    "THEOREM",
    stmt("Red-black trees.",
         [ln("A red-black tree is a binary search tree whose nodes are coloured red or black so that:"),
          ln("the root and every NIL leaf are black; both children of a red node are black;", True),
          ln("every path from a node to a descendant NIL leaf contains the same number of black nodes.", True),
          ln("A red-black tree with $n$ internal nodes has height at most $2\\log_2(n+1)$.")],
         "IISc DSA notes 5.2; CLRS 13.1 (Lemma 13.1)"),
    "Every route from the top of the catalogue passes the same number of black cards, and red cards never come twice in a row. How long can a route be?",
    ["<strong>$2^{\\text{bh}}-1$ = the black skeleton.</strong> Ignoring red nodes leaves a complete tree of depth bh.",
     "<strong>bh $\\ge h/2$ = no two reds in a row.</strong> At least every other node on a path is black.",
     "<strong>$2\\log_2(n+1)$ = solve for $h$.</strong> Worst-case logarithmic height."])
story(c3, "RED-BLACK", "Red-black trees trade a weaker height bound for O(1) rotations per update; they are 2-3-4 trees in disguise.",
      f=[(70801, "AVL trees")], n=[(70804, "red-black insertion"), (70805, "2-3 trees")])

# ---------- 8.04 RB insertion ----------
parts = [N(60, 14, "case 1: uncle red", 6.4), N(180, 14, "case 2/3: uncle black", 6.4),
         tree({"g": (60, 32), "p": (36, 56), "u": (84, 56), "x": (24, 80)}, [("g", "p"), ("g", "u"), ("p", "x")], r=7, sz=6,
              labels={"g": "g", "p": "p", "u": "u", "x": "x"}, fill={"g": DARK}),
         N(60, 102, "recolour: p, u black; g red", 6), N(60, 112, "then repeat at g", 6),
         tree({"g": (196, 32), "p": (172, 56), "u": (220, 56), "x": (160, 80)}, [("g", "p"), ("g", "u"), ("p", "x")], r=7, sz=6,
              labels={"g": "g", "p": "p", "u": "u", "x": "x"}, fill={"g": DARK, "u": DARK}),
         N(180, 102, "rotate at g, swap colours", 6), N(180, 112, "of p and g: done", 6),
         N(120, 130, "insert ≤ 2 rotations · delete ≤ 3 rotations", 6.4),
         N(120, 141, "new node x is red; p red breaks the rule", 6)]
c4 = card(TP, 4, "RB INSERT", "Red-Black Insertion: Recolour, or At Most Two Rotations",
    parts,
    "Fixing a red node x with a red parent p. If the uncle u is red (left), recolour p and u black and g red, and continue the check at "
    "g. If u is black (right), one rotation at g (two if x is an inside child) and a colour swap finish the job.",
    ["<strong>Insert:</strong> insert as in a BST and colour the new node red; only the rule “red has black children” can fail, at $x$ and its parent $p$.",
     "<strong>Case 1 (uncle red):</strong> recolour, which moves the violation two levels up; $O(\\log n)$ recolourings at most, no rotations.",
     "<strong>Cases 2, 3 (uncle black):</strong> at most two rotations and a recolouring end the repair; deletion needs at most three rotations."],
    "$$\\text{insert: } O(\\log n)\\text{ time},\\ \\le 2\\text{ rotations};\\qquad \\text{delete: } O(\\log n)\\text{ time},\\ \\le 3\\text{ rotations}$$",
    "<strong>Colour fixes before re-hanging.</strong> A new red card lands under a red card. If the neighbouring drawer's card is red too, "
    "just repaint three cards and look one level higher. Only when it is black do you re-hang drawers, and then once or twice is enough.",
    "Colouring a new node black: that changes the black-height of one path and breaks the equal-black-count rule everywhere above. "
    "New nodes are red; the only possible fault is a red parent.",
    "ALGORITHM",
    stmt("Red-black insertion.",
         [ln("Insert $x$ as in a binary search tree and colour it red. While the parent $p$ of $x$ is red, with grandparent $g$ and uncle $u$:"),
          ln("if $u$ is red, colour $p$ and $u$ black and $g$ red, and set $x\\leftarrow g$;", True),
          ln("if $u$ is black, rotate (twice if $x$ is an inner grandchild, once otherwise) and recolour so the subtree root is black; stop.", True),
          ln("Finally colour the root black. Insertion takes $O(\\log n)$ time and at most two rotations; deletion at most three.")],
         "IISc DSA notes 5.2.2; CLRS 13.3, 13.4"),
    "A new red card lands under a red card. When is repainting enough, and when must drawers be re-hung?",
    ["<strong>Uncle red = recolour.</strong> Black-heights unchanged; the problem moves to $g$.",
     "<strong>Uncle black = rotate.</strong> One or two rotations and the tree is valid again.",
     "<strong>$\\le 2$ rotations = cheap structural change.</strong> Why red-black trees are the usual library map (e.g. C++ std::map)."])
story(c4, "RB INSERT", "Few rotations per update is what makes red-black trees the standard balanced tree in practice.",
      f=[(70803, "the red-black rules")], n=[(70805, "2-3 trees: balance by splitting")])

# ---------- 8.05 2-3 trees ----------
def node3(cx, y, keys, w=None, fill="#ffffff"):
    w = w or 14 * len(keys) + 4
    out = R(f1(cx - w / 2), y, f1(w), 12, fill, 0.9, 2)
    for i in range(1, len(keys)):
        xx = cx - w / 2 + i * w / len(keys)
        out += L(f1(xx), y, f1(xx), y + 12, 0.6)
    for i, k in enumerate(keys):
        out += N(f1(cx - w / 2 + (i + 0.5) * w / len(keys)), y + 8.4, str(k), 6)
    return out

parts = [node3(120, 14, [20, 40]),
         L(108, 26, 50, 44, 0.8), L(120, 26, 120, 44, 0.8), L(132, 26, 190, 44, 0.8),
         node3(50, 44, [5, 12]), node3(120, 44, [25]), node3(190, 44, [50, 60, 70], fill=GREY),
         N(190, 70, "4 children: split", 6),
         arrow(190, 76, 190, 86, 0.8),
         node3(176, 90, [50]), node3(206, 90, [70]), N(190, 112, "60 moves up", 6),
         N(14, 76, "every internal node:", 6, "start"), N(14, 86, "2 or 3 children", 6, "start"),
         N(14, 96, "all leaves at one level", 6, "start"),
         N(14, 120, "levels between 1 + log₃ n and 1 + log₂ n", 6.2, "start"),
         N(14, 132, "insert: split full nodes upward; root split adds a level", 6.2, "start")]
c5 = card(TP, 5, "2-3 TREE", "2-3 Trees: Grow at the Root, Keep All Leaves on One Level",
    parts,
    "A 2-3 tree: each internal node has 2 or 3 children and all leaves sit on one level. An insert that overfills a node (here the "
    "leaf block with 50, 60, 70) splits it in two and passes the middle key 60 up; if the root splits, the tree gains a level at the top.",
    ["<strong>Definition:</strong> every interior node has 2 or 3 children, all leaves are at the same depth, and the keys are kept in search order (the notes keep elements at the leaves, with each interior node holding the smallest keys of its 2nd and 3rd subtrees).",
     "<strong>Height:</strong> a 2-3 tree with $n$ leaves has between $1+\\log_3 n$ and $1+\\log_2 n$ levels.",
     "<strong>Insert / delete:</strong> insert at the bottom; a node with 4 children splits into two nodes of 2 and the parent gains a child, possibly up to the root. Delete merges or borrows from a sibling. Both $O(\\log n)$."],
    "$$2^{\\,\\text{levels}-1}\\ \\le\\ n\\ \\le\\ 3^{\\,\\text{levels}-1}\\ \\Longrightarrow\\ 1+\\log_3 n\\le \\text{levels}\\le 1+\\log_2 n$$",
    "<strong>Card drawers that split.</strong> Each drawer of the catalogue holds two or three dividers. When a new card makes a drawer "
    "too full, it is split into two drawers and one divider moves up to the drawer above. The cabinet only ever grows taller at the top, "
    "so every card is always the same number of drawers from the top.",
    "Splitting a node into 3 and 1 children, or growing the tree at the leaves: a node with 4 children splits into 2 + 2, and height "
    "grows only when the root splits, which is why all leaves stay at one depth.",
    "DEFINITION",
    stmt("2-3 trees.",
         [ln("A 2-3 tree is a tree in which every interior node has two or three children and all leaves are at the same depth;"),
          ln("the keys are stored in search order.", True),
          ln("A 2-3 tree with $n$ leaves has between $1+\\log_3 n$ and $1+\\log_2 n$ levels."),
          ln("Insertion splits a node that would get four children into two nodes with two children each, propagating towards the root;"),
          ln("search, insert and delete take $O(\\log n)$ time.", True)],
         "IISc DSA notes 5.3; Aho–Hopcroft–Ullman 5.4"),
    "A drawer in the card catalogue becomes too full. How do you make room without making some cards deeper than others?",
    ["<strong>$2^{\\text{levels}-1}\\le n$ = all nodes binary.</strong> The tallest 2-3 tree.",
     "<strong>$n\\le 3^{\\text{levels}-1}$ = all nodes ternary.</strong> The shortest.",
     "<strong>Split 4 → 2 + 2.</strong> Height grows only at the root, so the leaves stay level."])
story(c5, "2-3 TREE", "2-3 trees are B-trees of order 3; perfect leaf balance by splitting instead of rotating.",
      f=[(70803, "red-black trees")], n=[(70806, "B-trees for disks")])

# ---------- 8.06 B-trees ----------
parts = [R(80, 12, 80, 14, GREY, 0.9, 2), N(120, 22, "root drawer", 6)]
xs = [30, 92, 154, 210]
for x in xs:
    parts.append(L(120, 26, x, 46, 0.7))
    parts.append(R(x - 20, 46, 40, 12, "#ffffff", 0.9, 2))
    for k in range(1, 4):
        parts.append(L(x - 20 + k * 10, 46, x - 20 + k * 10, 58, 0.5))
for x in xs:
    for dx in (-14, 0, 14):
        parts.append(L(x, 58, x + dx, 72, 0.5))
        parts.append(R(x + dx - 5, 72, 10, 8, "#ffffff", 0.7))
parts += [N(120, 94, "one drawer = one disk block: m-way branching", 6.2),
          N(120, 106, "non-root drawers hold ⌈m/2⌉ to m children", 6.2),
          N(120, 118, "leaves at one level hold the records", 6.2),
          N(120, 132, "m = 200, b = 100, n = 10⁹: at most 4 levels", 6.2)]
c6 = card(TP, 6, "B-TREE", "B-Trees of Order m: Few Levels, Few Disk Reads",
    parts,
    "A B-tree as a cabinet of drawers: each drawer is one disk block holding many dividers, so it branches m ways at once. Every "
    "non-root drawer is at least half full and all leaves are on one level, so the number of levels, and of disk reads, is about "
    "log base m/2 of n/b: 4 levels for a billion records.",
    ["<strong>Order $m$:</strong> the root is a leaf or has 2 to $m$ children; every other interior node has $\\lceil m/2\\rceil$ to $m$ children; all leaves are at the same depth (records kept in the leaves, $b$ per block).",
     "<strong>Height:</strong> with $n$ records, levels $\\le 1+\\log_{\\lceil m/2\\rceil}(n/b)$; with $m$ in the hundreds, a few levels cover billions of records.",
     "<strong>Updates:</strong> an overfull node splits into two half-full nodes (as in 2-3 trees, which are $m=3$); B+ trees also chain the leaves for range scans."],
    "$$\\text{levels}\\ \\le\\ 1+\\log_{\\lceil m/2\\rceil}\\frac{n}{b},\\qquad \\text{cost}=\\text{number of block reads}$$",
    "<strong>The stacks' drawer cabinet.</strong> The closed stacks hold a billion records, and opening a drawer (a disk read) is slow. A "
    "cabinet whose drawers each hold up to 200 dividers needs only about 4 drawer openings to reach any record, instead of 30 card "
    "comparisons in a binary catalogue.",
    "Counting comparisons for B-trees: on disk the cost that matters is block reads, the number of levels. Inside a node the m keys "
    "are searched in memory. And the half-full rule does not apply to the root.",
    "DEFINITION",
    stmt("B-trees.",
         [ln("A B-tree of order $m$ is an $m$-ary search tree such that the root is a leaf or has between 2 and $m$ children,"),
          ln("every other interior node has between $\\lceil m/2\\rceil$ and $m$ children, and all leaves are at the same depth."),
          ln("A B-tree holding $n$ records in leaf blocks of $b$ records has at most $1+\\log_{\\lceil m/2\\rceil}(n/b)$ levels;"),
          ln("search, insert and delete each read $O(\\log_m n)$ blocks.", True)],
         "IISc DSA notes 5.4; CLRS 18.1–18.2"),
    "The closed stacks hold a billion records on disk, and every drawer opening is slow. How many openings does a well-built cabinet need?",
    ["<strong>$\\lceil m/2\\rceil$ = at least half full.</strong> Guarantees the branching factor that makes the tree short.",
     "<strong>$\\log_{\\lceil m/2\\rceil}(n/b)$ = levels.</strong> A large base makes the logarithm tiny.",
     "<strong>Block reads = the cost.</strong> One per level, the quantity a disk-based index minimises."])
story(c6, "B-TREE", "B-trees close the dictionary arc: the structure behind database and file-system indexes.",
      f=[(70805, "2-3 trees")], n=[(70901, "priority queues")])
