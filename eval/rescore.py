"""Re-score finished runs with the old and the new verdict matching, without calling the AI.

    python eval/rescore.py m4_full            # reads eval/results_private/cache/m4_full/

Needs cache files written after the scorer fix (they hold `item_verdicts`). Older cache files have to be
recomputed once: delete them, or run `python eval/run_eval.py <config> --fresh`.
Prints, per case, which labels land on a different item with "best" than with "first", then the totals.
"""
import importlib.util
import json
import sys
from pathlib import Path

_spec = importlib.util.spec_from_file_location("run_eval", Path(__file__).parent / "run_eval.py")
run_eval = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(run_eval)
ROOT = run_eval.ROOT


def labels_of(case):
    for d in ("cases", "cases_private"):
        f = ROOT / "eval" / d / case / "labels.json"
        if f.exists():
            return json.loads(f.read_text(encoding="utf-8"))


def main(name):
    cache = ROOT / "eval" / "results_private" / "cache" / name
    tally = {"first": [0, 0, 0], "best": [0, 0, 0]}  # right, scored, false met
    for f in sorted(cache.glob("*.json")):
        rec = json.loads(f.read_text(encoding="utf-8"))
        if rec.get("failed") or not rec.get("item_verdicts"):
            if rec.get("verdicts"):
                print(f"{rec['case']}: no item_verdicts in the cache, run it again with --fresh")
            continue
        labels = labels_of(rec["case"])
        kept, results = rec["items"], rec["item_verdicts"]
        rows = {m: run_eval.flag_conflicts({"verdicts": run_eval.score_verdicts(kept, results, labels, m)})["verdicts"]
                for m in tally}
        for a, b in zip(rows["first"], rows["best"]):
            if a.get("item") != b.get("item"):
                print(f"{rec['case']}: {a['keys']} expected {a['expected']}: first item {a.get('item')} -> {a['got']}, "
                      f"best item {b.get('item')} -> {b['got']}")
        for m, rs in rows.items():
            rs = [r for r in rs if r["got"] != "not extracted"]
            tally[m][0] += sum(r["got"] == r["expected"] for r in rs)
            tally[m][1] += len(rs)
            tally[m][2] += sum(r["got"] == "met" and r["expected"] != "met" for r in rs)
    for m, (ok, n, fm) in tally.items():
        if n:
            print(f"{m:5}: accuracy {ok}/{n} = {ok / n:.3f}, false met {fm}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python eval/rescore.py <run name, e.g. m4_full>")
    main(sys.argv[1])
