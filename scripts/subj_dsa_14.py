"""DSA topic 14: quicksort (partition, worst case, average case) and mergesort (two-way, external and multiway).
Library picture: reshelving a cart of returns: quicksort splits the cart around one pivot call number; mergesort merges
two already-ordered carts by always taking the smaller front book."""
from dsa_lib import *

SUBJECT = "DSA"
TP = 14


def row(x, y, vals, hl=(), dark=(), w=20, h=13, sz=6.4):
    return cells(x, y, vals, w=w, h=h, hl=hl, dark=dark, sz=sz)


# ---------- 14.01 Quicksort and partition ----------
parts = [N(14, 14, "pivot 5; i scans right for ≥ 5, j scans left for < 5", 6.2, "start"),
         row(20, 22, ["5", "3", "8", "1", "9", "2", "7", "4"], hl=(0,)),
         N(30, 46, "i →", 6.4), N(170, 46, "← j", 6.4),
         N(14, 64, "swap, continue until i and j cross:", 6.2, "start"),
         row(20, 72, ["4", "3", "2", "1", "9", "8", "7", "5"], hl=(0, 1, 2, 3), dark=(4, 5, 6, 7)),
         brace(20, 100, 92, "keys < 5"), brace(100, 180, 92, "keys ≥ 5"),
         N(120, 120, "then quicksort each part recursively", 6.2),
         N(120, 132, "partition: n − 1 comparisons, in place", 6.2)]
c1 = card(TP, 1, "QUICKSORT", "Quicksort: Partition Around a Pivot, Then Recurse",
    parts,
    "Quicksort picks a pivot call number (5) and partitions the cart: a pointer from the left stops at a key ≥ 5, one from the right at "
    "a key < 5, and the two are swapped, until the pointers cross. Then the small part and the large part are sorted separately.",
    ["<strong>Algorithm:</strong> if $n>1$, choose a pivot $v$; partition $A$ into $A[1..k]$ with keys $<v$ and $A[k+1..n]$ with keys $\\ge v$; quicksort both parts.",
     "<strong>Partition:</strong> $i$ moves right past keys $<v$, $j$ moves left past keys $\\ge v$; if $i<j$ swap $A[i],A[j]$; stop when they cross. $\\Theta(n)$ time, in place.",
     "<strong>Pivot rule (notes):</strong> the larger of the first two distinct keys, so both parts are non-empty; otherwise first element, random, or median of three."],
    "$$T(n)=T(k)+T(n-k)+\\Theta(n),\\qquad 1\\le k\\le n-1$$",
    "<strong>Splitting the returns cart.</strong> Pick one book's call number as the dividing line. Walk in from both ends of the cart, "
    "swapping any pair that is on the wrong side. Now the cart has a small-numbers half and a large-numbers half, which can be "
    "reshelved separately, by the same trick.",
    "Assuming partition leaves the pivot exactly in the middle: the split point k depends on the pivot's rank, anything from 1 to n − 1. "
    "The quality of the split decides the running time.",
    "ALGORITHM",
    stmt("Quicksort.",
         [ln("If $A$ has more than one distinct key, choose a pivot $v$ (the larger of the first two distinct keys)."),
          ln("Partition $A$ so that all keys in $A[1..k]$ are less than $v$ and all keys in $A[k+1..n]$ are at least $v$,"),
          ln("using two pointers that move inwards and exchange out-of-place keys; then sort $A[1..k]$ and $A[k+1..n]$ recursively.", True),
          ln("Partitioning takes $\\Theta(n)$ time and no extra array.")],
         "IISc DSA notes 9.7; CLRS 7.1"),
    "How do you split a cart of returns into a small-numbers half and a large-numbers half without a second cart?",
    ["<strong>$T(k)+T(n-k)$ = the two parts.</strong> Their sizes depend on the pivot's rank.",
     "<strong>$\\Theta(n)$ = one partition pass.</strong> Every key compared with the pivot once.",
     "<strong>$1\\le k\\le n-1$ = never empty.</strong> Guaranteed by the notes' pivot rule."])
story(c1, "QUICKSORT", "Divide and conquer where the work is in the split; everything depends on how balanced it is.",
      f=[(71306, "heapsort")], n=[(71402, "the worst case"), (71403, "the average case")])

# ---------- 14.02 Worst case ----------
parts = [N(14, 14, "sorted input, pivot = first key:", 6.2, "start")]
for k in range(5):
    y = 24 + k * 17
    vals = [str(i) for i in range(1 + k, 7)]
    parts.append(row(20 + k * 22, y, vals, hl=(0,), w=22))
parts += [N(232, 32, "n − 1", 6, "end"), N(232, 49, "n − 2", 6, "end"), N(232, 66, "n − 3", 6, "end"), N(232, 83, "…", 6, "end"),
          N(120, 120, "T(n) = T(n − 1) + n − 1 = n(n − 1)/2 = Θ(n²)", 6.2),
          N(120, 132, "and recursion depth n", 6.2)]
c2 = card(TP, 2, "WORST CASE", "Quicksort's Worst Case: Θ(n²) When Every Split Is 1 and n − 1",
    parts,
    "On an already sorted cart with the first key as pivot, every partition splits off just one book, so the problem shrinks by one each "
    "time: n − 1, n − 2, … comparisons, n(n − 1)/2 in all. The recursion is also n levels deep.",
    ["<strong>Recurrence:</strong> if the pivot is always the smallest or largest key, $T(n)=T(n-1)+\\Theta(n)$, so $T(n)=\\Theta(n^2)$.",
     "<strong>When:</strong> with the first key as pivot, sorted and reverse-sorted input; any fixed rule has some bad input.",
     "<strong>Remedies:</strong> random pivot or median of three make the worst case unlikely; recursing on the smaller part first keeps the stack $O(\\log n)$."],
    "$$T(n)=T(n-1)+(n-1)=\\sum_{i=1}^{n-1}i=\\frac{n(n-1)}2=\\Theta(n^2)$$",
    "<strong>A cart that is already in order.</strong> If the cart happens to be in order and you always use the first book as the dividing "
    "line, each split peels off one book and leaves the rest: quicksort becomes a slow selection sort.",
    "Thinking a sorted input is quicksort's best case: with a first-element pivot it is the worst. The best case is when each pivot is "
    "the median, giving Θ(n log n).",
    "PROPOSITION",
    stmt("Worst case of quicksort.",
         [ln("If every pivot chosen is the smallest (or largest) key of its subarray, quicksort makes $n(n-1)/2$ comparisons."),
          ln("Its worst-case running time is therefore $\\Theta(n^2)$; with the first key as pivot this happens on sorted input.")],
         "IISc DSA notes 9.7.1; CLRS 7.2"),
    "The returns cart is already in call-number order and the first book is always the pivot. What happens?",
    ["<strong>$T(n-1)$ = one book split off.</strong> The other part is empty or a single key.",
     "<strong>$n-1$ = the partition cost.</strong> Paid at every one of $n$ levels.",
     "<strong>$\\Theta(n^2)$ = the sum.</strong> No better than the simple sorts."])
story(c2, "WORST CASE", "Quicksort's worst case is quadratic, but it is rare: the average is n log n.",
      f=[(71401, "partition")], n=[(71403, "average case")])

# ---------- 14.03 Average case ----------
parts = [axes(24, 120, 226, 16),
         curve(lambda t: t * t / 2, 0, 20, 24, 120, 10, 0.5, n=60, w=0.9, d="3 2"),
         curve(lambda t: 1.39 * t * math.log2(max(t, 1)), 1, 20, 24, 120, 10, 0.5, n=60, w=1.15),
         N(226, 130, "n", 6.2, "end"), N(30, 18, "comparisons", 6.2, "start"),
         N(170, 40, "worst: n²/2", 6, "end"),
         N(222, 82, "average:", 6, "end"), N(222, 92, "1.39 n log₂ n", 6, "end"),
         N(30, 60, "same recurrence as a random BST", 6, "start")]
c3 = card(TP, 3, "AVERAGE CASE", "Quicksort's Average Case: about 1.39 n log₂ n Comparisons",
    parts,
    "If every split point is equally likely, the expected comparisons satisfy the same recurrence as the random BST: about "
    "2n ln n ≈ 1.39 n log₂ n (solid), far below the n²/2 worst case (dashed). Small constants make quicksort the fastest sort in practice.",
    ["<strong>Model:</strong> all $n!$ input orders equally likely, so the pivot's rank, hence the split $(i,n-i)$, is uniform.",
     "<strong>Recurrence:</strong> $T(n)=(n-1)+\\frac1n\\sum_{i=0}^{n-1}[T(i)+T(n-1-i)]=(n-1)+\\frac2n\\sum_{i=0}^{n-1}T(i)$.",
     "<strong>Solution:</strong> by induction $T(n)\\le Cn\\log n$ (the notes' proof, with $C$ a constant); exactly $T(n)\\approx 2n\\ln n\\approx1.39\\,n\\log_2 n$."],
    "$$T(n)=(n-1)+\\frac{2}{n}\\sum_{i=0}^{n-1}T(i)\\ \\Longrightarrow\\ T(n)\\approx 2n\\ln n\\approx 1.39\\,n\\log_2 n$$",
    "<strong>Carts in no particular order.</strong> Returned books arrive in random order, so the dividing book is as likely to be small as "
    "large. Splits are lopsided now and then, but on average the work is about $1.39\\,n\\log_2 n$ comparisons.",
    "Calling quicksort O(n log n) without saying “average”: the worst case is Θ(n²). The average assumes random order (or a random "
    "pivot); with randomised pivots the expectation holds for every input.",
    "THEOREM",
    stmt("Average case of quicksort.",
         [ln("If all orderings of $n$ distinct keys are equally likely, the expected number of comparisons $T(n)$ made by quicksort satisfies"),
          ln("$T(n)=(n-1)+\\frac2n\\sum_{i=0}^{n-1}T(i)$, $T(0)=T(1)=0$.", True),
          ln("Hence $T(n)\\le Cn\\log n$ for a constant $C$; in fact $T(n)=2(n+1)H_n-4n\\approx 1.39\\,n\\log_2 n$.")],
         "IISc DSA notes 9.7.2; CLRS 7.4"),
    "Returned books arrive in random order. On average, how many comparisons does quicksort make?",
    ["<strong>$n-1$ = partition.</strong> Every other key against the pivot.",
     "<strong>$\\frac2n\\sum T(i)$ = the two parts, averaged.</strong> Each size $i$ occurs with probability $1/n$, on either side.",
     "<strong>$1.39\\,n\\log_2 n$ = the answer.</strong> Same constant as the random BST's path length."])
story(c3, "AVERAGE CASE", "Quicksort and random BSTs share one recurrence: the pivot is the root.",
      f=[(70604, "random BST path length"), (71402, "worst case")], n=[(71404, "mergesort: n log n guaranteed")])

# ---------- 14.04 Mergesort ----------
parts = [N(14, 14, "merge two sorted carts: take the smaller front", 6.2, "start"),
         row(20, 24, ["1", "4", "7", "9"], hl=(0,)), row(140, 24, ["2", "3", "8", "10"]),
         arrow(60, 42, 90, 62, 0.8), arrow(180, 42, 150, 62, 0.8),
         row(40, 66, ["1", "2", "3", "4", "7", "8", "9", "10"], hl=(0, 1, 2, 3)),
         N(120, 98, "T(n) = 2T(n/2) + n − 1", 6.4),
         N(120, 110, "= n log₂ n − n + 1 comparisons (n = 2ᵏ)", 6.2),
         N(120, 124, "Θ(n log n) in every case, stable", 6.2),
         N(120, 136, "but needs an extra array of n slots", 6.2)]
c4 = card(TP, 4, "MERGESORT", "Mergesort: Split in Half, Sort, Merge: Θ(n log n) Always",
    parts,
    "Mergesort splits the cart in half, sorts each half recursively, and merges: compare the front books of the two sorted halves and "
    "move the smaller to the output. Merging n books costs at most n − 1 comparisons, so T(n) = 2T(n/2) + n − 1 = Θ(n log n).",
    ["<strong>Algorithm:</strong> if $n>1$: sort $A[1..n/2]$ and $A[n/2+1..n]$ recursively, then merge them into one sorted list.",
     "<strong>Merge:</strong> repeatedly move the smaller of the two front keys to the output: at most $n-1$ comparisons, $\\Theta(n)$ time, $\\Theta(n)$ extra space for arrays.",
     "<strong>Cost:</strong> $T(n)=2T(n/2)+n-1$ gives $n\\log_2 n-n+1$ comparisons for $n=2^k$: $\\Theta(n\\log n)$ worst, average and best; stable."],
    "$$T(n)=2T(n/2)+(n-1),\\ T(1)=0\\ \\Longrightarrow\\ T(n)=n\\log_2 n-n+1$$",
    "<strong>Two volunteers, two carts.</strong> Split the returns between two volunteers; each puts their half in order. Then merge: look at "
    "the front book of each cart and shelve the smaller. One look per book shelved, and it works the same however the books arrived.",
    "Saying mergesort is in place: the array version needs Θ(n) extra space for merging. (Linked lists can be merged without it.) And "
    "unlike quicksort its running time does not depend on the input order.",
    "THEOREM",
    stmt("Mergesort.",
         [ln("To sort $n>1$ keys, sort each half recursively and merge the two sorted halves by repeatedly moving the smaller front key."),
          ln("Merging two sorted lists of total length $n$ takes at most $n-1$ comparisons. Hence the number of comparisons satisfies"),
          ln("$T(n)=2T(n/2)+n-1$, and for $n=2^k$, $T(n)=n\\log_2 n-n+1$: mergesort is $\\Theta(n\\log n)$ in every case.", True)],
         "IISc DSA notes 9.11; CLRS 2.3"),
    "Two volunteers each put half the returns in order. How do you combine their carts into one ordered shelf, and what does the whole method cost?",
    ["<strong>$2T(n/2)$ = the two halves.</strong> Same problem, half the size.",
     "<strong>$n-1$ = merging.</strong> Each comparison shelves one book; the last needs none.",
     "<strong>$n\\log_2 n-n+1$ = solved.</strong> $\\log_2 n$ levels of $\\approx n$ work each."])
story(c4, "MERGESORT", "Guaranteed n log n at the price of extra space; its merge is the basis of sorting files on disk.",
      f=[(70105, "the mergesort recurrence"), (71403, "quicksort's average")], n=[(71405, "external and multiway merging")])

# ---------- 14.05 External / multiway mergesort ----------
parts = [N(14, 14, "file of n records, runs of r fit in memory", 6.2, "start")]
for i in range(4):
    parts.append(R(20 + i * 30, 26, 24, 40, "#ffffff", 0.8))
    parts.append(N(32 + i * 30, 50, f"run {i + 1}", 5.4))
parts += [arrow(32 + 30 * i, 68, 162 + 12 * i, 85, 0.7) for i in range(4)]
parts += [
          R(150, 86, 60, 14, GREY, 0.8), N(180, 96, "m-way merge", 6),
          N(174, 40, "heap of the m", 6), N(174, 50, "front records:", 6), N(174, 60, "log₂ m per record", 6),
          N(14, 116, "passes: ⌈log_m(n/r)⌉ instead of ⌈log₂(n/r)⌉", 6.2, "start"),
          N(14, 128, "comparisons still O(n log n): n log₂ m per pass", 6.2, "start"),
          N(14, 140, "what shrinks is the number of disk passes", 6.2, "start")]
c5 = card(TP, 5, "EXTERNAL SORT", "External and Multiway Mergesort: Fewer Passes over the Disk",
    parts,
    "Sorting a file too big for memory: sort memory-sized runs, then merge m runs at a time with a heap holding their front records. "
    "Each pass reads and writes the whole file once, and there are only log base m of the number of runs, instead of log base 2.",
    ["<strong>Runs:</strong> read $r$ records at a time, sort them in memory, write $\\lceil n/r\\rceil$ sorted runs; two-way merging then needs $\\lceil\\log_2(n/r)\\rceil$ passes.",
     "<strong>Multiway:</strong> merge $m$ runs at once, using a heap of their $m$ front keys ($\\log_2 m$ comparisons per record): $\\lceil\\log_m(n/r)\\rceil$ passes.",
     "<strong>Cost:</strong> comparisons $O(n\\log_2 m\\cdot\\log_m n)=O(n\\log n)$, unchanged; disk transfers drop by a factor $\\log_2 m$, which is what matters for external data."],
    "$$\\text{passes}=\\Big\\lceil\\log_m\\frac nr\\Big\\rceil,\\qquad \\text{comparisons}=O\\big(n\\log_2 m\\cdot\\log_m n\\big)=O(n\\log n)$$",
    "<strong>Merging the annual catalogue.</strong> The year's acquisitions list is too big for the desk: sort it in desk-sized batches, "
    "then merge many batches at once, always taking the smallest front entry among them. Each round through the boxes is slow, so "
    "merging 16 at a time instead of 2 cuts the rounds by a factor of 4.",
    "Expecting multiway merging to reduce the comparisons: it does not, since log₂ m · log_m n = log₂ n. It reduces the number of passes "
    "over the external file, the dominant cost when data live on disk.",
    "PROPOSITION",
    stmt("External multiway mergesort.",
         [ln("Form sorted runs of $r$ records each, and merge $m$ runs at a time using a priority queue of the $m$ current front records."),
          ln("The file is sorted after $\\lceil\\log_m(n/r)\\rceil$ merge passes, each reading and writing all $n$ records once;"),
          ln("the total number of comparisons is $O(n\\log_2 m\\cdot\\log_m n)=O(n\\log n)$.", True)],
         "IISc DSA notes 9.12; Knuth vol. 3, 5.4"),
    "The year's acquisitions list is too big for the desk. How do you sort it with as few slow rounds through the boxes as possible?",
    ["<strong>$\\lceil\\log_m(n/r)\\rceil$ = passes.</strong> Each pass divides the number of runs by $m$.",
     "<strong>$\\log_2 m$ per record = heap step.</strong> Picking the smallest of $m$ fronts.",
     "<strong>$\\log_2 m\\cdot\\log_m n=\\log_2 n$.</strong> Comparisons unchanged; disk passes cut."])
story(c5, "EXTERNAL SORT", "Mergesort scales to disk; next, how fast can any comparison sort be?",
      f=[(71404, "mergesort"), (70806, "B-trees: also built for disks")], n=[(71503, "the Ω(n log n) lower bound")])
