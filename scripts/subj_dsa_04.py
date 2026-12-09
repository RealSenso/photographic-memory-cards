"""DSA topic 04: skip lists (structure, search and insert, expected O(log n) search cost, choice of p).
Library picture: one long aisle of books in call-number order, with express signs at random books: level-2 signs point to the
next level-2 sign, level-3 signs skip further. A search walks along the highest signs and steps down when it would overshoot."""
from dsa_lib import *

SUBJECT = "DSA"
TP = 4

KEYS = [3, 6, 7, 9, 12, 17, 19, 21, 25, 26]
LEV = [1, 3, 1, 2, 1, 4, 1, 2, 1, 3]


def skiplist(x0=24, base=104, dx=19, dy=14, hl_path=(), sz=6, keys=KEYS, lev=LEV, maxl=4):
    """aisle of books with express-sign towers; returns svg; hl_path = list of (node index or -1 for header, level)"""
    out = []
    xs = [x0 + (i + 1) * dx for i in range(len(keys))]
    hx = x0
    out.append(R(hx - 6, base - maxl * dy, 12, maxl * dy, LIGHT, 0.8))
    out.append(N(hx, base + 10, "hdr", 5.6))
    end = xs[-1] + dx
    out.append(R(end - 5, base - maxl * dy, 10, maxl * dy, LIGHT, 0.8) + N(end, base + 10, "NIL", 5.6))
    for i, (k, l) in enumerate(zip(keys, lev)):
        out.append(R(xs[i] - 5, base - l * dy, 10, l * dy, GREY if (i, 0) in hl_path else "#ffffff", 0.8))
        out.append(N(xs[i], base + 10, k, sz))
    for level in range(1, maxl + 1):
        y = base - level * dy + dy / 2
        prev = hx + 6
        for i, l in enumerate(lev):
            if l >= level:
                out.append(ptr(prev, y, xs[i] - 6, y, 0.6))
                prev = xs[i] + 5
        out.append(ptr(prev, y, end - 6, y, 0.6))
    return "".join(out), xs


# ---------- 4.01 Structure ----------
sl, xs = skiplist()
c1 = card(TP, 1, "PROBABILISTIC BALANCE", "Skip Lists: Express Signs Over a Sorted List",
    [N(120, 12, "one aisle in call-number order, signs of random height", 6.4), sl,
     N(120, 130, "a book is level i with chance pᶦ⁻¹(1 − p); p = ½: half level 1,", 6.2),
     N(120, 139, "a quarter level 2, an eighth level 3, …", 6.2)],
    "Ten books in order along one aisle. Each carries a sign of random height; a level-i pointer jumps to the next sign of height i or more. "
    "With p = ½, about half the signs reach level 2 and a quarter level 3, as in a perfectly balanced scheme but without enforcing it.",
    ["<strong>Idea:</strong> if every $2^i$-th node had a pointer $2^i$ ahead, search would take $\\lceil\\log_2n\\rceil$ steps, but inserts would have to relabel levels.",
     "<strong>Skip list:</strong> each node's level is chosen at random on insertion ($\\Pr[\\text{level}\\ge i]=p^{i-1}$); its $i$-th pointer goes to the next node of level $\\ge i$.",
     "<strong>Balance by chance:</strong> no rebalancing ever; bad level patterns are possible but very unlikely (Pugh: with 250+ elements, a search 3 times slower than expected has probability below $10^{-6}$)."],
    "$$\\Pr[\\text{level}(x)\\ge i]=p^{\\,i-1},\\qquad \\mathbb E[\\#\\text{nodes of level}\\ge i]=n\\,p^{\\,i-1}$$",
    "<strong>Express signs in a long aisle.</strong> Along a 300-metre aisle, a reader walking book by book takes ages. Put express signs above "
    "some books, pointing to the next express sign; over some of those, longer-range signs. Deciding the height of each new sign by coin "
    "flips keeps the proportions right without ever re-planning the signs.",
    "Thinking a skip list guarantees O(log n): the bound is on the expected cost, over the random levels; the worst case is O(n). "
    "But no input order is bad (unlike a plain BST), because the levels do not depend on the keys.",
    "DEFINITION",
    stmt("Skip list.",
         [ln("A skip list is a sorted linked list in which each node has a level $\\ge 1$, chosen at random when the node is inserted:"),
          ln("level $\\ge i$ with probability $p^{i-1}$, independently, up to MaxLevel.", True),
          ln("A level-$i$ node has $i$ forward pointers; its $j$-th pointer leads to the next node of level $\\ge j$."),
          ln("A header of level MaxLevel starts every list; all lists end in NIL, a key larger than any legal key.")],
         "IISc DSA notes 3.8; Pugh (1990)"),
    "A 300-metre aisle of books in order. How do signs of random height let a reader skip most of it, without anyone planning them?",
    ["<strong>$p^{i-1}$ = $i-1$ coin flips in a row.</strong> Flip until tails; the number of heads + 1 is the level.",
     "<strong>$np^{i-1}$ = how many signs reach level $i$.</strong> Each level is a sparser copy of the one below.",
     "<strong>Pointer to the next node of level $\\ge i$.</strong> Inserting a node changes only the pointers that cross it; no other level changes."])
story(c1, "SKIP LIST", "A dictionary that keeps keys in order like a list but searches like a balanced tree, using coin flips instead of rotations.",
      f=[(70202, "the linked list underneath"), (70301, "the dictionary operations")], n=[(70402, "search and insert"), (70801, "balance enforced deterministically instead")])

# ---------- 4.02 Search and insert ----------
path = [(-1, 4), (-1, 3), (1, 3), (1, 2), (3, 2), (3, 1)]
sl, xs = skiplist(hl_path=[(1, 0), (3, 0)])
pts = [(24, 104 - 4 * 14 + 7), (24, 104 - 3 * 14 + 7), (xs[1], 104 - 3 * 14 + 7), (xs[1], 104 - 2 * 14 + 7),
       (xs[3], 104 - 2 * 14 + 7), (xs[3], 104 - 14 + 7), (xs[4] - 6, 104 - 14 + 7)]
c2 = card(TP, 2, "SEARCH", "Skip List Search and Insert: Right Until You Would Overshoot, Then Down",
    [N(120, 12, "search 12: the walk drops a level when the next sign is too far", 6.4), sl,
     poly([(x, y - 2.5) for x, y in pts], 1.2, "3 2"),
     N(120, 130, "update[i] = last node left of 12 on level i: 9, 9, 6, hdr", 6.2),
     N(120, 139, "insert: draw a random level, splice after update[1 … level]", 6.2)],
    "Searching for 12: from the header's top pointer the walk would overshoot (17), so it drops; at level 3 it moves to 6, at level 2 "
    "to 9, at level 1 it stops before 12. The last node visited on each level is update[i]; an insert splices the new node after them.",
    ["<strong>Search:</strong> start at the header's top level; at each level move forward while the next key $\\lt$ searchkey, then go down; at level 1 the next node is the answer or the key is absent.",
     "<strong>update[ ]:</strong> update$[i]$ = the rightmost node of level $\\ge i$ left of the target, recorded on the way down.",
     "<strong>Insert / delete:</strong> search, then splice: for $i\\le$ newLevel set $x.\\text{fwd}[i]=\\text{update}[i].\\text{fwd}[i]$ and update$[i].\\text{fwd}[i]=x$; raise the list level if needed."],
    "$$\\textbf{while } x.\\text{fwd}[i].\\text{key}\\lt k:\\ x\\leftarrow x.\\text{fwd}[i];\\qquad \\text{update}[i]\\leftarrow x;\\ \\ i\\leftarrow i-1$$",
    "<strong>Finding call number 12 in the aisle.</strong> Follow the longest-range signs as long as they don't take you past 12; when the next "
    "one would, look at the next lower sign at the same spot. You end just in front of 12. To shelve a new book there, re-point exactly "
    "the signs you stopped at.",
    "Moving forward while next.key ≤ key instead of < key: the search then passes the target on level 1 and must look back. "
    "And after deleting the tallest node, the list's level must be lowered while the header's top pointer is NIL.",
    "ALGORITHM",
    stmt("Skip list search and insertion.",
         [ln("Search$(k)$: $x\\leftarrow$ header; for $i=$ level down to 1: while $x.\\text{fwd}[i].\\text{key}\\lt k$ do $x\\leftarrow x.\\text{fwd}[i]$."),
          ln("Then $x\\leftarrow x.\\text{fwd}[1]$; report found iff $x.\\text{key}=k$.", True),
          ln("Insert$(k)$: as Search, recording update$[i]=x$ before descending from level $i$;"),
          ln("if $k$ is absent, draw newLevel; if newLevel $\\gt$ level, set update$[i]=$ header for the new levels;", True),
          ln("make node $x$; for $i=1..$newLevel: $x.\\text{fwd}[i]\\leftarrow$ update$[i].\\text{fwd}[i]$, update$[i].\\text{fwd}[i]\\leftarrow x$.", True)],
         "IISc DSA notes 3.8.1; Pugh (1990)"),
    "You want call number 12 in the long aisle. When do you follow an express sign, and when do you look at a lower one?",
    ["<strong>$x.\\text{fwd}[i].\\text{key}\\lt k$ = the sign does not overshoot.</strong> Strictly less, so the walk stops in front of $k$.",
     "<strong>update$[i]\\leftarrow x$ = where level $i$ was left.</strong> Exactly the pointers that a new node at this place must take over.",
     "<strong>$i\\leftarrow i-1$ = step down a level.</strong> The same place, a shorter-range sign; at level 1 the next node decides."])
story(c2, "SEARCH PATH", "Search, insert and delete share one walk; its length is what the analysis bounds.",
      f=[(70401, "the levels being walked")], n=[(70403, "how long the walk is on average")])

# ---------- 4.03 Expected cost ----------
parts = [N(120, 12, "analyse the path backwards: up when possible, else left", 6.4)]
stairs = [(200, 120), (200, 106), (176, 106), (152, 106), (152, 92), (152, 78), (128, 78), (128, 64), (104, 64), (80, 64), (80, 50), (80, 36)]
parts.append(poly(stairs, 1.1))
for (xa, ya), (xb, yb) in zip(stairs, stairs[1:]):
    if xa != xb:
        parts.append(N((xa + xb) / 2, ya - 3, "left", 5.4))
parts += [N(204, 121, "start", 5.8, "start"), N(76, 36, "level L(n)", 5.8, "end"),
          N(84, 112, "each step: up with chance p,", 6.2, "start"), N(84, 121, "left with chance 1 − p", 6.2, "start"),
          N(120, 134, "C(k) = p(1 + C(k−1)) + (1 − p)(1 + C(k))  ⇒  C(k) = k/p", 6.4),
          N(100, 30, "then ≤ 1/(1 − p) more levels", 6, "start"), N(100, 39, "and ≤ 1/p sideways steps", 6, "start")]
c3 = card(TP, 3, "EXPECTED COST", "Expected Search Cost in a Skip List: O(log n)",
    parts,
    "Read backwards, the search path climbs from level 1: at each node it goes up with chance p (the node is taller) or left with chance "
    "1 − p. Climbing k levels takes k/p steps on average; with L(n) = log_{1/p} n levels the total is O(log n).",
    ["<strong>Climb:</strong> $C(k)=p\\,(1+C(k-1))+(1-p)\\,(1+C(k))$, $C(0)=0$, gives $C(k)=k/p$ expected steps to climb $k$ levels.",
     "<strong>Start level:</strong> $L(n)=\\log_{1/p}n$; climbing from 1 to $L(n)$ costs at most $(L(n)-1)/p$.",
     "<strong>Rest:</strong> at most $1/p$ expected left moves among the $\\approx 1/p$ nodes of level $\\ge L(n)$, and at most $1/(1-p)$ further levels: total $\\le L(n)/p+1/(1-p)+1=O(\\log n)$."],
    "$$\\mathbb E[\\text{search cost}]\\le\\frac{L(n)}{p}+\\frac1{1-p}+1,\\qquad L(n)=\\log_{1/p}n$$",
    "<strong>Walking the route backwards.</strong> Trace your route from the book back to the aisle entrance. At each sign, either it is taller "
    "(you would have come down here, so go up) or it is not (you came from the left). With p = ½, every second step goes up, so "
    "reaching the top level $\\log_2 n$ takes about $2\\log_2 n$ steps.",
    "Bounding by the worst case: a single search can take Θ(n) if the levels come out badly; the O(log n) is an expectation over the "
    "coin flips (and holds with high probability). It does not depend on the order in which keys were inserted.",
    "THEOREM",
    stmt("Expected search cost of a skip list.",
         [ln("In a skip list of $n$ elements with level probability $p$, let $L(n)=\\log_{1/p}n$."),
          ln("Climbing $k$ levels backwards along a search path in an infinite list takes $C(k)=k/p$ expected steps."),
          ln("The expected length of a search path is at most"),
          ln("$\\dfrac{L(n)}{p}+\\dfrac{1}{1-p}+1=O(\\log n)$,", True),
          ln("and the same bound governs Insert and Delete, which add work proportional to the new node's level.")],
         "IISc DSA notes 3.9-3.9.1; Pugh (1990)"),
    "Trace a search backwards from the book to the aisle entrance. At each sign, do you go up or left, and with what chance?",
    ["<strong>$L(n)/p$ = climbing to the busy top.</strong> $L(n)$ levels, each taking $1/p$ steps on average.",
     "<strong>$1/(1-p)$ = the few levels above $L(n)$.</strong> $\\Pr[\\text{max level}\\gt k]\\le np^k$, so only $O(1)$ extra levels on average.",
     "<strong>$+1$ = the last step on level 1.</strong> Constant overhead; the total is $O(\\log n)$ for any fixed $p$."])
story(c3, "O(log n) EXPECTED", "The analysis reverses the path and turns it into a coin-flip walk, the same trick used for many randomised structures.",
      f=[(70402, "the path being measured")], n=[(70404, "how to choose p"), (70604, "random BSTs: O(log n) on average too")])

# ---------- 4.04 Choice of p, MaxLevel ----------
parts = [N(120, 12, "levels of 16 books with p = ½ (expected counts)", 6.4)]
for i, cnt in enumerate([8, 4, 2, 1, 1]):
    parts.append(R(30 + i * 34, 104 - cnt * 9, 24, cnt * 9, GREY, 0.8))
    parts.append(N(42 + i * 34, 112, f"{i + 1}", 6.2))
    parts.append(N(42 + i * 34, 100 - cnt * 9, str(cnt), 6))
parts += [N(42 + 2 * 34, 124, "level", 6.2), L(22, 104, 204, 104, 0.8),
          N(216, 40, "pointers per node:", 6, "end"), N(216, 49, "1/(1 − p) = 2", 6, "end"),
          N(216, 64, "MaxLevel =", 6, "end"), N(216, 73, "log₂ N = 4", 6, "end"),
          N(120, 138, "smaller p: fewer pointers, more variable search times", 6.2)]
c4 = card(TP, 4, "PARAMETERS", "Choosing p and MaxLevel in a Skip List",
    parts,
    "With p = ½, 16 books are expected to give 8 signs of level 1 only, 4 of level 2, 2 of level 3, and 1–2 taller. Each node carries "
    "1/(1 − p) = 2 pointers on average; MaxLevel = log₂ N for N up to 16.",
    ["<strong>Level distribution:</strong> $\\Pr[\\text{level}=i]=p^{i-1}(1-p)$, so a node has $1/(1-p)$ pointers on average.",
     "<strong>MaxLevel:</strong> $L(N)=\\log_{1/p}N$ for an upper bound $N$ on the number of elements; starting the search at level $L(n)$ is optimal, at the top level costs little more.",
     "<strong>Choice of p:</strong> smaller $p$ means fewer pointers but more variable times; $p=\\tfrac14$ is usually best, $p=\\tfrac12$ is easy with random bits."],
    "$$\\mathbb E[\\text{pointers per node}]=\\sum_{i\\ge1}p^{\\,i-1}=\\frac1{1-p},\\qquad \\text{MaxLevel}=\\log_{1/p}N$$",
    "<strong>How tall should signs be?</strong> If every second sign is raised (p = ½), signs are cheap to decide (one coin flip each) and "
    "the aisle carries about twice as many sign-arrows as books. Raising only every fourth (p = ¼) halves the arrows but makes some walks luckier and others longer.",
    "Setting MaxLevel from the current n instead of an upper bound N: when the list grows, MaxLevel would have to change. And the search "
    "cost has the factor 1/p: p = 1/16 has few pointers but each level takes 16 steps on average.",
    "PROPOSITION",
    stmt("Level distribution and parameters.",
         [ln("A node's level $l$ satisfies $\\Pr[l=i]=p^{i-1}(1-p)$, so $\\mathbb E[l]=\\dfrac1{1-p}$ forward pointers per node."),
          ln("For a list of at most $N$ elements choose MaxLevel $=L(N)=\\log_{1/p}N$."),
          ln("Decreasing $p$ decreases the number of pointers per node and increases the variability of running times;"),
          ln("$p=\\tfrac14$ is recommended unless that variability matters.", True)],
         "IISc DSA notes 3.9, 3.9.1; Pugh (1990)"),
    "You raise every second sign by a coin flip. How many arrows does the aisle carry per book, and how tall can signs get?",
    ["<strong>$\\sum p^{i-1}$ = pointers per node.</strong> Level $\\ge 1$ always, $\\ge 2$ with chance $p$, $\\ge 3$ with $p^2$, …",
     "<strong>$1/(1-p)$ = space overhead.</strong> 2 pointers per node at $p=\\tfrac12$, $1\\tfrac13$ at $p=\\tfrac14$.",
     "<strong>$\\log_{1/p}N$ = the useful height.</strong> Above it, levels have $O(1)$ nodes and add nothing."])
story(c4, "PARAMETERS", "Space and speed of a skip list are both set by one coin bias p.",
      f=[(70403, "the cost formula with 1/p in it")], n=[(70601, "ordered dictionaries as trees")])
