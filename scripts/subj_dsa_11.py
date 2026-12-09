"""DSA topic 11: graph search in digraphs: depth-first search and arc classification, the acyclicity test, breadth-first
search, topological sort, strong components (Kosaraju). Library picture: the courier exploring the one-way van routes
(DFS: follow a new route as far as it goes, back up with the returns-cart stack; BFS: branches in order of hops, a queue)."""
from dsa_lib import *

SUBJECT = "DSA"
TP = 11

# ---------- 11.01 DFS and arc classification ----------
A, B, Cc, D = (70, 22), (40, 64), (40, 110), (130, 64)
parts = [node(*A, "A", 8, GREY, 6.4), node(*B, "B", 8, GREY, 6.4), node(*Cc, "C", 8, GREY, 6.4), node(*D, "D", 8, GREY, 6.4),
         edge(*A, *B, 8, 8, 1.15, ar=True), edge(*B, *Cc, 8, 8, 1.15, ar=True), edge(*A, *D, 8, 8, 1.15, ar=True),
         P("M 32 106 Q 4 64 62 26", "none", 0.8, "3 2", ar=True), N(21, 88, "back", 5.8, "start"),
         P("M 76 30 Q 82 92 48 108", "none", 0.8, "1.5 1.5", ar=True), N(82, 76, "forward", 6, "start"),
         edge(*D, *Cc, 8, 8, 0.8, d="5 2", ar=True), N(102, 96, "cross", 6, "start"),
         N(82, 14, "1", 5.6, "start"), N(26, 58, "2", 5.6, "end"), N(26, 116, "3", 5.6, "end"), N(142, 58, "4", 5.6, "start"),
         N(160, 22, "dfnumber order:", 6, "start"), N(160, 32, "A 1, B 2, C 3, D 4", 6, "start"),
         N(160, 50, "thick: tree arcs", 6, "start"),
         N(14, 132, "each vertex visited once, each arc examined once: O(n + e)", 6.2, "start")]
c1 = card(TP, 1, "DFS", "Depth-First Search and the Four Kinds of Arcs",
    parts,
    "A depth-first search from A follows a new route as far as it goes (A → B → C), then backs up and tries A → D. Arcs to an "
    "unvisited branch become tree arcs; the rest are back arcs (to an ancestor), forward arcs (to a descendant) or cross arcs "
    "(to a branch finished earlier, with a smaller dfnumber).",
    ["<strong>DFS$(v)$:</strong> mark $v$ visited, give it the next dfnumber; for each arc $v\\to w$, if $w$ is unvisited call DFS$(w)$. Restart from any unvisited vertex until all are visited.",
     "<strong>Arc types:</strong> tree arcs form the depth-first spanning forest; back arcs go to an ancestor, forward arcs to a proper descendant (non-tree), cross arcs to a vertex in a finished subtree, always right to left (to a smaller dfnumber).",
     "<strong>Cost:</strong> with adjacency lists every vertex is visited once and every arc examined once: $O(n+e)$."],
    "$$T_{\\text{DFS}}=O(n+e);\\qquad v\\to w\\ \\text{cross}\\ \\Rightarrow\\ \\text{dfnumber}(w)<\\text{dfnumber}(v)$$",
    "<strong>The courier's exploration.</strong> A new courier learns the van network by always taking an untried route out of the "
    "current branch, and walking back only when none is left, keeping the way back on a stack. Routes that lead to a branch already "
    "seen are classified by where that branch sits in the courier's trail.",
    "Calling a non-tree arc to an already visited vertex a back arc by default: it is back only if the target is an ancestor still on "
    "the recursion stack. Arcs into finished vertices are forward (descendant) or cross (elsewhere).",
    "ALGORITHM",
    stmt("Depth-first search.",
         [ln("DFS$(v)$: mark $v$ visited and assign its dfnumber; for each $w$ on the adjacency list of $v$, if $w$ is unvisited, call DFS$(w)$."),
          ln("Calling DFS from each unvisited vertex in turn visits every vertex once and builds a depth-first spanning forest."),
          ln("Every arc is a tree arc, a back arc (to an ancestor), a forward arc (to a descendant) or a cross arc (between subtrees,"),
          ln("to a vertex of smaller dfnumber). With adjacency lists DFS takes $O(n+e)$ time.", True)],
         "IISc DSA notes 7.6; CLRS 22.3"),
    "A new courier explores the one-way routes by always taking an untried road. How do the routes to already-seen branches sort themselves out?",
    ["<strong>$O(n+e)$ = one visit per vertex, one look per arc.</strong> Adjacency lists make it linear.",
     "<strong>dfnumber = visiting order.</strong> Tells ancestors, descendants and earlier subtrees apart.",
     "<strong>Cross arcs point to smaller dfnumbers.</strong> Right-to-left in the drawn forest."])
story(c1, "DFS", "DFS is the engine of this topic: cycles, topological order and strong components all read off its arcs.",
      f=[(70203, "the stack behind recursion"), (70503, "preorder numbering"), (71007, "reachability")],
      n=[(71102, "cycle test: back arcs"), (71103, "breadth-first search")])

# ---------- 11.02 Acyclicity ----------
parts = [node(40, 24, "1", 8, GREY, 6.4), node(40, 64, "2", 8, GREY, 6.4), node(40, 104, "3", 8, GREY, 6.4),
         edge(40, 24, 40, 64, 8, 8, 1.15, ar=True), edge(40, 64, 40, 104, 8, 8, 1.15, ar=True),
         P("M 50 100 Q 84 64 50 28", "none", 0.9, "3 2", ar=True), N(76, 64, "back arc", 6, "start"),
         N(40, 128, "cycle 1 → 2 → 3 → 1", 6),
         L(122, 14, 122, 130, 0.5),
         node(160, 24, "1", 8, GREY, 6.4), node(160, 64, "2", 8, GREY, 6.4), node(210, 64, "3", 8, GREY, 6.4),
         edge(160, 24, 160, 64, 8, 8, 1.15, ar=True), edge(160, 24, 210, 64, 8, 8, 0.8, d="1.5 1.5", ar=True),
         edge(160, 64, 210, 64, 8, 8, 1.15, ar=True), N(202, 38, "forward", 6, "start"),
         N(185, 128, "no back arc: acyclic", 6)]
c2 = card(TP, 2, "DAG TEST", "A Digraph Is Acyclic Iff DFS Finds No Back Arc",
    parts,
    "Left: the back arc 3 → 1 closes the cycle 1 → 2 → 3 → 1. Right: the extra arc 1 → 3 is a forward arc, and a graph with only "
    "tree, forward and cross arcs has no cycle. So one depth-first search decides whether a route network loops, in O(n + e).",
    ["<strong>Back arc ⇒ cycle:</strong> a back arc $v\\to w$ goes to an ancestor $w$, and the tree path $w\\leadsto v$ plus the arc is a cycle.",
     "<strong>Cycle ⇒ back arc:</strong> on a cycle let $w$ be the vertex with the smallest dfnumber; every other cycle vertex becomes its descendant, so the cycle arc entering $w$ is a back arc.",
     "<strong>Test:</strong> run DFS and report a cycle on any arc to a vertex still on the recursion stack: $O(n+e)$."],
    "$$G\\ \\text{acyclic}\\iff \\text{a depth-first search of } G \\text{ has no back arcs}$$",
    "<strong>Do the van routes loop?</strong> If the courier ever finds a route leading back to a branch still on the current trail, "
    "the van could circle forever along it. If no such route turns up during the whole exploration, the network has no loops.",
    "Treating forward or cross arcs as evidence of a cycle: only back arcs close cycles. A cross arc into a finished subtree never "
    "returns to the current path.",
    "THEOREM",
    stmt("Test for acyclicity.",
         [ln("A directed graph $G$ is cyclic if and only if a depth-first search of $G$ finds a back arc."),
          ln("Hence acyclicity can be tested in $O(n+e)$ time.")],
         "IISc DSA notes 7.7; CLRS 22.4 (Lemma 22.11)"),
    "The courier finds a route back to a branch on the current trail. What does that prove about the network?",
    ["<strong>$\\Leftarrow$: back arc + tree path = cycle.</strong> The ancestor reaches the descendant by tree arcs.",
     "<strong>$\\Rightarrow$: first-visited cycle vertex.</strong> The rest of the cycle is explored inside its subtree.",
     "<strong>$O(n+e)$ = one DFS.</strong> No extra cost beyond the search."])
story(c2, "DAG TEST", "Acyclic digraphs are where topological sort and the DAG recurrence of Topic 10 work.",
      f=[(71101, "arc classification")], n=[(71104, "topological sort")])

# ---------- 11.03 BFS ----------
pos = {"s": (24, 64), "a": (76, 30), "b": (76, 98), "c": (130, 30), "d": (130, 98), "e": (184, 64)}
lvl = {"s": 0, "a": 1, "b": 1, "c": 2, "d": 2, "e": 3}
arcs = [("s", "a"), ("s", "b"), ("a", "c"), ("b", "d"), ("a", "d"), ("c", "e"), ("d", "e")]
tree_arcs = {("s", "a"), ("s", "b"), ("a", "c"), ("a", "d"), ("c", "e")}
parts = [E(24, 64, 12, 52, 0, "none", 0.5, "2 2"), E(76, 64, 12, 52, 0, "none", 0.5, "2 2"),
         E(130, 64, 12, 52, 0, "none", 0.5, "2 2"), E(184, 64, 12, 52, 0, "none", 0.5, "2 2")]
for a, b in arcs:
    parts.append(edge(*pos[a], *pos[b], 7, 7, 1.15 if (a, b) in tree_arcs else 0.7, d=None if (a, b) in tree_arcs else "3 2", ar=True))
for k, (x, y) in pos.items():
    parts.append(node(x, y, k, 7, GREY, 6.2))
parts += [N(24, 128, "0 hops", 6), N(76, 128, "1", 6), N(130, 128, "2", 6), N(184, 128, "3", 6),
          N(120, 141, "queue: s | a b | c d | e  ·  O(n + e)", 6.2)]
c3 = card(TP, 3, "BFS", "Breadth-First Search: Visit by Distance, Using a Queue",
    parts,
    "Breadth-first search from s visits branches in rings: first those one route away (a, b), then two (c, d), then three (e). A "
    "queue holds the frontier. The tree arcs (thick) give each branch a route with the fewest hops from s.",
    ["<strong>BFS$(s)$:</strong> mark $s$, enqueue it; repeatedly dequeue $v$ and, for each arc $v\\to w$ with $w$ unmarked, mark $w$, record $v$ as its parent and enqueue $w$.",
     "<strong>Order:</strong> vertices leave the queue in non-decreasing distance (number of arcs) from $s$, so tree paths are shortest in hops: shortest paths for unit weights.",
     "<strong>Cost:</strong> each vertex enters the queue once and each arc is examined once: $O(n+e)$ with adjacency lists."],
    "$$\\text{dist}(w)=\\text{dist}(v)+1\\ \\text{ for each tree arc } v\\to w,\\qquad T_{\\text{BFS}}=O(n+e)$$",
    "<strong>Fewest van hops.</strong> To find how many route changes each branch is from the central one, call the direct neighbours "
    "first, then their unvisited neighbours, and so on: a checkout line of branches to visit, served first come, first served.",
    "Using BFS for weighted shortest paths: BFS minimises the number of arcs, not their total cost. With weights use Dijkstra (non-negative) "
    "or Bellman-Ford.",
    "ALGORITHM",
    stmt("Breadth-first search.",
         [ln("BFS$(s)$: mark $s$ and insert it into an empty queue $Q$. While $Q$ is non-empty, remove the front vertex $v$;"),
          ln("for each arc $v\\to w$ with $w$ unmarked, mark $w$, make $v\\to w$ a tree arc and insert $w$ into $Q$.", True),
          ln("Vertices are removed in non-decreasing order of their distance (number of arcs) from $s$,"),
          ln("the tree path to each vertex has the fewest arcs, and BFS takes $O(n+e)$ time.", True)],
         "IISc DSA notes 7.6.3; CLRS 22.2"),
    "How many route changes is each branch from the central one? Which order of visiting answers that directly?",
    ["<strong>Queue = FIFO frontier.</strong> Vertices at distance $d$ all leave before any at $d+1$.",
     "<strong>dist$(v)+1$ = one more hop.</strong> Tree arcs only step one ring outward.",
     "<strong>$O(n+e)$ = linear.</strong> Same as DFS; only the order differs (queue vs stack)."])
story(c3, "BFS", "BFS is DFS with a queue instead of a stack; it gives shortest paths when every arc costs 1.",
      f=[(70204, "the queue"), (71101, "DFS")], n=[(71104, "topological sort")])

# ---------- 11.04 Topological sort ----------
names = ["C1", "C2", "C3", "C4", "C5"]
pos = {"C1": (30, 30), "C2": (30, 90), "C3": (100, 60), "C4": (170, 30), "C5": (170, 90)}
arcs = [("C1", "C3"), ("C2", "C3"), ("C3", "C4"), ("C3", "C5"), ("C4", "C5")]
parts = []
for a, b in arcs:
    parts.append(edge(*pos[a], *pos[b], 9, 9, 0.9, ar=True))
for k, (x, y) in pos.items():
    parts.append(node(x, y, k, 9, GREY, 6))
parts += [N(48, 18, "post 4", 5.6, "start"), N(48, 104, "post 5", 5.6, "start"), N(100, 80, "post 3", 5.6),
          N(188, 22, "post 2", 5.6, "start"), N(188, 104, "post 1", 5.6, "start"),
          N(120, 124, "reverse postorder: C2 C1 C3 C4 C5", 6.4),
          N(120, 136, "every arc goes left to right", 6.2)]
c4 = card(TP, 4, "TOPOSORT", "Topological Sort: Reverse DFS Finishing Order",
    parts,
    "Courses C1 … C5 with prerequisite arcs. A DFS records each vertex when it finishes (postorder). Listing the vertices in reverse "
    "postorder puts every course after all its prerequisites: starting at C1, then C2, it gives C2, C1, C3, C4, C5.",
    ["<strong>Topological order:</strong> a linear order of the vertices of a DAG such that every arc $v\\to w$ has $v$ before $w$; it exists iff the graph is acyclic.",
     "<strong>Algorithm:</strong> run DFS and print (or push) each vertex when its call finishes; the reverse of this postorder is a topological order.",
     "<strong>Why:</strong> in a DAG there are no back arcs, and for tree, forward and cross arcs $v\\to w$ the call for $w$ finishes before the call for $v$. Cost $O(n+e)$."],
    "$$v\\to w\\in E\\ \\Longrightarrow\\ \\text{finish}(w)<\\text{finish}(v)\\quad(\\text{no back arcs})$$",
    "<strong>The reading list with prerequisites.</strong> A study guide at the library lists books that must be read before others. "
    "Exploring “what does this lead to?” in depth and writing each book down only when everything it leads to is done, then reading "
    "the list backwards, gives a valid reading order.",
    "Using preorder (dfnumber) instead of finishing order: a vertex can be discovered before one of its predecessors (via a different "
    "start), so preorder can violate arcs. Only reverse postorder is guaranteed.",
    "ALGORITHM",
    stmt("Topological sort.",
         [ln("A topological order of a directed acyclic graph lists its vertices so that every arc goes from an earlier to a later vertex."),
          ln("Performing a depth-first search and listing the vertices in decreasing order of finishing time gives a topological order."),
          ln("The algorithm takes $O(n+e)$ time.")],
         "IISc DSA notes 7.7.1; CLRS 22.4"),
    "A study guide says which books must be read before which. How do you get a valid reading order from one exploration?",
    ["<strong>finish$(w)<$ finish$(v)$ = $w$ done first.</strong> Every successor finishes before its predecessor.",
     "<strong>No back arcs = the DAG condition.</strong> A back arc is the only arc where this fails.",
     "<strong>Reverse = sources first.</strong> The last to finish has no unfinished predecessors."])
story(c4, "TOPOSORT", "Topological order is the processing order for DAG dynamic programming, and the first pass of Kosaraju.",
      f=[(71102, "acyclicity"), (71005, "the DAG recurrence")], n=[(71105, "strong components")])

# ---------- 11.05 Strong components: Kosaraju ----------
pos = {"a": (28, 30), "b": (78, 30), "c": (53, 74), "d": (138, 30), "e": (188, 30), "f": (163, 74)}
arcs = [("a", "b"), ("b", "c"), ("c", "a"), ("b", "d"), ("d", "e"), ("e", "f"), ("f", "d")]
parts = [E(53, 50, 44, 40, 0, "none", 0.6, "3 2"), E(163, 50, 44, 40, 0, "none", 0.6, "3 2")]
for a, b in arcs:
    parts.append(edge(*pos[a], *pos[b], 8, 8, 0.9, ar=True))
for k, (x, y) in pos.items():
    parts.append(node(x, y, k, 8, GREY, 6.4))
parts += [N(53, 104, "component 1", 6), N(163, 104, "component 2", 6),
          N(14, 120, "1. DFS on G, number vertices by finishing time", 6, "start"),
          N(14, 130, "2. reverse every arc", 6, "start"),
          N(14, 140, "3. DFS on reversed G, highest number first: tree = component", 6, "start")]
c5 = card(TP, 5, "SCC", "Strong Components: Kosaraju's Two Depth-First Searches",
    parts,
    "Branches a, b, c can all reach one another, and so can d, e, f; the single route b → d joins the two groups one way only. "
    "Kosaraju finds such groups with two searches: one on G to get finishing order, one on the reversed graph, highest finisher first; "
    "each tree of the second search is one strong component.",
    ["<strong>Strong component:</strong> a maximal set of vertices in which every vertex reaches every other; the components partition $V$ and contracting them gives a DAG.",
     "<strong>Algorithm:</strong> (1) DFS on $G$, numbering vertices in order of completion; (2) form $G^R$ by reversing every arc; (3) DFS on $G^R$, always restarting from the highest-numbered unvisited vertex.",
     "<strong>Result:</strong> the vertices of each depth-first tree of step 3 form one strong component; total cost $O(n+e)$."],
    "$$\\text{SCC}(v)=\\{w: v\\leadsto w\\ \\text{and}\\ w\\leadsto v\\},\\qquad T=O(n+e)\\ \\text{(two DFS + reversal)}$$",
    "<strong>Groups of branches that can swap books both ways.</strong> Some branches can send books to each other and back; others only "
    "one way. Exploring the network, then exploring the reversed network starting from the branch finished last, carves out the "
    "two-way groups one at a time.",
    "Running the second DFS on G instead of the reversed graph, or in increasing finishing order: the search would leak from one "
    "component into the components it can reach. Reversal plus decreasing finish order is what confines each tree.",
    "ALGORITHM",
    stmt("Strongly connected components (Kosaraju).",
         [ln("1. Perform a depth-first search of $G$ and number the vertices in order of completion of their recursive calls."),
          ln("2. Construct $G^R$ by reversing the direction of every arc of $G$."),
          ln("3. Perform a depth-first search of $G^R$, starting each new tree at the highest-numbered unvisited vertex."),
          ln("Each tree of the resulting spanning forest is a strongly connected component of $G$; the algorithm takes $O(n+e)$ time.")],
         "IISc DSA notes 7.8; CLRS 22.5"),
    "Which groups of branches can all exchange books with each other, both ways? How do two explorations find them?",
    ["<strong>$v\\leadsto w$ and $w\\leadsto v$ = mutual reachability.</strong> An equivalence relation; its classes are the components.",
     "<strong>Reversed graph.</strong> Same components, but arcs between components now point the other way.",
     "<strong>Two DFS = $O(n+e)$.</strong> Linear time for the whole decomposition."])
story(c5, "SCC", "Strong components shrink any digraph to a DAG of components, joining this topic's two halves.",
      f=[(71104, "finishing order")], n=[(71106, "why Kosaraju works")])

# ---------- 11.06 Kosaraju correctness ----------
parts = [E(60, 64, 40, 44, 0, GREY, 0.8), E(180, 64, 40, 44, 0, "#ffffff", 0.8),
         N(60, 30, "component X", 6.2), N(180, 30, "component Y", 6.2),
         arrow(100, 58, 140, 58, 0.9), N(120, 52, "G: X → Y", 5.8),
         L(140, 74, 100, 74, 0.8, d="3 2", ar=True), N(120, 84, "Gᴿ: Y → X", 5.8),
         N(60, 64, "max finish", 6), N(60, 74, "in X is larger", 6),
         N(180, 70, "finishes first", 6),
         N(120, 122, "start Gᴿ search in X: arcs lead only to finished components", 6),
         N(120, 134, "so each tree is exactly one component", 6)]
c6 = card(TP, 6, "SCC PROOF", "Why Kosaraju Works: the Highest Finisher Lies in a Source Component",
    parts,
    "If some arc runs from component X to component Y, the latest finishing time in X exceeds every finishing time in Y. So the second "
    "search starts in a component no other unvisited component points into in Gᴿ; it cannot leak out, and each tree is one component.",
    ["<strong>Lemma:</strong> if $G$ has an arc from component $X$ to component $Y\\ne X$, then $\\max_{x\\in X}\\text{finish}(x)>\\max_{y\\in Y}\\text{finish}(y)$.",
     "<strong>Second pass:</strong> the highest-numbered unvisited vertex lies in a component with no arcs, in $G^R$, to unvisited components; its tree covers exactly that component.",
     "<strong>Key facts:</strong> $G$ and $G^R$ have the same strong components; the second DFS tree from $v$ contains exactly the vertices that reach $v$ in $G$ and are still unvisited."],
    "$$X\\to Y\\ \\text{in } G\\ \\Rightarrow\\ f(X)>f(Y),\\qquad f(C)=\\max_{v\\in C}\\text{finish}(v)$$",
    "<strong>Why starting from the last finisher works.</strong> The branch the courier finished last belongs to a group that sends books "
    "to others but gets none from unexplored groups. Reversing all routes, nothing leads out of it into unexplored groups, so the "
    "second exploration stays inside it.",
    "Claiming the vertex finishing last is in a sink component of G: it lies in a source component of G (equivalently, a sink of Gᴿ). "
    "Starting the second search in the wrong graph merges components.",
    "THEOREM",
    stmt("Correctness of Kosaraju's algorithm.",
         [ln("Let $C$ and $C'$ be distinct strong components of $G$ with an arc from $C$ to $C'$. Then the largest finishing time in $C$"),
          ln("exceeds the largest finishing time in $C'$.", True),
          ln("Consequently, in the depth-first search of $G^R$ in decreasing order of finishing time, each new tree"),
          ln("consists of exactly the vertices of one strong component of $G$.", True)],
         "IISc DSA notes 7.8; CLRS 22.5 (Lemma 22.14, Theorem 22.16)"),
    "Why does the reversed exploration, started at the branch finished last, never stray into another group?",
    ["<strong>$f(C)$ = a component's latest finish.</strong> Orders the components topologically.",
     "<strong>$f(X)>f(Y)$ = arcs go from late to early.</strong> As in topological sort.",
     "<strong>In $G^R$ arcs go early → late.</strong> From the highest unvisited component they reach only visited ones."])
story(c6, "SCC PROOF", "Finishing times order components like a topological sort; the next topic turns to undirected graphs.",
      f=[(71105, "Kosaraju's algorithm")], n=[(71201, "undirected graphs")])
