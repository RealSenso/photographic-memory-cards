"""DSA topic 12: undirected graphs: free trees and undirected DFS, the MST property, Prim's and Kruskal's algorithms,
union-find (MFSET), and the travelling salesman problem (greedy heuristic, branch-and-bound lower bound).
Library picture: two-way roads between branches; the cheapest set of cables (or roads to pave) joining all branches is an MST;
the book van's daily tour of every branch is a TSP tour."""
from dsa_lib import *

SUBJECT = "DSA"
TP = 12

# the notes' MST example (AHU): six branches, ten roads
V = {1: (120, 18), 2: (40, 58), 3: (120, 64), 4: (200, 58), 5: (66, 108), 6: (174, 108)}
EW = [(1, 2, 6), (1, 3, 1), (1, 4, 5), (2, 3, 5), (2, 5, 3), (3, 4, 5), (3, 5, 6), (3, 6, 4), (4, 6, 2), (5, 6, 6)]
MST = {(1, 3), (4, 6), (2, 5), (3, 6), (2, 3)}


def net(chosen=frozenset(), rejected=frozenset(), sz=6, wts=True, fill=None):
    out = []
    for a, b, w in EW:
        if (a, b) in chosen:
            out.append(road(*V[a], *V[b], w if wts else None, r=10, w=1.15, sz=sz))
        elif (a, b) in rejected:
            out.append(road(*V[a], *V[b], w if wts else None, r=10, w=0.6, d="1.5 2", sz=sz))
        else:
            out.append(road(*V[a], *V[b], w if wts else None, r=10, w=0.6, d="3 2", sz=sz))
    for k, (x, y) in V.items():
        out.append(branch(x, y, k, 16, 11, (fill or {}).get(k, "#ffffff"), 6.2))
    return "".join(out)


# ---------- 12.01 Undirected graphs, free trees ----------
pos = {"a": (30, 30), "b": (80, 30), "c": (55, 72), "d": (130, 30), "e": (130, 80), "f": (190, 50), "g": (190, 100)}
tree_e = [("a", "b"), ("b", "c"), ("b", "d"), ("d", "e")]
back_e = [("c", "a"), ("e", "b")]
parts = []
for a, b in tree_e:
    parts.append(edge(*pos[a], *pos[b], 8, 8, 1.15))
for a, b in back_e:
    parts.append(edge(*pos[a], *pos[b], 8, 8, 0.7, d="3 2"))
parts.append(edge(*pos["f"], *pos["g"], 8, 8, 1.15))
for k, (x, y) in pos.items():
    parts.append(node(x, y, k, 8, GREY, 6.2))
parts += [E(190, 75, 20, 42, 0, "none", 0.5, "2 2"), N(190, 130, "2nd component", 6),
          N(14, 112, "thick: DFS tree edges · dashed: back edges", 6, "start"),
          N(14, 123, "no cross edges in an undirected DFS", 6, "start"),
          N(14, 134, "free tree: connected, acyclic, n − 1 edges", 6, "start")]
c1 = card(TP, 1, "UNDIRECTED", "Undirected Graphs: Free Trees and DFS with Only Tree and Back Edges",
    parts,
    "Two-way roads between branches. A depth-first search of an undirected graph produces only tree edges (thick) and back edges "
    "(dashed): an edge to an already visited vertex always leads to an ancestor. Each DFS tree spans one connected component.",
    ["<strong>Free tree:</strong> a connected acyclic undirected graph; it has exactly $n-1$ edges, adding any edge creates exactly one cycle, and deleting any edge disconnects it.",
     "<strong>Undirected DFS:</strong> every edge is a tree edge or a back edge; there are no forward or cross edges, so the graph is acyclic iff DFS finds no back edge.",
     "<strong>Components:</strong> each call of DFS (or BFS) from an unvisited vertex visits exactly one connected component; $O(n+e)$ in total."],
    "$$\\text{free tree on } n \\text{ vertices}\\iff \\text{connected with } n-1 \\text{ edges}\\iff \\text{acyclic with } n-1 \\text{ edges}$$",
    "<strong>Two-way roads.</strong> Between branches the roads run both ways. A network that connects every branch with no loops uses "
    "exactly one road fewer than there are branches; any extra road makes a loop. Exploring from one branch reaches exactly the "
    "branches in its connected part of the city.",
    "Looking for cross edges in an undirected DFS: an edge (u, v) with v finished would have been explored from v while u was "
    "unvisited, making it a tree edge. So undirected DFS has only tree and back edges.",
    "PROPOSITION",
    stmt("Free trees and undirected DFS.",
         [ln("A free tree is a connected acyclic undirected graph. Every free tree with $n\\ge1$ vertices has exactly $n-1$ edges,"),
          ln("and adding any edge to a free tree creates exactly one cycle.", True),
          ln("In a depth-first search of an undirected graph every edge is either a tree edge or a back edge."),
          ln("The trees of the depth-first spanning forest are the connected components; DFS takes $O(n+e)$ time.")],
         "IISc DSA notes 8.1, 8.5; CLRS B.5.1, 22.3 (Theorem 22.10)"),
    "The city wants every branch connected by two-way roads with no loops. How many roads does that take?",
    ["<strong>$n-1$ edges = minimally connected.</strong> One fewer would disconnect; one more makes a cycle.",
     "<strong>Connected + $n-1$ edges = tree.</strong> Any two of connected, acyclic, $n-1$ edges imply the third.",
     "<strong>Only tree and back edges.</strong> Why undirected cycle detection is simpler than directed."])
story(c1, "UNDIRECTED", "Spanning trees are where the greedy algorithms of this topic live.",
      f=[(71101, "directed DFS"), (70501, "rooted trees")], n=[(71202, "the MST property")])

# ---------- 12.02 MST property ----------
parts = [E(64, 66, 52, 54, 0, GREY, 0.7), E(186, 66, 44, 54, 0, "#ffffff", 0.7),
         N(52, 30, "U", 7), N(190, 30, "V − U", 7),
         node(80, 44, "u", 7, "#ffffff", 6), node(80, 96, "", 4), node(40, 72, "", 4),
         node(168, 44, "v", 7, "#ffffff", 6), node(170, 96, "", 4), node(204, 70, "", 4),
         edge(80, 44, 168, 44, 7, 7, 1.15), N(124, 38, "cheapest crossing", 5.8),
         edge(80, 96, 170, 96, 4, 4, 0.7, d="3 2"), N(124, 92, "dearer crossing", 5.8),
         edge(40, 72, 80, 96, 4, 4, 0.7), edge(168, 44, 204, 70, 7, 4, 0.7),
         N(120, 128, "some minimum spanning tree contains (u, v)", 6.2),
         N(120, 139, "swap argument: exchange it for the tree's crossing edge", 6)]
c2 = card(TP, 2, "MST", "The MST Property: the Cheapest Edge Across Any Cut Is Safe",
    parts,
    "Split the branches into any two groups U and V − U. The cheapest road (u, v) crossing between them belongs to some minimum "
    "spanning tree: if a tree used another crossing road, swapping it for (u, v) would not cost more.",
    ["<strong>MST:</strong> a spanning tree of a connected weighted undirected graph with minimum total edge cost.",
     "<strong>MST property:</strong> for any proper non-empty $U\\subset V$, if $(u,v)$ is a lowest-cost edge with $u\\in U$, $v\\in V\\setminus U$, then some MST contains $(u,v)$.",
     "<strong>Proof (exchange):</strong> if an MST $T$ avoids $(u,v)$, adding it closes a cycle that crosses the cut again at some $(u',v')$; $T+(u,v)-(u',v')$ is a spanning tree costing no more."],
    "$$c\\big(T+(u,v)-(u',v')\\big)=c(T)+c(u,v)-c(u',v')\\ \\le\\ c(T)$$",
    "<strong>Paving roads between branches.</strong> The city will pave just enough roads to connect all branches, as cheaply as possible. "
    "Whatever two groups you split the branches into, the cheapest road between the groups can always be part of the cheapest "
    "network.",
    "Concluding the cheapest crossing edge is in every MST: only in some MST (in every MST when edge costs are distinct). And the "
    "property is about crossing edges: the overall cheapest edge in a cycle need not be in it, the most expensive edge of a cycle can be dropped.",
    "LEMMA",
    stmt("MST property.",
         [ln("Let $G=(V,E)$ be a connected undirected graph with edge costs $c$, and let $U$ be a proper non-empty subset of $V$."),
          ln("If $(u,v)$ is an edge of lowest cost with $u\\in U$ and $v\\in V\\setminus U$, then there is a minimum-cost spanning tree"),
          ln("that includes $(u,v)$ as an edge.", True),
          ln("More generally, if a set of edges $A$ is contained in some MST (is promising) and no edge of $A$ crosses the cut,"),
          ln("then $A\\cup\\{(u,v)\\}$ is also promising.", True)],
         "IISc DSA notes 8.2; CLRS 23.1 (Theorem 23.1)"),
    "The branches are split into any two groups. Why can the cheapest road between the groups always be part of the cheapest network?",
    ["<strong>$c(u,v)\\le c(u',v')$ = both cross the cut.</strong> $(u,v)$ is the cheapest crossing edge.",
     "<strong>$T+(u,v)-(u',v')$ = swap.</strong> Still connected and acyclic: a spanning tree.",
     "<strong>$\\le c(T)$ = no worse.</strong> So an MST containing $(u,v)$ exists."])
story(c2, "MST", "One exchange lemma justifies both greedy MST algorithms.",
      f=[(71201, "free trees"), (70505, "Huffman's greedy proof")], n=[(71203, "Prim"), (71204, "Kruskal")])

# ---------- 12.03 Prim ----------
parts = [net(chosen=MST, fill={k: GREY for k in V}),
         N(14, 134, "from 1: add 1–3 (1), 3–6 (4), 6–4 (2), 3–2 (5), 2–5 (3)", 6, "start")]
c3 = card(TP, 3, "PRIM", "Prim's Algorithm: Grow One Tree by the Cheapest Edge Leaving It",
    parts,
    "Prim's algorithm on six branches, starting at branch 1. It always adds the cheapest road from the connected group to a branch "
    "outside it: 1–3, 3–6, 6–4, 3–2, 2–5. The thick roads form the minimum spanning tree, total cost 15.",
    ["<strong>Algorithm:</strong> $U=\\{1\\}$, $T=\\emptyset$; while $U\\ne V$: pick the lowest-cost edge $(u,v)$ with $u\\in U$, $v\\notin U$; add it to $T$ and $v$ to $U$.",
     "<strong>Correctness:</strong> each choice is the cheapest edge across the cut $(U,V\\setminus U)$, so by the MST property $T$ stays promising.",
     "<strong>Cost:</strong> keep LOWCOST$[v]$ and CLOSEST$[v]$ for $v\\notin U$ and scan them: $O(n^2)$; with a heap $O(e\\log n)$."],
    "$$\\text{LOWCOST}[v]=\\min_{u\\in U}c(u,v),\\qquad T_{\\text{Prim}}=O(n^2)\\ \\text{(array)}\\ \\text{or}\\ O(e\\log n)\\ \\text{(heap)}$$",
    "<strong>Paving outward from the central branch.</strong> Start at the central branch. Each week, pave the cheapest road that connects "
    "the already-linked group to a new branch. After five weeks all six branches are linked at the least total cost.",
    "Adding the cheapest edge anywhere in the graph (that is Kruskal), or the cheapest edge from the last vertex added: Prim takes the "
    "cheapest edge leaving the whole set U. Prim's loop mirrors Dijkstra's, but compares single edge costs, not path lengths.",
    "ALGORITHM",
    stmt("Prim's algorithm.",
         [ln("Let $U=\\{1\\}$ and $T=\\emptyset$. While $U\\ne V$, find a lowest-cost edge $(u,v)$ with $u\\in U$ and $v\\in V\\setminus U$,"),
          ln("and add $(u,v)$ to $T$ and $v$ to $U$.", True),
          ln("Then $T$ is a minimum-cost spanning tree. With arrays LOWCOST and CLOSEST the algorithm takes $O(n^2)$ time.")],
         "IISc DSA notes 8.3; CLRS 23.2"),
    "Paving starts at the central branch and links one new branch each week. Which road is paved next?",
    ["<strong>LOWCOST$[v]$ = cheapest link from the group to $v$.</strong> Updated when a vertex joins $U$.",
     "<strong>$O(n^2)$ = $n$ scans of $n$ entries.</strong> Best for dense graphs.",
     "<strong>$O(e\\log n)$ with a heap.</strong> Better for sparse graphs, exactly like Dijkstra."])
story(c3, "PRIM", "Prim grows one tree; its structure is Dijkstra's with edge costs instead of path lengths.",
      f=[(71202, "the MST property"), (71002, "Dijkstra")], n=[(71204, "Kruskal")])

# ---------- 12.04 Kruskal ----------
parts = [net(chosen=MST, rejected={(1, 4), (3, 4)}),
         N(14, 134, "sorted: 1–3, 4–6, 2–5, 3–6 ✓; 1–4, 3–4 ✗ (cycle); 2–3 ✓", 6, "start")]
c4 = card(TP, 4, "KRUSKAL", "Kruskal's Algorithm: Cheapest Edges First, Skip Those That Close a Cycle",
    parts,
    "Kruskal's algorithm takes roads in increasing cost: 1–3, 4–6, 2–5, 3–6 join separate groups and are kept. The cost-5 roads 1–4 "
    "and 3–4 (dotted) would close a cycle and are skipped; 2–3 joins the last two groups. Same tree, cost 15.",
    ["<strong>Algorithm:</strong> start with $n$ one-vertex components; take edges in increasing cost; accept an edge if its endpoints lie in different components, merging them; stop after $n-1$ acceptances.",
     "<strong>Correctness:</strong> an accepted edge $(u,v)$ is the cheapest edge leaving the component of $u$, so the MST property applies.",
     "<strong>Cost:</strong> sorting $O(e\\log e)$, plus $e$ Finds and $n-1$ Merges on an MFSET: $O(e\\log e)$ in all."],
    "$$T_{\\text{Kruskal}}=O(e\\log e)=O(e\\log n)\\qquad(e\\le n^2\\Rightarrow \\log e\\le 2\\log n)$$",
    "<strong>Paving the cheapest roads first.</strong> Go down the list of roads from cheapest to dearest and pave each one, unless both "
    "ends are already linked through paved roads, in which case it would only make a loop. Stop when every branch is linked.",
    "Rejecting an edge because one endpoint is already in the tree: Kruskal builds a forest, not one tree. An edge is rejected only "
    "when both endpoints are already in the same component.",
    "ALGORITHM",
    stmt("Kruskal's algorithm.",
         [ln("Start with $T$ containing all vertices and no edges. Examine the edges in order of increasing cost;"),
          ln("add an edge to $T$ if it joins two different connected components of $T$, and discard it otherwise.", True),
          ln("When $T$ has $n-1$ edges it is a minimum-cost spanning tree. Using a priority queue or sorting and an MFSET,"),
          ln("the algorithm takes $O(e\\log e)$ time.", True)],
         "IISc DSA notes 8.4; CLRS 23.2"),
    "Go down the list of roads from cheapest to dearest. Which roads do you pave, and which do you skip?",
    ["<strong>$e\\log e$ = sorting the edges.</strong> Dominates the union-find work.",
     "<strong>Different components = no cycle.</strong> Checked by two Finds.",
     "<strong>$\\log e=O(\\log n)$.</strong> At most $n^2$ edges, so both forms are equal."])
story(c4, "KRUSKAL", "Kruskal needs a fast test for “same component?”, which is the union-find structure on the next card.",
      f=[(71203, "Prim"), (70505, "greedy by increasing weight")], n=[(71205, "union-find")])

# ---------- 12.05 Union-find ----------
parts = [N(60, 14, "before union", 6.2), N(180, 14, "after union by size", 6.2),
         tree({"a": (40, 32), "b": (24, 56), "c": (56, 56), "d": (56, 80)}, [("b", "a"), ("c", "a"), ("d", "c")], r=7, sz=6),
         tree({"e": (96, 32), "f": (96, 56)}, [("f", "e")], r=7, sz=6),
         tree({"a": (180, 32), "b": (150, 56), "c": (180, 56), "e": (210, 56), "d": (180, 80), "f": (210, 80)},
              [("b", "a"), ("c", "a"), ("e", "a"), ("d", "c"), ("f", "e")], r=7, sz=6, fill={"e": GREY}),
         N(14, 108, "each set: a tree of parent pointers; root = name", 6, "start"),
         N(14, 119, "find: follow parents · union: smaller root under larger", 6, "start"),
         N(14, 130, "height ≤ log₂ n, so find is O(log n);", 6, "start"),
         N(14, 141, "with path compression: almost O(1) amortized", 6, "start")]
c5 = card(TP, 5, "UNION-FIND", "Union-Find (MFSET): Union by Size and Path Compression",
    parts,
    "Disjoint sets as trees of parent pointers, each named by its root. Union by size hangs the smaller tree (e, f) under the root of "
    "the larger (a). Then a node's depth grows only when its set at least doubles, so no tree is taller than log₂ n.",
    ["<strong>MFSET:</strong> Merge$(A,B)$ and Find$(x)$ on disjoint sets; used by Kruskal to test whether an edge joins two components.",
     "<strong>Union by size:</strong> make the root of the smaller tree a child of the root of the larger; each time a node gets deeper its set at least doubles, so height $\\le\\log_2 n$ and Find is $O(\\log n)$.",
     "<strong>Path compression:</strong> on Find, point every node on the path directly at the root; with union by size, $m$ operations take $O(m\\log^* n)$, almost linear."],
    "$$\\text{depth}(x)\\le\\log_2 n\\qquad(\\text{depth increases}\\Rightarrow |\\text{set}(x)|\\ \\text{at least doubles})$$",
    "<strong>Which branches are already linked.</strong> Each group of linked branches names one branch as its head; every branch keeps "
    "a slip pointing towards its head. To merge two groups, the smaller group's head points to the larger's. Asking “same group?” "
    "means following slips to the heads.",
    "Merging the larger tree under the smaller, or always the second under the first: that allows chains of height n − 1 and Θ(n) "
    "Finds. Balance by size (or rank) is what gives the log₂ n bound.",
    "THEOREM",
    stmt("Union-find with union by size.",
         [ln("Represent each set by a tree of parent pointers whose root names the set; Find$(x)$ follows parents to the root,"),
          ln("and Merge makes the root of the smaller tree a child of the root of the larger.", True),
          ln("Then every tree with $k$ nodes has height at most $\\log_2 k$, so Find takes $O(\\log n)$ time and Merge $O(1)$."),
          ln("With path compression as well, any $m$ operations on $n$ elements take $O(m\\log^* n)$ time.")],
         "IISc DSA notes 8.4.1; CLRS 21.3"),
    "Each group of linked branches has a head, and every branch points towards its head. How should two groups be merged so that asking “same group?” stays fast?",
    ["<strong>Smaller under larger.</strong> The nodes that get deeper are in the smaller set.",
     "<strong>Set at least doubles.</strong> Can happen at most $\\log_2 n$ times to any node.",
     "<strong>$\\log^* n\\le 5$ in practice.</strong> Path compression makes Finds almost free."])
story(c5, "UNION-FIND", "A small data structure that makes Kruskal fast; it closes the spanning-tree story.",
      f=[(71204, "Kruskal")], n=[(71206, "the van's tour: TSP")])

# ---------- 12.06 TSP ----------
P4 = {"a": (40, 30), "b": (180, 30), "c": (180, 100), "d": (40, 100)}
W4 = [("a", "b", 3), ("a", "c", 4), ("a", "d", 2), ("b", "c", 4), ("b", "d", 6), ("c", "d", 5)]
tour = {("a", "b"), ("b", "c"), ("c", "d"), ("a", "d")}
parts = []
for a, b, w in W4:
    on = (a, b) in tour
    t = 0.3 if (a, b) in {("a", "c"), ("b", "d")} else 0.5
    parts.append(road(*P4[a], *P4[b], w, r=11, w=1.15 if on else 0.6, d=None if on else "3 2", t=t, sz=6.2))
for k, (x, y) in P4.items():
    parts.append(branch(x, y, k, 16, 11, GREY, 6.4))
parts += [N(120, 124, "bound: ½[(2+3) + (3+4) + (4+4) + (2+5)] = 13.5", 6),
          N(120, 136, "greedy tour a–d–… costs 14 = ⌈13.5⌉: optimal", 6)]
c6 = card(TP, 6, "TSP", "The Travelling Salesman: Greedy Tours and a Branch-and-Bound Lower Bound",
    parts,
    "The van's daily tour of four branches. The greedy heuristic takes the cheapest roads that keep every degree at most 2 and close no "
    "early loop: a–d, a–b, b–c, c–d, cost 14. Each branch's two cheapest roads give a lower bound of 13.5, so 14 is optimal here.",
    ["<strong>TSP:</strong> find a minimum-cost tour visiting every vertex exactly once; NP-hard, so exact methods are exponential in the worst case.",
     "<strong>Greedy heuristic:</strong> take edges in increasing cost, skipping one that would give a vertex degree 3 or close a cycle on fewer than $n$ vertices; fast, but not optimal in general.",
     "<strong>Branch and bound:</strong> each vertex contributes two tour edges, so cost $\\ge\\frac12\\sum_v$(two cheapest edges at $v$); prune any partial tour whose bound exceeds the best tour found."],
    "$$\\text{cost(tour)}\\ \\ge\\ \\frac12\\sum_{v\\in V}\\big(c_1(v)+c_2(v)\\big)\\qquad c_1,c_2=\\text{two cheapest edges at } v$$",
    "<strong>The van's daily round.</strong> The book van leaves the central branch, must call at every branch once and return. Trying "
    "every order is hopeless for many branches. A greedy plan is quick; the two-cheapest-roads bound tells you how far from optimal "
    "it can be, and branch and bound prunes plans that cannot beat it.",
    "Taking the greedy tour as optimal: here it matches the bound, but in general the greedy and nearest-neighbour heuristics can be "
    "far off. Only a matching lower bound (or exhaustive search) certifies optimality.",
    "WORKED EXAMPLE",
    stmt("Travelling salesman: heuristic and bound.",
         [ln("A tour is a cycle through all $n$ vertices. Greedy heuristic: consider edges in order of increasing cost and accept an edge"),
          ln("unless it gives some vertex degree 3 or closes a cycle on fewer than $n$ vertices.", True),
          ln("Every tour uses two edges at each vertex, so its cost is at least $\\frac12\\sum_v(c_1(v)+c_2(v))$; branch and bound"),
          ln("explores partial tours and prunes those whose lower bound is not below the best tour found so far.", True)],
         "IISc DSA notes 8.6; Aho–Hopcroft–Ullman 10.3, 10.4"),
    "The van must visit four branches once each and return. How do you find a good tour quickly, and prove it is the best?",
    ["<strong>$c_1(v)+c_2(v)$ = the best a tour can do at $v$.</strong> Every tour enters and leaves each vertex once.",
     "<strong>$\\frac12$ = each edge counted at both ends.</strong> Gives 13.5 here, so a tour costs at least 14.",
     "<strong>Bound = tour ⇒ optimal.</strong> Otherwise the bound prunes the search tree."])
story(c6, "TSP", "The tour problem has no known efficient algorithm; Topic 16 explains why it is NP-complete.",
      f=[(71204, "greedy edge selection")], n=[(71601, "tractable and intractable problems")])
