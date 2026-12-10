"""DSA topic 03: dictionaries and hashing (chaining, open addressing, hash functions, universal hashing, the 1/(1-α) analysis,
restructuring). Library picture: the hold shelf, m pigeonholes labelled 0 … m-1; a reserved book goes into pigeonhole
h(member ID). Collisions: two members' books in one pigeonhole (chaining) or the next free pigeonhole (open addressing)."""
from dsa_lib import *

SUBJECT = "DSA"
TP = 3

# ---------- 3.01 Dictionary ADT ----------
rows = [("unsorted list", "O(n)", "O(n)", "O(n)"), ("sorted array", "O(log n)", "O(n)", "O(n)"),
        ("hash table", "O(1) avg", "O(1) avg", "O(1) avg"), ("balanced tree", "O(log n)", "O(log n)", "O(log n)")]
parts = [N(120, 14, "the library catalogue: Search, Insert, Delete by call number", 6.4)]
xs = [12, 86, 140, 192]
for j, h in enumerate(["structure", "Search", "Insert", "Delete"]):
    parts.append(N(xs[j] + (0 if j == 0 else 22), 32, h, 6.4, "start" if j == 0 else "middle"))
parts.append(L(10, 36, 232, 36, 0.8))
for i, r in enumerate(rows):
    y = 50 + i * 16
    if i == 2:
        parts.append(R(10, y - 10, 222, 14, GREY, 0.6))
    for j, v in enumerate(r):
        parts.append(N(xs[j] + (0 if j == 0 else 22), y, v, 6.4, "start" if j == 0 else "middle"))
parts += [N(120, 126, "hashing: O(1) on average, O(n) in the worst case", 6.6), N(120, 137, "trees: O(log n) guaranteed, plus order", 6.6)]
c1 = card(TP, 1, "DICTIONARY", "The Dictionary ADT and Its Implementations",
    parts,
    "Four ways to keep the catalogue. A sorted array searches in O(log n) but inserts in O(n); a hash table does all three in O(1) on "
    "average (O(n) in the worst case); a balanced search tree guarantees O(log n) and also keeps the books in order.",
    ["<strong>Dictionary:</strong> a dynamic set with Makenull, Insert$(x)$, Delete$(x)$, Search$(x)$; used for symbol tables, databases, page tables.",
     "<strong>Implementations:</strong> arrays, sorted or unsorted lists, skip lists, hash tables (open, closed), BSTs, AVL, red-black, splay, 2-3 and B-trees, tries.",
     "<strong>Choice:</strong> hashing for fast average lookup; trees when order matters (min, successor, range) or a worst-case bound is needed."],
    "$$\\text{hash: } \\Theta(1+\\alpha)\\ \\text{average},\\ \\ \\Theta(n)\\ \\text{worst};\\qquad \\text{balanced tree: } \\Theta(\\log n)\\ \\text{worst}$$",
    "<strong>The catalogue's three questions.</strong> Is this call number in the library? Add a new book. Remove a withdrawn book. "
    "A shelf list in order answers the first quickly but makes the second slow; pigeonholes by number answer all three at once, "
    "but cannot list the books in order.",
    "Claiming hashing is O(1) in the worst case: it is O(1) on average under uniform hashing and Θ(n) in the worst case. And a hash "
    "table cannot answer Min, Successor or range queries efficiently; a search tree can.",
    "DEFINITION",
    stmt("Dictionary.",
         [ln("A dictionary is a dynamic set ADT with the operations Makenull$(D)$, Insert$(x,D)$, Delete$(x,D)$ and Search$(x,D)$."),
          ln("It can be implemented by arrays, sorted or unsorted linked lists, skip lists, hash tables (open or closed),"),
          ln("binary search trees, balanced trees (AVL, red-black, splay), multiway search trees (2-3, B-trees) and tries.", True),
          ln("Hash tables give $O(1)$ average time per operation; balanced trees give $O(\\log n)$ worst-case time.")],
         "IISc DSA notes 3.2; CLRS 11 (introduction)"),
    "The catalogue must answer “is this call number here?”, add books and remove books. Which way of storing it is fast at all three?",
    ["<strong>$\\Theta(1+\\alpha)$ = one hash, a short chain.</strong> Average cost of hashing; $\\alpha=n/m$ is the load factor.",
     "<strong>$\\Theta(n)$ worst = all keys in one pigeonhole.</strong> A bad hash function or bad luck puts everything together.",
     "<strong>$\\Theta(\\log n)$ = a balanced tree.</strong> Slower on average than hashing, but guaranteed and ordered."])
story(c1, "DICTIONARY", "Finding a book by its key is the central question of this arc: hashing first, then skip lists and search trees.",
      f=[(70202, "lists to build chains from")], n=[(70302, "hashing with chains"), (70601, "the ordered alternative: search trees")])

# ---------- 3.02 Open hashing / chaining ----------
keys = [0, 1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
m = 7
chains = {i: [k for k in keys if k % m == i] for i in range(m)}
parts = [N(120, 12, "hold shelf, m = 7 pigeonholes, h(k) = k mod 7", 6.4),
         vcells(30, 20, ["", "", "", "", "", "", ""], w=16, h=15, idx=0, isz=6)]
for i in range(m):
    y = 20 + i * 15 + 7.5
    x, prev = 52, 41
    for kk in chains[i]:
        parts.append(ptr(prev, y, x - 1, y, 0.7))
        parts.append(R(x, y - 5.5, 20, 11, "#ffffff", 0.8) + N(x + 10, y + 2.3, kk, 6.2))
        prev, x = x + 20, x + 28
parts += [N(160, 50, "n = 11 keys, m = 7", 6.4, "start"), N(160, 60, "load factor α = n/m ≈ 1.6", 6.4, "start"),
          N(160, 80, "chain lengths 2, 3, 3, 0, 3, 0, 0", 6.2, "start"),
          N(120, 136, "search = hash, then walk one chain: Θ(1 + α) on average", 6.6)]
c2 = card(TP, 2, "HASHING", "Open Hashing (Chaining) and the Load Factor α",
    parts,
    "The keys 0, 1, 4, 9, …, 100 hashed by h(k) = k mod 7: pigeonholes 0, 1, 2 and 4 hold short chains, the others are empty. "
    "A search hashes once and walks one chain, of average length α = n/m.",
    ["<strong>Chaining:</strong> bucket $j$ holds a linked list of all keys with $h(k)=j$; Insert at the head, Search and Delete within one list.",
     "<strong>Average cost:</strong> under simple uniform hashing, unsuccessful and successful searches take $\\Theta(1+\\alpha)$, $\\alpha=n/m$.",
     "<strong>Consequence:</strong> if $n=O(m)$ then $\\alpha=O(1)$ and every operation is $O(1)$ on average; the worst case is $\\Theta(n)$ (one long chain)."],
    "$$\\alpha=\\frac nm,\\qquad \\mathbb E[\\text{search time}]=\\Theta(1+\\alpha)$$",
    "<strong>Pigeonholes with a pile in each.</strong> Reserved books go into pigeonhole (member ID mod 7). When two members' books share "
    "a pigeonhole they simply stack up there. Finding a book: compute the pigeonhole, then look through that one pile, which on average "
    "holds $\\alpha$ books.",
    "Reading Θ(1 + α) as Θ(1): the 1 is the hash, the α is the chain. If n grows while m stays fixed, α grows and so does the search. "
    "The average also assumes simple uniform hashing; with adversarial keys every key can land in one chain.",
    "THEOREM",
    stmt("Hashing with chaining.",
         [ln("Let a table with $m$ buckets hold $n$ keys, load factor $\\alpha=n/m$, and assume simple uniform hashing"),
          ln("(each key equally likely to hash to any of the $m$ buckets, independently of the others) and $O(1)$ time to compute $h$.", True),
          ln("Then an unsuccessful search takes $\\Theta(1+\\alpha)$ expected time, and so does a successful search."),
          ln("If $n=O(m)$, all dictionary operations take $O(1)$ expected time; the worst case is $\\Theta(n)$.")],
         "IISc DSA notes 3.3.1; CLRS 11.2 (Theorems 11.1, 11.2)"),
    "11 reserved books go into 7 pigeonholes by member ID mod 7. How many books do you expect to look through to find one?",
    ["<strong>$\\alpha=n/m$ = books per pigeonhole.</strong> The average chain length; it, not $n$ alone, decides the cost.",
     "<strong>$1$ = computing the pigeonhole.</strong> One hash evaluation, assumed $O(1)$.",
     "<strong>$\\Theta(1+\\alpha)$ = hash plus one chain.</strong> Unsuccessful: the whole chain; successful: about half of it plus the key itself."])
story(c2, "CHAINING", "The basic hash table: hash to a bucket, keep collisions in a list. Everything after this tunes either the bucket choice or the collision rule.",
      f=[(70301, "the dictionary it implements"), (70202, "the chains are linked lists")],
      n=[(70303, "store collisions in the table itself"), (70304, "choosing h")])

# ---------- 3.03 Closed hashing ----------
parts = [N(120, 12, "open addressing, m = 7, h(x, i) = (x mod 7 + i) mod 7", 6.4),
         N(42, 26, "insert 20, 30, 9, 45, 14", 6.2),
         vcells(36, 32, ["14", "", "30", "9", "45", "", "20"], w=22, h=13, idx=0, hl=(0,), isz=6),
         N(150, 26, "delete 9, then search 45", 6.2),
         vcells(140, 32, ["14", "", "30", "DEL", "45", "", "20"], w=22, h=13, idx=0, dark=(3,), isz=6, sz=5.8),
         P("M 166 64 C 178 64 178 77 166 77", "none", 0.7, ar=True), P("M 166 77 C 178 77 178 90 166 90", "none", 0.7, ar=True),
         N(182, 72, "45 mod 7 = 3:", 5.8, "start"), N(182, 80, "go past DEL", 5.8, "start"), N(182, 88, "found at 4", 5.8, "start"),
         N(62, 44, "← 14 mod 7 = 0", 5.8, "start"),
         N(120, 136, "search stops only at an empty slot, never at DELETED", 6.4)]
c3 = card(TP, 3, "HASHING", "Closed Hashing (Open Addressing): Probe Sequences and DELETED",
    parts,
    "Linear probing in a 7-slot table: 9 hashes to 2, finds it taken and moves to 3; 45 lands at 4 after 3 is taken. Deleting 9 "
    "leaves a DELETED marker, so a later search for 45 still walks past slot 3 instead of stopping there.",
    ["<strong>Probe sequence:</strong> $\\langle h(x,0),\\dots,h(x,m-1)\\rangle$ must be a permutation of $\\langle 0,\\dots,m-1\\rangle$ so every slot is eventually tried.",
     "<strong>Rehash rules:</strong> linear $h(x,i)=(h(x)+i)\\bmod m$ (primary clustering), quadratic $(h(x)+c_1i+c_2i^2)\\bmod m$, double $(h(x)+i\\,h'(x))\\bmod m$ ($m^2$ sequences).",
     "<strong>Delete:</strong> mark the slot DELETED (not empty); Search continues past it, Insert may reuse it."],
    "$$h(x,i)=\\big(h(x)+i\\cdot h'(x)\\big)\\bmod m,\\qquad i=0,1,\\dots,m-1$$",
    "<strong>No piles, only pigeonholes.</strong> If a member's pigeonhole is taken, the book goes into the next free one along. "
    "When a book is collected, a “collected” card is left in its pigeonhole: otherwise a later search would stop at the gap and miss "
    "books that had been pushed further along.",
    "Marking a deleted slot as empty: searches for keys inserted after it would stop early and fail. Also, a probe sequence that is not "
    "a permutation (e.g. quadratic probing with a bad m, or h′(x) sharing a factor with m) may never reach a free slot even though one exists.",
    "DEFINITION",
    stmt("Closed hashing (open addressing).",
         [ln("All keys are stored in the table $T[0..m-1]$. Each key $x$ has a probe sequence $\\langle h(x,0),h(x,1),\\dots,h(x,m-1)\\rangle$,"),
          ln("which must be a permutation of $\\langle 0,1,\\dots,m-1\\rangle$.", True),
          ln("Search probes until it finds $x$ or an empty slot; Delete replaces $x$ by the mark DELETED;"),
          ln("Insert searches first and places $x$ in the first empty or DELETED slot of its sequence.", True),
          ln("Linear probing: $h(x,i)=(h(x)+i)\\bmod m$; quadratic: $(h(x)+c_1i+c_2i^2)\\bmod m$; double hashing: $(h(x)+i\\,h'(x))\\bmod m$.")],
         "IISc DSA notes 3.4; CLRS 11.4"),
    "A member's pigeonhole is taken, so the book goes into the next free one. What must you leave behind when it is collected?",
    ["<strong>$h(x)$ = the home pigeonhole.</strong> The first slot tried, $i=0$.",
     "<strong>$i\\cdot h'(x)$ = the step to the next try.</strong> Step 1 everywhere is linear probing; a key-dependent step $h'(x)$ breaks up clusters.",
     "<strong>$\\bmod m$ for $i\\lt m$ = every slot once.</strong> With $h'(x)$ coprime to $m$ the $m$ probes visit each slot exactly once."])
story(c3, "OPEN ADDRESSING", "No lists at all: collisions are resolved inside the table by a probe sequence, at the price of a load factor below 1.",
      f=[(70302, "chaining, the alternative")], n=[(70306, "how many probes: 1/(1 − α)"), (70304, "the hash functions behind h(x)")])

# ---------- 3.04 Hash functions ----------
A = (5 ** 0.5 - 1) / 2
parts = [N(120, 12, "multiplication method, A = 0.618…, m = 8", 6.4),
         L(20, 40, 220, 40, 0.9), N(20, 50, "0", 6), N(220, 50, "1", 6), N(120, 57, "fractional part of k·A on [0, 1)", 6.2)]
for i in range(9):
    parts.append(L(20 + i * 25, 37, 20 + i * 25, 43, 0.7))
for k in range(1, 9):
    fr = (k * A) % 1
    x = 20 + fr * 200
    parts.append(C(f1(x), 40, 2.4, "#000000", 0.6) + N(f1(x), 30 if k % 2 else 26, f"k={k}", 5.2))
parts += [cells(20, 62, [str(int(8 * ((k * A) % 1))) for k in range(1, 9)], w=25, h=13, sz=6.4),
          N(20, 84, "h(k) for k = 1 … 8: all 8 buckets used once", 6.2, "start"),
          N(20, 102, "division: h(k) = k mod m, m a prime not near 2ᵖ", 6.4, "start"),
          N(20, 114, "m = 2ᵖ keeps only the last p bits of k: bad", 6.4, "start"),
          N(20, 130, "multiplication: h(k) = ⌊m (kA mod 1)⌋, m = 2ᵖ is fine", 6.4, "start")]
c4 = card(TP, 4, "HASH FUNCTIONS", "Hash Functions: Division and Multiplication Methods",
    parts,
    "Member IDs k = 1 … 8 multiplied by A = 0.618… : the fractional parts spread evenly over [0, 1), so ⌊8 · frac(kA)⌋ sends the "
    "eight IDs to eight different pigeonholes. Division by m works too, if m is a prime away from powers of 2.",
    ["<strong>Goal:</strong> simple uniform hashing, each bucket equally likely, independent of patterns in the keys (pt, pts, ptt should not collide).",
     "<strong>Division:</strong> $h(k)=k\\bmod m$; avoid $m=2^p$ (only the low bits count), $10^p$, and $2^p-1$ (transposed characters collide); choose a prime not near a power of 2.",
     "<strong>Multiplication:</strong> $h(k)=\\lfloor m\\,(kA\\bmod 1)\\rfloor$, $0\\lt A\\lt 1$; $m$ is not critical (often $2^p$); Knuth: $A\\approx(\\sqrt5-1)/2$."],
    "$$h(k)=k\\bmod m\\qquad\\text{or}\\qquad h(k)=\\big\\lfloor m\\,(kA-\\lfloor kA\\rfloor)\\big\\rfloor$$",
    "<strong>Pigeonhole by the last digits.</strong> A hold shelf keyed on the last two digits of the member ID (m = 100) works only if those "
    "digits are random. If IDs are issued as year + serial, they are not. Dividing by a prime such as 97 mixes in every digit.",
    "Choosing m = 2ᵖ with the division method: then h(k) is just the p lowest bits of k and ignores the rest. With the multiplication "
    "method m = 2ᵖ is fine; the quality comes from A.",
    "DEFINITION",
    stmt("Division and multiplication methods.",
         [ln("Division method: $h(k)=k\\bmod m$. Good values of $m$ are primes not too close to exact powers of 2;"),
          ln("$m$ should not be $2^p$, $10^p$ or $2^p-1$.", True),
          ln("Multiplication method: for a constant $0\\lt A\\lt 1$,"),
          ln("$h(k)=\\lfloor m\\,(kA\\bmod 1)\\rfloor$, where $kA\\bmod 1=kA-\\lfloor kA\\rfloor$.", True),
          ln("The value of $m$ is not critical (typically $m=2^p$); Knuth suggests $A\\approx(\\sqrt5-1)/2=0.6180339887\\ldots$")],
         "IISc DSA notes 3.5.1-3.5.2; CLRS 11.3.1-11.3.2"),
    "The hold shelf uses the last two digits of the member ID. When does that spread books evenly, and when does it fail?",
    ["<strong>$k\\bmod m$ = remainder.</strong> One division; a prime $m$ makes every digit of $k$ matter.",
     "<strong>$kA\\bmod 1$ = a scrambled fraction.</strong> Multiplying by an irrational-looking $A$ spreads consecutive keys across $[0,1)$.",
     "<strong>$\\lfloor m\\,\\cdot\\rfloor$ = cut $[0,1)$ into $m$ buckets.</strong> The top $p$ bits of the fraction when $m=2^p$."])
story(c4, "HASH FUNCTION", "Every hashing bound assumes keys spread evenly; this card is how a fixed h tries to earn that assumption.",
      f=[(70302, "the uniformity it must deliver")], n=[(70305, "randomise h itself: universal hashing")])

# ---------- 3.05 Universal hashing ----------
parts = [N(120, 12, "pick h at random from a family H, before the keys arrive", 6.4)]
for j in range(6):
    x = 20 + j * 36
    hit = j == 2
    parts.append(R(x, 24, 30, 16, GREY if hit else "#ffffff", 0.8) + N(x + 15, 34.5, f"h{'₁₂₃₄₅₆'[j]}", 6.4))
    parts.append(N(x + 15, 50, "same" if hit else "differ", 5.8))
parts += [N(120, 62, "two different member IDs x ≠ y:", 6.4),
          N(120, 72, "h(x) = h(y) for exactly |H| / m of the functions", 6.4),
          N(120, 90, "so Pr[collision] = 1/m for every pair, chosen by us, not by the keys", 6.2),
          N(120, 108, "example (m prime, x = (x₀, …, xᵣ) in base-m digits):", 6.2),
          N(120, 118, "hₐ(x) = (a₀x₀ + a₁x₁ + … + aᵣxᵣ) mod m, a random", 6.4),
          N(120, 136, "E[chain length of x] ≤ 1 + α for any fixed set of keys", 6.6)]
c5 = card(TP, 5, "HASHING", "Universal Hashing: Randomise the Function, Not the Keys",
    parts,
    "Six hash functions; for one fixed pair of IDs x ≠ y, only one of six makes them collide. In a universal family that fraction is "
    "exactly 1/m for every pair, so no set of keys is bad for a randomly chosen h.",
    ["<strong>Universal:</strong> a finite family $\\mathcal H$ of maps $U\\to\\{0,\\dots,m-1\\}$ with $|\\{h\\in\\mathcal H: h(x)=h(y)\\}|=|\\mathcal H|/m$ for all $x\\ne y$.",
     "<strong>Guarantee:</strong> with $h$ drawn at random and chaining, the expected length of the chain searched for any key is at most $1+\\alpha$.",
     "<strong>Construction:</strong> $m$ prime, $x=(x_0,\\dots,x_r)$ with $x_i\\lt m$, $h_a(x)=\\sum a_ix_i\\bmod m$; the $m^{r+1}$ functions $h_a$ form a universal family."],
    "$$\\Pr_{h\\in\\mathcal H}\\big[h(x)=h(y)\\big]=\\frac1m\\quad\\forall\\,x\\ne y\\ \\Rightarrow\\ \\mathbb E[\\text{chain length}]\\le 1+\\alpha$$",
    "<strong>A malicious reader cannot clog the hold shelf.</strong> With a fixed rule (ID mod 100), someone who knows it can reserve 50 books "
    "under IDs ending in 00 and pile them in one pigeonhole. If each morning the librarian draws the rule at random from a universal family, "
    "no list of IDs is bad on average.",
    "Thinking universality makes collisions impossible or that it needs random keys: the keys may be chosen adversarially; the randomness "
    "is in the choice of h, made once before the keys arrive. The bound is on the expectation over h.",
    "THEOREM",
    stmt("Universal hashing.",
         [ln("A finite family $\\mathcal H$ of functions $U\\to\\{0,\\dots,m-1\\}$ is universal if for each pair of distinct keys $x,y$"),
          ln("the number of $h\\in\\mathcal H$ with $h(x)=h(y)$ is exactly $|\\mathcal H|/m$.", True),
          ln("If $h$ is chosen uniformly from a universal $\\mathcal H$ and collisions are resolved by chaining,"),
          ln("the expected length of the list searched for a key is at most $1+\\alpha$, for any set of $n$ keys.", True),
          ln("For $m$ prime and $x=(x_0,\\dots,x_r)$ with $x_i\\lt m$, the functions $h_a(x)=\\sum_{i=0}^r a_ix_i\\bmod m$ form a universal family.")],
         "IISc DSA notes 3.5.3; CLRS 11.3.3 (Theorem 11.3)"),
    "Someone knows the hold-shelf rule and reserves 50 books that all land in one pigeonhole. How does drawing the rule at random each morning stop this?",
    ["<strong>$\\Pr_h$ = the randomness is in $h$.</strong> The keys can be anything; the probability is over the draw of the function.",
     "<strong>$1/m$ = as good as random placement.</strong> Each pair collides as rarely as if the buckets were chosen by coin flips.",
     "<strong>$1+\\alpha$ = the key itself plus the others.</strong> Linearity of expectation over the $n-1$ other keys, each colliding with chance at most $1/m$."])
story(c5, "UNIVERSAL HASHING", "Replaces the assumption “the keys are random” by a choice we control, which is how hashing earns its O(1) honestly.",
      f=[(70304, "a single fixed h"), (70302, "the 1 + α it recovers")], n=[(70306, "the probe count for open addressing")])

# ---------- 3.06 Analysis of closed hashing ----------
x0, y0, sx, sy = 30, 116, 190, 9
parts = [axes(x0, y0, 226, 14),
         curve(lambda a: 1 / (1 - a), 0, 0.92, x0, y0, sx, sy, w=1.2),
         curve(lambda a: (1 / a) * math.log(1 / (1 - a)) if a > 0.01 else 1, 0.01, 0.95, x0, y0, sx, sy, w=1, d="4 3"),
         L(x0 + 0.5 * sx, y0, x0 + 0.5 * sx, y0 - 2 * sy, 0.7, d="2 2"), L(x0 + 0.9 * sx, y0, x0 + 0.9 * sx, y0 - 10 * sy, 0.7, d="2 2"),
         N(x0 + 0.5 * sx, y0 + 9, "α = 0.5", 6), N(x0 + 0.9 * sx, y0 + 9, "α = 0.9", 6), N(x0, y0 + 9, "0", 6),
         N(x0 + 0.5 * sx - 3, y0 - 2 * sy - 4, "2 probes", 6, "end"), N(x0 + 0.9 * sx - 3, y0 - 10 * sy - 2, "10 probes", 6, "end"),
         N(40, 34, "solid: miss or insert, 1/(1 − α)", 6.4, "start"), N(40, 44, "dashed: hit, (1/α) ln 1/(1 − α)", 6.4, "start"),
         N(x0 + 3, 12, "expected probes", 6.2, "start"), N(128, 138, "load factor α = n/m", 6.2)]
c6 = card(TP, 6, "HASHING ANALYSIS", "Closed Hashing: 1/(1 − α) Probes per Unsuccessful Search",
    parts,
    "Expected probes under uniform hashing against the load factor α. A miss (or an insert) costs 1/(1 − α): 2 probes at α = 0.5, "
    "10 at α = 0.9. A hit costs less, (1/α) ln 1/(1 − α), because the key was inserted when the table was emptier.",
    ["<strong>Unsuccessful search:</strong> $\\le 1/(1-\\alpha)$ expected probes, since each further probe is needed with chance about $\\alpha$.",
     "<strong>Insertion:</strong> an unsuccessful search plus a placement, so also $\\le 1/(1-\\alpha)$.",
     "<strong>Successful search / deletion:</strong> $\\le\\frac1\\alpha\\ln\\frac1{1-\\alpha}$ (+ $\\frac1\\alpha$ with the notes' bound), averaging $\\frac1{1-i/m}$ over the $n$ insertions."],
    "$$\\mathbb E[\\text{probes, miss}]\\le\\sum_{i\\ge 0}\\alpha^i=\\frac1{1-\\alpha},\\qquad \\mathbb E[\\text{probes, hit}]\\le\\frac1\\alpha\\ln\\frac1{1-\\alpha}$$",
    "<strong>A nearly full hold shelf.</strong> With half the pigeonholes taken, a book that is not there is found missing after about 2 tries. "
    "At 90% full it takes about 10 tries, because each pigeonhole you check is taken with chance 0.9. Keep the shelf well below full.",
    "Forgetting the assumption and the regime: the bounds need uniform hashing (every probe sequence equally likely) and α < 1. "
    "Linear probing does worse than 1/(1 − α) because of clustering; at α = 1 open addressing fails outright.",
    "THEOREM",
    stmt("Expected probes in closed hashing.",
         [ln("Assume uniform hashing (each key's probe sequence equally likely to be any permutation of $0,\\dots,m-1$)"),
          ln("and load factor $\\alpha=n/m\\lt 1$. Then", True),
          ln("an unsuccessful search, and hence an insertion, makes at most $\\dfrac{1}{1-\\alpha}$ expected probes;"),
          ln("a successful search, and hence a deletion, makes at most $\\dfrac1\\alpha\\ln\\dfrac{1}{1-\\alpha}$ expected probes,"),
          ln("if each key in the table is equally likely to be searched for.", True)],
         "IISc DSA notes 3.6.1-3.6.4; CLRS 11.4 (Theorems 11.6, 11.8)"),
    "The hold shelf is 90% full. About how many pigeonholes do you check before concluding a book is not there?",
    ["<strong>$\\alpha^i$ = the first $i$ probes all hit taken slots.</strong> $q_i=\\frac nm\\cdot\\frac{n-1}{m-1}\\cdots\\le\\alpha^i$.",
     "<strong>$\\sum\\alpha^i=1/(1-\\alpha)$ = the geometric tail sum.</strong> $\\mathbb E[X]=\\sum_{i\\ge1}q_i$, plus the final empty probe.",
     "<strong>$\\frac1\\alpha\\ln\\frac1{1-\\alpha}$ = average over insertion times.</strong> The $(i+1)$-th key cost $\\frac{1}{1-i/m}$ to insert; average this over $i\\lt n$."])
story(c6, "PROBE COUNT", "The exam-favourite calculation for open addressing: a geometric series in α, and why tables are kept from filling up.",
      f=[(70303, "the probe sequences being counted")], n=[(70307, "grow the table before α gets large")])

# ---------- 3.07 Restructuring / table doubling ----------
parts = [N(120, 12, "double the hold shelf when it gets full", 6.4)]
sizes = [1, 2, 4, 8]
y = 26
for s_ in sizes:
    parts.append(cells(20, y, [""] * s_, w=10, h=9, hl=tuple(range(s_))))
    parts.append(cells(20 + s_ * 10, y, [""] * s_, w=10, h=9))
    parts.append(N(20 + 2 * s_ * 10 + 6, y + 7, f"m = {2 * s_}: move {s_}", 6, "start"))
    y += 16
parts += [N(20, 102, "moves for n inserts ≤ 1 + 2 + 4 + … < 2n", 6.6, "start"),
          N(20, 114, "so each insert costs O(1) amortized", 6.6, "start"),
          N(20, 132, "rehash at α ≈ 2 (chaining) or α ≈ 0.9 (open addressing)", 6.2, "start")]
c7 = card(TP, 7, "RESTRUCTURING", "Hash Table Restructuring: Doubling Keeps O(1) Amortized",
    parts,
    "Each time the table fills, a table twice as large is made and every key is rehashed into it: 1, then 2, then 4, then 8 moves. "
    "The moves add up to less than 2n for n inserts, so an insert costs O(1) amortized.",
    ["<strong>When:</strong> rebuild once $n$ passes a threshold, e.g. $n\\ge 2m$ with chaining or $n\\ge 0.9m$ with open addressing.",
     "<strong>How:</strong> allocate a table of size $2m$ (or another constant factor), rehash every key with the new $h$, transfer the records.",
     "<strong>Cost:</strong> doubling at $1,2,4,\\dots,2^k\\le n$ moves $\\sum_{j\\le k}2^j\\lt 2n$ keys in total: $O(1)$ amortized per insertion."],
    "$$\\sum_{j=0}^{\\lfloor\\log_2 n\\rfloor}2^j\\lt 2n\\ \\Rightarrow\\ \\frac{n+2n}{n}=O(1)\\ \\text{per insert}$$",
    "<strong>Moving to a bigger hold shelf.</strong> When the 100 pigeonholes are nearly full, the library installs 200 and re-sorts every reserved "
    "book into its new pigeonhole. That evening is slow, but it happens rarely: by the next move twice as many books will have arrived, and they pay for it.",
    "Growing by a constant amount instead of a constant factor: adding 10 slots each time makes the total rehashing Θ(n²) and the amortized "
    "cost Θ(n). Also, every key must be rehashed: the bucket depends on m, so keys cannot just be copied across.",
    "PROPOSITION",
    stmt("Table doubling.",
         [ln("When the load factor reaches a threshold, replace the table of size $m$ by one of size $2m$ and reinsert all keys."),
          ln("Starting from an empty table, any sequence of $n$ insertions moves fewer than $2n$ keys in all rebuilds together,"),
          ln("so the amortized cost of an insertion is $O(1)$ (given $O(1)$ expected cost per ordinary insert).", True),
          ln("Growing by a constant additive amount instead gives $\\Theta(n)$ amortized cost.")],
         "IISc DSA notes 3.7; CLRS 17.4.1"),
    "The hold shelf is full and the library installs one twice as big. Why is that occasional slow evening cheap per reserved book?",
    ["<strong>$2^j$ = the books moved at the $j$-th rebuild.</strong> Each rebuild moves the keys present, which equals the old size.",
     "<strong>$\\sum 2^j\\lt 2n$ = a geometric series.</strong> Dominated by its last term, at most $n$.",
     "<strong>$O(1)$ per insert = paid in advance.</strong> Each new key pays for itself and for moving one older key at the next doubling."])
story(c7, "REBUILDING", "Hashing's last piece: keep α bounded by growing the table, and pay for it with an amortized argument.",
      f=[(70306, "why α must stay small"), (70104, "amortized cost")], n=[(70401, "a dictionary that also keeps order: skip lists")])
