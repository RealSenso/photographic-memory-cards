"""DSA topic 13: elementary sorting (bubble, insertion, selection), inversions and the Ω(n²) bound for adjacent swaps,
Shellsort, heapsort. Library picture: reshelving a cart of returned books into call-number order on a shelf."""
from dsa_lib import *

SUBJECT = "DSA"
TP = 13


def shelfrow(x, y, vals, hl=(), dark=(), w=18, h=26, sz=6.4, base=True):
    out = []
    for i, v in enumerate(vals):
        out.append(book(x + i * (w + 2), y, v, w, h, DARK if i in dark else (GREY if i in hl else "#ffffff"), sz))
    if base:
        out.append(shelf(x - 4, x + len(vals) * (w + 2) + 2, y, 1))
    return "".join(out)


# ---------- 13.01 Bubble sort ----------
parts = [N(14, 14, "pass 1: compare neighbours, swap if out of order", 6.2, "start"),
         shelfrow(30, 50, ["5", "1", "4", "2", "8", "3"], hl=(0, 1)),
         N(152, 40, "→ swap", 6, "start"),
         shelfrow(30, 92, ["1", "4", "2", "5", "3", "8"], dark=(5,)),
         N(152, 70, "after pass 1:", 6, "start"), N(152, 80, "8 in place", 6, "start"),
         N(120, 116, "pass i fixes the i-th largest: n − 1 passes", 6.2),
         N(120, 128, "comparisons n(n − 1)/2; swaps = inversions", 6.2),
         N(120, 140, "Θ(n²) worst and average", 6.2)]
c1 = card(TP, 1, "BUBBLE", "Bubble Sort: Neighbouring Swaps, n(n − 1)/2 Comparisons",
    parts,
    "Bubble sort on a shelf of six returned books: each pass compares neighbours left to right and swaps any pair out of order, so the "
    "largest call number bubbles to the right end. After pass i the i largest are in place; n − 1 passes finish the job.",
    ["<strong>Algorithm:</strong> for $i=1,\\dots,n-1$, for $j=1,\\dots,n-i$: if $A[j]>A[j+1]$ swap them (the notes bubble the smallest down from the end; same idea).",
     "<strong>Comparisons:</strong> $\\sum_{i=1}^{n-1}(n-i)=n(n-1)/2$ always; stop early if a pass makes no swap (best case $n-1$ on sorted input).",
     "<strong>Swaps:</strong> each swap removes exactly one inversion, so the number of swaps equals the number of inversions: up to $n(n-1)/2$, on average $n(n-1)/4$."],
    "$$C(n)=\\sum_{i=1}^{n-1}(n-i)=\\frac{n(n-1)}{2},\\qquad S(n)=\\text{inv}(A)\\le\\frac{n(n-1)}2$$",
    "<strong>Tidying a shelf by neighbours.</strong> Walk along the shelf, and whenever two neighbouring books are in the wrong order, swap "
    "them. After one walk the largest call number has reached the right end; walk again for the next. Simple, but every book only "
    "ever moves one slot at a time.",
    "Counting bubble sort's swaps as n(n − 1)/2 always: that is the comparison count. Swaps equal the number of inversions, which is 0 "
    "for sorted input and n(n − 1)/2 only for reverse-sorted input.",
    "ALGORITHM",
    stmt("Bubble sort.",
         [ln("For $i=1,\\dots,n-1$ and $j=1,\\dots,n-i$, exchange $A[j]$ and $A[j+1]$ if $A[j]>A[j+1]$."),
          ln("After pass $i$ the $i$ largest keys are in their final positions."),
          ln("Bubble sort makes $n(n-1)/2$ comparisons and one exchange per inversion; it takes $\\Theta(n^2)$ time in the worst and average case.")],
         "IISc DSA notes 9.1; Knuth vol. 3, 5.2.2"),
    "You tidy a shelf by swapping any two neighbouring books that are out of order. How many comparisons and swaps does it take?",
    ["<strong>$n-i$ = comparisons in pass $i$.</strong> The last $i-1$ slots are already final.",
     "<strong>$n(n-1)/2$ = the sum.</strong> Quadratic regardless of the input (without the early exit).",
     "<strong>inv$(A)$ = swaps.</strong> Each neighbour swap fixes exactly one out-of-order pair."])
story(c1, "BUBBLE", "The simplest sort; its swap count is the inversion count, which also governs insertion sort.",
      f=[(70104, "worst and average case")], n=[(71302, "insertion sort"), (71304, "why neighbour swaps are slow")])

# ---------- 13.02 Insertion sort ----------
parts = [N(14, 14, "insert 2 into the sorted part 1 4 5", 6.2, "start"),
         shelfrow(30, 52, ["1", "4", "5", "2", "8", "3"], hl=(0, 1, 2), dark=(3,)),
         P("M 101 22 Q 80 12 60 22", "none", 0.8, ar=True),
         N(14, 64, "sorted part", 6, "start"),
         shelfrow(30, 96, ["1", "2", "4", "5", "8", "3"], hl=(0, 1, 2, 3), dark=(1,)),
         N(152, 84, "4, 5 shift right", 6, "start"),
         N(120, 116, "best (sorted): n − 1 comparisons, Θ(n)", 6.2),
         N(120, 128, "worst (reversed): n(n − 1)/2, Θ(n²)", 6.2),
         N(120, 140, "average: about n²/4 comparisons", 6.2)]
c2 = card(TP, 2, "INSERTION", "Insertion Sort: Θ(n) on Sorted Input, Θ(n²) on Average",
    parts,
    "Insertion sort keeps a sorted part at the left of the shelf. The next book (2) is taken out, the larger books 4 and 5 slide one "
    "slot right, and 2 drops into the gap. Nearly sorted shelves cost almost nothing; a reversed shelf costs n(n − 1)/2 comparisons.",
    ["<strong>Algorithm:</strong> for $i=2,\\dots,n$: let $x=A[i]$; shift each $A[j]>x$ ($j<i$) one place right; put $x$ in the gap. $A[1..i]$ is sorted afterwards.",
     "<strong>Cost:</strong> the shifts for $A[i]$ equal the number of earlier keys larger than it, so total work $=n-1+\\text{inv}(A)$: $\\Theta(n)$ sorted, $\\Theta(n^2)$ reversed.",
     "<strong>Average:</strong> a random permutation has $n(n-1)/4$ inversions on average, so about $n^2/4$ comparisons; stable and in place."],
    "$$T(n)=\\Theta\\big(n+\\text{inv}(A)\\big),\\qquad \\mathbb E[\\text{inv}]=\\frac{n(n-1)}4$$",
    "<strong>Shelving one returned book at a time.</strong> The left part of the shelf is already in order. Take the next book, slide the "
    "larger books one slot right, and drop it into the gap. On a shelf that is nearly in order, almost nothing moves.",
    "Calling insertion sort O(n log n) with binary search for the position: binary search cuts comparisons to O(n log n), but the shifts "
    "are still Θ(n²) in the worst case.",
    "PROPOSITION",
    stmt("Insertion sort.",
         [ln("For $i=2,\\dots,n$, insert $A[i]$ into the sorted sequence $A[1..i-1]$ by shifting larger keys one place to the right."),
          ln("The number of shifts equals the number of inversions of $A$; the running time is $\\Theta(n+\\text{inv}(A))$:"),
          ln("$\\Theta(n)$ for sorted input, $\\Theta(n^2)$ in the worst and in the average case.", True)],
         "IISc DSA notes 9.2; CLRS 2.1, Problem 2-4"),
    "The left part of a shelf is already in order, and returned books are shelved one at a time. When is this fast and when slow?",
    ["<strong>$n$ = one look per book.</strong> The floor when the input is sorted.",
     "<strong>inv$(A)$ = slides.</strong> Each slide moves one larger book past the new one.",
     "<strong>$n(n-1)/4$ = expected inversions.</strong> Each pair is out of order with probability 1/2."])
story(c2, "INSERTION", "Insertion sort is the best simple sort on nearly sorted input, and the inner loop of Shellsort.",
      f=[(71301, "bubble sort"), (70201, "shifting in an array")], n=[(71303, "selection sort"), (71305, "Shellsort")])

# ---------- 13.03 Selection sort ----------
parts = [N(14, 14, "pass 2: find the minimum of the unsorted part", 6.2, "start"),
         shelfrow(30, 52, ["1", "4", "5", "2", "8", "3"], hl=(0,), dark=(3,)),
         P("M 91 56 Q 80 66 69 56", "none", 0.8, ar=True), P("M 69 56 Q 80 66 91 56", "none", 0.8, ar=True),
         N(80, 74, "one swap", 6),
         N(152, 40, "scan 4 5 2 8 3", 6, "start"), N(152, 50, "→ min 2", 6, "start"),
         N(120, 98, "comparisons: (n − 1) + … + 1 = n(n − 1)/2, always", 6.2),
         N(120, 110, "swaps: n − 1 at most", 6.2),
         N(120, 124, "fewest moves of any simple sort,", 6.2), N(120, 136, "but Θ(n²) comparisons even if sorted", 6.2)]
c3 = card(TP, 3, "SELECTION", "Selection Sort: n − 1 Swaps, n(n − 1)/2 Comparisons",
    parts,
    "Selection sort scans the unsorted part for the smallest book and swaps it into the next slot: here 2 swaps with 4. Every pass makes "
    "exactly one swap, so n − 1 in all, but the scans always cost n(n − 1)/2 comparisons, even on a sorted shelf.",
    ["<strong>Algorithm:</strong> for $i=1,\\dots,n-1$: find the index $m$ of the minimum of $A[i..n]$ and exchange $A[i]$ and $A[m]$.",
     "<strong>Comparisons:</strong> $(n-1)+(n-2)+\\dots+1=n(n-1)/2$ regardless of the input: $\\Theta(n^2)$ best, worst and average.",
     "<strong>Moves:</strong> at most $n-1$ exchanges, the fewest of the simple sorts; useful when moving records is expensive. Not stable as usually written."],
    "$$C(n)=\\sum_{i=1}^{n-1}(n-i)=\\frac{n(n-1)}2,\\qquad \\text{exchanges}\\le n-1$$",
    "<strong>Heavy atlases.</strong> When each book is a heavy atlas, moving it is the expensive part. Look along the unsorted part for the "
    "smallest call number, then make one move to put it in place. Lots of looking, but never more than one move per slot.",
    "Assuming selection sort benefits from sorted input: it does not; it always makes n(n − 1)/2 comparisons. Insertion sort is the one "
    "that becomes linear on sorted input.",
    "PROPOSITION",
    stmt("Selection sort.",
         [ln("For $i=1,\\dots,n-1$, select the smallest key among $A[i..n]$ and exchange it with $A[i]$."),
          ln("Selection sort makes exactly $n(n-1)/2$ comparisons and at most $n-1$ exchanges, for every input.")],
         "IISc DSA notes 9.3; Knuth vol. 3, 5.2.3"),
    "Each book is a heavy atlas, so moving books is the expensive part. Which simple sort moves them least?",
    ["<strong>$n-i$ comparisons in pass $i$.</strong> Scanning the unsorted part for its minimum.",
     "<strong>$n(n-1)/2$ = always.</strong> No early exit is possible.",
     "<strong>$\\le n-1$ exchanges.</strong> One per position: optimal data movement."])
story(c3, "SELECTION", "Selection sort's repeated find-min becomes heapsort once a heap does the finding.",
      f=[(71302, "insertion sort")], n=[(71304, "the Ω(n²) barrier"), (71306, "heapsort")])

# ---------- 13.04 Inversions lower bound ----------
vals = ["3", "1", "4", "2"]
xs = [40, 80, 120, 160]
parts = [shelfrow(30, 48, vals, w=24, h=28, sz=6.6)]
pairs = [(0, 1), (0, 3), (2, 3)]
for k, (i, j) in enumerate(pairs):
    x1, x2 = 30 + i * 26 + 12, 30 + j * 26 + 12
    yy = 56 + k * 9
    parts.append(P(f"M {x1} {yy - 4} L {x1} {yy} L {x2} {yy} L {x2} {yy - 4}", "none", 0.7))
parts += [N(150, 30, "inversions: (3,1) (3,2) (4,2)", 6, "start"), N(150, 40, "inv = 3", 6, "start"),
          N(120, 100, "a neighbour swap removes at most one inversion", 6.2),
          N(120, 112, "random input: n(n − 1)/4 inversions on average", 6.2),
          N(120, 124, "so any neighbour-swap sort is Ω(n²) on average", 6.2),
          N(120, 138, "faster sorts must move keys far in one step", 6.2)]
c4 = card(TP, 4, "INVERSIONS", "Inversions: Any Sort by Neighbour Swaps Needs Ω(n²) on Average",
    parts,
    "The shelf 3 1 4 2 has three inversions: pairs in the wrong order. Swapping two neighbours fixes at most one, so bubble and "
    "insertion sort need at least inv(A) swaps. A random shelf has n(n − 1)/4 inversions on average, so neighbour-swap sorts are Ω(n²).",
    ["<strong>Inversion:</strong> a pair $i<j$ with $A[i]>A[j]$; $0\\le\\text{inv}(A)\\le n(n-1)/2$, 0 for sorted and the maximum for reversed input.",
     "<strong>Average:</strong> pairing each permutation with its reverse, every pair is inverted in exactly one of the two, so the average is $\\frac12\\binom n2=n(n-1)/4$.",
     "<strong>Bound:</strong> an exchange of adjacent elements changes inv by exactly 1, so every such algorithm takes $\\Omega(n^2)$ on average; Shellsort, heapsort, quicksort, mergesort beat it by moving keys far."],
    "$$\\mathbb E[\\text{inv}(A)]=\\frac12\\binom n2=\\frac{n(n-1)}4\\ \\Longrightarrow\\ \\Omega(n^2)\\ \\text{adjacent swaps on average}$$",
    "<strong>Why neighbour swaps are doomed.</strong> On a shelf in random order, about a quarter of all pairs of books are in the wrong "
    "order relative to each other. If each move only swaps two neighbours, each move fixes at most one such pair, so the work grows like "
    "the square of the shelf length.",
    "Concluding that every comparison sort is Ω(n²): the bound is only for algorithms that exchange adjacent elements. Comparison sorts "
    "that move keys far (heapsort, mergesort) achieve O(n log n), and their own lower bound is Ω(n log n).",
    "THEOREM",
    stmt("Inversions and adjacent exchanges.",
         [ln("An inversion of $A[1..n]$ is a pair $i<j$ with $A[i]>A[j]$. The average number of inversions of a random permutation"),
          ln("of $n$ distinct keys is $n(n-1)/4$.", True),
          ln("Any algorithm that sorts by exchanging adjacent elements requires $\\Omega(n^2)$ time on average.")],
         "IISc DSA notes 9.4; Weiss 7.3"),
    "On a randomly ordered shelf, how many pairs of books are out of order, and what does that mean for sorting by neighbour swaps?",
    ["<strong>$\\frac12\\binom n2$ = half of all pairs.</strong> A permutation and its reverse together invert every pair once.",
     "<strong>One swap, one inversion.</strong> Adjacent exchanges can do no better.",
     "<strong>$\\Omega(n^2)$ = the barrier.</strong> Broken only by moving keys across long distances."])
story(c4, "INVERSIONS", "Inversions explain why the simple sorts are quadratic and point to Shellsort's long-distance moves.",
      f=[(71301, "bubble sort"), (71302, "insertion sort")], n=[(71305, "Shellsort")])

# ---------- 13.05 Shellsort ----------
vals = ["8", "3", "6", "1", "7", "2", "5", "4"]
parts = [N(14, 14, "h = 4: sort the four interleaved pairs", 6.2, "start"),
         shelfrow(22, 52, vals, w=22, h=26, sz=6.4, hl=(0, 4))]
for i in range(4):
    x1, x2 = 22 + i * 24 + 11, 22 + (i + 4) * 24 + 11
    yy = 58 + i * 6
    parts.append(P(f"M {x1} {yy - 4} L {x1} {yy} L {x2} {yy} L {x2} {yy - 4}", "none", 0.6))
parts += [N(14, 100, "then h = 2, then h = 1 (insertion sort)", 6.2, "start"),
          N(14, 112, "an h-sorted file stays h-sorted after k-sorting", 6.2, "start"),
          N(14, 124, "Hibbard's 1, 3, 7, …, 2ᵏ − 1: Θ(n^1.5) worst case", 6.2, "start"),
          N(14, 136, "Shell's n/2, n/4, …, 1: Θ(n²) worst case", 6.2, "start")]
c5 = card(TP, 5, "SHELLSORT", "Shellsort: Insertion Sort on Long Strides, h-Sorted Files Stay Sorted",
    parts,
    "Shellsort first sorts books 4 slots apart (8 with 7, 3 with 2, …), then 2 apart, then neighbours. Early passes move books far in one "
    "step, removing many inversions at once, so the final insertion sort has little left to do.",
    ["<strong>Algorithm:</strong> for a decreasing increment sequence $h_t>\\dots>h_1=1$, $h_k$-sort the array: insertion sort on each of the $h_k$ interleaved subsequences.",
     "<strong>Key fact:</strong> an $h_k$-sorted array remains $h_k$-sorted after it is $h_{k-1}$-sorted, so the work of earlier passes is never undone.",
     "<strong>Cost:</strong> depends on the increments: Shell's $n/2,n/4,\\dots$ is $\\Theta(n^2)$ worst case; Hibbard's $2^k-1$ gives $\\Theta(n^{3/2})$; in place, not stable."],
    "$$A[i]\\le A[i+h_k]\\ \\ \\forall i\\quad\\text{is preserved by } h_{k-1}\\text{-sorting};\\qquad T_{\\text{Hibbard}}=\\Theta(n^{3/2})$$",
    "<strong>Rough sorting first.</strong> Before tidying neighbours, swap books that stand far apart: first those 4 slots apart, then 2, "
    "then 1. A book that belongs at the other end of the shelf crosses it in a few long jumps instead of many small ones.",
    "Using increments with common factors (like powers of 2): odd and even positions never mix until the last pass, which can leave "
    "Θ(n²) work for the final insertion sort. Relatively prime increments such as 2ᵏ − 1 avoid this.",
    "THEOREM",
    stmt("Shellsort.",
         [ln("Given increments $h_t>\\dots>h_1=1$, Shellsort performs, for $k=t,\\dots,1$, an insertion sort on each subsequence"),
          ln("of elements $h_k$ apart. If an array is $h_k$-sorted and then $h_{k-1}$-sorted, it remains $h_k$-sorted.", True),
          ln("With Shell's increments $\\lfloor n/2^k\\rfloor$ the worst case is $\\Theta(n^2)$; with Hibbard's increments $2^k-1$ it is $\\Theta(n^{3/2})$.")],
         "IISc DSA notes 9.5; Weiss 7.4 (Theorems 7.3, 7.4)"),
    "Before tidying neighbours, you swap books that are far apart. Why does that help, and why is the work of early passes not wasted?",
    ["<strong>$A[i]\\le A[i+h_k]$ = $h_k$-sorted.</strong> Every stride-$h_k$ chain is in order.",
     "<strong>Preserved by later passes.</strong> So inversions removed early stay removed.",
     "<strong>$\\Theta(n^{3/2})$ = Hibbard.</strong> Beats the $\\Omega(n^2)$ neighbour-swap barrier."])
story(c5, "SHELLSORT", "The first sort to break the quadratic barrier, by long-distance moves.",
      f=[(71304, "inversions"), (71302, "insertion sort")], n=[(71306, "heapsort")])

# ---------- 13.06 Heapsort ----------
parts = [N(14, 14, "1. buildheap (max-heap): O(n)", 6.2, "start"),
         cells(22, 22, ["8", "7", "6", "4", "5", "2", "1", "3"], w=22, h=13, hl=(0,), sz=6.4),
         N(14, 52, "2. swap max to the end, shrink, percolate down", 6.2, "start"),
         cells(22, 60, ["7", "5", "6", "4", "3", "2", "1", "8"], w=22, h=13, dark=(7,), sz=6.4),
         N(204, 84, "sorted", 6, "middle"),
         N(14, 104, "n − 1 deletemax steps of O(log n)", 6.2, "start"),
         N(14, 116, "total O(n log n) worst case, in place", 6.2, "start"),
         N(14, 128, "about 2n log₂ n comparisons, not stable", 6.2, "start")]
c6 = card(TP, 6, "HEAPSORT", "Heapsort: Buildheap Plus n − 1 Deletemax, O(n log n) in Place",
    parts,
    "Heapsort makes the shelf a max-heap in O(n), then repeatedly swaps the largest book at the root into the last unsorted slot and "
    "repairs the heap on the shrunken part. Each repair is O(log n), so the whole sort is O(n log n) in the worst case, with no extra space.",
    ["<strong>Algorithm:</strong> buildheap on $A[1..n]$ (max at the root); for $i=n,\\dots,2$: exchange $A[1]$ and $A[i]$, then percolate $A[1]$ down in $A[1..i-1]$.",
     "<strong>Cost:</strong> buildheap $O(n)$ plus $n-1$ percolations of $O(\\log n)$: $O(n\\log n)$ worst case, about $2n\\log_2 n$ comparisons.",
     "<strong>Properties:</strong> in place (the sorted part grows at the end of the same array), not stable; selection sort with a heap instead of a linear scan."],
    "$$T(n)=\\underbrace{O(n)}_{\\text{buildheap}}+\\sum_{i=2}^{n}O(\\log i)=O(n\\log n)$$",
    "<strong>The holds trick for reshelving.</strong> Arrange the cart so the largest call number is always on top (a heap). Take it, put it "
    "at the far end of the shelf, let the cart settle, repeat. The cart and the finished shelf share the same space, so no second cart "
    "is needed.",
    "Building the heap by n inserts and calling that the main cost: buildheap is O(n); the n − 1 deletemax steps are what cost "
    "O(n log n). And heapsort uses a max-heap to fill the array from the back, not a min-heap.",
    "ALGORITHM",
    stmt("Heapsort.",
         [ln("Build a max-heap on $A[1..n]$. For $i=n$ down to 2: exchange $A[1]$ with $A[i]$ and restore the heap property in $A[1..i-1]$"),
          ln("by percolating $A[1]$ down.", True),
          ln("Heapsort sorts in place in $O(n\\log n)$ time in the worst case; it is not stable.")],
         "IISc DSA notes 9.6; CLRS 6.4"),
    "The returns cart is arranged so the largest call number is always on top. How do you fill the shelf from it without a second cart?",
    ["<strong>$O(n)$ = buildheap.</strong> Bottom-up, as in Topic 9.",
     "<strong>$\\sum O(\\log i)$ = deletemax steps.</strong> One root-to-leaf repair each.",
     "<strong>$O(n\\log n)$ worst case.</strong> Matches the comparison lower bound up to a constant."])
story(c6, "HEAPSORT", "Heapsort is selection sort with a heap: guaranteed n log n, in place, but quicksort is faster on average.",
      f=[(70903, "buildheap"), (71303, "selection sort")], n=[(71401, "quicksort")])
