"""DSA topic 10: directed graphs and shortest paths: representations, Dijkstra (algorithm, proof, cost, negative weights),
shortest paths in DAGs by dynamic programming, Floyd's all-pairs algorithm, Warshall's transitive closure.
Library picture: the branch libraries joined by one-way van routes; the book van's driving time on each route is the weight."""
from dsa_lib import *

SUBJECT = "DSA"
TP = 10

# the notes' Dijkstra example: 1→2 10, 1→4 30, 1→5 100, 2→3 50, 3→5 10, 4→3 20, 4→5 60
V = {1: (22, 60), 2: (74, 22), 3: (128, 60), 4: (74, 98), 5: (180, 60)}
E5 = [(1, 2, 10), (1, 4, 30), (2, 3, 50), (3, 5, 10), (4, 3, 20), (4, 5, 60)]


def city(hl=(), dark=(), wts=True, sz=6.2):
    out = []
    for a, b, w in E5:
        out.append(road(*V[a], *V[b], w if wts else None, r=10, ar=True, sz=sz, d="3 2" if (a, b) in dark else None,
                        w=1.15 if (a, b) in hl else 0.8))
    # 1 → 5, the long way round below vertex 4
    out.append(P(f"M {V[1][0]} {V[1][1] + 10} Q 96 176 {V[5][0] - 2} {V[5][1] + 10}", "none", 0.8, ar=True))
    if wts:
        out.append(N(160, 108, "100", sz))
    for k, (x, y) in V.items():
        out.append(branch(x, y, k, 18, 12, GREY if k in hl else "#ffffff", 6.4))
    return "".join(out)


# ---------- 10.01 Representations ----------
parts = [city(),
         N(206, 18, "adjacency", 6, "middle"), N(206, 27, "lists:", 6, "middle"),
         N(194, 98, "1: 2, 4, 5", 6, "start"), N(194, 108, "2: 3", 6, "start"), N(194, 118, "3: 5", 6, "start"),
         N(194, 128, "4: 3, 5", 6, "start"), N(194, 138, "5: —", 6, "start"),
         N(14, 128, "matrix: n² space, O(1) edge test", 6, "start"),
         N(14, 139, "lists: n + e space, scan out-edges", 6, "start")]
c1 = card(TP, 1, "DIGRAPHS", "Directed Graphs: Adjacency Matrix or Adjacency Lists",
    parts,
    "Five branch libraries and the one-way van routes between them, with driving times. As adjacency lists each branch keeps the "
    "routes leaving it; an adjacency matrix keeps an n × n table of route costs. Matrix: n² space; lists: n + e.",
    ["<strong>Digraph:</strong> $G=(V,E)$ with $n$ vertices and $e$ arcs $v\\to w$; a path is a sequence of arcs; weighted digraphs carry a cost $C(v,w)$ per arc.",
     "<strong>Adjacency matrix:</strong> $A[i,j]=1$ (or $C(i,j)$) if the arc exists; $\\Theta(n^2)$ space and time to read, $O(1)$ to test an arc.",
     "<strong>Adjacency lists:</strong> for each vertex the list of its successors; $\\Theta(n+e)$ space, best for sparse graphs ($e\\ll n^2$)."],
    "$$\\text{matrix: }\\Theta(n^2)\\ \\text{space};\\qquad \\text{lists: }\\Theta(n+e)\\ \\text{space},\\quad 0\\le e\\le n(n-1)$$",
    "<strong>The van routes.</strong> The library system's routes are one-way: the van goes from the central branch 1 to branch 2, but not "
    "back on the same road. A wall map of all $n\\times n$ pairs wastes space when most pairs have no route; a list of outgoing routes "
    "at each branch does not.",
    "Choosing the matrix for a sparse graph: any algorithm that reads it pays Θ(n²) even when e is O(n). With adjacency lists DFS, BFS "
    "and Dijkstra with a heap run in time near n + e.",
    "DEFINITION",
    stmt("Directed graphs.",
         [ln("A directed graph $G=(V,E)$ has a set $V$ of $n$ vertices and a set $E$ of $e$ arcs, ordered pairs $v\\to w$."),
          ln("It is represented by an adjacency matrix $A$ with $A[i,j]$ true (or the cost $C(i,j)$) when $i\\to j$ is an arc,"),
          ln("using $\\Theta(n^2)$ space, or by adjacency lists, one list of successors per vertex, using $\\Theta(n+e)$ space.", True)],
         "IISc DSA notes 7.1; CLRS 22.1"),
    "The library system has n branches but only a few one-way van routes. How should the route map be stored?",
    ["<strong>$\\Theta(n^2)$ = every pair has a slot.</strong> Good for dense graphs and $O(1)$ arc tests.",
     "<strong>$\\Theta(n+e)$ = only existing arcs.</strong> Good for sparse graphs and for scanning neighbours.",
     "<strong>$e\\le n(n-1)$ = at most one arc per ordered pair.</strong> Dense means $e$ near $n^2$."])
story(c1, "DIGRAPHS", "Graphs model the library network; how they are stored decides the running time of every algorithm in this arc.",
      f=[(70202, "linked lists")], n=[(71002, "shortest routes from the central branch"), (71101, "searching a graph")])

# ---------- 10.02 Dijkstra's algorithm ----------
rows = [("S", "D2", "D3", "D4", "D5"), ("{1}", "10", "∞", "30", "100"), ("+2", "10", "60", "30", "100"),
        ("+4", "10", "50", "30", "90"), ("+3", "10", "50", "30", "60"), ("+5", "10", "50", "30", "60")]
parts = [city(hl=(1, 2, 3, 4), wts=True),
         N(206, 16, "D after adding", 5.8, "middle"),
         N(206, 26, "1: 10 ∞ 30 100", 5.8, "middle"), N(206, 36, "2: 10 60 30 100", 5.8, "middle"),
         N(206, 46, "4: 10 50 30 90", 5.8, "middle"),
         N(14, 128, "pick w ∉ S with least D[w]; add it to S;", 6.2, "start"),
         N(14, 139, "D[v] = min(D[v], D[w] + C(w, v))", 6.2, "start"),
         N(210, 104, "3: 10 50 30 60", 5.8, "middle"), N(210, 114, "final", 5.8, "middle")]
c2 = card(TP, 2, "DIJKSTRA", "Dijkstra's Algorithm: Grow S by the Nearest Vertex",
    parts,
    "Shortest van times from the central branch 1. Dijkstra keeps a set S of branches whose time is final; each round it adds the "
    "branch w outside S with the smallest tentative time D[w], then relaxes the routes out of w. Final times: 10, 50, 30, 60.",
    ["<strong>Initialise:</strong> $S=\\{1\\}$, $D[v]=C(1,v)$ ($\\infty$ if no arc).",
     "<strong>Repeat $n-1$ times:</strong> choose $w\\in V\\setminus S$ with $D[w]$ minimum; add $w$ to $S$; for each $v\\notin S$: $D[v]\\leftarrow\\min(D[v],D[w]+C(w,v))$.",
     "<strong>Result:</strong> $D[v]$ is the length of a shortest path from 1 to $v$; recording $P[v]=w$ when $D[v]$ improves gives the paths themselves."],
    "$$D[v]\\ \\leftarrow\\ \\min\\big(D[v],\\ D[w]+C(w,v)\\big)\\qquad w=\\arg\\min_{u\\notin S}D[u]$$",
    "<strong>The van's fastest routes.</strong> Start at the central branch. The nearest branch not yet settled, here branch 2 at 10 "
    "minutes, cannot be reached faster any other way, so settle it and check whether going through it shortens the trip to the "
    "others. Repeat until every branch is settled.",
    "Settling a vertex when it is first reached, or settling the most recently updated one: always settle the vertex with the smallest "
    "D among those not in S. And Dijkstra assumes non-negative arc costs.",
    "ALGORITHM",
    stmt("Dijkstra's algorithm.",
         [ln("Let $G$ have non-negative arc costs $C$ and source 1. Set $S=\\{1\\}$ and $D[v]=C(1,v)$ for all $v\\ne1$."),
          ln("For $i=1,\\dots,n-1$: choose $w\\in V\\setminus S$ with $D[w]$ minimum, add $w$ to $S$, and for each $v\\in V\\setminus S$"),
          ln("set $D[v]\\leftarrow\\min(D[v],\\,D[w]+C(w,v))$.", True),
          ln("On termination $D[v]$ is the cost of a shortest path from 1 to $v$, for every $v$.")],
         "IISc DSA notes 7.2; CLRS 24.3"),
    "From the central branch, the van must know the fastest time to every other branch. Which branch is safe to settle first, and why?",
    ["<strong>$\\arg\\min D[u]$ = the greedy choice.</strong> The nearest unsettled branch.",
     "<strong>$D[w]+C(w,v)$ = going through $w$.</strong> A candidate route via the newly settled branch.",
     "<strong>$\\min$ = relaxation.</strong> Keep the better of the old estimate and the new route."])
story(c2, "DIJKSTRA", "The arc's central algorithm: a greedy choice made safe by non-negative weights.",
      f=[(71001, "the route map"), (70901, "the priority queue")], n=[(71003, "why it is correct"), (71004, "running time and negative weights")])

# ---------- 10.03 Correctness proof ----------
parts = [E(82, 70, 58, 46, 0, GREY, 0.9), N(48, 34, "S", 7),
         node(44, 74, "1", 7, "#ffffff", 6.2), node(110, 60, "", 4, "#ffffff"), node(112, 96, "", 4, "#ffffff"),
         edge(44, 74, 110, 60, 7, 4, 0.9), edge(110, 60, 176, 54, 4, 7, 1.1, ar=True),
         node(176, 54, "w", 7, DARK, 6.2),
         edge(44, 74, 112, 96, 7, 4, 0.8, d="3 2"), edge(112, 96, 172, 112, 4, 6, 0.8, d="3 2", ar=True),
         node(178, 114, "x", 6, "#ffffff", 6), edge(184, 108, 182, 62, 6, 7, 0.8, d="3 2", ar=True),
         N(150, 44, "special path", 6, "middle"),
         N(206, 92, "costs ≥ 0", 6, "start"),
         N(120, 130, "a shorter path must leave S at some x, but D[x] ≥ D[w]", 6),
         N(120, 141, "and the rest of the path costs ≥ 0: contradiction", 6)]
c3 = card(TP, 3, "PROOF", "Why Dijkstra Is Correct: Special Paths and Non-Negative Costs",
    parts,
    "Suppose the vertex w chosen next had a shorter path than D[w]. That path leaves S somewhere, at a first vertex x outside S. Up to "
    "x it is a special path, so it costs at least D[x] ≥ D[w], and the rest costs at least 0. So it is not shorter: contradiction.",
    ["<strong>Special path:</strong> a path from the source whose vertices, except possibly the last, all lie in $S$; $D[v]$ is the length of the shortest special path to $v$.",
     "<strong>Invariant:</strong> for $v\\in S$, $D[v]$ is the true shortest distance; for $v\\notin S$, $D[v]$ is the shortest special path length.",
     "<strong>Step:</strong> a path to $w$ shorter than $D[w]$ must leave $S$ first at some $x\\ne w$, costing $\\ge D[x]\\ge D[w]$ up to $x$; non-negative costs make the remainder $\\ge0$."],
    "$$\\text{cost}(1\\leadsto x\\leadsto w)\\ \\ge\\ D[x]+0\\ \\ge\\ D[w]\\qquad(\\text{since } D[w]\\le D[x],\\ C\\ge0)$$",
    "<strong>Why the nearest branch is settled.</strong> Any other route to the nearest unsettled branch must first leave the settled "
    "area at some branch that is already at least as far away. Driving further never takes negative time, so that route cannot "
    "beat the current best.",
    "Applying the proof with a negative arc: the step “the rest of the path costs ≥ 0” fails, and Dijkstra can settle a vertex too "
    "early. With negative costs (but no negative cycles) use Bellman-Ford.",
    "THEOREM",
    stmt("Correctness of Dijkstra's algorithm.",
         [ln("Call a path from the source special if all its vertices except possibly the last are in $S$. If all arc costs are non-negative,"),
          ln("then at every stage $D[v]$ is the length of a shortest special path to $v$, and for $v\\in S$ it is the length of a shortest path."),
          ln("In particular, when $S=V$, $D[v]$ is the shortest-path distance to every vertex $v$.")],
         "IISc DSA notes 7.2.1; CLRS 24.3 (Theorem 24.6)"),
    "Why can no route beat the current best time to the nearest unsettled branch?",
    ["<strong>$1\\leadsto x$ = special path to $x$.</strong> Costs at least $D[x]$ by the invariant.",
     "<strong>$D[w]\\le D[x]$ = the greedy choice.</strong> $w$ was chosen with the smallest $D$ outside $S$.",
     "<strong>$x\\leadsto w$ costs $\\ge 0$ = non-negative arcs.</strong> The step that fails with negative weights."])
story(c3, "PROOF", "The greedy invariant is the proof; its one assumption, non-negative weights, is the classic exam trap.",
      f=[(71002, "the algorithm")], n=[(71004, "cost and negative weights")])

# ---------- 10.04 Complexity, negative weights ----------
parts = [N(120, 14, "n = vertices, e = arcs", 6.4),
         N(14, 32, "array D, linear scan for the min:", 6.2, "start"), N(226, 32, "O(n²)", 6.2, "end"),
         N(14, 46, "binary heap + adjacency lists:", 6.2, "start"), N(226, 46, "O(e log n)", 6.2, "end"),
         N(14, 60, "Fibonacci heap:", 6.2, "start"), N(226, 60, "O(e + n log n)", 6.2, "end"),
         L(10, 68, 230, 68, 0.6),
         branch(34, 100, "1", 18, 12), branch(120, 100, "3", 18, 12), branch(206, 100, "2", 18, 12),
         road(34, 100, 120, 100, 2, ar=True),
         P("M 46 108 Q 120 140 196 108", "none", 0.8, ar=True), N(120, 132, "5", 6.2),
         road(206, 100, 120, 100, "−4", ar=True),
         N(120, 82, "Dijkstra settles 3 at 2, then 2 at 5; true D[3] = 5 − 4 = 1", 5.8),
         N(120, 143, "negative arcs: use Bellman-Ford, O(ne)", 6.2)]
c4 = card(TP, 4, "COST", "Dijkstra's Running Time, and Why Negative Arcs Break It",
    parts,
    "With an array, each of n rounds scans for the minimum: O(n²), best for dense graphs. With a heap, each arc may cause one "
    "decrease: O(e log n), best for sparse graphs. Below: with a −4 arc, Dijkstra settles D[3] = 2 too early; the true distance is 1.",
    ["<strong>Array:</strong> $n$ selections of $O(n)$ each plus $O(e)$ updates: $O(n^2)$, optimal for dense graphs ($e\\approx n^2$).",
     "<strong>Heap:</strong> $n$ deletemins and up to $e$ decreasekeys at $O(\\log n)$: $O((n+e)\\log n)$; with Fibonacci heaps $O(e+n\\log n)$.",
     "<strong>Negative arcs:</strong> the proof fails; Bellman-Ford relaxes every arc $n-1$ times in $O(ne)$ and also detects negative cycles."],
    "$$T_{\\text{array}}=O(n^2),\\qquad T_{\\text{heap}}=O(e\\log n),\\qquad T_{\\text{Bellman-Ford}}=O(ne)$$",
    "<strong>Which bookkeeping for the van.</strong> With a few branches and roads between nearly all of them, a simple table scanned each "
    "round is best. With hundreds of branches and few roads each, a holds-style heap of tentative times is much faster. And if some "
    "route earns time back (a negative weight), Dijkstra's shortcut no longer holds.",
    "Running Dijkstra on a graph with negative arcs, or with positive cycles counted as a problem: negative arcs break it, and "
    "negative cycles make shortest paths undefined. Use Bellman-Ford for negative weights (a quiz-2 trap).",
    "PROPOSITION",
    stmt("Cost of Dijkstra's algorithm.",
         [ln("On a digraph with $n$ vertices and $e$ arcs, Dijkstra's algorithm runs in $O(n^2)$ time with an array of $D$ values"),
          ln("and in $O(e\\log n)$ time with adjacency lists and a binary heap (for $e\\ge n-1$).", True),
          ln("If some arc costs are negative the algorithm may return wrong distances; the Bellman-Ford algorithm"),
          ln("handles them in $O(ne)$ time provided no negative-cost cycle is reachable.", True)],
         "IISc DSA notes 7.2.2; CLRS 24.1, 24.3"),
    "A dense network of a few branches, or a sparse one of hundreds: which bookkeeping makes Dijkstra fastest? And what breaks it?",
    ["<strong>$O(n^2)$ = $n$ scans of $n$.</strong> Dense graphs: cannot do better, since the input is $n^2$.",
     "<strong>$O(e\\log n)$ = one heap update per arc.</strong> Sparse graphs.",
     "<strong>$O(ne)$ = Bellman-Ford.</strong> The price of allowing negative arcs."])
story(c4, "COST", "The choice of priority queue sets Dijkstra's cost; negative weights need a different algorithm.",
      f=[(71003, "the proof"), (70906, "Fibonacci heaps")], n=[(71005, "shortest paths in DAGs")])

# ---------- 10.05 DAG shortest paths by DP ----------
L5 = {"s": (18, 60), "a": (70, 28), "b": (70, 92), "c": (130, 28), "d": (130, 92), "t": (190, 60)}
EDG = [("s", "a", 2), ("s", "b", 4), ("a", "c", 7), ("a", "d", 3), ("b", "c", 1), ("b", "d", 6), ("c", "t", 2), ("d", "t", 8)]
J = {"t": 0, "c": 2, "d": 8, "a": 9, "b": 3, "s": 7}
parts = []
for a, b, w in EDG:
    parts.append(road(*L5[a], *L5[b], w, r=9, ar=True, sz=6, t=0.3 if (a, b) in {("a", "d"), ("b", "c")} else 0.5, d=None if (a, b) in {("s", "b"), ("b", "c"), ("c", "t")} else "3 2",
                      w=1.15 if (a, b) in {("s", "b"), ("b", "c"), ("c", "t")} else 0.8))
for k, (x, y) in L5.items():
    parts.append(node(x, y, k, 8, GREY, 6.2))
    parts.append(N(x, y - 12 if y < 60 else (y + 18 if y > 60 else y - 13), f"J = {J[k]}", 5.6))
parts += [N(120, 126, "J(i) = min over arcs i → j of [ C(i, j) + J(j) ]", 6.2),
          N(120, 138, "solve from t backwards: O(n + e)", 6.2)]
c5 = card(TP, 5, "DAG / DP", "Shortest Paths in a DAG: J(i) = min [C(i, j) + J(j)]",
    parts,
    "A one-way network with no cycles, solved backwards from the destination t: each vertex's cost to go J is the best over its "
    "outgoing arcs of the arc cost plus the successor's J. The best route s → b → c → t costs 4 + 1 + 2 = 7.",
    ["<strong>Principle of optimality:</strong> a shortest path from $i$ to $t$ starts with some arc $i\\to j$ followed by a shortest path from $j$ to $t$.",
     "<strong>Recurrence:</strong> $J(t)=0$, $J(i)=\\min_{i\\to j}[C(i,j)+J(j)]$; acyclicity lets us evaluate it in reverse topological order.",
     "<strong>Cost:</strong> every arc is examined once: $O(n+e)$, and negative arc costs are allowed (no cycles, so no negative cycles)."],
    "$$J(t)=0,\\qquad J(i)=\\min_{(i,j)\\in E}\\big[C(i,j)+J(j)\\big]$$",
    "<strong>The van's one-way rounds.</strong> On the morning delivery the van only ever moves outward through the stages of the network "
    "and never loops back. Work out the cost to finish from the last stops first; each earlier stop just picks its best next stop.",
    "Running this backward recurrence on a graph with cycles: J(i) would depend on itself. It needs a DAG (or a stage graph), processed "
    "in reverse topological order.",
    "THEOREM",
    stmt("Shortest paths in a DAG.",
         [ln("Let $G$ be a directed acyclic graph with arc costs $C$ and destination $t$, and let $J(i)$ be the cost of a shortest path from $i$ to $t$."),
          ln("Then $J(t)=0$ and $J(i)=\\min_{(i,j)\\in E}[C(i,j)+J(j)]$."),
          ln("Evaluating $J$ in reverse topological order gives all shortest paths to $t$ in $O(n+e)$ time, for arbitrary arc costs.")],
         "IISc DSA notes 7.3; CLRS 24.2, 15.3"),
    "The van's morning round never loops back. How do you find the cheapest way through, working from the end?",
    ["<strong>$J(j)$ = cost to finish from $j$.</strong> Already known when $i$ is processed.",
     "<strong>$C(i,j)+J(j)$ = go to $j$ first.</strong> One candidate per outgoing arc.",
     "<strong>$\\min$ = principle of optimality.</strong> The tail of an optimal path is optimal."])
story(c5, "DAG / DP", "Dynamic programming on a DAG: the same principle of optimality drives Floyd's algorithm next.",
      f=[(71004, "Dijkstra's limits")], n=[(71006, "all pairs: Floyd"), (71104, "topological order")])

# ---------- 10.06 Floyd ----------
def mat(x, y, vals, hl=(), dark=(), c=16, sz=6):
    out = []
    for i, row in enumerate(vals):
        for j, v in enumerate(row):
            f = DARK if (i, j) in dark else (GREY if (i, j) in hl else "#ffffff")
            out.append(R(x + j * c, y + i * c, c, c, f, 0.7) + N(x + j * c + c / 2, y + i * c + c / 2 + 2.2, v, sz))
    return "".join(out)


A1 = [["0", "8", "5"], ["3", "0", "∞"], ["∞", "2", "0"]]
A2 = [["0", "8", "5"], ["3", "0", "8"], ["∞", "2", "0"]]
parts = [N(56, 16, "A₀ = costs", 6.2), mat(32, 24, A1, hl={(0, 0), (0, 1), (0, 2), (1, 0), (2, 0)}),
         arrow(90, 48, 120, 48, 0.9), N(105, 42, "k = 1", 5.8),
         N(158, 16, "A₁", 6.2), mat(134, 24, A2, hl={(0, 0), (0, 1), (0, 2), (1, 0), (2, 0)}, dark={(1, 2)}),
         N(220, 52, "2 → 1 → 3", 5.8, "end"), N(220, 62, "3 + 5 = 8", 5.8, "end"),
         N(56, 84, "row and column k fixed", 5.8),
         N(120, 104, "A_k[i, j] = min( A_k−1[i, j], A_k−1[i, k] + A_k−1[k, j] )", 6),
         N(120, 118, "paths with intermediate vertices in {1, …, k}", 6.2),
         N(120, 132, "three nested loops: O(n³)", 6.2)]
c6 = card(TP, 6, "FLOYD", "Floyd's Algorithm: All-Pairs Shortest Paths in O(n³)",
    parts,
    "Floyd's algorithm on 3 branches. After allowing branch 1 as a stopover (k = 1), the trip 2 → 3, impossible directly, becomes "
    "2 → 1 → 3 at 3 + 5 = 8. Row and column k never change in round k. After k = n every entry is a shortest distance.",
    ["<strong>Meaning:</strong> $A_k[i,j]$ = length of a shortest path from $i$ to $j$ whose intermediate vertices are all in $\\{1,\\dots,k\\}$; $A_0=C$.",
     "<strong>Recurrence:</strong> such a path either avoids $k$ ($A_{k-1}[i,j]$) or goes through $k$ once ($A_{k-1}[i,k]+A_{k-1}[k,j]$).",
     "<strong>Cost:</strong> $n$ rounds of $n^2$ updates: $\\Theta(n^3)$ time, one $n\\times n$ array in place; record $P[i,j]=k$ to recover paths. Negative arcs allowed, negative cycles not."],
    "$$A_k[i,j]=\\min\\big(A_{k-1}[i,j],\\ A_{k-1}[i,k]+A_{k-1}[k,j]\\big)$$",
    "<strong>A timetable between every pair of branches.</strong> First allow only direct routes. Then allow a stopover at branch 1, then "
    "at branches 1 or 2, and so on. Each round, every pair checks whether going via the newly allowed branch is faster.",
    "Putting the k loop innermost: k must be the outermost loop, because round k needs all of A_{k−1}. With k inside, entries are "
    "combined before their sub-paths are final.",
    "ALGORITHM",
    stmt("Floyd's algorithm.",
         [ln("Let $A_0[i,j]=C(i,j)$ (0 on the diagonal, $\\infty$ if no arc). For $k=1,\\dots,n$ and all $i,j$:"),
          ln("$A_k[i,j]=\\min(A_{k-1}[i,j],\\,A_{k-1}[i,k]+A_{k-1}[k,j])$.", True),
          ln("$A_k[i,j]$ is the cost of a shortest path from $i$ to $j$ with intermediate vertices in $\\{1,\\dots,k\\}$; $A_n$ gives all shortest paths."),
          ln("The algorithm takes $\\Theta(n^3)$ time and works in place in one array.")],
         "IISc DSA notes 7.4; CLRS 25.2"),
    "You want a timetable of the fastest van trip between every pair of branches. How do you build it, one stopover at a time?",
    ["<strong>$A_{k-1}[i,j]$ = don't use $k$.</strong> The best path so far.",
     "<strong>$A_{k-1}[i,k]+A_{k-1}[k,j]$ = via $k$.</strong> Two halves that themselves avoid $k$.",
     "<strong>$\\min$ over $n$ rounds = $\\Theta(n^3)$.</strong> Same as $n$ Dijkstras on a dense graph, much simpler."])
story(c6, "FLOYD", "Dynamic programming over allowed stopovers; replacing min/+ by or/and gives Warshall's algorithm.",
      f=[(71005, "the principle of optimality")], n=[(71007, "Warshall's transitive closure")])

# ---------- 10.07 Warshall ----------
B0 = [["0", "1", "0"], ["0", "0", "1"], ["1", "0", "0"]]
B3 = [["1", "1", "1"], ["1", "1", "1"], ["1", "1", "1"]]
parts = [branch(30, 40, "1", 18, 12), branch(90, 40, "2", 18, 12), branch(60, 92, "3", 18, 12),
         road(30, 40, 90, 40, None, ar=True), road(90, 40, 60, 92, None, ar=True), road(60, 92, 30, 40, None, ar=True),
         N(144, 16, "A₀", 6.2), mat(120, 24, B0), N(208, 16, "A₃ = closure", 6.2), mat(184, 24, B3),
         N(176, 86, "a cycle: everyone reaches everyone", 5.8),
         N(120, 118, "A_k[i, j] = A_k−1[i, j] or ( A_k−1[i, k] and A_k−1[k, j] )", 6),
         N(120, 132, "is there any route from i to j?  O(n³)", 6.2)]
c7 = card(TP, 7, "WARSHALL", "Warshall's Algorithm: Transitive Closure in O(n³)",
    parts,
    "Can the van get from branch i to branch j at all? Warshall's algorithm runs Floyd's scheme with “or” and “and” instead of “min” "
    "and “+”. Here the three routes form a cycle, so every branch can reach every other: the closure is all 1s.",
    ["<strong>Transitive closure:</strong> $A^*[i,j]=1$ iff there is a path of length $\\ge1$ from $i$ to $j$.",
     "<strong>Recurrence:</strong> $A_k[i,j]=A_{k-1}[i,j]\\lor(A_{k-1}[i,k]\\land A_{k-1}[k,j])$, starting from the adjacency matrix; $\\Theta(n^3)$, or $O(n(n+e))$ by a DFS from every vertex.",
     "<strong>Incremental:</strong> adding one arc $u\\to v$ to a closure only needs $A[i,j]\\leftarrow A[i,j]\\lor(A[i,u]\\land A[v,j])$: $O(n^2)$, not a fresh $O(n^3)$."],
    "$$A_k[i,j]=A_{k-1}[i,j]\\ \\lor\\ \\big(A_{k-1}[i,k]\\land A_{k-1}[k,j]\\big)$$",
    "<strong>Which branches can send books to which.</strong> Before planning times, the library wants to know only whether a book at "
    "branch i can reach branch j by any chain of van routes. The same stopover-by-stopover table answers it with yes/no entries.",
    "Recomputing the closure from scratch after each new arc: one new arc u → v adds exactly the pairs (i, j) with i reaching u and v "
    "reaching j, an O(n²) update (a quiz-2 trap on incremental closure).",
    "ALGORITHM",
    stmt("Warshall's algorithm.",
         [ln("Let $A_0$ be the adjacency matrix of $G$. For $k=1,\\dots,n$ and all $i,j$:"),
          ln("$A_k[i,j]=A_{k-1}[i,j]\\lor(A_{k-1}[i,k]\\land A_{k-1}[k,j])$.", True),
          ln("Then $A_n[i,j]=1$ exactly when $G$ has a path from $i$ to $j$; the algorithm takes $\\Theta(n^3)$ time.")],
         "IISc DSA notes 7.5; CLRS 25.2"),
    "Before planning any times, which branches can send a book to which, by any chain of van routes?",
    ["<strong>$A_{k-1}[i,j]$ = reachable already.</strong> Without stopping at $k$.",
     "<strong>$A_{k-1}[i,k]\\land A_{k-1}[k,j]$ = reachable via $k$.</strong> Reach $k$, then continue.",
     "<strong>$\\lor$ = either way.</strong> Floyd's min and + become or and and."])
story(c7, "WARSHALL", "Reachability closes the shortest-path arc; graph search answers the same question for one source in O(n + e).",
      f=[(71006, "Floyd")], n=[(71101, "depth-first search")])
