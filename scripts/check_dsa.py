"""Static checks for the DSA cards (run by build_dsa.py): fields, statement markup, $ pairing, story links, drawing rules."""
import re

FIELDS = ["title", "math", "coreTranslation", "examTrap", "hint", "statement", "stmtKind", "breakdown",
          "personalConnection", "drawingSvg", "drawingCaption"]
KINDS = {"DEFINITION", "THEOREM", "PROPOSITION", "LEMMA", "COROLLARY", "ALGORITHM", "WORKED EXAMPLE"}
ALLOWED = re.compile(r'</?b>|<span class="(ln|ln in|ln in2|src)">|</span>')


def _textlen(s, sz):
    return len(s) * sz * 0.52


def run(cards, story):
    bad = 0
    ids = {c["id"] for c in cards}
    for c in cards:
        e = []
        for f in FIELDS:
            if not c.get(f):
                e.append(f"missing {f}")
        if c.get("stmtKind") not in KINDS:
            e.append(f"stmtKind {c.get('stmtKind')}")
        st = c.get("statement", "")
        for tag in re.findall(r"<[^>]+>", st):
            if not ALLOWED.fullmatch(tag):
                e.append(f"statement markup {tag}")
        if st.count("<span") != st.count("</span>"):
            e.append("unbalanced span")
        for k in ("statement", "hint", "personalConnection", "examTrap", "math"):
            if re.sub(r"\$\$", "", c.get(k, "")).count("$") % 2:
                e.append(f"odd $ in {k}")
        for k in ("breakdown", "coreTranslation"):
            for x in c.get(k, []):
                if re.sub(r"\$\$", "", x).count("$") % 2:
                    e.append(f"odd $ in {k}")
        for b in c.get("breakdown", []):
            if not b.startswith("<strong>"):
                e.append("breakdown bullet must start with <strong>")
        if not c.get("personalConnection", "").startswith("<strong>"):
            e.append("translation must start with a bold title")
        sv = c.get("drawingSvg", "")
        if 'viewBox="0 0 240 145"' not in sv:
            e.append("viewBox")
        if 'font-weight="bold"' in sv:
            e.append("bold text in drawing")
        for w in re.findall(r'stroke-width="([\d.]+)"', sv):
            if float(w) > 1.2:
                e.append(f"stroke {w}")
        for m in re.finditer(r'<text x="([\d.-]+)" y="([\d.-]+)" font-size="([\d.]+)"[^>]*text-anchor="(\w+)"[^>]*>([^<]*)<', sv):
            x, y, sz, a, s = float(m.group(1)), float(m.group(2)), float(m.group(3)), m.group(4), m.group(5)
            s = s.replace("&amp;", "&").replace("&lt;", "<")
            if "_" in s:
                e.append(f"underscore in drawing text: {s}")
            w = _textlen(s, sz)
            x0 = x - w / 2 if a == "middle" else x if a == "start" else x - w
            if x0 < 1 or x0 + w > 239 or y < sz * 0.7 or y > 144.5:
                e.append(f"text off canvas: {s!r} at {x:.0f},{y:.0f}")
        stb = story.get(str(c["id"]))
        if not stb:
            e.append("no story band")
        else:
            for kind in ("f", "n"):
                for lk in stb[kind]:
                    if lk[0] not in ids:
                        e.append(f"story link to unknown card {lk[0]}")
            if not stb["f"] and not stb["n"]:
                e.append("story band without links")
        if e:
            bad += 1
            print(f"{c['id']} {c['title'][:40]}: " + "; ".join(dict.fromkeys(e)))
    print("check_dsa:", "all cards pass" if not bad else f"{bad} cards with problems")
    return 1 if bad else 0
