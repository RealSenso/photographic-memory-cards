"""Builds the ML subject: imports every scripts/subj_ml_NN.py (each defines TOPIC, CARDS = {k: {...}} and STORY = {id: story(...)})
and writes cards_ml.js and story_ml.js. Safe to re-run.  Usage: python3 scripts/build_ml.py [sheet]
With 'sheet' it also writes sheet_ml_NN.html contact sheets (one per topic) into the scratch folder given by $SHEET_DIR."""
import glob, importlib, os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
from ml_lib import make, write_all

cards, stories = [], {}
for p in sorted(glob.glob(os.path.join(here, "subj_ml_[0-9][0-9].py"))):
    mod = importlib.import_module(os.path.basename(p)[:-3])
    for k, v in mod.CARDS.items():
        cards.append(make(mod.TOPIC, k, v))
    stories.update({str(k): v for k, v in mod.STORY.items()})
    missing = {50000 + mod.TOPIC * 100 + k for k in mod.CARDS} - set(mod.STORY)
    assert not missing, f"no story band for {sorted(missing)}"
write_all(cards, stories)

if len(sys.argv) > 1 and sys.argv[1] == "sheet":
    out_dir = os.environ.get("SHEET_DIR", ".")
    by_topic = {}
    for c in cards:
        by_topic.setdefault(c["topicId"][:2], []).append(c)
    for t, cs in by_topic.items():
        html = "".join(f"<div style='width:380px;display:inline-block;vertical-align:top;margin:3px;font:9px sans-serif'>"
                       f"<div style='border:1px solid #ccc;background:#fff'>{c['drawingSvg']}</div><b>{c['id']}</b> {c['title']}<br>{c['drawingCaption']}</div>"
                       for c in cs)
        open(os.path.join(out_dir, f"sheet_ml_{t}.html"), "w").write("<meta charset=utf-8><body style='background:#eee'>" + html)
