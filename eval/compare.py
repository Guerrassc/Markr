"""Print a before/after table from two result files.

    python eval/compare.py eval/results/m3_baseline.json eval/results/<after>.json
"""
import json
import sys

KEYS = [("n_all", "cases scored"), ("recall_all", "requirement recall (all)"),
        ("recall_real", "requirement recall (real briefs)"), ("verdict_accuracy", "verdict accuracy"),
        ("false_met_rate", "false 'met' rate"), ("false_met", "false 'met' count"),
        ("verdicts_not_extracted", "verdicts lost (not extracted)"), ("items_per_brief", "items per brief"),
        ("dropped_by_quote_check", "dropped by quote check"), ("downgraded_by_evidence_check", "downgraded by evidence check"),
        ("median_call_seconds", "median seconds per call"), ("worst_call_seconds", "worst seconds per call"),
        ("retries", "retries"), ("failed_cases", "failed cases"), ("input_tokens_per_case", "input tokens per case"),
        ("output_tokens_per_case", "output tokens per case"), ("cost_usd_per_case", "cost USD per case")]

before, after = (json.load(open(p, encoding="utf-8")) for p in sys.argv[1:3])
print(f"| metric | before ({before['config']['name']}) | after ({after['config']['name']}) |")
print("|---|---|---|")
for k, label in KEYS:
    b, a = before["summary"].get(k, "-"), after["summary"].get(k, "-")
    if b != "-" or a != "-":
        print(f"| {label} | {b} | {a} |")
