"""Print what the checker said about the items of one case, with its evidence.

    python eval/show_evidence.py eval/results_private/m4_full__heldout.json own_m2 "ten cases"

The keyword is optional; it filters items whose requirement or quote contains it. Needs a result file from after
the scorer fix (it stores `item_verdicts`). Reads the private file, so do not paste the output anywhere public.
"""
import json
import sys

if len(sys.argv) < 3:
    sys.exit(__doc__)
rec = next(r for r in json.load(open(sys.argv[1], encoding="utf-8"))["records"] if r["case"] == sys.argv[2])
kw = sys.argv[3].lower() if len(sys.argv) > 3 else ""
for i, v in enumerate(rec.get("item_verdicts", [])):
    if kw in (v["requirement"] + " " + v["source_quote"]).lower():
        print(f"[{i}] {v['status'].upper():9} {v['requirement']}\n     quote:    {v['source_quote']}\n     evidence: {v['evidence']}\n")
