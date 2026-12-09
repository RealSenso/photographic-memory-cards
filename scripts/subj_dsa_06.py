"""DSA topic 06: binary search trees (property, search/insert, delete, average-case analysis, worst case).
Library picture: the card catalogue as a decision tree of call numbers: at each card, 'smaller call numbers to the left
drawer, larger to the right'."""
from dsa_lib import *

SUBJECT = "DSA"
TP = 6

# ---------- 6.01 BST property ----------
svg_, pos = bst([50, 30, 70, 20, 40, 60, 80], x0=120, y0=22, dx=56, dy=28, r=8, sz=6.6,
                fill={50: GREY})
parts = [svg_,
         R(22, 36, 84, 52, "none", 0.6, 4), N(64, 100, "left: all < 50", 6.4),
         R(134, 36, 84, 52, "none", 0.6, 4), N(176, 100, "right: all > 50", 6.4),
         N(120, 124, "inorder: 20 30 40 50 60 70 80", 6.6),
         N(120, 136, "the shelf order, read straight off the tree", 6.2)]
c1 = card(TP, 1, "BST", "The Binary Search Tree Property: Inorder Is Sorted",
    parts,
    "A catalogue of call numbers as a binary search tree: everything in the left subtree of 50 is smaller, everything in the right "
    "subtree larger, and the same holds at every node. Reading the tree in inorder gives the shelf order 20 … 80.",
    ["<strong>Property:</strong> for every node $x$, keys in the left subtree are $<\\text{key}(x)$ and keys in the right subtree are $>\\text{key}(x)$ (distinct keys).",
     "<strong>Consequence:</strong> an inorder traversal lists the keys in increasing order, in $\\Theta(n)$ time.",
     "<strong>Operations:</strong> Search, Insert, Delete, Min, Max, Successor and Predecessor all take $O(h)$, with $h$ the height."],
    "$$y\\in\\text{left}(x)\\Rightarrow \\text{key}(y)<\\text{key}(x),\\qquad y\\in\\text{right}(x)\\Rightarrow \\text{key}(y)>\\text{key}(x)$$",
    "<strong>The catalogue that halves.</strong> At each index card the catalogue says: smaller call numbers in the left drawer, larger "
    "in the right. Following the drawers finds any book; walking the whole cabinet left part, card, right part lists the shelf order.",
    "Checking only the children: 50 with left child 30 whose right child is 60 satisfies every parent–child test but breaks the property, "
    "because 60 sits in the left subtree of 50. The condition is on whole subtrees.",
    "DEFINITION",
    stmt("Binary search tree.",
         [ln("A binary search tree is a binary tree in which every node $x$ holds a key such that"),
          ln("every key in the left subtree of $x$ is less than key$(x)$ and every key in the right subtree is greater.", True),
          ln("The inorder listing of a binary search tree is the sorted order of its keys."),
          ln("Search, Insert, Delete, Min, Max, Successor and Predecessor run in $O(h)$ time on a tree of height $h$.")],
         "IISc DSA notes 4.4; CLRS 12.1–12.3"),
    "Every index card sends smaller call numbers left and larger ones right. How do you print the shelf order from the cabinet?",
    ["<strong>$y\\in\\text{left}(x)$ = the whole left subtree.</strong> Not just the left child; that is what makes search work.",
     "<strong>Inorder = sorted.</strong> Left subtree (all smaller), then $x$, then the right subtree (all larger), recursively.",
     "<strong>$O(h)$ = one root-to-leaf path.</strong> Every operation walks down one path, so the height is everything."])
story(c1, "BST", "The ordered dictionary: one comparison per level, so the cost of everything is the height of the tree.",
      f=[(70301, "the dictionary ADT"), (70503, "inorder traversal")], n=[(70602, "searching and inserting"), (70604, "how tall a random BST is")])

# ---------- 6.02 Search and insert ----------
svg_, pos = bst([50, 30, 70, 20, 40, 60, 80, 45], x0=120, y0=20, dx=56, dy=26, r=8, sz=6.4,
                fill={50: GREY, 30: GREY, 40: GREY, 45: DARK})
x50, y50 = pos[50]; x30, y30 = pos[30]; x40, y40 = pos[40]; x45, y45 = pos[45]
parts = [svg_,
         N(86, 26, "45 < 50", 6, "end"), N(54, 52, "45 > 30", 6, "end"), N(84, 100, "45 > 40", 6, "end"),
         N(116, 101, "new leaf 45", 6.2, "start"),
         N(120, 124, "search: compare, go left or right, O(h)", 6.4),
         N(120, 136, "insert: search, attach at the null link", 6.4)]
c2 = card(TP, 2, "BST SEARCH", "Search and Insert in a BST: One Root-to-Leaf Path",
    parts,
    "Inserting call number 45: compare with 50 (go left), 30 (go right), 40 (go right); the right link of 40 is empty, so 45 becomes "
    "a new leaf there. A search for 45 follows the same path; a search for 47 would end at the same empty link, unsuccessfully.",
    ["<strong>Search$(k)$:</strong> start at the root; if $k=$ key stop; if $k<$ key go left, else go right; reaching a null link means $k$ is absent.",
     "<strong>Insert$(k)$:</strong> search for $k$; the null link where the search fails is where the new leaf goes, so the tree shape depends on the insertion order.",
     "<strong>Min / successor:</strong> min = follow left links; the successor of $x$ is the min of its right subtree, or else the nearest ancestor whose left subtree holds $x$."],
    "$$T_{\\text{search}}=T_{\\text{insert}}=O(\\text{depth of the path})=O(h)$$",
    "<strong>Filing a new index card.</strong> A new book with call number 45 arrives. The cataloguer walks the cabinet as if searching "
    "for it: left at 50, right at 30, right at 40. Where the walk finds an empty slot, the new card goes.",
    "Inserting a new key in the middle of the tree: insertion always creates a new leaf at the null link where the search failed. "
    "The order of insertion decides the shape: inserting sorted keys builds a path.",
    "ALGORITHM",
    stmt("Search and insert.",
         [ln("Search$(k)$: start at the root $x$. If $x$ is null, $k$ is absent; if $k=$ key$(x)$, found;"),
          ln("if $k<$ key$(x)$ continue in the left subtree, otherwise in the right subtree.", True),
          ln("Insert$(k)$: search for $k$; if it is absent, place a new leaf holding $k$ at the null link where the search ended."),
          ln("Both take $O(h)$ time, where $h$ is the height of the tree.")],
         "IISc DSA notes 4.4.1; CLRS 12.2, 12.3"),
    "A new book with call number 45 arrives. Where in the cabinet does its index card go?",
    ["<strong>One comparison per level.</strong> Each step moves one level down, so the number of steps is at most $h+1$.",
     "<strong>Null link = the only free place.</strong> The failed search position is exactly where the key belongs in sorted order.",
     "<strong>$O(h)$ not $O(\\log n)$.</strong> Logarithmic only if the tree stays balanced."])
story(c2, "BST SEARCH", "Search and insert walk one path, so their cost is the depth reached.",
      f=[(70601, "the BST property")], n=[(70603, "deleting a node"), (70605, "what sorted input does to the height")])

# ---------- 6.03 Delete ----------
svg_, pos = bst([50, 30, 70, 20, 40, 60, 80, 65], x0=70, y0=22, dx=34, dy=24, r=7, sz=6, fill={50: DARK, 60: GREY})
svg2, pos2 = bst([60, 30, 70, 20, 40, 65, 80], x0=184, y0=22, dx=30, dy=24, r=7, sz=6, fill={60: GREY})
parts = [svg_, svg2, arrow(122, 50, 140, 50, 0.9),
         N(70, 106, "delete 50: two children", 6.2), N(70, 116, "successor 60 = min of right", 6.2),
         N(184, 106, "60 copied up,", 6.2), N(184, 116, "65 takes 60's place", 6.2),
         N(120, 134, "leaf: remove · one child: splice · two: successor", 6.2)]
c3 = card(TP, 3, "BST DELETE", "Deletion in a BST: Leaf, One Child, Two Children",
    parts,
    "Deleting call number 50, which has two children: its inorder successor 60 (the smallest key in the right subtree) replaces it, "
    "and 60's own right child 65 moves up into 60's old place. The successor never has a left child, so removing it is easy.",
    ["<strong>Leaf:</strong> remove it. <strong>One child:</strong> splice the node out by linking its parent to its only child.",
     "<strong>Two children:</strong> replace key$(x)$ by the key of its inorder successor (min of the right subtree) or predecessor (max of the left), then delete that node, which has at most one child.",
     "<strong>Cost:</strong> finding $x$ and its successor is one downward path: $O(h)$. Inorder order is preserved in every case."],
    "$$\\text{succ}(x)=\\min(\\text{right}(x))\\ \\text{ has no left child}\\ \\Rightarrow\\ \\text{removing it is case 1 or 2}$$",
    "<strong>Withdrawing a book whose card has two drawers below it.</strong> You cannot just pull the card: both drawers would lose "
    "their parent. Instead, take the next call number in shelf order (the leftmost card of the right drawer), move it into the empty "
    "spot, and close up the gap it leaves.",
    "Replacing a two-child node by an arbitrary child or by the right child: the replacement must be the inorder successor or "
    "predecessor, or keys on one side end up in the wrong subtree.",
    "ALGORITHM",
    stmt("Deletion.",
         [ln("To delete the node $x$ holding key $k$ from a binary search tree:"),
          ln("if $x$ is a leaf, remove it; if $x$ has one child, make that child take the place of $x$;", True),
          ln("if $x$ has two children, let $y$ be the node with the smallest key in the right subtree of $x$ (its inorder successor);", True),
          ln("copy key$(y)$ into $x$ and delete $y$, which has no left child.", True),
          ln("Deletion takes $O(h)$ time.")],
         "IISc DSA notes 4.4.1; CLRS 12.3"),
    "A withdrawn book's index card has both a left and a right drawer under it. What fills the gap?",
    ["<strong>succ$(x)$ = next in shelf order.</strong> Larger than everything on the left, smaller than the rest of the right.",
     "<strong>No left child.</strong> If it had one, that child would be smaller and still in the right subtree, so it would be the min.",
     "<strong>$O(h)$.</strong> One path down to $x$, one path down to its successor."])
story(c3, "BST DELETE", "Deletion is the operation that rebalancing schemes must repair afterwards.",
      f=[(70602, "search and insert")], n=[(70604, "average cost of a random BST"), (70801, "AVL trees")])

# ---------- 6.04 Average path length ----------
parts = [axes(24, 120, 226, 16),
         curve(lambda t: math.log2(t), 1, 64, 24, 120, 3.05, 14, n=80, w=1),
         curve(lambda t: 1.386 * math.log2(t), 1, 64, 24, 120, 3.05, 14, n=80, w=1, d="3 2"),
         N(226, 130, "n keys", 6.2, "end"), N(30, 18, "comparisons", 6.2, "start"),
         N(104, 92, "dashed: random BST, 2 ln n ≈ 1.39 log₂ n", 6, "start"),
         N(104, 103, "solid: perfect tree, log₂ n", 6, "start"),
         N(120, 140, "random order: only 39% worse than the best tree", 6.2)]
c4 = card(TP, 4, "AVERAGE CASE", "Average Path Length of a Random BST: about 1.39 log₂ n",
    parts,
    "Inserting n call numbers in random order builds a tree whose average search path is about 2 ln n ≈ 1.39 log₂ n comparisons "
    "(dashed), only about 39% above a perfectly balanced tree (solid). Bad shapes need bad orders, which random arrivals rarely give.",
    ["<strong>Model:</strong> all $n!$ insertion orders equally likely; $P(n)$ = average path length (root to a node) over all nodes and orders.",
     "<strong>Recurrence:</strong> the first key is the $i$-th smallest with probability $1/n$; then $P(n)=1+\\frac1{n^2}\\sum_{i=1}^n\\big[(i-1)P(i-1)+(n-i)P(n-i)\\big]$.",
     "<strong>Solution:</strong> $P(n)\\le 1+4\\ln n$ by induction, and more precisely $P(n)\\approx 2\\ln n\\approx 1.39\\log_2 n$: $O(\\log n)$ on average."],
    "$$P(n)=1+\\frac{2}{n^2}\\sum_{i=0}^{n-1} i\\,P(i)\\ \\Rightarrow\\ P(n)\\approx 2\\ln n\\approx 1.39\\log_2 n$$",
    "<strong>Books arriving in random order.</strong> If new acquisitions arrive in no particular order of call number, the catalogue tree "
    "grows bushy on its own: a typical lookup takes about $1.39\\log_2 n$ card comparisons, against $\\log_2 n$ for a perfectly balanced "
    "cabinet.",
    "Concluding that a BST is O(log n) in the worst case: the 1.39 log₂ n is an average over random insertion orders. Sorted or nearly "
    "sorted arrivals, which are common in practice, give height n − 1.",
    "THEOREM",
    stmt("Average-case BST.",
         [ln("Suppose $n$ distinct keys are inserted into an empty binary search tree in a uniformly random order."),
          ln("Let $P(n)$ be the expected average path length from the root to a node. Then"),
          ln("$P(n)=1+\\frac{2}{n^2}\\sum_{i=0}^{n-1}iP(i)$ and $P(n)\\le 1+4\\log n$;", True),
          ln("more precisely $P(n)\\approx 2\\ln n\\approx 1.39\\log_2 n$, so a search costs $O(\\log n)$ on average.")],
         "IISc DSA notes 4.4.2; CLRS 12.4"),
    "New books arrive with call numbers in random order and are filed into the catalogue tree. How many comparisons does a typical lookup take?",
    ["<strong>$1/n$ = the root is equally likely to be any rank.</strong> It splits the keys into $i-1$ smaller and $n-i$ larger.",
     "<strong>$\\frac{2}{n^2}\\sum iP(i)$ = the two subtrees, each a random BST.</strong> The same recurrence as quicksort's comparisons.",
     "<strong>$2\\ln n\\approx 1.39\\log_2 n$ = the price of not balancing.</strong> About 39% over the optimum, on average only."])
story(c4, "AVERAGE CASE", "Random insertion keeps BSTs logarithmic on average; the same recurrence will reappear as quicksort's average case.",
      f=[(70601, "the BST"), (70104, "average-case analysis")], n=[(70605, "the worst case"), (71403, "quicksort's identical recurrence")])

# ---------- 6.05 Worst case ----------
pts = [(30, 18), (58, 38), (86, 58), (114, 78), (142, 98)]
parts = []
for i, (a, b) in enumerate(zip(pts, pts[1:])):
    parts.append(edge(*a, *b, 7, 7))
for (x, y), k in zip(pts, [10, 20, 30, 40, 50]):
    parts.append(node(x, y, str(k), 7, GREY, 6.4))
parts += [N(164, 30, "insert 10 20 30 40 50", 6.2, "start"), N(164, 41, "in sorted order:", 6.2, "start"),
          N(164, 52, "every key goes right", 6.2, "start"),
          N(150, 118, "height n − 1: a linked list", 6.4), N(150, 130, "search O(n), not O(log n)", 6.4),
          N(150, 141, "fix: keep the tree balanced", 6.4)]
c5 = card(TP, 5, "WORST CASE", "The Skewed BST: Height n − 1 on Sorted Input",
    parts,
    "Call numbers 10, 20, 30, 40, 50 filed in increasing order: each new key is larger than everything so far and goes right. The tree "
    "is a path of height n − 1 and searching it is a linear scan. Balanced trees exist to rule this out.",
    ["<strong>Height range:</strong> $\\lfloor\\log_2 n\\rfloor\\le h\\le n-1$; the upper end is reached by sorted (or reverse-sorted) insertion.",
     "<strong>Cost:</strong> on the skewed tree, Search, Insert and Delete take $\\Theta(n)$, and building it by $n$ inserts takes $\\Theta(n^2)$.",
     "<strong>Remedy:</strong> restructure on update to keep $h=O(\\log n)$ (AVL, red-black, 2-3, B-trees) or amortize it away (splay trees)."],
    "$$\\lfloor\\log_2 n\\rfloor\\ \\le\\ h\\ \\le\\ n-1,\\qquad \\sum_{i=1}^{n}(i-1)=\\frac{n(n-1)}{2}=\\Theta(n^2)\\ \\text{to build}$$",
    "<strong>A donation of a whole series.</strong> A collector donates volumes 1 to 500 of a journal, already in call-number order. Filed "
    "one by one into an unbalanced catalogue tree, each goes to the right of the last: the cabinet becomes one long chain and "
    "finding volume 499 means opening 499 cards.",
    "Assuming BST operations are always O(log n): that needs a balanced tree. A plain BST fed sorted data degenerates into a list. "
    "Its average-case O(log n) assumes random insertion order.",
    "PROPOSITION",
    stmt("Height of a binary search tree.",
         [ln("A binary search tree with $n$ nodes has height between $\\lfloor\\log_2 n\\rfloor$ and $n-1$."),
          ln("Inserting $n$ keys in increasing (or decreasing) order gives height $n-1$: every node has at most one child."),
          ln("Then each operation takes $\\Theta(n)$ time in the worst case, and building the tree takes $\\Theta(n^2)$.")],
         "IISc DSA notes 4.4.2; CLRS 12.4"),
    "A collector donates volumes 1 to 500 of a journal in order, and they are filed one by one into the catalogue tree. What does it look like?",
    ["<strong>$\\lfloor\\log_2 n\\rfloor$ = the best shape.</strong> A complete binary tree.",
     "<strong>$n-1$ = the worst shape.</strong> A path: every node has one child.",
     "<strong>$\\Theta(n^2)$ = building it.</strong> The $i$-th insert walks past the $i-1$ earlier keys."])
story(c5, "WORST CASE", "Sorted input ruins plain BSTs; the next cards keep trees short by amortizing (splay) or by rebalancing (AVL, red-black, B-trees).",
      f=[(70602, "insertion")], n=[(70701, "splay trees"), (70801, "AVL trees")])
