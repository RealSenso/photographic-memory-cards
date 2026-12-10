"""DSA topic 02: the list ADT, array and pointer implementations, stacks, queues (circular array), stack-realizable permutations.
Library picture: a shelf row of slots (array), "see next" slips between books (linked list), the returns cart (stack),
the checkout line at the round desk (circular queue)."""
from dsa_lib import *

SUBJECT = "DSA"
TP = 2

# ---------- 2.01 List ADT, array implementation ----------
parts = [N(120, 14, "shelf row: positions 1 … n in contiguous slots", 6.6),
         cells(20, 24, ["a₁", "a₂", "a₃", "a₄", "a₅", "a₆", "", ""], w=24, h=16, idx=1, sz=7),
         cells(20, 74, ["a₁", "a₂", "x", "a₃", "a₄", "a₅", "a₆", ""], w=24, h=16, hl=(2,), idx=1, sz=7),
         N(120, 110, "Insert(x, 3): every book from position 3 on moves one slot right", 6.4)]
for i in range(2, 6):
    parts.append(arrow(20 + i * 24 + 14, 48, 20 + (i + 1) * 24 + 10, 71, 0.7))
parts += [N(120, 124, "Retrieve(p): one step · Insert / Delete at p: n − p + 1 moves", 6.4),
          N(120, 136, "Locate(x): scan up to n slots", 6.4)]
c1 = card(TP, 1, "SEQUENCES", "The List ADT and Its Array Implementation",
    parts,
    "A shelf row holds a₁ … a₆ in contiguous slots. Inserting x at position 3 shifts a₃ … a₆ one slot to the right, so an insertion "
    "or deletion at position p costs n − p + 1 moves, while reading position p costs one step.",
    ["<strong>List ADT:</strong> a sequence $a_1,\\dots,a_n$ ($n\\ge 0$) with Insert$(x,p)$, Delete$(p)$, Locate$(x)$, Retrieve$(p)$, Next, Prev, First, End.",
     "<strong>Array implementation:</strong> elements in contiguous cells plus an index <i>last</i>; End$(L)=$ last$+1$.",
     "<strong>Costs:</strong> Retrieve is $O(1)$; Insert and Delete shift up to $n$ elements, $O(n)$; Locate scans, $O(n)$."],
    "$$\\text{Insert}(x,p):\\ a_{i+1}\\leftarrow a_i\\ \\ (i=n,\\dots,p),\\quad a_p\\leftarrow x\\qquad\\Rightarrow\\ n-p+1 \\text{ moves}$$",
    "<strong>A new book in the middle of a full shelf.</strong> On a packed shelf in call-number order, a new book at position 3 means "
    "sliding every later book one slot along. Finding the 5th book is instant (count five slots); making room near the front is the slow part.",
    "Forgetting the shift count: inserting at the front of an array list is Θ(n), not O(1). And the array has a fixed maxlength: "
    "Insert must check “list is full” and that p is a valid position (1 ≤ p ≤ last + 1).",
    "DEFINITION",
    stmt("List ADT (array implementation).",
         [ln("A list is a sequence $a_1,a_2,\\dots,a_n$ ($n\\ge 0$) of elements of one type; $a_i$ is at position $i$."),
          ln("Operations: Insert$(x,p,L)$, Delete$(p,L)$, Locate$(x,L)$, Retrieve$(p,L)$, Next, Prev, Makenull, First, End$(L)$."),
          ln("In the array implementation the elements occupy contiguous cells $0,\\dots,$last; End$(L)=$last$+1$."),
          ln("Retrieve takes $O(1)$ time; Insert and Delete at position $p$ shift $n-p+1$ elements, $O(n)$ in the worst case.", True)],
         "IISc DSA notes 2.1, 2.2.1; CLRS 10.1"),
    "A new book belongs at position 3 of a packed shelf row. How many books have to move, and how long does finding the 5th book take?",
    ["<strong>$a_{i+1}\\leftarrow a_i$ = sliding a book along.</strong> Done from the end backwards so nothing is overwritten.",
     "<strong>$i=n,\\dots,p$ = only the books after the gap.</strong> Inserting at the end costs nothing; at the front, everything moves.",
     "<strong>$n-p+1$ moves = the price of contiguity.</strong> Direct access to position $p$ comes from the same contiguity that makes insertion slow."])
story(c1, "ARRAY LIST", "Sequences are the first of the four basic structures (lists, dictionaries, priority queues, graphs); arrays are the simplest way to store one.",
      f=[(70103, "costs stated as growth rates")], n=[(70202, "slips between books remove the shifting"), (71302, "insertion sort shifts the same way")])

# ---------- 2.02 Linked lists ----------
parts = [N(120, 14, "singly linked: each book carries a slip naming the next one", 6.4)]
xs = [14, 66, 118, 170]
labs = ["header", "a₁", "a₂", "a₃"]
for i, x in enumerate(xs):
    parts.append(listnode(x, 22, labs[i], w=34, h=13, sz=6.2))
    if i < 3:
        parts.append(ptr(x + 30, 28.5, xs[i + 1] - 1, 28.5))
parts.append(N(214, 31, "∅", 7))
parts += [N(120, 56, "Insert x after a₁: two slip changes, nothing moves", 6.4),
          listnode(66, 64, "a₁", w=34, h=13, sz=6.2), listnode(170, 64, "a₂", w=34, h=13, sz=6.2),
          listnode(118, 92, "x", w=34, h=13, sz=6.2),
          ptr(96, 70.5, 168, 70.5, d="3 2"), N(132, 66, "old slip", 5.8),
          ptr(96, 73, 120, 92), N(98, 88, "1", 6, "end"), ptr(148, 98.5, 186, 78), N(176, 92, "2", 6, "start"),
          N(120, 122, "doubly linked: a second slip back to the previous book", 6.4),
          N(120, 134, "Insert / Delete at a known place O(1) · Locate O(n)", 6.6)]
c2 = card(TP, 2, "SEQUENCES", "Linked Lists: Singly and Doubly Linked",
    parts,
    "Each book carries a slip naming the next book. Inserting x after a₁ changes two slips (x → a₂, then a₁ → x) and moves no book; "
    "the old slip a₁ → a₂ is dropped. Finding a book still means following the slips from the header.",
    ["<strong>Singly linked:</strong> cells $(a_i,\\ \\text{next})$; a header cell; position $i$ = pointer to the cell before $a_i$, so insertion before $a_i$ is $O(1)$.",
     "<strong>Doubly linked:</strong> cells carry next and previous pointers; Delete$(p)$ and Prev$(p)$ become $O(1)$ at the cost of one extra pointer per element.",
     "<strong>Trade-off with arrays:</strong> no shifting and no fixed size, but no $O(1)$ access to the $k$-th element and extra space for pointers."],
    "$$x.\\text{next}\\leftarrow p.\\text{next};\\quad p.\\text{next}\\leftarrow x\\qquad(O(1),\\ \\text{order matters})$$",
    "<strong>Slips instead of slots.</strong> If every book carries a slip saying which book comes next, a new book can go anywhere in "
    "the order: write its slip, then change one old slip. No book moves. The price: to find the 40th book you follow 40 slips.",
    "Doing the two pointer changes in the wrong order: setting p.next ← x first loses the rest of the list. Also, deleting from a "
    "singly linked list needs the pointer to the cell before the one removed; that is why position i points to the previous cell.",
    "DEFINITION",
    stmt("Pointer implementation of lists.",
         [ln("A singly linked list stores each $a_i$ in a cell with a pointer to the cell of $a_{i+1}$; a header cell precedes $a_1$."),
          ln("Position $i$ is a pointer to the cell holding the pointer to $a_i$, so End$(L)$ points to the last cell."),
          ln("Insert$(x,p)$ and Delete$(p)$ take $O(1)$ time; Locate and Retrieve by index take $O(n)$."),
          ln("A doubly linked list adds a pointer to the previous cell, making Prev and Delete $O(1)$ without a predecessor search.")],
         "IISc DSA notes 2.2.2-2.2.3; CLRS 10.2"),
    "Every book carries a slip naming the next book. How do you put a new book after a₁ without moving any book?",
    ["<strong>$x.\\text{next}\\leftarrow p.\\text{next}$ = the new book points on.</strong> First copy the old slip, so the tail is not lost.",
     "<strong>$p.\\text{next}\\leftarrow x$ = redirect the old slip.</strong> Now a₁ names x; the order reads a₁, x, a₂.",
     "<strong>$O(1)$ = no shifting.</strong> Only two slips change, however long the list is; finding $p$ in the first place is the $O(n)$ part."])
story(c2, "LINKED LIST", "Pointers trade direct access for cheap insertion; stacks, queues, hash chains and skip lists are all built from these cells.",
      f=[(70201, "the shifting this removes")], n=[(70203, "a list used only at one end"), (70302, "chains in a hash table"), (70401, "skip lists add express pointers")])

# ---------- 2.03 Stack ----------
parts = [N(70, 14, "the returns cart", 6.6),
         flatbook(36, 30, "Ross", 60, 11, GREY), flatbook(36, 41, "CLRS", 60, 11), flatbook(36, 52, "Axler", 60, 11), flatbook(36, 63, "Knuth", 60, 11),
         L(30, 76, 110, 76, 1), L(36, 76, 36, 104, 0.9), L(104, 76, 104, 104, 0.9), C(40, 108, 3.5, "#ffffff", 0.9), C(100, 108, 3.5, "#ffffff", 0.9),
         N(32, 37, "top", 6.2, "end"),
         arrow(150, 36, 112, 36, 0.8), N(156, 30, "push(x): put on top", 6.4, "start"),
         arrow(112, 46, 150, 54, 0.8), N(156, 58, "pop: take the top one", 6.4, "start"),
         N(156, 78, "last in, first out", 6.4, "start"),
         N(156, 94, "array: top index", 6.2, "start"), N(156, 102, "list: top = first cell", 6.2, "start"),
         N(120, 128, "push, pop, top, empty: O(1) each", 6.8)]
c3 = card(TP, 3, "LIFO", "Stacks: Last In, First Out",
    parts,
    "Returned books are piled on the cart; push puts a book on top, pop takes the top one off. The book returned last (Ross) is "
    "reshelved first. With an array or a linked list, every operation is O(1).",
    ["<strong>Stack ADT:</strong> a list in which all insertions and deletions happen at one end, the top: Makenull, Top, Pop, Push$(x)$, Empty.",
     "<strong>Implementations:</strong> an array with a top index (fixed capacity) or a linked list whose first cell is the top; all operations $O(1)$.",
     "<strong>Use:</strong> procedure calls and recursion (the call stack), expression evaluation, depth-first search."],
    "$$\\text{Pop}(\\text{Push}(x,S))=S,\\qquad \\text{Top}(\\text{Push}(x,S))=x$$",
    "<strong>The returns cart.</strong> Books dropped at the desk are piled on a cart, and the assistant always takes the top one. "
    "The book returned last is shelved first; the first book returned waits at the bottom. That is a stack, and it costs one step per book either way.",
    "Popping an empty stack or pushing onto a full array stack: check Empty first. And a stack reverses order: n pushes then n pops "
    "give the sequence backwards, which is why it cannot output every permutation (see 2.05).",
    "DEFINITION",
    stmt("Stack (LIFO list).",
         [ln("A stack is a list in which all insertions and deletions occur at one end, the top."),
          ln("Operations: Makenull$(S)$, Top$(S)$, Pop$(S)$, Push$(x,S)$, Empty$(S)$, with"),
          ln("Top$(\\text{Push}(x,S))=x$ and Pop$(\\text{Push}(x,S))=S$.", True),
          ln("In the array and the linked implementation each operation takes $O(1)$ time.")],
         "IISc DSA notes 2.3; CLRS 10.1"),
    "Books are piled on the returns cart as they come in. Which one is shelved first, and how long does each step take?",
    ["<strong>$\\text{Top}(\\text{Push}(x,S))=x$ = last in is first seen.</strong> The book just put on the cart is the one on top.",
     "<strong>$\\text{Pop}(\\text{Push}(x,S))=S$ = undo.</strong> Taking it off leaves the cart exactly as before.",
     "<strong>One end only = $O(1)$.</strong> Nothing below the top is touched, so no operation depends on $n$."])
story(c3, "STACK", "Restricting a list to one end gives the stack, the structure behind recursion and depth-first search.",
      f=[(70202, "a list with one working end")], n=[(70205, "which orders a stack can produce"), (71101, "DFS keeps its path on a stack")])

# ---------- 2.04 Queue, circular array ----------
cx, cy, R1, R2 = 70, 74, 44, 26
parts = [N(70, 14, "checkout desk: n = 8 slots in a ring", 6.4)]
labs = ["", "", "r₁", "r₂", "r₃", "r₄", "", ""]
for i in range(8):
    a0, a1 = math.radians(-90 + i * 45 + 1), math.radians(-90 + (i + 1) * 45 - 1)
    pts = [(cx + R1 * math.cos(a0), cy + R1 * math.sin(a0)), (cx + R1 * math.cos(a1), cy + R1 * math.sin(a1)),
           (cx + R2 * math.cos(a1), cy + R2 * math.sin(a1)), (cx + R2 * math.cos(a0), cy + R2 * math.sin(a0))]
    parts.append(PG(" ".join(f"{x:.1f},{y:.1f}" for x, y in pts), GREY if labs[i] else "#ffffff", 0.8))
    am = math.radians(-90 + i * 45 + 22.5)
    if labs[i]:
        parts.append(N(cx + 35 * math.cos(am), cy + 35 * math.sin(am) + 2.2, labs[i], 6.2))
    parts.append(N(cx + 51 * math.cos(am), cy + 51 * math.sin(am) + 2, str(i), 5.6))
parts += [N(cx, cy - 2, "clockwise", 5.8), N(cx, cy + 6, "→", 6.4),
          N(132, 46, "front = 2: next reader served", 6.4, "start"),
          N(132, 58, "rear = 5: last reader in line", 6.4, "start"),
          N(132, 76, "enqueue: rear ← (rear + 1) mod n", 6.4, "start"),
          N(132, 88, "dequeue: front ← (front + 1) mod n", 6.4, "start"),
          N(132, 106, "one slot kept empty:", 6.4, "start"), N(132, 116, "full when (rear + 2) mod n = front", 6.4, "start"),
          N(132, 130, "all operations O(1)", 6.4, "start")]
c4 = card(TP, 4, "FIFO", "Queues and the Circular Array",
    parts,
    "Readers r₁ … r₄ wait in slots 2 to 5 of an 8-slot ring. Enqueue moves rear one slot clockwise, dequeue moves front; the line "
    "travels round the ring and never needs shifting. One slot stays empty so that full and empty can be told apart.",
    ["<strong>Queue ADT:</strong> insert at the rear (Enqueue), delete at the front (Dequeue), plus Front, Empty, Makenull; first in, first out.",
     "<strong>Circular array:</strong> indices move clockwise mod $n$; with front pointing at the first element and rear at the last, the length is $(\\text{rear}-\\text{front}+1)\\bmod n$.",
     "<strong>Full versus empty:</strong> keep one slot unused (at most $n-1$ elements) or keep a count; a circular linked list needs only a tail pointer."],
    "$$\\text{rear}\\leftarrow(\\text{rear}+1)\\bmod n,\\qquad \\text{front}\\leftarrow(\\text{front}+1)\\bmod n$$",
    "<strong>The round checkout desk.</strong> Readers join the line at the rear and are served at the front. If the line were a straight row, "
    "serving the front reader would shuffle everyone forward; at a round desk with numbered spots, only the two markers “next to serve” "
    "and “last in line” move round.",
    "Testing full and empty with the same condition: with front and rear alone, an empty and a completely full ring look identical. "
    "Leave one slot free (capacity n − 1) or store the count, and state the convention you use for front and rear.",
    "DEFINITION",
    stmt("Queue and its circular-array implementation.",
         [ln("A queue is a list with insertions at the rear and deletions at the front (FIFO)."),
          ln("In a circular array $Q[0..n-1]$ with front at the first and rear at the last element,"),
          ln("Enqueue sets rear $\\leftarrow$ (rear$+1)\\bmod n$; Dequeue sets front $\\leftarrow$ (front$+1)\\bmod n$.", True),
          ln("The queue holds (rear $-$ front $+1)\\bmod n$ elements; using at most $n-1$ slots,"),
          ln("it is empty iff (rear$+1)\\bmod n=$ front and full iff (rear$+2)\\bmod n=$ front. Each operation is $O(1)$.", True)],
         "IISc DSA notes 2.4, problem 2.6.8; Aho-Hopcroft-Ullman 2.4"),
    "Readers wait at a round desk with 8 numbered spots. What moves when one is served, and how do you tell a full ring from an empty one?",
    ["<strong>(rear + 1) mod n = join the line.</strong> The last-in-line marker steps clockwise; past slot 7 it wraps to 0.",
     "<strong>(front + 1) mod n = serve a reader.</strong> Only the marker moves; nobody shuffles forward.",
     "<strong>One empty slot = an unambiguous ring.</strong> Otherwise front and rear sit in the same relative place for 0 and for n readers."])
story(c4, "QUEUE", "The other one-ended discipline: first in, first out. Breadth-first search and Kruskal's edge stream both run on it.",
      f=[(70203, "the LIFO counterpart")], n=[(71103, "BFS visits branches in queue order"), (70901, "a queue ordered by priority instead of arrival")])

# ---------- 2.05 Stack-realizable permutations ----------
parts = [N(120, 14, "books 1, 2, 3 come in; each can wait on the cart", 6.4),
         N(30, 40, "in: 1 2 3", 6.8), arrow(54, 46, 96, 62, 0.8), N(72, 64, "push", 6, "end"),
         R(100, 50, 40, 46, "#ffffff", 0.9), flatbook(104, 84, "1", 32, 9, GREY), flatbook(104, 75, "3", 32, 9),
         N(120, 104, "cart (stack)", 6.2),
         arrow(144, 62, 184, 46, 0.8), N(166, 64, "pop", 6, "start"), N(206, 40, "out: 2 …", 6.8),
         N(120, 122, "out 2 3 1: possible · out 3 1 2: impossible", 6.6),
         N(120, 134, "(3 came out, so 1 is under 2 on the cart)", 6.2)]
c5 = card(TP, 5, "STACK ORDERS", "Stack-Realizable Permutations and the Catalan Numbers",
    parts,
    "Books 1, 2, 3 arrive in order and may wait on the cart before leaving. After 2 has left and 3 is pushed, 1 lies under 3: "
    "the order 2 3 1 is possible, but 3 1 2 is not, because once 3 is out, 1 is buried under 2.",
    ["<strong>Realizable:</strong> output $p_1\\dots p_n$ of input $1\\dots n$ through one stack; possible iff no $i\\lt j\\lt k$ with $p_j\\lt p_k\\lt p_i$ (no 312 pattern).",
     "<strong>Count:</strong> exactly $C_n=\\frac1{n+1}\\binom{2n}n$ permutations are realizable: 1, 2, 5, 14, 42, …",
     "<strong>Same number:</strong> $C_n$ also counts binary trees on $n$ nodes and well-formed strings of $n$ pairs of parentheses (push = “(”, pop = “)”)."],
    "$$\\#\\{\\text{stack-realizable permutations of } 1..n\\}=C_n=\\frac{1}{n+1}\\binom{2n}{n}$$",
    "<strong>Which shelving orders can the cart produce?</strong> Books arrive at the desk in order 1, 2, 3 and each may wait on the cart. "
    "The assistant can produce 1 2 3, 3 2 1 or 2 3 1, but never 3 1 2: to get 3 out first, 1 and 2 go on the cart with 2 on top, so 2 must leave before 1. "
    "Of the 6 orders of three books, 5 are possible.",
    "Thinking a stack can produce every order: only Cₙ of the n! permutations (5 of 6 for n = 3, 14 of 24 for n = 4). The forbidden "
    "pattern is p_j < p_k < p_i with i < j < k: a large element, then the smallest, then the middle one.",
    "THEOREM",
    stmt("Stack-realizable permutations.",
         [ln("Pass $1,2,\\dots,n$ in order through a stack, popping at any time, to output $p_1p_2\\dots p_n$."),
          ln("The output $p$ is realizable if and only if there are no indices $i\\lt j\\lt k$ with $p_j\\lt p_k\\lt p_i$."),
          ln("The number of realizable permutations is the Catalan number"),
          ln("$C_n=\\dfrac{1}{n+1}\\dbinom{2n}{n}$,", True),
          ln("which also counts binary trees with $n$ nodes and well-formed strings of $n$ parenthesis pairs.")],
         "IISc DSA notes 4.2, problem 2.6.9; Knuth Vol. 1, 2.2.1"),
    "Books 1, 2, 3 arrive in order and can wait on the cart. Can the assistant shelve them in the order 3, 1, 2?",
    ["<strong>$p_j\\lt p_k\\lt p_i$ = the forbidden pattern.</strong> When $p_i$ leaves, every smaller book is on the cart in increasing order upwards, so they must leave largest first.",
     "<strong>$C_n$ = how many orders survive.</strong> A push/pop sequence is a balanced string of $n$ pushes and $n$ pops.",
     "<strong>$\\frac1{n+1}\\binom{2n}n$ = balanced strings.</strong> Of the $\\binom{2n}n$ arrangements of pushes and pops, a $\\frac1{n+1}$ fraction never pops an empty cart."])
story(c5, "STACK ORDERS", "A classic exam fact: a stack cannot permute freely, and the count of what it can do reappears as the number of binary trees.",
      f=[(70203, "the stack being counted")], n=[(70502, "Cₙ binary trees on n nodes")])
