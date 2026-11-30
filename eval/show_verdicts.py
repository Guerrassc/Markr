"""List every verdict of a run next to the expected one.

    python eval/show_verdicts.py eval/results_private/m4_full.json
"""
import json
import sys

data = json.load(open(sys.argv[1], encoding="utf-8"))
for r in data["records"]:
    for v in r.get("verdicts", []):
        got = v["got"] if v["got"] != "merged item" else v.get("actual", "?")
        mark = "ok " if got == v["expected"] else "XX "
        print(f"{mark}{r['case']:18} {'+'.join(v['keys']):42} expected {v['expected']:9} got {got}")
