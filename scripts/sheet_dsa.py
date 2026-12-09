"""Contact sheet of DSA drawings -> sheet_dsa.html (not committed). Usage: python3 scripts/sheet_dsa.py [topic numbers...]"""
import re, json, sys
want = {int(a) for a in sys.argv[1:]}
t = open('cards_dsa.js').read(); i = re.search(r"\[\s*\{", t).start(); j = t.rindex("]") + 1
out = []
for c in json.loads(t[i:j]):
    if not want or int(c['topicId'][:2]) in want:
        out.append(f"<div style='width:480px;display:inline-block;vertical-align:top;margin:6px;font:11px sans-serif'><div style='border:1px solid #ccc;background:#fff'>{c['drawingSvg']}</div>{c['id']} {c['title']}<br>{c.get('drawingCaption','')}</div>")
open("sheet_dsa.html", "w").write("<meta charset=utf-8><body style='background:#eee'>" + "".join(out))
print(len(out), "drawings")
