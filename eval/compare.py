"""Before and after, from two full result files.

    python eval/compare.py eval/results_private/m3_baseline.json eval/results_private/m4_prompt_v3.json

A case that failed counts as recall 0, because a student whose check fails gets nothing. The summary
inside each file only averages the cases that finished, which flatters a run with failures.
"""
import importlib.util
import json
import sys
from pathlib import Path

_spec = importlib.util.spec_from_file_location("run_eval", Path(__file__).parent / "run_eval.py")
run_eval = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(run_eval)

VERDICT_KEYS = ("verdicts_scored", "verdicts_conflicting", "verdicts_not_extracted", "verdict_accuracy",
                "verdict_accuracy_without_conflicts", "false_met", "false_met_rate")


def load(path):
    """Load a result file and score its verdicts with the current rules.

    Every label is scored, none is excluded. Re-scoring every file here with the same code keeps the
    comparison fair, also for files written by an older version of the scoring.
    """
    data = json.load(open(path, encoding="utf-8"))
    for rec in data["records"]:
        if not rec.get("failed"):
            run_eval.flag_conflicts(rec)
    fresh = run_eval.summarize(data["records"], None)
    data["summary"] = {**{k: v for k, v in data["summary"].items() if k not in VERDICT_KEYS},
                       **{k: fresh[k] for k in VERDICT_KEYS if k in fresh}}
    return data


def recalls(data, source=None):
    """case -> recall (None when the case failed)."""
    return {r["case"]: (None if r["failed"] else r["recall"])
            for r in data["records"] if source is None or r["source"] == source}


def mean_failed_as_zero(values):
    values = list(values)
    return round(sum(v or 0 for v in values) / len(values), 3) if values else "-"


def mean_common(a, b):
    common = [c for c in a if a[c] is not None and b.get(c) is not None]
    if not common:
        return "-", "-", 0
    return (round(sum(a[c] for c in common) / len(common), 3),
            round(sum(b[c] for c in common) / len(common), 3), len(common))


def changes(a, b, threshold=0.001):
    better = [(c, a[c] or 0, b[c] or 0) for c in a if c in b and (b[c] or 0) - (a[c] or 0) > threshold]
    worse = [(c, a[c] or 0, b[c] or 0) for c in a if c in b and (a[c] or 0) - (b[c] or 0) > threshold]
    return better, worse


def main(path_a, path_b):
    A, B = load(path_a), load(path_b)
    ra, rb = recalls(A), recalls(B)
    real_a, real_b = recalls(A, "real"), recalls(B, "real")
    cm_a, cm_b, n_common = mean_common(ra, rb)
    sa, sb = A["summary"], B["summary"]
    rows = [
        ("recall, real briefs (failed = 0)", mean_failed_as_zero(real_a.values()), mean_failed_as_zero(real_b.values())),
        ("recall, all cases (failed = 0)", mean_failed_as_zero(ra.values()), mean_failed_as_zero(rb.values())),
        (f"recall, the {n_common} cases both runs finished", cm_a, cm_b),
        ("failed cases", sa["failed_cases"], sb["failed_cases"]),
        ("items per brief", sa.get("items_per_brief", "-"), sb.get("items_per_brief", "-")),
        ("dropped by quote check", sa.get("dropped_by_quote_check", "-"), sb.get("dropped_by_quote_check", "-")),
        ("verdicts scored", sa.get("verdicts_scored", "-"), sb.get("verdicts_scored", "-")),
        ("labels on a merged item that cannot all be right", sa.get("verdicts_conflicting", "-"), sb.get("verdicts_conflicting", "-")),
        ("verdict accuracy (every label)", sa.get("verdict_accuracy", "-"), sb.get("verdict_accuracy", "-")),
        ("verdict accuracy without merged-item labels", sa.get("verdict_accuracy_without_conflicts", "-"), sb.get("verdict_accuracy_without_conflicts", "-")),
        ("false 'met' count", sa.get("false_met", "-"), sb.get("false_met", "-")),
        ("input tokens per case", sa.get("input_tokens_per_case", "-"), sb.get("input_tokens_per_case", "-")),
        ("output tokens per case", sa.get("output_tokens_per_case", "-"), sb.get("output_tokens_per_case", "-")),
        ("cost USD per case", sa.get("cost_usd_per_case", "-"), sb.get("cost_usd_per_case", "-")),
        ("retries", sa.get("retries", "-"), sb.get("retries", "-")),
    ]
    print(f"| metric | before ({A['config']['name']}) | after ({B['config']['name']}) |")
    print("|---|---|---|")
    for label, x, y in rows:
        print(f"| {label} | {x} | {y} |")
    better, worse = changes(ra, rb)
    print(f"\nBetter in {len(better)} cases, worse in {len(worse)}.")
    for title, group in (("Worse (check these first)", worse), ("Better", better)):
        if group:
            print(f"\n{title}:")
            for case, x, y in sorted(group, key=lambda t: t[1] - t[2], reverse=(title.startswith("Worse"))):
                print(f"  {case}: {x:.2f} -> {y:.2f}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: python eval/compare.py <before.json> <after.json>  (from eval/results_private)")
    main(sys.argv[1], sys.argv[2])
