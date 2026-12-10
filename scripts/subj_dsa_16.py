"""DSA topic 16: NP-completeness: tractable vs intractable problems, decision vs optimisation, P and NP (certificates),
polynomial-time reductions, NP-hard and NP-complete problems and Cook's theorem.
Library picture: packing the book van (bin packing / knapsack) and planning its tour of the branches (TSP): easy to check
a proposed plan, apparently hard to find the best one."""
from dsa_lib import *

SUBJECT = "DSA"
TP = 16

# ---------- 16.01 Tractable vs intractable ----------
rows = [("n", "n²", "n³", "2ⁿ", "n!"), ("10", "100", "1000", "1024", "3.6·10⁶"), ("20", "400", "8000", "10⁶", "2.4·10¹⁸"),
        ("50", "2500", "1.3·10⁵", "10¹⁵", "3·10⁶⁴"), ("100", "10⁴", "10⁶", "10³⁰", "9·10¹⁵⁷")]
xs = [30, 72, 112, 156, 204]
parts = []
for i, r in enumerate(rows):
    y = 20 + i * 15
    if i == 0:
        parts.append(L(12, y + 4, 230, y + 4, 0.7))
    for j, v in enumerate(r):
        parts.append(N(xs[j], y, v, 6.2))
parts += [R(136, 10, 92, 72, "none", 0.6, 3, d="3 2"),
          N(120, 104, "polynomial: tractable · exponential: intractable", 6.2),
          N(120, 118, "a 1000× faster machine: n² grows 31×, 2ⁿ adds 10", 6.2),
          N(120, 132, "no polynomial algorithm known for TSP, knapsack, …", 6.2)]
c1 = card(TP, 1, "TRACTABILITY", "Tractable and Intractable Problems: Polynomial Versus Exponential Time",
    parts,
    "Step counts for growing n. Polynomial counts stay manageable; exponential and factorial counts (dashed box) explode, so a problem "
    "whose best algorithm is exponential becomes hopeless beyond small inputs, whatever the hardware.",
    ["<strong>Tractable:</strong> solvable by an algorithm running in time $O(n^k)$ for some constant $k$ (the class P); intractable: no polynomial-time algorithm exists, or none is known.",
     "<strong>Why polynomial:</strong> a 1000-fold faster machine multiplies the solvable size by $1000^{1/k}$ for $n^k$, but only adds $\\log_2 1000\\approx10$ for $2^n$.",
     "<strong>Examples:</strong> sorting, shortest paths, MST are in P; TSP, subset sum, 0/1 knapsack, bin packing, job-shop scheduling, satisfiability have no known polynomial algorithm."],
    "$$\\text{tractable: } T(n)=O(n^k);\\qquad 2^{n+10}\\approx 1000\\cdot 2^n\\ \\text{(a 1000× machine adds only 10)}$$",
    "<strong>Two jobs at the library.</strong> Sorting a day's returns takes about $n\\log n$ steps, easy for any $n$. Choosing the best way to "
    "pack the van, or the best order to visit branches, seems to need trying a huge number of combinations: double the branches and "
    "the work squares.",
    "Calling an n¹⁰⁰ algorithm practical, or a 2ⁿ one hopeless at n = 20: tractability is an asymptotic classification. Its point is the "
    "growth: polynomial-time problems scale with faster machines, exponential ones do not.",
    "DEFINITION",
    stmt("Tractable and intractable problems.",
         [ln("A problem is tractable if it can be solved by an algorithm whose running time is $O(n^k)$ for some constant $k$,"),
          ln("$n$ being the input size; the class of such decision problems is P.", True),
          ln("A problem is intractable if no polynomial-time algorithm solves it. For many important problems (TSP, knapsack,"),
          ln("bin packing, satisfiability) no polynomial-time algorithm is known and none is believed to exist.", True)],
         "IISc DSA notes 10.1; Garey–Johnson 1.3"),
    "Sorting returns is easy for any cart size, but packing the van optimally seems hopeless for many books. What separates the two?",
    ["<strong>$O(n^k)$ = polynomial.</strong> The working definition of efficient.",
     "<strong>$2^{n+10}$ = exponential growth.</strong> Faster hardware buys almost nothing.",
     "<strong>No known algorithm ≠ proof none exists.</strong> That gap is the P vs NP question."])
story(c1, "TRACTABILITY", "The last topic asks which problems have efficient algorithms at all.",
      f=[(70103, "growth rates"), (71206, "the TSP")], n=[(71602, "decision versus optimisation")])

# ---------- 16.02 Decision vs optimisation ----------
parts = [R(14, 20, 100, 44, GREY, 0.8, 3), N(64, 34, "optimisation:", 6.2), N(64, 46, "the cheapest tour?", 6.2),
         N(64, 58, "(output: a tour)", 5.8),
         R(126, 20, 100, 44, "#ffffff", 0.8, 3), N(176, 34, "decision:", 6.2), N(176, 46, "a tour of cost ≤ B?", 6.2),
         N(176, 58, "(output: yes / no)", 5.8),
         arrow(114, 36, 126, 36, 0.8), arrow(126, 50, 114, 50, 0.8),
         N(120, 84, "decision easy ⇐ optimisation easy: compare with B", 6),
         N(120, 96, "optimisation easy ⇐ decision easy: binary search on B", 6),
         N(120, 114, "so complexity theory studies yes/no problems", 6.2),
         N(120, 128, "a yes-instance is a string; the problem is a language", 6.2)]
c2 = card(TP, 2, "DECISION", "Decision Versus Optimisation Problems",
    parts,
    "The optimisation question asks for the cheapest van tour; the decision version asks only whether some tour costs at most B. Each "
    "reduces to the other with polynomial overhead (compare with B; binary search on B), so theory can work with yes/no problems.",
    ["<strong>Decision problem:</strong> a question with answer yes or no for each instance, e.g. “does $G$ have a tour of cost $\\le B$?”; formally the set (language) of yes-instances.",
     "<strong>Optimisation problem:</strong> find a feasible solution of minimum (maximum) cost, e.g. the cheapest tour.",
     "<strong>Equivalence:</strong> an optimum answers the decision question at once; conversely, binary search over $B$ (with integer costs) uses polynomially many decision calls to find the optimum value."],
    "$$\\text{OPT}\\le B\\iff \\text{answer yes};\\qquad \\text{binary search: } O(\\log(\\text{max cost}))\\ \\text{decision calls}$$",
    "<strong>Asking the yes/no question.</strong> Instead of “what is the cheapest round for the van?”, ask “is there a round under 3 hours?”. "
    "If you could answer that quickly, you could find the cheapest time by halving the bound repeatedly.",
    "Assuming the decision version is easier in a useful sense: if the optimisation problem is hard, so is the decision version, up to "
    "polynomial factors. That is why NP-completeness results for decision problems transfer to optimisation.",
    "DEFINITION",
    stmt("Decision and optimisation problems.",
         [ln("A decision problem asks, for each instance, a question whose answer is yes or no; its yes-instances form a language over an alphabet."),
          ln("An optimisation problem asks for a feasible solution of minimum or maximum cost."),
          ln("With integer costs, an optimisation problem can be solved by polynomially many calls to its decision version"),
          ln("(“is there a solution of cost at most $B$?”), and conversely.", True)],
         "IISc DSA notes 10.2; Garey–Johnson 2.1"),
    "Instead of “what is the cheapest round for the van?”, you can only ask “is there a round under B hours?”. Is that enough?",
    ["<strong>OPT $\\le B$ = the yes/no form.</strong> One threshold per question.",
     "<strong>Binary search on $B$.</strong> Logarithmic in the range of costs: polynomial in the input size.",
     "<strong>Languages.</strong> Yes/no problems are sets of strings, which P and NP classify."])
story(c2, "DECISION", "Recasting problems as yes/no questions lets P and NP be defined cleanly.",
      f=[(71601, "tractability")], n=[(71603, "P and NP")])

# ---------- 16.03 P and NP ----------
parts = [E(120, 62, 96, 50, 0, "#ffffff", 0.8), E(88, 70, 50, 32, 0, GREY, 0.8),
         N(150, 34, "NP: checkable in poly time", 6),
         N(88, 64, "P: solvable in", 6), N(88, 74, "polynomial time", 6),
         N(176, 56, "TSP, SAT,", 6), N(176, 66, "knapsack,", 6), N(176, 76, "bin packing", 6),
         N(120, 126, "certificate: a proposed van plan; check it in O(n)", 6.2),
         N(120, 138, "P ⊆ NP; whether P = NP is open", 6.2)]
c3 = card(TP, 3, "P AND NP", "P and NP: Solving Versus Checking a Certificate in Polynomial Time",
    parts,
    "P holds the yes/no problems that can be solved in polynomial time. NP holds those whose yes-answers can be checked in polynomial "
    "time given a short certificate, like a proposed van round: just add up its times. Every P problem is in NP; nobody knows whether P = NP.",
    ["<strong>P:</strong> decision problems decided by a deterministic algorithm in time polynomial in the input size.",
     "<strong>NP:</strong> decision problems for which every yes-instance has a certificate of polynomial length that a polynomial-time algorithm can verify (equivalently: solvable by a nondeterministic algorithm in polynomial time).",
     "<strong>Examples:</strong> TSP (certificate: the tour), SAT (an assignment), subset sum (the subset) are in NP; $P\\subseteq NP$, and $P\\stackrel?=NP$ is the central open question."],
    "$$x\\in L\\iff \\exists\\,c,\\ |c|\\le p(|x|):\\ V(x,c)=\\text{yes},\\quad V \\text{ polynomial-time}$$",
    "<strong>Checking a proposed plan.</strong> A volunteer hands in a van round claimed to take under 3 hours. Checking it is easy: follow "
    "the round and add the times. Finding such a round yourself may require trying a vast number of orders. NP is the class where "
    "checking is easy.",
    "Reading NP as “not polynomial”: it means nondeterministic polynomial, polynomial-time checkable. Every problem in P is in NP, and "
    "for an NP problem only the yes-answers need short certificates.",
    "DEFINITION",
    stmt("The classes P and NP.",
         [ln("P is the class of decision problems solvable by a deterministic algorithm in polynomial time."),
          ln("NP is the class of decision problems $L$ for which there are a polynomial $p$ and a polynomial-time algorithm $V$ such that"),
          ln("$x\\in L$ if and only if $V(x,c)$ accepts for some certificate $c$ with $|c|\\le p(|x|)$.", True),
          ln("$P\\subseteq NP$; whether $P=NP$ is unknown.")],
         "IISc DSA notes 10.3; CLRS 34.1, 34.2"),
    "A volunteer hands in a van round claimed to take under 3 hours. Is checking that claim easier than finding such a round?",
    ["<strong>$c$ = the certificate.</strong> A proposed solution, of polynomial length.",
     "<strong>$V(x,c)$ = the checker.</strong> Runs in polynomial time.",
     "<strong>$\\exists c$ = some certificate works.</strong> Only yes-instances need one."])
story(c3, "P AND NP", "NP collects the problems with easily checked answers; reductions compare their difficulty.",
      f=[(71602, "decision problems")], n=[(71604, "polynomial reductions")])

# ---------- 16.04 Reductions ----------
parts = [R(14, 40, 40, 24, GREY, 0.8, 3), N(34, 55, "x of A", 6.2),
         arrow(54, 52, 80, 52, 0.9), R(80, 36, 56, 32, "#ffffff", 0.8, 3), N(108, 50, "transform f", 6), N(108, 60, "poly time", 5.8),
         arrow(136, 52, 162, 52, 0.9), R(162, 40, 36, 24, "#ffffff", 0.8, 3), N(180, 55, "f(x)", 6.2),
         arrow(198, 52, 214, 52, 0.9), N(222, 55, "B", 6.6),
         N(120, 24, "A ≤p B", 7),
         N(120, 88, "x is a yes-instance of A ⇔ f(x) is one of B", 6.2),
         N(120, 104, "B in P ⇒ A in P · A hard ⇒ B hard", 6.2),
         N(120, 118, "≤p is transitive: chains of reductions", 6.2),
         N(120, 132, "e.g. Hamiltonian cycle ≤p TSP (weights 1 and 2)", 6.2)]
c4 = card(TP, 4, "REDUCTIONS", "Polynomial-Time Reductions: A ≤p B Means B Is at Least as Hard",
    parts,
    "A reduction turns any instance x of problem A, in polynomial time, into an instance f(x) of problem B with the same yes/no answer. "
    "Then a fast algorithm for B gives one for A, and if A is hard, B must be at least as hard.",
    ["<strong>Definition:</strong> $A\\le_p B$ if there is a polynomial-time computable $f$ with $x\\in A\\iff f(x)\\in B$ for every instance $x$.",
     "<strong>Use:</strong> if $A\\le_p B$ and $B\\in P$ then $A\\in P$; contrapositively, if $A$ is hard then $B$ is hard. $\\le_p$ is transitive.",
     "<strong>Example:</strong> Hamiltonian cycle $\\le_p$ TSP: give edges of $G$ weight 1, non-edges weight 2; $G$ has a Hamiltonian cycle iff there is a tour of cost $\\le n$."],
    "$$A\\le_p B:\\ \\ x\\in A\\iff f(x)\\in B,\\qquad T_A(n)\\le T_f(n)+T_B\\big(p(n)\\big)$$",
    "<strong>Rephrasing one library problem as another.</strong> “Can the van visit every branch along existing roads, each once?” becomes "
    "“is there a round of total cost at most n?” by charging 1 for real roads and 2 for imaginary ones. Any fast round-planner would "
    "then answer the first question too.",
    "Reducing in the wrong direction: to show a new problem B is hard, reduce a known hard problem A to B (A ≤p B), not B to A. "
    "Reducing B to an easy problem proves B easy; reducing it to a hard one proves nothing.",
    "DEFINITION",
    stmt("Polynomial-time reductions.",
         [ln("A decision problem $A$ reduces to $B$ in polynomial time, $A\\le_p B$, if there is a function $f$ computable in polynomial time"),
          ln("such that for every instance $x$, $x$ is a yes-instance of $A$ if and only if $f(x)$ is a yes-instance of $B$.", True),
          ln("If $A\\le_p B$ and $B\\in P$, then $A\\in P$. If $A\\le_p B$ and $B\\le_p C$, then $A\\le_p C$.")],
         "IISc DSA notes 10.4; CLRS 34.3 (Lemma 34.3)"),
    "How can a fast van-round planner be used to answer “can the van visit every branch along existing roads, once each”?",
    ["<strong>$f$ = the translation.</strong> Polynomial time, answer-preserving.",
     "<strong>$T_B(p(n))$ = solve the translated instance.</strong> Polynomial if $B$ is.",
     "<strong>Direction matters.</strong> Known-hard $\\le_p$ new problem proves the new one hard."])
story(c4, "REDUCTIONS", "Reductions order problems by difficulty; at the top of NP sit the NP-complete problems.",
      f=[(71603, "P and NP")], n=[(71605, "NP-complete problems")])

# ---------- 16.05 NP-complete, Cook ----------
nodes = {"SAT": (120, 18), "3-SAT": (120, 44), "CLIQUE": (56, 72), "VC": (56, 100), "HAM": (184, 72), "TSP": (184, 100),
         "SUBSET": (120, 72), "KNAP": (120, 100)}
labs = {"SAT": "SAT", "3-SAT": "3-SAT", "CLIQUE": "clique", "VC": "vertex cover", "HAM": "Ham. cycle", "TSP": "TSP",
        "SUBSET": "subset sum", "KNAP": "knapsack"}
parts = []
for a, b in [("SAT", "3-SAT"), ("3-SAT", "CLIQUE"), ("CLIQUE", "VC"), ("3-SAT", "HAM"), ("HAM", "TSP"), ("3-SAT", "SUBSET"), ("SUBSET", "KNAP")]:
    (x1, y1), (x2, y2) = nodes[a], nodes[b]
    parts.append(arrow(x1, y1 + 6, x2, y2 - 6, 0.7))
for k, (x, y) in nodes.items():
    w = len(labs[k]) * 3.4 + 8
    parts.append(R(f1(x - w / 2), y - 6, f1(w), 12, GREY if k == "SAT" else "#ffffff", 0.8, 2) + N(x, y + 2.2, labs[k], 5.8))
parts += [N(14, 18, "Cook:", 6, "start"), N(14, 28, "SAT is", 6, "start"), N(14, 38, "NP-complete", 6, "start"),
          N(120, 124, "NP-complete: in NP and every NP problem ≤p it", 6.2),
          N(120, 136, "one polynomial algorithm for any ⇒ P = NP", 6.2)]
c5 = card(TP, 5, "NP-COMPLETE", "NP-Hard and NP-Complete Problems: Cook's Theorem and Chains of Reductions",
    parts,
    "Cook's theorem makes SAT the first NP-complete problem: every NP problem reduces to it. Chains of reductions from SAT then prove other "
    "problems NP-complete: 3-SAT, clique, vertex cover, Hamiltonian cycle, TSP, subset sum, knapsack. A polynomial algorithm for any one would give P = NP.",
    ["<strong>NP-hard:</strong> $B$ is NP-hard if $A\\le_p B$ for every $A\\in NP$; NP-complete if moreover $B\\in NP$.",
     "<strong>Cook's theorem:</strong> satisfiability of Boolean formulas (SAT) is NP-complete; it was proved by encoding any polynomial-time verifier's computation as a formula.",
     "<strong>Method:</strong> to show $B$ NP-complete, show $B\\in NP$ and $A\\le_p B$ for one known NP-complete $A$. If any NP-complete problem is in P, then $P=NP$."],
    "$$B\\ \\text{NP-complete}\\iff B\\in NP\\ \\text{and}\\ \\forall A\\in NP:\\ A\\le_p B$$",
    "<strong>Why the van planner should not wait for a perfect algorithm.</strong> Packing the van (bin packing, knapsack) and planning its round "
    "(TSP) are NP-complete. A fast exact method for either would crack thousands of famous problems at once, so the library settles for "
    "heuristics and bounds, as on the TSP card.",
    "Calling every NP-hard problem NP-complete: an NP-hard problem need not be in NP (optimisation versions, or harder problems). And "
    "NP-complete does not mean “no algorithm”: exponential exact algorithms exist; only polynomial ones are unknown.",
    "THEOREM",
    stmt("NP-completeness.",
         [ln("A decision problem $B$ is NP-hard if every problem in NP reduces to $B$ in polynomial time, and NP-complete if also $B\\in NP$."),
          ln("Cook's theorem: the satisfiability problem SAT is NP-complete."),
          ln("If $A$ is NP-complete, $B\\in NP$ and $A\\le_p B$, then $B$ is NP-complete. If some NP-complete problem is in P, then $P=NP$.")],
         "IISc DSA notes 10.5; CLRS 34.3–34.5; Cook (1971)"),
    "Packing the van and planning its round are NP-complete. What would a fast exact algorithm for either one imply?",
    ["<strong>$B\\in NP$ = answers are checkable.</strong> The membership half.",
     "<strong>$\\forall A\\in NP:\\ A\\le_p B$ = hardest in NP.</strong> Shown via one known NP-complete problem and transitivity.",
     "<strong>Any in P ⇒ P = NP.</strong> Why NP-complete problems are believed intractable."])
story(c5, "NP-COMPLETE", "The end of the course: some problems seem to need exponential time, and reductions show which.",
      f=[(71604, "reductions"), (71206, "TSP heuristics and bounds")])
