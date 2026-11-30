"""Print what the AI extracted for one case, to judge by eye whether the checklist is right.

    python eval/show_items.py eval/results_private/m4_prompt_v3.json it_ex03
"""
import json
import sys

data = json.load(open(sys.argv[1], encoding="utf-8"))
for r in data["records"]:
    if r["case"] == sys.argv[2]:
        if r["failed"]:
            sys.exit(f"{r['case']} failed: {r['failed']}")
        print(f"{r['case']}: recall {r['recall']:.2f}, {len(r['items'])} items, {r['dropped']} dropped by the quote check")
        for i, it in enumerate(r["items"], 1):
            print(f"{i:2}. {it['requirement']}\n    quote: {it['source_quote']}")
        print("labelled but not found:", r["missed"])
        break
else:
    sys.exit("case not found")
