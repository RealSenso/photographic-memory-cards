"""DSA topic 05: trees (definitions, binary trees, traversals) and Huffman codes.
Library picture: the subject classification (a tree of subjects: Science → Mathematics → Algebra …); request slips that
carry section codes, shorter codes for busier sections (a prefix code = leaves of a binary tree)."""
from dsa_lib import *

SUBJECT = "DSA"
TP = 5

# ---------- 5.01 Tree definitions ----------
pos = {"lib": (120, 22), "sci": (64, 56), "art": (176, 56), "math": (36, 90), "phys": (92, 90), "lit": (176, 90),
       "alg": (20, 124), "geo": (56, 124)}
lab = {"lib": "Library", "sci": "Science", "art": "Arts", "math": "Maths", "phys": "Physics", "lit": "Literature",
       "alg": "Algebra", "geo": "Geometry"}
parts = []
for a, b in [("lib", "sci"), ("lib", "art"), ("sci", "math"), ("sci", "phys"), ("art", "lit"), ("math", "alg"), ("math", "geo")]:
    parts.append(L(*pos[a], *pos[b], 0.8))
for k, (x, y) in pos.items():
    w = len(lab[k]) * 3.6 + 8
    parts.append(R(f1(x - w / 2), y - 6, f1(w), 12, GREY if k == "lib" else "#ffffff", 0.8, 2) + N(x, y + 2.3, lab[k], 6))
parts += [N(224, 22, "depth 0", 6, "end"), N(224, 56, "depth 1", 6, "end"), N(224, 90, "depth 2", 6, "end"), N(224, 124, "depth 3", 6, "end"),
          N(104, 116, "height(Library) = 3", 6.2, "start"), N(104, 127, "8 nodes, 7 edges", 6.2, "start"), N(104, 138, "leaves: no children", 6.2, "start")]
c1 = card(TP, 1, "TREES", "Trees: Root, Subtrees, Depth and Height",
    parts,
    "The library's subject classification as a tree: Library is the root, Science and Arts its children, Algebra and Geometry are "
    "leaves at depth 3. The height of the root is the longest path down to a leaf, 3; 8 nodes are joined by 7 edges.",
    ["<strong>Recursive definition:</strong> a single node is a tree; a node $r$ with subtrees $T_1,\\dots,T_k$ (roots $r_1,\\dots,r_k$, the children of $r$) is a tree; the null tree is allowed.",
     "<strong>Measures:</strong> path length = number of edges; depth of a node = length of the path from the root; height of a node = longest path down to a leaf; height of the tree = height of the root.",
     "<strong>Counting:</strong> every node except the root has exactly one parent, so a tree with $n$ nodes has $n-1$ edges."],
    "$$\\text{depth}(v)=\\text{depth}(\\text{parent}(v))+1,\\qquad \\text{height}(v)=1+\\max_{c\\text{ child of }v}\\text{height}(c)$$",
    "<strong>The subject hierarchy.</strong> The catalogue sorts subjects as a tree: Library, then Science, then Mathematics, then Algebra. "
    "The depth of Algebra is how many clicks from the top it takes; the height of Science is how deep its deepest sub-subject goes. "
    "Every subject except the top one sits under exactly one parent.",
    "Mixing up depth and height: depth is measured from the root down to the node, height from the node down to its deepest leaf. "
    "A path of k nodes has length k − 1, so a single node has height 0 (some books use 1; say which).",
    "DEFINITION",
    stmt("Tree, path, depth, height.",
         [ln("A single node is a tree (its root). If $r$ is a node and $T_1,\\dots,T_k$ are trees with roots $r_1,\\dots,r_k$,"),
          ln("then $r$ with subtrees $T_1,\\dots,T_k$ is a tree, and $r_1,\\dots,r_k$ are the children of $r$.", True),
          ln("A path is a sequence $n_1,\\dots,n_k$ with $n_i$ the parent of $n_{i+1}$; its length is $k-1$."),
          ln("The depth of a node is the length of the path from the root to it; its height is the length of a longest path from it to a leaf."),
          ln("The height of a tree is the height of its root.")],
         "IISc DSA notes 4.1.1; CLRS B.5"),
    "In the subject hierarchy, how far is Algebra from the top, and how deep does Science go below itself?",
    ["<strong>depth(parent) + 1 = one level down.</strong> Depth counts edges from the root; the root has depth 0.",
     "<strong>1 + max over children = the deepest branch.</strong> Height looks downwards; a leaf has height 0.",
     "<strong>$n-1$ edges = one parent each.</strong> Every node but the root contributes exactly one edge."])
story(c1, "TREES", "Trees are the backbone of dictionaries and priority queues; this card fixes the words used for every tree that follows.",
      f=[(70202, "nodes linked by pointers")], n=[(70502, "binary trees"), (70503, "visiting every node once")])

# ---------- 5.02 Binary trees ----------
pos = {i: None for i in range(1, 11)}
coords = {1: (120, 20), 2: (72, 46), 3: (168, 46), 4: (48, 72), 5: (96, 72), 6: (144, 72), 7: (192, 72), 8: (36, 98), 9: (60, 98), 10: (84, 98)}
edges = [(i // 2, i) for i in range(2, 11)]
parts = [tree(coords, edges, r=7, sz=6.2, fill={i: GREY for i in range(1, 11)})]
parts += [N(120, 118, "complete: nodes 1 … n of the level numbering", 6.4),
          N(120, 128, "children of i: 2i and 2i + 1 · parent of i: ⌊i/2⌋", 6.4),
          N(120, 139, "height h: at most 2ʰ leaves and 2ʰ⁺¹ − 1 nodes", 6.4),
          N(216, 98, "depth 3: up to 8", 6, "end")]
c2 = card(TP, 2, "BINARY TREES", "Binary Trees: Level Numbering, Complete Trees and Node Counts",
    parts,
    "A complete binary tree with 10 nodes, numbered level by level from the left: node i has children 2i and 2i + 1, so it can be "
    "stored in an array. A binary tree of height h has at most 2ʰ leaves and 2ʰ⁺¹ − 1 nodes.",
    ["<strong>Binary tree:</strong> empty, or a root with a left and a right binary subtree (left and right are distinguished).",
     "<strong>Bounds:</strong> height $h$ allows at most $2^h$ leaves and $2^{h+1}-1$ nodes; reaching both makes it a full binary tree, so $n$ nodes need height $\\ge\\lceil\\log_2(n+1)\\rceil-1$.",
     "<strong>Complete:</strong> contains exactly the first $n$ nodes of the level numbering; stored in an array with children $2i,2i+1$. The number of binary trees on $n$ nodes is $C_n=\\frac1{n+1}\\binom{2n}n$."],
    "$$n\\le 2^{h+1}-1\\iff h\\ge\\log_2(n+1)-1,\\qquad \\text{children of } i:\\ 2i,\\ 2i+1$$",
    "<strong>A strict two-way split.</strong> If every subject is split into exactly two sub-subjects (left and right), a hierarchy "
    "$h$ levels deep holds at most $2^{h+1}-1$ subjects. Numbering subjects level by level lets the whole hierarchy live in one row of "
    "shelf slots: the two sub-subjects of slot $i$ are in slots $2i$ and $2i+1$.",
    "Treating a binary tree as an ordered tree with up to two children: a binary tree distinguishes a lone left child from a lone right "
    "child. And “complete” (filled level by level from the left) is not “full” (every level completely filled).",
    "PROPOSITION",
    stmt("Binary trees.",
         [ln("A binary tree is either empty or a root with two binary trees, the left and the right subtree."),
          ln("A binary tree of height $h$ has at most $2^h$ leaves and at most $2^{h+1}-1$ nodes; with exactly $2^{h+1}-1$ nodes it is full."),
          ln("Numbering nodes level by level, left to right, a tree with $n$ nodes is complete if it contains nodes $1,\\dots,n$;"),
          ln("then node $i$ has children $2i$, $2i+1$ and parent $\\lfloor i/2\\rfloor$.", True),
          ln("The number of binary trees with $n$ nodes is $C_n=\\frac1{n+1}\\binom{2n}{n}$.")],
         "IISc DSA notes 4.2; CLRS B.5.3"),
    "Every subject splits into exactly two sub-subjects. How many subjects fit in a hierarchy h levels deep, and how do you store it in one row?",
    ["<strong>$2^{h+1}-1$ = $1+2+4+\\dots+2^h$.</strong> Each level can at most double the level above.",
     "<strong>$h\\ge\\log_2(n+1)-1$ = the shortest possible tree.</strong> Why balanced trees aim for logarithmic height.",
     "<strong>$2i$, $2i+1$ = arithmetic instead of pointers.</strong> Complete trees need no child pointers; heaps use exactly this."])
story(c2, "BINARY TREES", "Binary trees carry search trees, heaps and codes; their height bound log₂ n is the target of every balanced tree.",
      f=[(70501, "tree vocabulary"), (70205, "the Catalan count again")], n=[(70601, "binary search trees"), (70901, "heaps stored by level numbering")])

# ---------- 5.03 Traversals ----------
coords = {"A": (120, 22), "B": (74, 50), "C": (166, 50), "D": (50, 78), "E": (98, 78), "F": (190, 78)}
parts = [tree(coords, [("A", "B"), ("A", "C"), ("B", "D"), ("B", "E"), ("C", "F")], r=7, sz=6.6),
         N(20, 104, "preorder (root first):  A B D E C F", 6.6, "start"),
         N(20, 116, "inorder (root between):  D B E A C F", 6.6, "start"),
         N(20, 128, "postorder (root last):  D E B F C A", 6.6, "start"),
         N(20, 140, "leaves D, E, F in the same order in all three", 6.2, "start")]
c3 = card(TP, 3, "TRAVERSAL", "Preorder, Inorder and Postorder Traversals",
    parts,
    "One tree of subjects listed three ways. Preorder writes a subject before its sub-subjects (A B D E C F), inorder between its left "
    "and right parts (D B E A C F), postorder after them (D E B F C A). The leaves D, E, F keep the same relative order in all three.",
    ["<strong>Definitions:</strong> preorder = root, then subtrees in preorder; inorder = left subtree, root, right subtree; postorder = subtrees, then root (for general trees: $T_1$, root, $T_2,\\dots,T_k$).",
     "<strong>Cost:</strong> each visits every node once and crosses each edge twice: $\\Theta(n)$ time, $O(h)$ stack space for the recursion.",
     "<strong>Reconstruction:</strong> preorder + inorder, or postorder + inorder, determine a binary tree uniquely; preorder + postorder do not."],
    "$$\\text{pre}(T)=r\\,\\text{pre}(T_L)\\,\\text{pre}(T_R),\\quad \\text{in}(T)=\\text{in}(T_L)\\,r\\,\\text{in}(T_R),\\quad \\text{post}(T)=\\text{post}(T_L)\\,\\text{post}(T_R)\\,r$$",
    "<strong>Three ways to print the subject guide.</strong> A table of contents lists each subject before its sub-subjects (preorder). "
    "A stocktake that must finish every sub-subject before signing off the subject works in postorder. For a search tree of call numbers, "
    "inorder prints the shelf order.",
    "Rebuilding a tree from preorder and postorder: if a node has one child, the two listings cannot tell whether it is left or right. "
    "You need the inorder sequence to split left from right.",
    "PROPOSITION",
    stmt("Tree traversals.",
         [ln("For a tree $T$ with root $r$ and subtrees $T_1,\\dots,T_k$ (empty tree: empty listing):"),
          ln("preorder$(T)=r$, preorder$(T_1),\\dots,$ preorder$(T_k)$; postorder$(T)=$ postorder$(T_1),\\dots,$ postorder$(T_k)$, $r$;", True),
          ln("inorder$(T)=$ inorder$(T_1)$, $r$, inorder$(T_2),\\dots,$ inorder$(T_k)$.", True),
          ln("The leaves appear in the same relative order in all three listings; each traversal takes $\\Theta(n)$ time."),
          ln("A binary tree is determined uniquely by its inorder together with its preorder or its postorder listing.")],
         "IISc DSA notes 4.1.2, 4.2; CLRS 12.1"),
    "You need a table of contents, a sign-off order for a stocktake, and the shelf order of a search tree. Which listing is which?",
    ["<strong>$r$ first = preorder.</strong> The root identifies itself before its parts; the first item is always the root.",
     "<strong>$r$ in the middle = inorder.</strong> Splits the listing into left and right parts, which is what reconstruction needs.",
     "<strong>$r$ last = postorder.</strong> Every part is finished before its parent: deleting a tree, evaluating an expression."])
story(c3, "TRAVERSAL", "Traversals turn a tree into a sequence; inorder of a search tree is the sorted order, which ties trees to sorting.",
      f=[(70501, "the trees being listed")], n=[(70601, "inorder of a BST is sorted"), (71101, "DFS is a preorder walk of a graph")])

# ---------- 5.04 Prefix codes ----------
coords = {"r": (120, 20), "0": (80, 46), "1": (160, 46), "00": (60, 72), "01": (100, 72), "10": (140, 72), "11": (180, 72),
          "000": (50, 98), "001": (70, 98)}
labels = {"r": "", "0": "", "1": "", "00": "", "01": "c", "10": "e", "11": "b", "000": "a", "001": "d"}
parts = [tree(coords, [("r", "0"), ("r", "1"), ("0", "00"), ("0", "01"), ("1", "10"), ("1", "11"), ("00", "000"), ("00", "001")],
              r=6.5, sz=6.4, labels=labels, fill={k: GREY for k in ("01", "10", "11", "000", "001")}),
         N(94, 30, "0", 5.8), N(146, 30, "1", 5.8), N(64, 57, "0", 5.8), N(96, 57, "1", 5.8),
         N(144, 57, "0", 5.8), N(176, 57, "1", 5.8), N(50, 84, "0", 5.8), N(70, 84, "1", 5.8),
         N(20, 118, "section a b c d e, share 0.12 0.40 0.15 0.08 0.25", 6.2, "start"),
         N(20, 128, "codes 000 11 01 001 10: average 2.2 bits", 6.2, "start"),
         N(20, 138, "a code is a leaf, so no code starts another", 6.2, "start")]
c4 = card(TP, 4, "PREFIX CODES", "Prefix Codes as Binary Trees: Average Code Length",
    parts,
    "Five sections a … e get codes as leaves of a binary tree: left edge 0, right edge 1. Because every code ends at a leaf, no code is "
    "the start of another, and a stream of bits splits into codes unambiguously. This code averages 2.2 bits per request.",
    ["<strong>Prefix property:</strong> no codeword is a prefix of another, so a bit string decodes by repeatedly stripping the unique codeword it starts with.",
     "<strong>Trees:</strong> prefix codes correspond to binary trees with the symbols at the leaves; the code of a symbol is the 0/1 path to its leaf, its length the depth $d_i$.",
     "<strong>Cost:</strong> the average length is $\\sum_i p_id_i$: code 1 (all 3 bits) costs 3, code 2 above costs $2.2$."],
    "$$L=\\sum_{i} p_i\\,d_i\\qquad(\\text{code 2: }0.12\\cdot3+0.40\\cdot2+0.15\\cdot2+0.08\\cdot3+0.25\\cdot2=2.2)$$",
    "<strong>Short codes on request slips.</strong> Requests are sent to the stacks as bit codes for sections a … e. Fiction (b, 40% of "
    "requests) deserves a shorter code than Rare Books (d, 8%). If no code begins another, the stack assistant can split a long stream of "
    "bits into requests without separators.",
    "Using a code where some codeword is a prefix of another (e.g. 0 and 01): decoding then needs look-ahead or becomes ambiguous. "
    "And the average length weights each depth by its probability; counting bits without the weights compares nothing.",
    "DEFINITION",
    stmt("Prefix codes.",
         [ln("A binary code for symbols $a_1,\\dots,a_n$ has the prefix property if no codeword is a prefix of another."),
          ln("Prefix codes correspond to binary trees whose leaves are labelled by the symbols: the codeword of $a_i$ is the path"),
          ln("from the root to its leaf (0 = left, 1 = right), of length equal to the leaf's depth $d_i$.", True),
          ln("If $a_i$ occurs with probability $p_i$, the average codeword length is $L=\\sum_i p_id_i$.")],
         "IISc DSA notes 4.3; CLRS 16.3"),
    "Requests for five sections are sent to the stacks as bits. How can a stream of bits be split into requests without separators?",
    ["<strong>$p_i$ = how often section $i$ is requested.</strong> The weights the code should exploit.",
     "<strong>$d_i$ = the depth of its leaf.</strong> The number of bits in its code.",
     "<strong>$\\sum p_id_i$ = expected bits per request.</strong> The quantity Huffman's algorithm minimises."])
story(c4, "PREFIX CODES", "Codes as trees: the cost of a code is a weighted depth, which Huffman minimises greedily.",
      f=[(70502, "binary trees")], n=[(70505, "Huffman's optimal code")])

# ---------- 5.05 Huffman ----------
coords = {"1.00": (120, 18), "b": (76, 44), "0.60": (164, 44), "e": (130, 70), "0.35": (198, 70), "c": (170, 96), "0.20": (220, 96),
          "d": (200, 122), "a": (230, 122)}
labels = {"1.00": "1", "b": "b", "0.60": ".60", "e": "e", "0.35": ".35", "c": "c", "0.20": ".20", "d": "d", "a": "a"}
parts = [tree(coords, [("1.00", "b"), ("1.00", "0.60"), ("0.60", "e"), ("0.60", "0.35"), ("0.35", "c"), ("0.35", "0.20"),
                       ("0.20", "d"), ("0.20", "a")], r=7, sz=6, labels=labels, fill={k: GREY for k in "bdeca"}),
         N(14, 66, "merge the two lightest:", 6.2, "start"),
         N(14, 77, "1. d .08 + a .12 → .20", 6.2, "start"), N(14, 87, "2. c .15 + .20 → .35", 6.2, "start"),
         N(14, 97, "3. e .25 + .35 → .60", 6.2, "start"), N(14, 107, "4. b .40 + .60 → 1", 6.2, "start"),
         N(14, 124, "b 1 bit, e 2, c 3, d and a 4:", 6.2, "start"), N(14, 134, "average 2.15 bits < 2.2", 6.2, "start")]
c5 = card(TP, 5, "GREEDY", "Huffman's Algorithm: Merge the Two Lightest Trees",
    parts,
    "Huffman's tree for the five sections: the two rarest (d and a) are merged first, then c with that pair, then e, then b. Busy b "
    "gets a 1-bit code, rare d and a get 4 bits; the average 2.15 bits beats the 2.2-bit code by hand.",
    ["<strong>Algorithm:</strong> start with $n$ one-node trees weighted $p_i$; repeat $n-1$ times: remove the two trees of least weight, join them under a new root of weight $w_1+w_2$.",
     "<strong>Greedy choice:</strong> some optimal tree has the two least likely symbols as sibling leaves at maximum depth; merging them reduces the problem to $n-1$ symbols.",
     "<strong>Optimal substructure and cost:</strong> $L(T)=L(T')+p_x+p_y$, so an optimal $T'$ gives an optimal $T$; with a heap the algorithm runs in $O(n\\log n)$."],
    "$$L(T)=L(T')+p_x+p_y\\qquad\\text{where } x,y \\text{ are the two least likely symbols merged into } z$$",
    "<strong>Assigning slip codes.</strong> Take the two least requested sections, give them a common parent; treat the pair as one section "
    "with their combined share and repeat. The rarest sections end up deepest. No other prefix code gives fewer bits per request on average.",
    "Merging the two most frequent symbols, or the two newest trees: always the two of least weight in the current forest (ties broken "
    "arbitrarily). Also, Huffman is optimal among prefix codes for known, independent symbol probabilities, not for every compression task.",
    "THEOREM",
    stmt("Huffman's algorithm.",
         [ln("Given symbols with probabilities $p_1,\\dots,p_n$, start with a forest of $n$ one-node trees of weight $p_i$."),
          ln("While more than one tree remains, replace the two trees of least weight by one tree whose root has them"),
          ln("as children and weight equal to the sum of their weights.", True),
          ln("The final tree gives a prefix code of minimum average length $\\sum_ip_id_i$."),
          ln("With a priority queue the algorithm takes $O(n\\log n)$ time.")],
         "IISc DSA notes 4.3, 4.3.2; CLRS 16.3 (Lemmas 16.2, 16.3)"),
    "Rare Books (8%) and Maps (12%) are the least requested sections. What does Huffman do with them first, and why is that safe?",
    ["<strong>$p_x,p_y$ = the two lightest.</strong> They can be swapped into the two deepest sibling leaves without increasing the cost.",
     "<strong>$T'$ = the smaller problem.</strong> $x$ and $y$ replaced by one symbol $z$ of probability $p_x+p_y$.",
     "<strong>$L(T)=L(T')+p_x+p_y$ = one extra bit for $x$ and $y$.</strong> The cost difference is fixed, so optimising $T'$ optimises $T$."])
story(c5, "HUFFMAN", "The course's first greedy algorithm with a proof: an exchange argument plus optimal substructure.",
      f=[(70504, "the cost being minimised")], n=[(70901, "the priority queue that finds the two lightest"), (71204, "the next greedy proof: MSTs")])
