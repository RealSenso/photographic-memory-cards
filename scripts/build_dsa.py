"""Builds the DSA subject: imports every scripts/subj_dsa_NN.py (each adds its cards and story bands through dsa_lib),
then writes cards_dsa.js and story_dsa.js from scratch and runs the checks in check_dsa.py.
Usage (from the repo root): python3 scripts/build_dsa.py
Do not run apply_subj_refine.py on dsa: the DSA modules have no FIX and are not patches."""
import glob, importlib, os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
import dsa_lib as D

for p in sorted(glob.glob(os.path.join(here, "subj_dsa_[0-9][0-9].py"))):
    importlib.import_module(os.path.basename(p)[:-3])

ids = [c["id"] for c in D.CARDS]
assert len(ids) == len(set(ids)), "duplicate card id"
cards, story = D.write_all(D.CARDS, D.STORY)
by_topic = {}
for c in cards:
    by_topic.setdefault(c["topicTitle"], 0)
    by_topic[c["topicTitle"]] += 1
for t, n in by_topic.items():
    print(f"  {t}: {n}")
print(f"DSA: {len(cards)} cards, {len(story)} story bands")
import check_dsa
sys.exit(check_dsa.run(cards, story))
