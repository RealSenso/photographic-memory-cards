"""DSA drawing helpers and card kit. The everyday picture for all of DSA is THE CITY LIBRARY:
books with call numbers (keys), shelf slots (array cells), "see next" slips (list pointers), the returns cart (stack),
the checkout line (queue), the hold shelf with pigeonholes (hash table), express signs along an aisle (skip list),
the catalogue (search tree) and its drawer cabinet (B-tree), the front-desk pile (splay tree), the holds list (heap),
the branches and the book van's roads (graphs), reshelving a cart of returns (sorting), and packing the van (NP).

Card ids are 7TTCC (topic TT, card CC). Topic modules scripts/subj_dsa_NN.py call card(...) and fill STORY;
scripts/build_dsa.py collects them and writes cards_dsa.js and story_dsa.js."""
import json, math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from subj_lib import T, L, P, C, R, E, PG, svg, poly  # noqa: F401
from subj_lib import N as _N


def N(x, y, s, sz=8.5, a="middle", w="normal"):
    """sans-serif label (x, y may be numbers or numeric strings); kept inside the canvas by subj_lib"""
    return _N(round(float(x), 1), round(float(y), 1), s, sz, a, w)
from air_lib import arrow  # noqa: F401

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HL = ["highlight-cyan", "highlight-amber", "highlight-emerald", "highlight-purple"]
GREY, LIGHT, DARK = "#e5e9f0", "#f8fafc", "#cbd2dc"

DSA_TOPICS = {
    1: ("01_Complexity_Asymptotic_Notation_and_Recurrences", "01 · Complexity, O/Ω/Θ & Recurrences"),
    2: ("02_Lists_Stacks_and_Queues", "02 · Lists, Stacks & Queues"),
    3: ("03_Dictionaries_and_Hashing", "03 · Dictionaries & Hashing"),
    4: ("04_Skip_Lists", "04 · Skip Lists"),
    5: ("05_Trees_Traversals_and_Huffman_Codes", "05 · Trees, Traversals & Huffman Codes"),
    6: ("06_Binary_Search_Trees", "06 · Binary Search Trees"),
    7: ("07_Splay_Trees_and_Amortized_Analysis", "07 · Splay Trees & Amortized Analysis"),
    8: ("08_Balanced_Trees_AVL_Red_Black_2_3_and_B_Trees", "08 · AVL, Red-Black, 2-3 & B-Trees"),
    9: ("09_Priority_Queues_Binary_Heaps_and_Binomial_Queues", "09 · Heaps & Binomial Queues"),
    10: ("10_Shortest_Paths_Dijkstra_Floyd_and_Warshall", "10 · Shortest Paths: Dijkstra, Floyd, Warshall"),
    11: ("11_Graph_Search_DFS_BFS_DAGs_and_Strong_Components", "11 · DFS, BFS, DAGs & Strong Components"),
    12: ("12_Undirected_Graphs_MST_Union_Find_and_TSP", "12 · MSTs, Union-Find & TSP"),
    13: ("13_Elementary_Sorting_Shellsort_and_Heapsort", "13 · Elementary Sorts, Shellsort & Heapsort"),
    14: ("14_Quicksort_and_Mergesort", "14 · Quicksort & Mergesort"),
    15: ("15_Selection_Sorting_Lower_Bound_and_Radix_Sort", "15 · Selection, Lower Bound & Radix Sort"),
    16: ("16_NP_Completeness", "16 · NP-Completeness"),
}

# story arcs: topics that read as one story (STORY n · STEP k)
ARCS = {1: [1], 2: [2], 3: [3, 4, 6, 7, 8], 4: [5], 5: [9], 6: [10, 11, 12], 7: [13, 14, 15], 8: [16]}


# ---------------------------------------------------------------- text helpers for cards
def ln(s, indent=False):
    return f'<span class="ln{" in" if indent else ""}">{s}</span>'


def stmt(head, lines, src):
    return f"<b>{head}</b>" + "".join(lines) + f'<span class="src">{src}</span>'


CARDS, STORY = [], {}


def card(topic, k, category, title, parts, caption, core, math_, conn, trap, kind, statement, hint, breakdown):
    tid, ttitle = DSA_TOPICS[topic]
    cid = 70000 + topic * 100 + k
    assert len(breakdown) == 3 and len(core) == 3, cid
    CARDS.append({
        "id": cid, "subject": "DSA", "topicId": tid, "topicTitle": ttitle, "cardNumber": f"{k:02d}",
        "category": category, "highlighterClass": HL[(k - 1) % 4], "title": title,
        "drawingSvg": svg(cid, *parts), "drawingCaption": caption, "coreTranslation": core, "math": math_,
        "personalConnection": conn, "examTrap": trap, "stmtKind": kind, "statement": statement, "hint": hint,
        "breakdown": breakdown, "textbookImg": None, "textbookRef": None,
    })
    return cid


def story(cid, tag, b, f=(), n=()):
    STORY[cid] = {"tag": tag, "b": b, "f": [list(x) for x in f], "n": [list(x) for x in n]}


# ---------------------------------------------------------------- drawing helpers (library picture)
def f1(v):
    return f"{v:.1f}"


def cells(x, y, vals, w=16, h=14, hl=(), dark=(), idx=None, sz=7, isz=5.6):
    """a row of shelf slots (array cells); hl = light-grey slots, dark = darker slots; idx = labels under each slot"""
    out = []
    for i, v in enumerate(vals):
        fill = DARK if i in dark else GREY if i in hl else "#ffffff"
        out.append(R(f1(x + i * w), y, w, h, fill, 0.9))
        if v != "" and v is not None:
            out.append(N(f1(x + i * w + w / 2), f1(y + h / 2 + sz * 0.36), str(v), sz))
        if idx is not None:
            out.append(N(f1(x + i * w + w / 2), f1(y + h + isz + 1.5), str(idx[i]) if not isinstance(idx, int) else str(idx + i), isz))
    return "".join(out)


def vcells(x, y, vals, w=18, h=12, hl=(), dark=(), idx=None, sz=6.6, isz=5.8):
    """a column of slots (pigeonholes); idx labels to the left"""
    out = []
    for i, v in enumerate(vals):
        fill = DARK if i in dark else GREY if i in hl else "#ffffff"
        out.append(R(f1(x), f1(y + i * h), w, h, fill, 0.9))
        if v != "" and v is not None:
            out.append(N(f1(x + w / 2), f1(y + i * h + h / 2 + sz * 0.36), str(v), sz))
        if idx is not None:
            out.append(N(f1(x - 3), f1(y + i * h + h / 2 + isz * 0.36), str(idx[i]) if not isinstance(idx, int) else str(idx + i), isz, "end"))
    return "".join(out)


def node(x, y, lab="", r=7, fill="#ffffff", sz=6.8, w=1):
    out = C(f1(x), f1(y), r, fill, w)
    if lab != "":
        out += N(f1(x), f1(y + sz * 0.36), str(lab), sz)
    return out


def edge(x1, y1, x2, y2, r1=7, r2=7, w=0.9, d=None, ar=False):
    """line between two node centres, trimmed so it starts and ends on the circles"""
    dx, dy = x2 - x1, y2 - y1
    s = math.hypot(dx, dy) or 1
    a = (x1 + dx * r1 / s, y1 + dy * r1 / s)
    b = (x2 - dx * (r2 + (1.5 if ar else 0)) / s, y2 - dy * (r2 + (1.5 if ar else 0)) / s)
    return L(f1(a[0]), f1(a[1]), f1(b[0]), f1(b[1]), w, d=d, ar=ar)


def tree(pos, edges, r=7, fill=None, sz=6.8, labels=None, w=1):
    """pos = {name: (x, y)}; edges = [(parent, child)]; labels = {name: text} (default: name); fill = {name: colour}"""
    fill = fill or {}
    labels = labels if labels is not None else {k: k for k in pos}
    out = [edge(*pos[a], *pos[b], r, r) for a, b in edges]
    out += [node(*pos[k], labels.get(k, ""), r, fill.get(k, "#ffffff"), sz, w) for k in pos]
    return "".join(out)


def bst(keys, x0=120, y0=18, dx=52, dy=22, r=7, fill=None, sz=6.6):
    """binary search tree built by inserting keys in order; horizontal gap halves per level. Returns (svg, positions)."""
    root, kids, pos = None, {}, {}
    for k in keys:
        if root is None:
            root, pos[k] = k, (x0, y0)
            continue
        cur, depth = root, 1
        while True:
            side = 0 if k < cur else 1
            nxt = kids.get((cur, side))
            if nxt is None:
                kids[(cur, side)] = k
                px, py = pos[cur]
                pos[k] = (px + (-1 if side == 0 else 1) * dx / (2 ** (depth - 1)), py + dy)
                break
            cur, depth = nxt, depth + 1
    edges = [(p, c) for (p, _), c in kids.items()]
    return tree(pos, edges, r, fill, sz, {k: k for k in pos}), pos


def branch(x, y, lab="", w=22, h=14, fill="#ffffff", sz=6.4):
    """a library branch building (graph vertex): box with a low roof, label inside; (x, y) = centre"""
    out = PG(f"{f1(x - w / 2 - 2)},{f1(y - h / 2)} {f1(x)},{f1(y - h / 2 - 6)} {f1(x + w / 2 + 2)},{f1(y - h / 2)}", "#ffffff", 0.9)
    out += R(f1(x - w / 2), f1(y - h / 2), w, h, fill, 0.9)
    if lab != "":
        out += N(f1(x), f1(y + sz * 0.36), str(lab), sz)
    return out


def road(x1, y1, x2, y2, wt=None, r=11, w=0.9, d=None, ar=False, off=6, sz=6.4, t=0.5):
    """a road between two branches (graph edge) with its length written beside the middle"""
    out = edge(x1, y1, x2, y2, r, r, w, d, ar)
    if wt is not None:
        mx, my = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
        s = math.hypot(x2 - x1, y2 - y1) or 1
        nx, ny = -(y2 - y1) / s, (x2 - x1) / s
        out += N(f1(mx + nx * off), f1(my + ny * off + sz * 0.36), str(wt), sz)
    return out


def book(x, y, lab="", w=12, h=30, fill="#ffffff", sz=6):
    """an upright book on a shelf, (x, y) = bottom-left; label above the spine"""
    out = R(f1(x), f1(y - h), w, h, fill, 0.9) + L(f1(x + 2), f1(y - h + 4), f1(x + w - 2), f1(y - h + 4), 0.6)
    if lab != "":
        out += N(f1(x + w / 2), f1(y - h / 2 + sz * 0.36), str(lab), sz)
    return out


def flatbook(x, y, lab="", w=34, h=9, fill="#ffffff", sz=6):
    """a book lying flat (on the returns cart), (x, y) = top-left"""
    out = R(f1(x), f1(y), w, h, fill, 0.9) + L(f1(x + 3), f1(y), f1(x + 3), f1(y + h), 0.6)
    if lab != "":
        out += N(f1(x + w / 2 + 1.5), f1(y + h / 2 + sz * 0.36), str(lab), sz)
    return out


def person(x, y, s=1.0, fill="#ffffff"):
    """a reader standing in line, (x, y) = feet"""
    return (C(f1(x), f1(y - 17 * s), f1(3.2 * s), fill, 0.9)
            + P(f"M {f1(x - 5 * s)} {f1(y)} L {f1(x - 4 * s)} {f1(y - 12 * s)} Q {f1(x)} {f1(y - 14.5 * s)} {f1(x + 4 * s)} {f1(y - 12 * s)} L {f1(x + 5 * s)} {f1(y)}", fill, 0.9))


def shelf(x1, x2, y, w=1):
    return L(f1(x1), f1(y), f1(x2), f1(y), w)


def axes(x0=24, y0=120, x1=226, y1=16):
    return L(x0, y0, x1, y0, 0.9, ar=True) + L(x0, y0, x0, y1, 0.9, ar=True)


def curve(fx, a, b, x0, y0, sx, sy, n=50, w=1.1, d=None, ymin=8):
    """y = fx(t) for t in [a, b] in screen coordinates x0 + t*sx, y0 - fx(t)*sy (clipped at the top)"""
    pts = []
    for i in range(n + 1):
        t = a + (b - a) * i / n
        yy = y0 - fx(t) * sy
        if yy < ymin:
            break
        pts.append((x0 + t * sx, yy))
    return poly(pts, w, d)


def brace(x1, x2, y, lab, sz=6.2, up=False):
    """a bracket under (or over) [x1, x2] with a label"""
    s = -1 if up else 1
    out = P(f"M {f1(x1)} {f1(y - 3 * s)} L {f1(x1)} {f1(y)} L {f1(x2)} {f1(y)} L {f1(x2)} {f1(y - 3 * s)}", "none", 0.7)
    return out + N(f1((x1 + x2) / 2), f1(y + (8 if not up else -3) ), lab, sz)


def ptr(x1, y1, x2, y2, w=0.8, d=None):
    """a 'see next' slip / pointer arrow"""
    return L(f1(x1), f1(y1), f1(x2), f1(y2), w, d=d, ar=True)


def listnode(x, y, lab, w=26, h=12, sz=6.4):
    """linked-list cell: [ key | • ] with a divider; (x, y) = top-left; returns svg; pointer leaves at x + w - 4"""
    return (R(f1(x), f1(y), w, h, "#ffffff", 0.9) + L(f1(x + w - 8), f1(y), f1(x + w - 8), f1(y + h), 0.7)
            + N(f1(x + (w - 8) / 2), f1(y + h / 2 + sz * 0.36), str(lab), sz) + C(f1(x + w - 4), f1(y + h / 2), 1.2, "#000000", 0.5))


# ---------------------------------------------------------------- writers
def _lt(s):
    """inside $...$, a bare '<' or '>' would start an HTML tag: write \\lt / \\gt"""
    fix = lambda m: re.sub(r"(?<![a-z\"/])>", r"\\gt ", re.sub(r"<(?!/?(span|b|strong|em|i|br|sup|sub)\b)", r"\\lt ", m.group(0)))
    return re.sub(r"\$\$[\s\S]*?\$\$|\$[^$]+\$", fix, s)


_SUB = dict(zip("0123456789aehijklmnoprstuvx", "₀₁₂₃₄₅₆₇₈₉ₐₑₕᵢⱼₖₗₘₙₒₚᵣₛₜᵤᵥₓ"))


def _unscore(svg_text):
    def fix(m):
        return re.sub(r"_\(?(\w)\)?", lambda k: _SUB.get(k.group(1), k.group(1)), m.group(0))
    return re.sub(r">[^<]*<", fix, svg_text)


def _light(s):
    s = s.replace('font-weight="bold"', 'font-weight="normal"')
    return re.sub(r'stroke-width="([\d.]+)"', lambda m: f'stroke-width="{min(float(m.group(1)), 1.2):g}"', s)


def finish(cards):
    for c in cards:
        c["drawingSvg"] = _light(_unscore(c["drawingSvg"]))
        for k in ("math", "statement", "personalConnection", "examTrap", "hint"):
            c[k] = _lt(c[k])
        for k in ("breakdown", "coreTranslation"):
            c[k] = [_lt(x) for x in c[k]]
    return cards


def write_all(cards, stories, tag="v"):
    cards = finish(sorted(cards, key=lambda c: c["id"]))
    with open(os.path.join(ROOT, "cards_dsa.js"), "w", encoding="utf-8") as fh:
        fh.write("/* DSA knowledge plates (all topics). Generated by scripts/build_dsa.py from scripts/subj_dsa_NN.py. */\n"
                 "window.MASTER_CARDS_DATA = (window.MASTER_CARDS_DATA || []).concat(\n" + json.dumps(cards, indent=2, ensure_ascii=False) + "\n);\n")
    # story bands: STORY n · STEP k · TAG, steps counted along each arc in card order
    topic_arc = {t: a for a, ts in ARCS.items() for t in ts}
    step, out = {}, {}
    for c in cards:
        cid = c["id"]
        if cid not in stories:
            continue
        a = topic_arc[(cid // 100) % 100]
        step[a] = step.get(a, 0) + 1
        s = stories[cid]
        out[str(cid)] = {"s": f"STORY {a} · STEP {step[a]} · {s['tag']}", "b": s["b"], "f": s["f"], "n": s["n"]}
    with open(os.path.join(ROOT, "story_dsa.js"), "w", encoding="utf-8") as fh:
        fh.write("/* DSA story bands: where each card sits in the big picture and what it links to. Generated by scripts/build_dsa.py. */\n"
                 "window.STORY_DATA = Object.assign(window.STORY_DATA || {}, " + json.dumps(out, indent=1, ensure_ascii=False) + ");\n")
    return cards, out
